"""Point d'entrée : analyse un match EPL depuis le dataset Kaggle."""
from __future__ import annotations

import argparse
from pathlib import Path

from dotenv import load_dotenv

from pipeline.load_data import commentaries_for_match, load_commentary
from pipeline.preprocess import commentary_to_text
from llm.analyze import analyze_match, score_match
from llm.client import LLMClient
from scoring.compute import compute_rule_based_rating
from display.show import print_match_report, save_analysis_json


def main() -> None:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Analyse LLM d'un match EPL")
    parser.add_argument("--match-id", required=True, help="ID du match à analyser")
    parser.add_argument("--csv", default=None, help="Chemin du CSV de commentaires")
    parser.add_argument("--out", default=None, help="Fichier JSON de sortie (optionnel)")
    parser.add_argument("--rule-based", action="store_true", help="Ajouter un score basé sur des règles")
    args = parser.parse_args()

    df = load_commentary(args.csv)
    match_df = commentaries_for_match(df, args.match_id)
    if match_df.empty:
        raise SystemExit(f"Aucun commentaire trouvé pour match_id={args.match_id}")

    text = commentary_to_text(match_df)
    client = LLMClient()
    analysis = analyze_match(text, client=client)
    score = score_match(analysis, client=client)

    print_match_report(analysis, score)

    if args.rule_based:
        rule = compute_rule_based_rating(analysis)
        print(f"\nNote (règles) : {rule['rating']}/10")
        print(f"  Détail : {rule['breakdown']}")

    if args.out:
        save_analysis_json({"analysis": analysis, "llm_score": score}, Path(args.out))
        print(f"\nSauvegardé dans {args.out}")


if __name__ == "__main__":
    main()
