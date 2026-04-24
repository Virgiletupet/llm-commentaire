"""CLI : analyse un match EPL via LLM et affiche le rapport.

Usage :
    python -m src.main --match-id 93323
    python -m src.main --match-id 93323 --rule-based --out results/93323.json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from dotenv import load_dotenv

from analyze import analyze_match, score_match
from load_data import extract_teams_from_events, load_matches
from scoring import compute_rule_based_rating


def print_report(analysis: dict, llm_score: dict, rule_score: dict | None = None) -> None:
    """Affiche un rapport lisible en console."""
    teams = analysis.get("teams", {})
    final = analysis.get("final_score", {})

    print("=" * 60)
    print(f"  {teams.get('home', '?')} {final.get('home', '?')} - {final.get('away', '?')} {teams.get('away', '?')}")
    print("=" * 60)
    print("\nResume :")
    print(f"  {analysis.get('summary', '')}")

    goals = analysis.get("goals", []) or []
    print(f"\nButs ({len(goals)}) :")
    for g in goals:
        assist = f" (p. {g['assist']})" if g.get("assist") else ""
        print(f"  {g.get('minute')}' - {g.get('scorer')} [{g.get('team')}]{assist} - {g.get('type')}")

    cards = analysis.get("cards", []) or []
    if cards:
        print(f"\nCartons ({len(cards)}) :")
        for c in cards:
            print(f"  {c.get('minute')}' - {c.get('player')} [{c.get('team')}] - {c.get('type')}")

    km = analysis.get("key_moments", []) or []
    if km:
        print("\nMoments cles :")
        for m in km:
            print(f"  {m.get('minute')}' - {m.get('description')}")

    motm = analysis.get("man_of_the_match")
    if motm:
        print(f"\nHomme du match : {motm}")

    print("\n" + "-" * 60)
    print(f"Note LLM : {llm_score.get('rating')}/10")
    print(f"  -> {llm_score.get('justification', '')}")
    if rule_score:
        print(f"\nNote regles : {rule_score['rating']}/10")
        print(f"  Detail : {rule_score['breakdown']}")
    print("-" * 60)


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(description="Analyse LLM d'un match EPL")
    parser.add_argument("--match-id", type=int, required=True, help="id du match (colonne `id` du CSV)")
    parser.add_argument("--rule-based", action="store_true", help="Ajouter la note par regles")
    parser.add_argument("--out", default=None, help="Exporter le JSON complet dans ce fichier")
    args = parser.parse_args()

    matches = load_matches()
    row = matches[matches["id"] == args.match_id]
    if row.empty:
        raise SystemExit(f"match_id {args.match_id} introuvable")
    row = row.iloc[0]

    home, away = extract_teams_from_events(row["events"])
    print(f"Match {args.match_id} - {home or '?'} vs {away or '?'} ({row['Date']})")
    print("Appel LLM en cours...\n")

    analysis = analyze_match(row["events"])
    llm_score = score_match(analysis)
    rule_score = compute_rule_based_rating(analysis) if args.rule_based else None

    print_report(analysis, llm_score, rule_score)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "match_id": args.match_id,
            "analysis": analysis,
            "llm_score": llm_score,
            "rule_score": rule_score,
        }
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nSauvegarde : {out_path}")


if __name__ == "__main__":
    main()
