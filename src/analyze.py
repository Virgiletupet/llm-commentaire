"""Analyse des commentaires par LLM (Groq — Llama 3.3 70B).

Deux appels principaux :
- analyze_match : commentaire brut -> JSON structuré (résumé, buts, cartons, ...)
- score_match   : JSON structuré -> note /10 + justification
"""
from __future__ import annotations

import json
import os
import time
from typing import Any

from groq import BadRequestError, Groq, RateLimitError

DEFAULT_MODEL = "llama-3.3-70b-versatile"


SYSTEM_PROMPT = """Tu es un analyste de football professionnel spécialisé en Premier League anglaise.
Tu reçois les commentaires minute-par-minute d'un match (en anglais) et tu extrais une analyse structurée.
Tu réponds UNIQUEMENT en JSON valide, sans texte avant ni après, sans markdown."""


ANALYZE_PROMPT = """Analyse les commentaires du match de Premier League ci-dessous et produis un JSON avec cette structure exacte :

{
  "summary": "résumé narratif du match en 3-5 phrases, en FRANÇAIS",
  "teams": {"home": "équipe à domicile", "away": "équipe visiteuse"},
  "final_score": {"home": <int>, "away": <int>},
  "goals": [
    {"minute": <int>, "scorer": "nom", "team": "home|away", "assist": "nom ou null", "type": "open_play|penalty|free_kick|header|own_goal"}
  ],
  "cards": [
    {"minute": <int>, "player": "nom", "team": "home|away", "type": "yellow|red|second_yellow"}
  ],
  "substitutions": [
    {"minute": <int>, "team": "home|away", "player_off": "nom", "player_on": "nom"}
  ],
  "key_moments": [
    {"minute": <int>, "description": "moment fort hors buts (occasion ratée, arrêt décisif...)"}
  ],
  "man_of_the_match": "joueur ayant le plus marqué le match"
}

Règles :
- Identifie les équipes depuis l'introduction ("welcome to ... between X and Y at <stadium>" — la 1ère équipe est à domicile).
- Si une info est absente, mets [] ou null.
- N'invente aucune donnée : uniquement ce qui figure dans les commentaires.
- **CRITIQUE : Dans TOUTES les listes (goals, cards, substitutions, key_moments), la clé `minute` est UNIQUEMENT un entier simple sans guillemets.** Exemples valides : `"minute": 45`, `"minute": 72`, `"minute": 93`. Exemples INTERDITS : `"minute": "90+3"`, `"minute": 45+1`, `"minute": "45+2"`. Pour le temps additionnel, calcule la minute réelle en entier (45+1 → 46, 90+3 → 93).
- Le résumé DOIT être en français, même si les commentaires sont en anglais.
- Ton JSON doit être strictement valide — pas d'expression mathématique dans les valeurs, pas de commentaire, pas de trailing comma.

Commentaires :
---
{commentary}
---"""


SCORE_PROMPT = """À partir de l'analyse structurée ci-dessous, attribue une note sur 10 à la qualité/intensité du match.

Critères :
- Nombre et qualité des buts
- Rebondissements de score
- Moments forts hors buts
- Tension (cartons, temps additionnel décisif)
- Équilibre entre les deux équipes

Réponds UNIQUEMENT en JSON :
{
  "rating": <float entre 0 et 10>,
  "justification": "2-3 phrases en FRANÇAIS"
}

Analyse :
---
{analysis}
---"""


def _get_client() -> Groq:
    """Construit le client Groq en lisant GROQ_API_KEY depuis l'environnement."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY manquante — crée un fichier .env avec : GROQ_API_KEY=gsk_..."
        )
    return Groq(api_key=api_key)


_LAST_USAGE: dict[str, Any] = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "model": ""}


def last_usage() -> dict[str, Any]:
    """Retourne les tokens du dernier appel LLM."""
    return dict(_LAST_USAGE)


def call_llm(
    system: str,
    user: str,
    *,
    max_tokens: int = 4096,
    temperature: float = 0.2,
    max_retries: int = 2,
) -> dict[str, Any]:
    """Envoie un prompt à Groq et parse la réponse JSON, avec retry automatique."""
    client = _get_client()
    model = os.getenv("GROQ_MODEL") or DEFAULT_MODEL

    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ]

    for attempt in range(max_retries + 1):
        try:
            resp = client.chat.completions.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                response_format={"type": "json_object"},
                messages=messages,
            )
            usage = resp.usage
            _LAST_USAGE.update({
                "prompt_tokens": getattr(usage, "prompt_tokens", 0),
                "completion_tokens": getattr(usage, "completion_tokens", 0),
                "total_tokens": getattr(usage, "total_tokens", 0),
                "model": model,
            })
            return json.loads(resp.choices[0].message.content)
        except BadRequestError as e:
            # JSON invalide produit par le modèle → on lui demande de corriger
            if attempt >= max_retries:
                raise
            messages.append({
                "role": "user",
                "content": (
                    "Ta réponse précédente contenait du JSON invalide. "
                    "Rappel critique : toutes les minutes sont des ENTIERS SIMPLES "
                    "(ex. 93, pas \"90+3\" ni 90+2). Recommence avec un JSON "
                    "strictement valide respectant la structure demandée."
                ),
            })
            time.sleep(1.5)
        except RateLimitError:
            # Rate limit → backoff exponentiel
            if attempt >= max_retries:
                raise
            wait = 10 * (attempt + 1)
            time.sleep(wait)
        except json.JSONDecodeError:
            if attempt >= max_retries:
                raise
            time.sleep(1.5)

    raise RuntimeError("call_llm: retries épuisées sans JSON valide")


def analyze_match(commentary: str) -> dict[str, Any]:
    """Transforme le commentaire brut d'un match en dict structuré."""
    return call_llm(SYSTEM_PROMPT, ANALYZE_PROMPT.replace("{commentary}", commentary))


def analyze_match_with_usage(commentary: str) -> tuple[dict[str, Any], dict[str, Any]]:
    """Comme analyze_match, mais retourne aussi le tracking tokens."""
    result = analyze_match(commentary)
    return result, last_usage()


def score_match(analysis: dict[str, Any]) -> dict[str, Any]:
    """Attribue une note /10 au match à partir de son analyse structurée."""
    user = SCORE_PROMPT.replace("{analysis}", json.dumps(analysis, ensure_ascii=False, indent=2))
    return call_llm(SYSTEM_PROMPT, user, max_tokens=512)


def score_match_with_usage(analysis: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    result = score_match(analysis)
    return result, last_usage()
