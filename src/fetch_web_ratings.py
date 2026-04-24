"""Enrichit results/matches.json avec `web_score` provenant de football-data.co.uk.

Source : https://www.football-data.co.uk/mmz4281/2324/E0.csv
  → CSV public, 380 matchs Premier League 2023-24, stats brutes non calculées.

Note "web" choisie = tirs cadrés totaux (HST + AST) normalisés 0-10
(0 tir cadré → 0, 20+ → 10). C'est une stat directement lue sur le site,
aucun calcul dérivé — juste une normalisation linéaire pour l'affichage.

Usage :
    python -m src.fetch_web_ratings
"""
from __future__ import annotations

import csv
import io
import json
from datetime import datetime

import requests

from src.storage import RESULTS_PATH


URL = "https://www.football-data.co.uk/mmz4281/2324/E0.csv"

# Table de normalisation vers un code 3 lettres : couvre les variantes LLM (Brighton,
# Brighton and Hove Albion, Brighton & Hove Albion, BHA…) et football-data (Brighton).
TEAM_TO_CODE = {
    "arsenal": "ARS",
    "aston villa": "AVL",
    "bournemouth": "BOU", "afc bournemouth": "BOU",
    "brentford": "BRE",
    "brighton": "BHA", "brighton & hove albion": "BHA", "brighton and hove albion": "BHA",
    "burnley": "BUR",
    "chelsea": "CHE",
    "crystal palace": "CRY",
    "everton": "EVE",
    "fulham": "FUL",
    "liverpool": "LIV",
    "luton": "LUT", "luton town": "LUT",
    "man city": "MCI", "manchester city": "MCI",
    "man united": "MUN", "manchester united": "MUN", "man utd": "MUN",
    "newcastle": "NEW", "newcastle united": "NEW",
    "nott'm forest": "NFO", "nottingham forest": "NFO",
    "sheffield united": "SHU", "sheffield utd": "SHU",
    "tottenham": "TOT", "tottenham hotspur": "TOT",
    "west ham": "WHU", "west ham united": "WHU",
    "wolves": "WOL", "wolverhampton": "WOL", "wolverhampton wanderers": "WOL",
}


def _code(name: str) -> str:
    """Code 3-lettres depuis un nom d'équipe (tolérant aux variantes)."""
    key = (name or "").strip().lower()
    return TEAM_TO_CODE.get(key, key[:3].upper())


def fetch_csv() -> list[dict]:
    """Télécharge le CSV et retourne une liste de dicts (1 par match)."""
    r = requests.get(URL, timeout=30)
    r.raise_for_status()
    reader = csv.DictReader(io.StringIO(r.text))
    return list(reader)


def build_web_index(rows: list[dict]) -> dict[tuple[str, str], list[tuple[str, dict]]]:
    """Index par (home_code, away_code) → liste de (date ISO, row).

    On stocke toutes les dates pour pouvoir match sur la plus proche
    (le dataset Kaggle a des dates parfois décalées de 1-2 jours).
    """
    idx: dict[tuple[str, str], list[tuple[str, dict]]] = {}
    for row in rows:
        try:
            dt = datetime.strptime(row["Date"], "%d/%m/%Y").date().isoformat()
        except (KeyError, ValueError):
            continue
        key = (_code(row.get("HomeTeam", "")), _code(row.get("AwayTeam", "")))
        idx.setdefault(key, []).append((dt, row))
    return idx


def _find_match(
    idx: dict[tuple[str, str], list[tuple[str, dict]]],
    home: str,
    away: str,
    date: str,
    max_days: int = 365,
) -> dict | None:
    """Cherche la ligne football-data correspondant à (home, away) en sélectionnant la date la plus proche.

    Le dataset Kaggle a des dates décalées (désalignement events vs Home/Away),
    donc on accepte n'importe quelle date dans la saison pour un même couple d'équipes.
    """
    from datetime import date as date_cls

    candidates = idx.get((_code(home), _code(away))) or []
    if not candidates:
        return None
    if len(candidates) == 1 or not date:
        return candidates[0][1]
    try:
        target = date_cls.fromisoformat(date)
    except (TypeError, ValueError):
        return candidates[0][1]

    best = None
    best_delta = 10**9
    for dt_iso, row in candidates:
        try:
            dt = date_cls.fromisoformat(dt_iso)
        except ValueError:
            continue
        delta = abs((dt - target).days)
        if delta < best_delta:
            best_delta = delta
            best = row
    return best if best_delta <= max_days else None


def web_score_from_row(row: dict) -> dict:
    """Construit le dict web_score à partir d'une ligne football-data.co.uk."""
    def _int(k: str) -> int:
        try:
            return int(row.get(k, 0) or 0)
        except ValueError:
            return 0

    hst = _int("HST")
    ast = _int("AST")
    total_sot = hst + ast
    # Normalisation linéaire 0 → 0, 20 → 10 (on plafonne)
    rating = min(total_sot, 20) / 2.0

    return {
        "rating": round(rating, 1),
        "source": "football-data.co.uk",
        "metric": "Tirs cadrés totaux (HST + AST) · normalisé /10",
        "raw": {
            "home_shots_on_target": hst,
            "away_shots_on_target": ast,
            "total_shots_on_target": total_sot,
            "home_shots": _int("HS"),
            "away_shots": _int("AS"),
            "home_corners": _int("HC"),
            "away_corners": _int("AC"),
            "home_fouls": _int("HF"),
            "away_fouls": _int("AF"),
            "ft_score": f"{_int('FTHG')}-{_int('FTAG')}",
        },
    }


def main() -> None:
    if not RESULTS_PATH.exists():
        raise SystemExit(f"{RESULTS_PATH} absent — lance d'abord batch_analyze.")

    print(f"[{datetime.now():%H:%M:%S}] Téléchargement football-data.co.uk…")
    rows = fetch_csv()
    print(f"[{datetime.now():%H:%M:%S}] {len(rows)} matchs récupérés depuis le CSV.")

    idx = build_web_index(rows)

    data = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    matched, missed = 0, []
    for mid, match in data.items():
        teams = match.get("teams", {})
        home, away, date = teams.get("home", ""), teams.get("away", ""), match.get("date", "")
        row = _find_match(idx, home, away, date)
        if row is not None:
            match["web_score"] = web_score_from_row(row)
            matched += 1
        else:
            missed.append((mid, home, away, date))

    RESULTS_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print(f"[{datetime.now():%H:%M:%S}] {matched} matchs enrichis avec web_score (source: football-data.co.uk).")
    if missed:
        print(f"  {len(missed)} sans correspondance trouvée :")
        for mid, h, a, d in missed[:10]:
            print(f"    id={mid}  {d}  {h} vs {a}")
        if len(missed) > 10:
            print(f"    ... et {len(missed) - 10} autres")


if __name__ == "__main__":
    main()
