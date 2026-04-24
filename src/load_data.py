"""Chargement du dataset EPL Match Commentary depuis Kaggle.

Dataset public : pranavkarnani/english-premier-league-match-commentary
https://www.kaggle.com/datasets/pranavkarnani/english-premier-league-match-commentary

Structure :
- 23_24_match_details.csv (303 lignes) : 1 ligne = 1 match, colonne `events` = texte complet du commentaire
- 23_24_match_stats.csv : stats par match en format long (possession, tirs, etc.)

ATTENTION : les colonnes Home/Away du CSV ne sont PAS toujours alignées avec le match décrit
dans `events`. On considère `events` comme source de vérité.
"""
from __future__ import annotations

import re
from pathlib import Path

import kagglehub
import pandas as pd

DATASET_ID = "pranavkarnani/english-premier-league-match-commentary"


def download_dataset() -> Path:
    """Télécharge (ou récupère du cache) et retourne le dossier contenant les CSV."""
    return Path(kagglehub.dataset_download(DATASET_ID))


def load_matches() -> pd.DataFrame:
    """Retourne un DataFrame avec les 303 matchs (colonne `events` = commentaire intégral)."""
    return pd.read_csv(download_dataset() / "23_24_match_details.csv")


def load_stats() -> pd.DataFrame:
    """Retourne les stats au format long (1 ligne par stat par match)."""
    return pd.read_csv(download_dataset() / "23_24_match_stats.csv")


def stats_for_match(stats_df: pd.DataFrame, match_id: int) -> pd.DataFrame:
    """Retourne les stats d'un match au format pivot (Stat en index, home/away en colonnes)."""
    return (
        stats_df[stats_df["id"] == match_id]
        .set_index("Stat")[["homeTeamStats", "awayTeamStats"]]
    )


_TEAM = r"[A-Z][A-Za-z&'\. ]+?(?:\s(?:FC|United|City|Albion|Palace|Forest|Villa|Hotspur|Ham))?"

_TEAMS_PATTERNS = [
    re.compile(rf"between\s+({_TEAM})\s+and\s+({_TEAM})\s*(?:at|from|\.|$)"),
    re.compile(rf"as\s+({_TEAM})\s+(?:get|got|kick|start)\b[^.]*?against\s+({_TEAM})\b"),
    re.compile(rf"({_TEAM})\s+kick\s+(?:their|off)[^.]*?against\s+({_TEAM})\b"),
    re.compile(rf"({_TEAM})\s+(?:host|welcome|face)\s+({_TEAM})\b"),
]


def extract_teams_from_events(events_text: str) -> tuple[str | None, str | None]:
    """Essaye d'extraire (home, away) depuis les premiers paragraphes du commentaire.

    Best-effort (≈85% de coverage) : si le regex échoue, le LLM fera l'extraction
    propre dans la phase d'analyse. Retourne (None, None) en cas d'échec.
    """
    if not isinstance(events_text, str):
        return None, None
    head = events_text[:800]
    for pat in _TEAMS_PATTERNS:
        m = pat.search(head)
        if m:
            return m.group(1).strip(), m.group(2).strip()
    return None, None
