"""Vue overview (corpus) — KPIs, histogramme, grille de matchs."""
from __future__ import annotations

import html
from datetime import datetime
from typing import Any

import streamlit as st

from .charts import histogram_html, score_bar_html
from .crests import club_crest
from .theme import rating_color


def _fmt(n: float, d: int = 1) -> str:
    return f"{n:.{d}f}"


def _fmt_date_short(date_str: str) -> str:
    try:
        dt = datetime.fromisoformat(date_str)
        months = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
                  "juil.", "août", "sept.", "oct.", "nov.", "déc."]
        return f"{dt.day:02d} {months[dt.month - 1]}"
    except Exception:
        return date_str


def _kpi(label: str, value: str, sub: str, theme: dict, accent: str | None = None) -> str:
    acc = accent or theme["ink"]
    return (
        f'<div class="llm-card" style="padding:22px 24px;display:flex;flex-direction:column;'
        f'gap:6px;min-height:120px">'
        f'<div class="llm-label">{html.escape(label)}</div>'
        f'<div class="llm-serif" style="font-size:42px;line-height:1;color:{acc};'
        f'font-variant-numeric:lining-nums tabular-nums;margin-top:4px">{value}</div>'
        f'<div style="font-size:12px;color:{theme["inkSoft"]};margin-top:2px">{html.escape(sub)}</div>'
        f'</div>'
    )


def _match_card(m: dict, theme: dict) -> str:
    h = m["final_score"]["home"]
    a = m["final_score"]["away"]
    winner = "home" if h > a else "away" if a > h else "draw"
    match_id = m["match_id"]
    journee = m.get("journee", "")
    date_str = _fmt_date_short(m.get("date", ""))
    llm = m.get("llm_score", {}).get("rating", 0.0)
    # Priorité : web_score > real_score > rule_score
    real_src = m.get("web_score") or m.get("real_score") or m.get("rule_score", {})
    real = real_src.get("rating", 0.0)
    real_label = (
        "Web" if "web_score" in m
        else "Réelle" if "real_score" in m
        else "Règles"
    )
    rcol = rating_color(llm, dark=(theme["ink"] != "#17140D"))
    t_short = m.get("teams_short", {})
    teams = m.get("teams", {})

    home_opacity = "0.55" if winner == "away" else "1"
    away_opacity = "0.55" if winner == "home" else "1"
    stadium = m.get("stadium", "").split(",")[0]

    home_crest = club_crest(t_short.get("home", "???"), 36, theme=theme)
    away_crest = club_crest(t_short.get("away", "???"), 36, theme=theme)

    llm_bar = score_bar_html("LLM", llm, theme["llm"], theme)
    rule_bar = score_bar_html(real_label, real, theme["rule"], theme)

    return (
        f'<a href="?match={match_id}" target="_self" class="llm-card-link llm-match-card" '
        f'style="background:{theme["surface"]};border:1px solid {theme["line"]};'
        f'border-radius:14px;padding:20px 22px;display:flex;flex-direction:column;gap:18px;'
        f'transition:transform 200ms ease, box-shadow 200ms ease, border-color 200ms ease;">'
        # Top row
        f'<div style="display:flex;justify-content:space-between;align-items:center">'
        f'<div class="llm-mono" style="font-size:10px;text-transform:uppercase;letter-spacing:0.14em;'
        f'color:{theme["muted"]}">{html.escape(journee)} · {html.escape(date_str)}</div>'
        f'<div class="llm-mono" style="font-size:10px;padding:3px 8px;border-radius:999px;'
        f'border:1px solid {rcol};color:{rcol};letter-spacing:0.02em">{_fmt(llm)}/10</div>'
        f'</div>'
        # Middle row
        f'<div style="display:flex;align-items:center;justify-content:space-between;gap:10px">'
        f'<div style="display:flex;align-items:center;gap:10px;flex:1;min-width:0">'
        f'{home_crest}'
        f'<div style="font-size:13px;font-weight:500;color:{theme["ink"]};overflow:hidden;'
        f'text-overflow:ellipsis;white-space:nowrap;opacity:{home_opacity}">{html.escape(teams.get("home", ""))}</div>'
        f'</div>'
        f'<div class="llm-serif" style="font-size:34px;line-height:1;color:{theme["ink"]};'
        f'letter-spacing:-0.02em;font-variant-numeric:lining-nums;white-space:nowrap">'
        f'{h} <span style="color:{theme["muted"]};font-style:italic">—</span> {a}'
        f'</div>'
        f'<div style="display:flex;align-items:center;gap:10px;flex:1;min-width:0;justify-content:flex-end">'
        f'<div style="font-size:13px;font-weight:500;color:{theme["ink"]};text-align:right;'
        f'overflow:hidden;text-overflow:ellipsis;white-space:nowrap;opacity:{away_opacity}">{html.escape(teams.get("away", ""))}</div>'
        f'{away_crest}'
        f'</div>'
        f'</div>'
        # Stadium
        f'<div class="llm-mono" style="font-size:11px;color:{theme["muted"]};text-align:center">'
        f'{html.escape(stadium)}</div>'
        # Twin bars
        f'<div style="display:flex;flex-direction:column;gap:6px;margin-top:auto">'
        f'{llm_bar}{rule_bar}'
        f'</div>'
        f'</a>'
    )


def render_overview(matches: dict[str, dict[str, Any]], theme: dict) -> None:
    """Rend la page overview complète."""
    # CSS hover + grid pour les cartes (injecté ici car scope spécifique)
    st.markdown(
        f"""
        <style>
        .llm-match-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
            gap: 14px;
        }}
        .llm-match-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 24px rgba(23,20,13,0.08);
            border-color: {theme['ink']}3d !important;
        }}
        .llm-kpi-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 14px;
        }}
        @media (max-width: 900px) {{
            .llm-kpi-grid {{ grid-template-columns: repeat(2, 1fr); }}
        }}
        .llm-stats-grid {{
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 14px;
        }}
        @media (max-width: 900px) {{
            .llm-stats-grid {{ grid-template-columns: 1fr; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    if not matches:
        _render_empty(theme)
        return

    match_list = list(matches.values())

    # Headline éditoriale
    st.markdown(
        f'<div style="display:flex;flex-direction:column;gap:8px;padding-top:8px">'
        f'<div class="llm-suptitle">Rapport d\'analyse · Saison 2023/24</div>'
        f'<h1 class="llm-serif" style="font-size:48px;line-height:1.18;color:{theme["ink"]};'
        f'font-weight:400;letter-spacing:-0.02em;margin:0;max-width:760px">'
        f'La saison anglaise, <em style="color:{theme["llm"]};font-style:italic">commentée</em> par le modèle '
        f'et <em style="color:{theme["rule"]};font-style:italic">notée</em> par les règles.</h1>'
        f'<div style="font-size:14px;color:{theme["inkSoft"]};max-width:640px;margin-top:28px;line-height:1.5">'
        f'Chaque rencontre est résumée par un LLM à partir des commentaires officiels, '
        f'puis confrontée à un score déterministe basé sur les événements du match. '
        f'On cherche où les deux divergent.</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # KPIs
    total = len(match_list)
    avg = sum(m.get("llm_score", {}).get("rating", 0) for m in match_list) / total
    best = max(match_list, key=lambda m: m.get("llm_score", {}).get("rating", 0))

    motm_counts: dict[str, int] = {}
    for m in match_list:
        name = m.get("man_of_the_match", "")
        if name:
            motm_counts[name] = motm_counts.get(name, 0) + 1
    top_motm_name, top_motm_count = (
        max(motm_counts.items(), key=lambda x: x[1]) if motm_counts else ("—", 0)
    )
    top_motm_last = top_motm_name.split(" ")[-1] if top_motm_name else "—"

    best_score = f"{best['final_score']['home']}–{best['final_score']['away']}"
    best_sub = (
        f"{best['teams_short']['home']} vs {best['teams_short']['away']} · "
        f"{_fmt(best['llm_score']['rating'])}/10"
    )

    kpi_html = (
        f'<div class="llm-kpi-grid">'
        f'{_kpi("Matchs analysés", str(total), "corpus actuel", theme)}'
        f'{_kpi("Note LLM moyenne", _fmt(avg), "sur 10", theme, accent=theme["llm"])}'
        f'{_kpi("Meilleur match", best_score, best_sub, theme, accent=theme["good"])}'
        f'{_kpi("Joueur · MOTM", top_motm_last, f"{top_motm_count} sélection{'s' if top_motm_count > 1 else ''}", theme)}'
        f'</div>'
    )
    st.markdown(kpi_html, unsafe_allow_html=True)

    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Histogramme + callout écart LLM vs web (priorité web_score)
    def _real_rating(m: dict) -> float:
        src = m.get("web_score") or m.get("real_score") or m.get("rule_score", {})
        return src.get("rating", 0) or 0
    avg_gap = sum(
        abs(m.get("llm_score", {}).get("rating", 0) - _real_rating(m))
        for m in match_list
    ) / total

    histogram = histogram_html(match_list, theme)
    callout = (
        f'<div class="llm-card-alt" style="display:flex;flex-direction:column;gap:10px">'
        f'<div class="llm-label">Écart LLM vs web</div>'
        f'<div class="llm-serif" style="font-size:36px;line-height:1.05;color:{theme["ink"]};'
        f'font-style:italic">{_fmt(avg_gap, 2)}</div>'
        f'<div style="font-size:12px;color:{theme["inkSoft"]};line-height:1.5">'
        f'Différence moyenne absolue entre la note narrative du LLM et la note récupérée depuis '
        f'football-data.co.uk (tirs cadrés totaux normalisés /10). Un grand écart signale un '
        f'dialogue tendu entre narratif et factuel brut.</div>'
        f'</div>'
    )
    st.markdown(
        f'<div class="llm-stats-grid">{histogram}{callout}</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Filtres via widgets Streamlit dans une barre visuelle
    teams_set = sorted({t for m in match_list for t in (m["teams"]["home"], m["teams"]["away"])})

    st.markdown(
        f'<div style="border-top:1px solid {theme["line"]};border-bottom:1px solid {theme["line"]};'
        f'padding:14px 0;margin-bottom:20px">'
        f'<div class="llm-label" style="margin-bottom:10px">Filtres</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
    col1, col2 = st.columns([3, 1])
    with col1:
        selected_teams = st.multiselect(
            "Équipes", teams_set, default=[], label_visibility="collapsed",
            placeholder="Filtrer par équipe",
        )
    with col2:
        min_rating = st.slider(
            "Note min", 0.0, 10.0, 0.0, 0.5, label_visibility="collapsed",
        )

    # Filtrage
    filtered = [
        m for m in match_list
        if (not selected_teams or any(t in (m["teams"]["home"], m["teams"]["away"]) for t in selected_teams))
        and m.get("llm_score", {}).get("rating", 0) >= min_rating
    ]

    # Tri chronologique décroissant (plus récent en haut)
    filtered.sort(key=lambda m: m.get("date", ""), reverse=True)

    # Header grille
    st.markdown(
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:14px">'
        f'<div class="llm-suptitle">Corpus · {len(filtered)} match{"s" if len(filtered) > 1 else ""}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if not filtered:
        st.markdown(
            f'<div style="padding:48px;text-align:center;border:1px dashed {theme["line"]};'
            f'border-radius:14px;color:{theme["muted"]};font-size:13px">'
            f'Aucun match ne correspond à ces filtres.</div>',
            unsafe_allow_html=True,
        )
    else:
        cards_html = "".join(_match_card(m, theme) for m in filtered)
        st.markdown(f'<div class="llm-match-grid">{cards_html}</div>', unsafe_allow_html=True)

    # Footer
    st.markdown(
        f'<div class="llm-footer"><span>Mockup · design preview · non-production</span>'
        f'<span>v0.1 — corpus {total} match{"s" if total > 1 else ""}</span></div>',
        unsafe_allow_html=True,
    )


def _render_empty(theme: dict) -> None:
    st.markdown(
        f'<div style="padding-top:8px">'
        f'<div class="llm-suptitle">LLM Commentaire</div>'
        f'<h1 class="llm-serif" style="font-size:48px;line-height:1.18;color:{theme["ink"]};'
        f'font-weight:400;letter-spacing:-0.02em;margin:0 0 20px 0">Aucun match analysé.</h1>'
        f'<div style="font-size:14px;color:{theme["inkSoft"]};max-width:640px;line-height:1.5">'
        f'Lance <code>python -m src.main --match-id &lt;id&gt;</code> pour analyser un premier match, '
        f'ou utilise le bouton d\'analyse dans la sidebar.</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
