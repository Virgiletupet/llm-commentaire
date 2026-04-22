"""Prétraitement des commentaires avant envoi au LLM."""
from __future__ import annotations

import pandas as pd


def commentary_to_text(df: pd.DataFrame, text_col: str = "commentary") -> str:
    """Concatène les commentaires d'un match en un texte chronologique.

    Cherche automatiquement la colonne texte si `text_col` n'existe pas.
    """
    if text_col not in df.columns:
        candidates = [c for c in df.columns if "comment" in c.lower() or "text" in c.lower()]
        if not candidates:
            raise ValueError(f"Aucune colonne de commentaire trouvée. Colonnes: {list(df.columns)}")
        text_col = candidates[0]

    time_col = next((c for c in ("minute", "time", "timestamp") if c in df.columns), None)

    lines = []
    for _, row in df.iterrows():
        prefix = f"[{row[time_col]}'] " if time_col else ""
        lines.append(f"{prefix}{row[text_col]}")
    return "\n".join(lines)


def chunk_text(text: str, max_chars: int = 12000) -> list[str]:
    """Découpe un long commentaire en morceaux pour tenir dans le contexte LLM."""
    if len(text) <= max_chars:
        return [text]
    chunks, current = [], []
    size = 0
    for line in text.splitlines():
        if size + len(line) + 1 > max_chars and current:
            chunks.append("\n".join(current))
            current, size = [], 0
        current.append(line)
        size += len(line) + 1
    if current:
        chunks.append("\n".join(current))
    return chunks
