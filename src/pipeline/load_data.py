"""Chargement du dataset EPL Match Commentary depuis Kaggle.

Dataset : pranavkarnani/english-premier-league-match-commentary
https://www.kaggle.com/datasets/pranavkarnani/english-premier-league-match-commentary
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"


def load_commentary(path: Path | str | None = None) -> pd.DataFrame:
    """Charge le fichier principal de commentaires.

    À ajuster une fois le dataset téléchargé (nom exact du CSV).
    """
    path = Path(path) if path else DATA_DIR / "commentary.csv"
    return pd.read_csv(path)


def load_matches(path: Path | str | None = None) -> pd.DataFrame:
    """Charge les métadonnées des matchs (si disponibles dans le dataset)."""
    path = Path(path) if path else DATA_DIR / "matches.csv"
    return pd.read_csv(path)


def commentaries_for_match(commentary_df: pd.DataFrame, match_id) -> pd.DataFrame:
    """Filtre les commentaires d'un match donné, triés chronologiquement."""
    col_match = "match_id" if "match_id" in commentary_df.columns else commentary_df.columns[0]
    col_time = next(
        (c for c in ("minute", "time", "timestamp") if c in commentary_df.columns),
        None,
    )
    df = commentary_df[commentary_df[col_match] == match_id]
    if col_time:
        df = df.sort_values(col_time)
    return df.reset_index(drop=True)
