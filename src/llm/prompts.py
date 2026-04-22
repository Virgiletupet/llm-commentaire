"""Prompts système pour l'analyse LLM des commentaires de match EPL."""

SYSTEM_ANALYST = """Tu es un analyste de football professionnel spécialisé en Premier League anglaise.
Tu reçois les commentaires minute-par-minute d'un match et tu dois en extraire une analyse structurée.
Réponds UNIQUEMENT en JSON valide, sans texte avant ni après."""


SUMMARY_AND_FACTS_PROMPT = """Analyse les commentaires du match ci-dessous et produis un JSON avec la structure exacte suivante :

{
  "summary": "résumé narratif du match en 3-5 phrases, en français",
  "teams": {"home": "...", "away": "..."},
  "final_score": {"home": <int>, "away": <int>},
  "goals": [
    {"minute": <int>, "scorer": "...", "team": "home|away", "assist": "... ou null", "type": "open_play|penalty|free_kick|header|own_goal"}
  ],
  "cards": [
    {"minute": <int>, "player": "...", "team": "home|away", "type": "yellow|red|second_yellow"}
  ],
  "substitutions": [
    {"minute": <int>, "team": "home|away", "player_off": "...", "player_on": "..."}
  ],
  "key_moments": [
    {"minute": <int>, "description": "moment décisif ou spectaculaire hors buts"}
  ],
  "man_of_the_match": "nom du joueur ayant le plus marqué le match selon les commentaires"
}

Règles :
- Si une information est absente, mets une liste vide [] ou null.
- Ne fabrique aucune donnée : appuie-toi uniquement sur les commentaires fournis.
- Les minutes sont des entiers (ex. 90 pour 90+3, précise dans description si temps additionnel).

Commentaires du match :
---
{commentary}
---"""


SCORING_PROMPT = """À partir de l'analyse structurée d'un match ci-dessous, attribue une note sur 10 à la qualité/intensité du match.

Critères :
- Nombre et qualité des buts (spectaculaires, tardifs, rebondissements)
- Rebondissements de score
- Moments forts hors buts (occasions, arrêts, gestes techniques)
- Tension et intensité (cartons, temps additionnel décisif)
- Équilibre entre les deux équipes

Réponds UNIQUEMENT en JSON :
{
  "rating": <float entre 0 et 10>,
  "justification": "2-3 phrases en français expliquant la note"
}

Analyse :
---
{analysis}
---"""
