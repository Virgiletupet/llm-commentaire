"""Suivi de la consommation de tokens : Groq (batch LLM) + estimations manuelles
pour Claude Code et Claude Design.

Stockage : results/token_usage.json

Format :
    {
        "groq": {
            "entries": [
                {"ts": "ISO timestamp", "match_id": 93323, "call": "analyze|score",
                 "model": "...", "prompt_tokens": N, "completion_tokens": N, "total_tokens": N}
            ]
        },
        "claude_code": {"total_tokens": N, "notes": "..."},
        "claude_design": {"total_tokens": N, "notes": "..."}
    }
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
USAGE_PATH = ROOT / "results" / "token_usage.json"


def _default() -> dict[str, Any]:
    return {
        "groq": {"entries": []},
        "claude_code": {"total_tokens": 0, "notes": "À renseigner manuellement depuis la console Anthropic."},
        "claude_design": {"total_tokens": 0, "notes": "À renseigner manuellement depuis la console Anthropic."},
    }


def load_usage() -> dict[str, Any]:
    if not USAGE_PATH.exists():
        return _default()
    try:
        data = json.loads(USAGE_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return _default()
    # Merge avec defaults pour clés manquantes
    base = _default()
    for k in base:
        if k not in data:
            data[k] = base[k]
    return data


def save_usage(data: dict[str, Any]) -> None:
    USAGE_PATH.parent.mkdir(parents=True, exist_ok=True)
    USAGE_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def log_groq_call(match_id: int, call: str, usage: dict[str, Any]) -> None:
    """Ajoute une entrée dans le log des appels Groq (appelé depuis batch_analyze)."""
    data = load_usage()
    data["groq"]["entries"].append({
        "ts": datetime.now().isoformat(timespec="seconds"),
        "match_id": int(match_id),
        "call": call,
        "model": usage.get("model", ""),
        "prompt_tokens": int(usage.get("prompt_tokens", 0)),
        "completion_tokens": int(usage.get("completion_tokens", 0)),
        "total_tokens": int(usage.get("total_tokens", 0)),
    })
    save_usage(data)


def set_manual(source: str, total_tokens: int, notes: str = "") -> None:
    """Met à jour l'estimation manuelle pour 'claude_code' ou 'claude_design'."""
    data = load_usage()
    if source in ("claude_code", "claude_design"):
        data[source] = {"total_tokens": int(total_tokens), "notes": notes}
        save_usage(data)


def groq_summary(data: dict[str, Any]) -> dict[str, Any]:
    """Agrégats Groq (total tokens, répartition par modèle, nb d'appels)."""
    entries = data.get("groq", {}).get("entries", []) or []
    total = sum(e.get("total_tokens", 0) for e in entries)
    prompt = sum(e.get("prompt_tokens", 0) for e in entries)
    completion = sum(e.get("completion_tokens", 0) for e in entries)
    by_model: dict[str, int] = {}
    for e in entries:
        m = e.get("model") or "?"
        by_model[m] = by_model.get(m, 0) + e.get("total_tokens", 0)
    by_call: dict[str, int] = {}
    for e in entries:
        c = e.get("call") or "?"
        by_call[c] = by_call.get(c, 0) + e.get("total_tokens", 0)
    # Unique match IDs
    match_ids = {e.get("match_id") for e in entries if e.get("match_id")}
    return {
        "total_tokens": total,
        "prompt_tokens": prompt,
        "completion_tokens": completion,
        "calls": len(entries),
        "matches": len(match_ids),
        "by_model": by_model,
        "by_call": by_call,
    }
