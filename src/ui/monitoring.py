"""Page monitoring — consommation de tokens Groq + estimations Claude Code / Design."""
from __future__ import annotations

import html
from collections import defaultdict
from datetime import datetime
from typing import Any

import streamlit as st

from src.monitoring import groq_summary, load_usage, save_usage


def _fmt_int(n: int) -> str:
    return f"{int(n):,}".replace(",", " ")


def _kpi_card(label: str, value: str, sub: str, theme: dict, accent: str | None = None) -> str:
    acc = accent or theme["ink"]
    return (
        f'<div class="llm-card" style="padding:22px 24px;display:flex;flex-direction:column;'
        f'gap:6px;min-height:120px">'
        f'<div class="llm-label">{html.escape(label)}</div>'
        f'<div class="llm-serif" style="font-size:42px;line-height:1;color:{acc};'
        f'font-variant-numeric:lining-nums tabular-nums;margin-top:4px">{html.escape(value)}</div>'
        f'<div style="font-size:12px;color:{theme["inkSoft"]};margin-top:2px">{html.escape(sub)}</div>'
        f'</div>'
    )


def _bar_breakdown(title: str, pairs: list[tuple[str, int]], theme: dict, color: str) -> str:
    """Petit bar chart horizontal des clés → tokens."""
    if not pairs:
        return (
            f'<div class="llm-card" style="padding:22px 24px">'
            f'<div class="llm-label">{html.escape(title)}</div>'
            f'<div style="color:{theme["muted"]};font-size:12px;margin-top:12px">Pas de données.</div>'
            f'</div>'
        )
    total = sum(v for _, v in pairs) or 1
    rows = []
    for k, v in sorted(pairs, key=lambda x: -x[1]):
        pct = (v / total) * 100
        rows.append(
            f'<div style="display:flex;flex-direction:column;gap:4px">'
            f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
            f'<div style="font-size:13px;color:{theme["ink"]};font-family:IBM Plex Mono,monospace">{html.escape(str(k))}</div>'
            f'<div class="llm-mono" style="font-size:11px;color:{theme["inkSoft"]}">{_fmt_int(v)} tok · {pct:.1f}%</div>'
            f'</div>'
            f'<div style="height:6px;background:{theme["lineSoft"]};border-radius:3px;overflow:hidden">'
            f'<div style="width:{pct:.1f}%;height:100%;background:{color};'
            f'transition:width 400ms ease"></div></div>'
            f'</div>'
        )
    return (
        f'<div class="llm-card" style="padding:22px 24px;display:flex;flex-direction:column;gap:14px">'
        f'<div class="llm-label">{html.escape(title)}</div>'
        f'<div style="display:flex;flex-direction:column;gap:14px">{"".join(rows)}</div>'
        f'</div>'
    )


def _timeseries_svg(entries: list[dict], theme: dict) -> str:
    """Courbe cumulative des tokens Groq au fil du temps (ts → total cumulé)."""
    if not entries:
        return (
            f'<div class="llm-card" style="padding:22px 24px">'
            f'<div class="llm-label">Évolution cumulée</div>'
            f'<div style="color:{theme["muted"]};font-size:12px;margin-top:12px">Pas de données.</div>'
            f'</div>'
        )
    pts: list[tuple[datetime, int]] = []
    cum = 0
    for e in sorted(entries, key=lambda x: x.get("ts", "")):
        try:
            t = datetime.fromisoformat(e["ts"])
        except Exception:
            continue
        cum += int(e.get("total_tokens", 0))
        pts.append((t, cum))
    if not pts:
        return ""

    W, H = 820, 200
    PL, PR, PT, PB = 50, 20, 20, 30
    inner_w = W - PL - PR
    inner_h = H - PT - PB
    t_min = pts[0][0].timestamp()
    t_max = pts[-1][0].timestamp()
    t_span = max(t_max - t_min, 1)
    max_cum = pts[-1][1] or 1

    def x_for(ts: float) -> float:
        return PL + ((ts - t_min) / t_span) * inner_w

    def y_for(v: int) -> float:
        return PT + inner_h - (v / max_cum) * inner_h

    path_d = " ".join(
        f"{'M' if i == 0 else 'L'}{x_for(p[0].timestamp()):.1f},{y_for(p[1]):.1f}"
        for i, p in enumerate(pts)
    )

    # Y grid (4 niveaux)
    grid = []
    for i in range(5):
        frac = i / 4
        y = PT + inner_h - frac * inner_h
        v = int(max_cum * frac)
        grid.append(
            f'<line x1="{PL}" x2="{W - PR}" y1="{y:.1f}" y2="{y:.1f}" '
            f'stroke="{theme["lineSoft"]}" stroke-width="1"/>'
            f'<text x="{PL - 8}" y="{y + 4:.1f}" fill="{theme["muted"]}" font-size="10" '
            f'text-anchor="end" font-family="IBM Plex Mono, monospace">{_fmt_int(v)}</text>'
        )

    # X labels : début, milieu, fin
    x_labels = []
    for frac in (0.0, 0.5, 1.0):
        ts = t_min + frac * t_span
        x = PL + frac * inner_w
        label = datetime.fromtimestamp(ts).strftime("%H:%M")
        x_labels.append(
            f'<text x="{x:.1f}" y="{H - 10}" fill="{theme["muted"]}" font-size="10" '
            f'text-anchor="middle" font-family="IBM Plex Mono, monospace">{label}</text>'
        )

    svg = (
        f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:auto;display:block">'
        f'{"".join(grid)}{"".join(x_labels)}'
        f'<path d="{path_d}" fill="none" stroke="{theme["llm"]}" stroke-width="2"/>'
        f'</svg>'
    )
    return (
        f'<div class="llm-card" style="padding:22px 24px;display:flex;flex-direction:column;gap:14px">'
        f'<div class="llm-label">Évolution cumulée des tokens Groq</div>'
        f'{svg}</div>'
    )


def render_monitoring(theme: dict) -> None:
    st.markdown(
        f"""
        <style>
        .llm-mon-grid {{ display:grid; grid-template-columns: repeat(4, 1fr); gap:14px; }}
        .llm-mon-two {{ display:grid; grid-template-columns: 1fr 1fr; gap:14px; }}
        @media (max-width: 900px) {{
            .llm-mon-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .llm-mon-two {{ grid-template-columns: 1fr; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    data = load_usage()
    groq = groq_summary(data)
    cc = data.get("claude_code", {})
    cd = data.get("claude_design", {})

    total_all = groq["total_tokens"] + cc.get("total_tokens", 0) + cd.get("total_tokens", 0)

    # Header éditorial
    st.markdown(
        f'<div style="display:flex;flex-direction:column;gap:8px;padding-top:8px">'
        f'<div class="llm-suptitle">Instrumentation · budgets & consommation</div>'
        f'<h1 class="llm-serif" style="font-size:48px;line-height:1.18;color:{theme["ink"]};'
        f'font-weight:400;letter-spacing:-0.02em;margin:0;max-width:760px">'
        f'Ce que le projet a <em style="color:{theme["llm"]};font-style:italic">coûté</em> en tokens — '
        f'du batch LLM à la génération du code et de l\'UI.</h1>'
        f'<div style="font-size:14px;color:{theme["inkSoft"]};max-width:640px;margin-top:28px;line-height:1.5">'
        f'Groq est mesuré précisément (chaque appel est loggé). Claude Code et Claude Design '
        f'sont des estimations à renseigner manuellement depuis le dashboard Anthropic.</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # KPIs globaux
    groq_sub = f"{groq['calls']} appels · {groq['matches']} matchs"
    kpi_html = (
        '<div class="llm-mon-grid">'
        + _kpi_card("Total tokens", _fmt_int(total_all), "toutes sources cumulées", theme, accent=theme["ink"])
        + _kpi_card("Groq (batch LLM)", _fmt_int(groq["total_tokens"]), groq_sub, theme, accent=theme["llm"])
        + _kpi_card("Claude Code", _fmt_int(cc.get("total_tokens", 0)), "génération du code (estimation)", theme, accent=theme["rule"])
        + _kpi_card("Claude Design", _fmt_int(cd.get("total_tokens", 0)), "mockup handoff (estimation)", theme, accent=theme["away"])
        + '</div>'
    )
    st.markdown(kpi_html, unsafe_allow_html=True)
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Groq détail
    st.markdown(
        f'<h2 class="llm-serif" style="font-size:24px;color:{theme["ink"]};margin:0 0 14px 0;font-weight:500">'
        f'Détail Groq</h2>',
        unsafe_allow_html=True,
    )

    # Prompt vs completion
    prompt_card = _kpi_card(
        "Tokens prompt",
        _fmt_int(groq["prompt_tokens"]),
        "commentaires envoyés au modèle",
        theme,
    )
    completion_card = _kpi_card(
        "Tokens completion",
        _fmt_int(groq["completion_tokens"]),
        "JSON produit par le modèle",
        theme,
        accent=theme["good"],
    )
    avg_per_match = (
        groq["total_tokens"] / groq["matches"] if groq["matches"] > 0 else 0
    )
    avg_card = _kpi_card(
        "Moyenne par match",
        _fmt_int(int(avg_per_match)),
        "analyze + score combinés",
        theme,
    )
    calls_card = _kpi_card(
        "Appels LLM",
        _fmt_int(groq["calls"]),
        f"{groq['matches']} matchs × ~2 appels",
        theme,
    )
    st.markdown(
        f'<div class="llm-mon-grid">{prompt_card}{completion_card}{avg_card}{calls_card}</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Breakdowns
    by_model = list(groq["by_model"].items())
    by_call = list(groq["by_call"].items())
    st.markdown(
        f'<div class="llm-mon-two">'
        f'{_bar_breakdown("Répartition par modèle", by_model, theme, theme["llm"])}'
        f'{_bar_breakdown("Répartition par type d\'appel", by_call, theme, theme["rule"])}'
        f'</div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Timeseries
    entries = data.get("groq", {}).get("entries", [])
    st.markdown(_timeseries_svg(entries, theme), unsafe_allow_html=True)
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Claude Code & Design — édition manuelle
    st.markdown(
        f'<h2 class="llm-serif" style="font-size:24px;color:{theme["ink"]};margin:0 0 14px 0;font-weight:500">'
        f'Claude Code & Claude Design</h2>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div style="font-size:13px;color:{theme["inkSoft"]};max-width:760px;line-height:1.5;margin-bottom:14px">'
        f'Les API Anthropic ne remontent pas les tokens par session dans notre pipeline. '
        f'Renseigne ici les totaux trouvés sur <a href="https://console.anthropic.com/settings/usage" '
        f'target="_blank" style="color:{theme["llm"]}">console.anthropic.com/settings/usage</a>.</div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    with cols[0]:
        st.markdown(f'<div class="llm-label" style="margin-bottom:8px">Claude Code</div>', unsafe_allow_html=True)
        cc_val = st.number_input(
            "Tokens Claude Code",
            min_value=0, value=int(cc.get("total_tokens", 0)), step=10000,
            key="cc_tokens", label_visibility="collapsed",
        )
        cc_notes = st.text_area(
            "Notes Claude Code",
            value=cc.get("notes", ""), height=80,
            key="cc_notes", label_visibility="collapsed",
            placeholder="Date(s) de session, sous-tâches, etc.",
        )
    with cols[1]:
        st.markdown(f'<div class="llm-label" style="margin-bottom:8px">Claude Design</div>', unsafe_allow_html=True)
        cd_val = st.number_input(
            "Tokens Claude Design",
            min_value=0, value=int(cd.get("total_tokens", 0)), step=10000,
            key="cd_tokens", label_visibility="collapsed",
        )
        cd_notes = st.text_area(
            "Notes Claude Design",
            value=cd.get("notes", ""), height=80,
            key="cd_notes", label_visibility="collapsed",
            placeholder="Artifact(s) générés, nb d'itérations, etc.",
        )

    if st.button("Enregistrer les totaux", type="primary"):
        data["claude_code"] = {"total_tokens": int(cc_val), "notes": cc_notes}
        data["claude_design"] = {"total_tokens": int(cd_val), "notes": cd_notes}
        save_usage(data)
        st.success("Totaux enregistrés.")
        st.rerun()
