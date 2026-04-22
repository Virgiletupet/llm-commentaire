"""Scoring déterministe (alternative / complément à la note LLM).

Permet de comparer la note générée par le LLM à une note calculée à partir des faits extraits.
"""
from __future__ import annotations

from typing import Any


def compute_rule_based_rating(analysis: dict[str, Any]) -> dict[str, Any]:
    """Note déterministe sur 10 basée sur les faits extraits.

    Heuristique simple :
    - +1 point par but (max 5)
    - +1 point si score serré (écart <= 1)
    - +0.5 par moment clé (max 2)
    - +0.5 si un carton rouge
    - +0.5 si > 1 changement de leader au score
    """
    goals = analysis.get("goals", []) or []
    cards = analysis.get("cards", []) or []
    key_moments = analysis.get("key_moments", []) or []
    final = analysis.get("final_score", {}) or {}

    score = min(len(goals), 5)

    home, away = final.get("home", 0) or 0, final.get("away", 0) or 0
    if abs(home - away) <= 1:
        score += 1

    score += min(0.5 * len(key_moments), 2)

    if any(c.get("type") in ("red", "second_yellow") for c in cards):
        score += 0.5

    lead_changes = _count_lead_changes(goals)
    if lead_changes > 1:
        score += 0.5

    return {
        "rating": round(min(score, 10), 2),
        "breakdown": {
            "goals": len(goals),
            "score_diff": abs(home - away),
            "key_moments": len(key_moments),
            "red_cards": sum(1 for c in cards if c.get("type") in ("red", "second_yellow")),
            "lead_changes": lead_changes,
        },
    }


def _count_lead_changes(goals: list[dict]) -> int:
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
