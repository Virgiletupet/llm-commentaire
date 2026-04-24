"""Analyse LLM en batch de tous les matchs du dataset EPL → results/matches.json.

Usage :
    python -m src.batch_analyze              # tous les matchs pas encore analysés
    python -m src.batch_analyze --limit 5    # juste 5 matchs (test)
    python -m src.batch_analyze --clear      # reset results/matches.json d'abord
    python -m src.batch_analyze --sleep 5    # pause entre matchs (défaut 3s)

Reprise automatique : le script saute les matchs déjà présents dans results/matches.json.
Sauvegarde incrémentale après chaque match → coupure sans perte.
"""
from __future__ import annotations

import argparse
import json
import time
import traceback
from datetime import datetime
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

from src.analyze import analyze_match_with_usage, score_match_with_usage
from src.load_data import download_dataset, load_matches as load_csv, load_stats, stats_for_match
from src.monitoring import log_groq_call
from src.scoring import compute_rule_based_rating
from src.storage import RESULTS_PATH
from src.ui.crests import team_code


STAT_NAMES = {
    "Possession %": "possession",
    "Shots": "shots",
    "Shots on target": "shots_on_target",
    "Corners": "corners",
    "Fouls conceded": "fouls",
}


def derive_journee(matches_csv: pd.DataFrame) -> dict[int, str]:
    """Assigne un numéro de journée J1..J38 en groupant par semaine de date.

    Approximation : on trie par date, on crée un groupe par tranche de 3 jours consécutifs.
    """
    df = matches_csv[["id", "Date"]].copy()
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)

    out: dict[int, str] = {}
    current_j = 1
    current_group_end = None
    for _, row in df.iterrows():
        if current_group_end is None or row["Date"] - current_group_end > pd.Timedelta(days=3):
            if current_group_end is not None:
                current_j += 1
            current_group_end = row["Date"]
        else:
            current_group_end = max(current_group_end, row["Date"])
        out[int(row["id"])] = f"J{current_j}"
    return out


def enrich_stats(stats_df: pd.DataFrame, match_id: int) -> dict:
    try:
        pivot = stats_for_match(stats_df, match_id)
    except Exception:
        return {}
    out: dict[str, dict] = {}
    for stat_name, ui_key in STAT_NAMES.items():
        if stat_name in pivot.index:
            row = pivot.loc[stat_name]
            try:
                out[ui_key] = {
                    "home": float(row["homeTeamStats"]),
                    "away": float(row["awayTeamStats"]),
                }
            except (ValueError, TypeError):
                continue
    return out


def build_match_record(
    row: pd.Series,
    analysis: dict,
    llm_score: dict,
    rule_score: dict,
    stats: dict,
    journee: str,
) -> dict:
    teams = analysis.get("teams") or {"home": "", "away": ""}
    return {
        "match_id": int(row["id"]),
        "date": str(row["Date"])[:10],
        "stadium": str(row["Stadium"]) if pd.notna(row["Stadium"]) else "",
        "referee": str(row["Referee"]) if pd.notna(row["Referee"]) else "",
        "journee": journee,
        "teams": {
            "home": teams.get("home", "") or "",
            "away": teams.get("away", "") or "",
        },
        "teams_short": {
            "home": team_code(teams.get("home", "")),
            "away": team_code(teams.get("away", "")),
        },
        "final_score": analysis.get("final_score") or {"home": 0, "away": 0},
        "summary": analysis.get("summary", "") or "",
        "man_of_the_match": analysis.get("man_of_the_match", "") or "",
        "goals": analysis.get("goals") or [],
        "cards": analysis.get("cards") or [],
        "substitutions": analysis.get("substitutions") or [],
        "key_moments": analysis.get("key_moments") or [],
        "stats": stats,
        "llm_score": llm_score,
        "rule_score": rule_score,
    }


def load_existing() -> dict:
    if not RESULTS_PATH.exists():
        return {}
    try:
        data = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def save_results(results: dict) -> None:
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(
        json.dumps(results, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Batch d'analyse LLM de tous les matchs EPL")
    parser.add_argument("--limit", type=int, default=None, help="Nombre max de matchs à traiter")
    parser.add_argument("--clear", action="store_true", help="Vider results/matches.json d'abord")
    parser.add_argument("--sleep", type=float, default=3.0, help="Pause entre matchs (s)")
    args = parser.parse_args()

    load_dotenv()

    print(f"[{datetime.now():%H:%M:%S}] Téléchargement / chargement du dataset...")
    download_dataset()
    matches_csv = load_csv()
    stats_df = load_stats()
    journees = derive_journee(matches_csv)
    print(f"[{datetime.now():%H:%M:%S}] {len(matches_csv)} matchs disponibles dans le CSV.")

    if args.clear:
        print(f"[{datetime.now():%H:%M:%S}] --clear : vidage de {RESULTS_PATH}")
        save_results({})

    results = load_existing()
    already = set(results.keys())
    print(f"[{datetime.now():%H:%M:%S}] {len(already)} matchs déjà présents dans le JSON.")

    to_process = [row for _, row in matches_csv.iterrows() if str(int(row["id"])) not in already]
    if args.limit:
        to_process = to_process[: args.limit]

    if not to_process:
        print(f"[{datetime.now():%H:%M:%S}] Rien à analyser — tous les matchs sont déjà dans le JSON.")
        return

    print(f"[{datetime.now():%H:%M:%S}] >> Lancement : {len(to_process)} match(s) a analyser.")
    print(f"[{datetime.now():%H:%M:%S}] Pause entre matchs : {args.sleep}s.")

    fails: list[tuple[int, str]] = []

    for i, row in enumerate(to_process, 1):
        mid = int(row["id"])
        events = str(row["events"]) if pd.notna(row["events"]) else ""
        if not events.strip():
            print(f"[{datetime.now():%H:%M:%S}] [{i}/{len(to_process)}] id={mid} — événements vides, skip.")
            continue

        try:
            t0 = time.monotonic()
            analysis, usage_a = analyze_match_with_usage(events)
            log_groq_call(mid, "analyze", usage_a)
            llm_score, usage_s = score_match_with_usage(analysis)
            log_groq_call(mid, "score", usage_s)
            rule_score = compute_rule_based_rating(analysis)
            stats = enrich_stats(stats_df, mid)
            record = build_match_record(row, analysis, llm_score, rule_score, stats, journees.get(mid, ""))

            results[str(mid)] = record
            save_results(results)
            dt = time.monotonic() - t0

            home = record["teams"]["home"] or "?"
            away = record["teams"]["away"] or "?"
            score = record["final_score"]
            print(
                f"[{datetime.now():%H:%M:%S}] [{i}/{len(to_process)}] id={mid}  "
                f"{home} {score.get('home', '?')}-{score.get('away', '?')} {away}  "
                f"LLM {llm_score.get('rating', '?'):.1f}/10  "
                f"({dt:.1f}s)"
            )
        except Exception as e:
            msg = f"{type(e).__name__}: {e}"
            print(f"[{datetime.now():%H:%M:%S}] [{i}/{len(to_process)}] id={mid} — ERREUR: {msg}")
            traceback.print_exc()
            fails.append((mid, msg))

        if i < len(to_process):
            time.sleep(args.sleep)

    print()
    print(f"[{datetime.now():%H:%M:%S}] [OK] Termine. {len(results)} matchs au total dans le JSON.")
    if fails:
        print(f"[{datetime.now():%H:%M:%S}] [WARN] {len(fails)} echec(s) :")
        for mid, msg in fails:
            print(f"    id={mid} : {msg}")


if __name__ == "__main__":
    main()
