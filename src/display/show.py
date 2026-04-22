"""Affichage des résultats d'analyse (console + export JSON/tableau)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


def print_match_report(analysis: dict[str, Any], score: dict[str, Any]) -> None:
    """Affichage console d'un rapport de match."""
    teams = analysis.get("teams", {})
    final = analysis.get("final_score", {})
    print("=" * 60)
    print(f"  {teams.get('home', '?')} {final.get('home', '?')} - {final.get('away', '?')} {teams.get('away', '?')}")
    print("=" * 60)
    print("\nRésumé :")
    print(f"  {analysis.get('summary', '')}")

    print(f"\nButs ({len(analysis.get('goals', []))}) :")
    for g in analysis.get("goals", []) or []:
        assist = f" (p. {g.get('assist')})" if g.get("assist") else ""
        print(f"  {g.get('minute')}' — {g.get('scorer')} [{g.get('team')}]{assist} — {g.get('type')}")

    cards = analysis.get("cards", []) or []
    if cards:
        print(f"\nCartons ({len(cards)}) :")
        for c in cards:
            print(f"  {c.get('minute')}' — {c.get('player')} [{c.get('team')}] — {c.get('type')}")

    km = analysis.get("key_moments", []) or []
    if km:
        print(f"\nMoments clés :")
        for m in km:
            print(f"  {m.get('minute')}' — {m.get('description')}")

    motm = analysis.get("man_of_the_match")
    if motm:
        print(f"\nHomme du match : {motm}")

    print("\n" + "-" * 60)
    print(f"Note : {score.get('rating')}/10")
    print(f"Justification : {score.get('justification', '')}")
    print("-" * 60)


def save_analysis_json(analysis: dict[str, Any], path: Path | str) -> None:
    Path(path).write_text(json.dumps(analysis, ensure_ascii=False, indent=2), encoding="utf-8")


def goals_dataframe(analysis: dict[str, Any]) -> pd.DataFrame:
    """Transforme la liste des buts en DataFrame pour affichage tabulaire."""
    return pd.DataFrame(analysis.get("goals", []) or [])
