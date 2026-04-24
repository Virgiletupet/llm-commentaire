"""Enrichit results/matches.json avec `real_score` calculé depuis les stats Opta.

Usage :
    python -m src.enrich_real_ratings

Idempotent : on peut relancer à volonté, il recalcule `real_score` pour chaque match.
"""
from __future__ import annotations

import json
from datetime import datetime

from src.load_data import load_stats
from src.real_rating import compute_real_rating_for_match
from src.storage import RESULTS_PATH


def main() -> None:
    if not RESULTS_PATH.exists():
        raise SystemExit(f"{RESULTS_PATH} absent — lance d'abord batch_analyze.")

    data = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    stats_df = load_stats()

    updated = 0
    missing = []
    for mid, match in data.items():
        try:
            mid_int = int(mid)
        except ValueError:
            continue  # matchs démo (id 1-9) n'ont pas de stats Opta correspondantes

        rr = compute_real_rating_for_match(stats_df, mid_int)
        if rr is None:
            missing.append(mid)
            continue
        match["real_score"] = rr
        updated += 1

    RESULTS_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print(f"[{datetime.now():%H:%M:%S}] {updated} matchs enrichis avec real_score.")
    if missing:
        print(f"  {len(missing)} matchs sans stats Opta (ids: {missing[:10]}{'...' if len(missing) > 10 else ''})")


if __name__ == "__main__":
    main()
