"""Note "réelle" d'un match basée sur les stats Opta (23_24_match_stats.csv).

On s'appuie uniquement sur les stats qui ont été *mesurées pendant le match*
(possession, tirs, tirs cadrés, corners, cartons, buts) — pas sur une
interprétation LLM. C'est donc un **proxy factuel** de la qualité du match,
comparable à l'évaluation "experts" faite par les sites d'analyse football.

Formule (0-10) :
- Buts (max 5)        → +0..4.0   (buts × 0.8, les 5 premiers seulement)
- Tirs cadrés (total) → +0..1.8   (min(total/12, 1) × 1.8)
- Équilibre           → +0..1.8   ((1 - |Δposs|/50) × 1.8)
- Intensité           → +0..1.4   (min((corners+fouls)/30, 1) × 1.4)
- Score serré         → +0..1.0   (écart 0 → 1.0, 1 → 0.6, 2 → 0.3, 3+ → 0)

→ Borné à [0, 10], arrondi à 1 décimale.
"""
from __future__ import annotations

import math
from typing import Any

import pandas as pd


STAT_KEYS = {
    "Possession %": "possession",
    "Shots": "shots",
    "Shots on target": "shots_on_target",
    "Corners": "corners",
    "Fouls conceded": "fouls",
    "Yellow cards": "yellow_cards",
    "Goal": "goals",
}


def stats_as_dict(stats_df: pd.DataFrame, match_id: int) -> dict[str, dict[str, float]]:
    """Retourne un dict {stat_key: {home, away}} pour un match donné."""
    rows = stats_df[stats_df["id"] == match_id]
    out: dict[str, dict[str, float]] = {}
    for _, row in rows.iterrows():
        k = STAT_KEYS.get(row["Stat"])
        if not k:
            continue
        try:
            out[k] = {
                "home": float(row["homeTeamStats"]),
                "away": float(row["awayTeamStats"]),
            }
        except (ValueError, TypeError):
            continue
    return out


def compute_real_rating(stats: dict[str, dict[str, float]]) -> dict[str, Any]:
    """Calcule une note 0-10 + détails à partir du dict stats Opta."""
    goals_h = stats.get("goals", {}).get("home", 0)
    goals_a = stats.get("goals", {}).get("away", 0)
    total_goals = goals_h + goals_a

    sot_h = stats.get("shots_on_target", {}).get("home", 0)
    sot_a = stats.get("shots_on_target", {}).get("away", 0)
    total_sot = sot_h + sot_a

    poss_h = stats.get("possession", {}).get("home", 50)
    poss_a = stats.get("possession", {}).get("away", 50)
    poss_diff = abs(poss_h - poss_a)

    corners_h = stats.get("corners", {}).get("home", 0)
    corners_a = stats.get("corners", {}).get("away", 0)
    fouls_h = stats.get("fouls", {}).get("home", 0)
    fouls_a = stats.get("fouls", {}).get("away", 0)
    intensity_total = corners_h + corners_a + fouls_h + fouls_a

    score_diff = abs(goals_h - goals_a)

    # Composants
    goals_score = min(total_goals, 5) * 0.8            # 0..4.0
    sot_score = min(total_sot / 12, 1.0) * 1.8          # 0..1.8
    balance_score = max(0.0, 1 - poss_diff / 50) * 1.8  # 0..1.8
    intensity_score = min(intensity_total / 30, 1.0) * 1.4  # 0..1.4
    if score_diff == 0:
        tight = 1.0
    elif score_diff == 1:
        tight = 0.6
    elif score_diff == 2:
        tight = 0.3
    else:
        tight = 0.0

    total = goals_score + sot_score + balance_score + intensity_score + tight
    total = max(0.0, min(total, 10.0))

    return {
        "rating": round(total, 1),
        "breakdown": {
            "goals": round(goals_score, 2),
            "shots_on_target": round(sot_score, 2),
            "balance": round(balance_score, 2),
            "intensity": round(intensity_score, 2),
            "tight_score": round(tight, 2),
        },
        "raw": {
            "total_goals": total_goals,
            "total_shots_on_target": total_sot,
            "possession_diff": poss_diff,
            "corners+fouls": intensity_total,
            "score_diff": score_diff,
        },
    }


def compute_real_rating_for_match(stats_df: pd.DataFrame, match_id: int) -> dict[str, Any] | None:
    """Raccourci : charge les stats du match puis compute_real_rating."""
    stats = stats_as_dict(stats_df, match_id)
    if not stats:
        return None
    return compute_real_rating(stats)
