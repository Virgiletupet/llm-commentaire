"""Fonctions d'analyse haut niveau : commentaire match -> JSON structuré + note."""
from __future__ import annotations

from typing import Any

from .client import LLMClient
from .prompts import SCORING_PROMPT, SUMMARY_AND_FACTS_PROMPT, SYSTEM_ANALYST


def analyze_match(commentary_text: str, client: LLMClient | None = None) -> dict[str, Any]:
    """Extrait résumé, buts, cartons, substitutions, moments clés d'un match."""
    client = client or LLMClient()
    user = SUMMARY_AND_FACTS_PROMPT.replace("{commentary}", commentary_text)
    return client.complete_json(system=SYSTEM_ANALYST, user=user)


def score_match(analysis: dict[str, Any], client: LLMClient | None = None) -> dict[str, Any]:
    """Attribue une note au match à partir de son analyse structurée."""
    import json

    client = client or LLMClient()
    user = SCORING_PROMPT.replace("{analysis}", json.dumps(analysis, ensure_ascii=False, indent=2))
    return client.complete_json(system=SYSTEM_ANALYST, user=user)
