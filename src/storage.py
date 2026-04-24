"""Lecture et écriture du fichier results/matches.json (source de vérité de l'UI).

Le JSON a la forme :
    {"<match_id>": {match_id, date, stadium, teams, final_score, goals, cards, ...}}

Cf. `design_handoff_llm_commentaire/data.jsx` pour la structure exacte.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
RESULTS_PATH = ROOT / "results" / "matches.json"


def load_matches() -> dict[str, dict[str, Any]]:
    """Charge le JSON. Retourne un dict vide si absent ou vide."""
    if not RESULTS_PATH.exists():
        return {}
    try:
        data = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    if not isinstance(data, dict):
        return {}
    return {str(k): _normalize(v) for k, v in data.items() if isinstance(v, dict)}


def save_match(match: dict[str, Any]) -> None:
    """Ajoute ou remplace un match dans le JSON."""
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = load_matches()
    data[str(match["match_id"])] = match
    RESULTS_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _normalize(match: dict[str, Any]) -> dict[str, Any]:
    """Aplatis un match produit par notre pipeline (forme {analysis: {...}, llm_score, rule_score})
    vers la forme à plat attendue par l'UI.
    """
    if "analysis" not in match:
        return match
    analysis = match["analysis"]
    flat = {
        "match_id": match.get("match_id"),
        "date": match.get("date", ""),
        "stadium": match.get("stadium", ""),
        "referee": match.get("referee", ""),
        "journee": match.get("journee", ""),
        "teams": analysis.get("teams", {"home": "", "away": ""}),
        "teams_short": match.get("teams_short", _derive_short(analysis.get("teams", {}))),
        "final_score": analysis.get("final_score", {"home": 0, "away": 0}),
        "summary": analysis.get("summary", ""),
        "man_of_the_match": analysis.get("man_of_the_match", ""),
        "goals": analysis.get("goals", []) or [],
        "cards": analysis.get("cards", []) or [],
        "substitutions": analysis.get("substitutions", []) or [],
        "key_moments": analysis.get("key_moments", []) or [],
        "stats": match.get("stats", {}),
        "llm_score": match.get("llm_score", {"rating": 0, "justification": ""}),
        "rule_score": match.get("rule_score", {"rating": 0, "breakdown": {}}),
    }
    return flat


def _derive_short(teams: dict[str, str]) -> dict[str, str]:
    def code(name: str) -> str:
        name = (name or "").strip().upper()
        return "".join(c for c in name if c.isalpha())[:3] or "???"
    return {"home": code(teams.get("home", "")), "away": code(teams.get("away", ""))}
