"""Note déterministe basée sur les faits extraits — sert de contre-vérification à la note LLM.

Heuristique simple :
- +1 point par but (max 5)
- +1 si score serré (écart <= 1 but)
- +0.5 par moment clé (max 2)
- +0.5 si carton rouge
- +0.5 si >1 changement de leader au score
"""
from __future__ import annotations

from typing import Any


def compute_rule_based_rating(analysis: dict[str, Any]) -> dict[str, Any]:
    """Calcule une note /10 à partir du dict d'analyse produit par le LLM."""
    goals = analysis.get("goals", []) or []
    cards = analysis.get("cards", []) or []
    key_moments = analysis.get("key_moments", []) or []
    final = analysis.get("final_score", {}) or {}

    score = 0.0
    score += min(len(goals), 5)

    home = final.get("home", 0) or 0
    away = final.get("away", 0) or 0
    if abs(home - away) <= 1:
        score += 1

    score += min(0.5 * len(key_moments), 2)

    if any(c.get("type") in ("red", "second_yellow") for c in cards):
        score += 0.5

    if _count_lead_changes(goals) > 1:
        score += 0.5

    return {
        "rating": round(min(score, 10), 2),
        "breakdown": {
            "goals": len(goals),
            "score_diff": abs(home - away),
            "key_moments": len(key_moments),
            "red_cards": sum(1 for c in cards if c.get("type") in ("red", "second_yellow")),
            "lead_changes": _count_lead_changes(goals),
        },
    }


def _count_lead_changes(goals: list[dict]) -> int:
    """Nombre de fois où l'équipe qui mène au score change."""
    home, away, leader, changes = 0, 0, None, 0
    for g in sorted(goals, key=lambda x: x.get("minute", 0) or 0):
        if g.get("team") == "home":
            home += 1
        elif g.get("team") == "away":
            away += 1
        new_leader = "home" if home > away else "away" if away > home else None
        if new_leader and new_leader != leader:
            if leader is not None:
                changes += 1
            leader = new_leader
    return changes
