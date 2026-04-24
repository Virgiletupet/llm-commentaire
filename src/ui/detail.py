"""Vue détail d'un match — hero, timeline, stats, résumé, événements, jauges."""
from __future__ import annotations

import html
from datetime import datetime
from typing import Any

import streamlit as st

from .charts import score_gauge_svg, score_timeline_svg, stat_bar_html
from .crests import club_crest
from .icons import GOAL_ICON, GOAL_LABEL, arrow_down, arrow_left, arrow_up, medal
from .theme import rating_color


def _fmt(n: float, d: int = 1) -> str:
    return f"{n:.{d}f}"


def _fmt_date_long(date_str: str) -> str:
    try:
        dt = datetime.fromisoformat(date_str)
        months = ["janvier", "février", "mars", "avril", "mai", "juin",
                  "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
        return f"{dt.day:02d} {months[dt.month - 1]} {dt.year}"
    except Exception:
        return date_str


def render_detail(match: dict[str, Any], theme: dict) -> None:
    """Rend la page détail complète d'un match."""
    # CSS grids spécifiques à la page détail
    st.markdown(
        """
        <style>
        .llm-hero {
            display: grid;
            grid-template-columns: 1fr auto 1fr;
            align-items: center;
            gap: 40px;
            padding-bottom: 24px;
        }
        .llm-two-col { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
        .llm-three-col { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 14px; }
        @media (max-width: 900px) {
            .llm-hero { grid-template-columns: 1fr; gap: 20px; text-align: center; }
            .llm-two-col, .llm-three-col { grid-template-columns: 1fr; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Bouton retour (vrai bouton Streamlit pour le clic)
    if st.button("← Retour aux matchs", key="back-btn"):
        st.query_params.clear()
        st.rerun()

    _render_hero(match, theme)
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Timeline
    st.markdown(score_timeline_svg(match, theme), unsafe_allow_html=True)
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Stats + Résumé
    _render_stats_and_summary(match, theme)
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # Buts (tableau)
    if match.get("goals"):
        _render_goals_table(match, theme)
        st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # 3 colonnes événements
    _render_event_columns(match, theme)
    st.markdown('<div style="height:28px"></div>', unsafe_allow_html=True)

    # 2 jauges notes
    _render_gauges(match, theme)


def _render_hero(match: dict, theme: dict) -> None:
    h = match["final_score"]["home"]
    a = match["final_score"]["away"]
    draw = h == a
    winner_side = None if draw else ("home" if h > a else "away")
    winner_col = (
        theme["ink"]
        if draw
        else (theme["home"] if winner_side == "home" else theme["away"])
    )
    winner_name = (
        None
        if draw
        else (match["teams"]["home"] if winner_side == "home" else match["teams"]["away"])
    )

    t_short = match.get("teams_short", {})
    teams = match.get("teams", {})
    home_crest = club_crest(t_short.get("home", "???"), 72, theme=theme)
    away_crest = club_crest(t_short.get("away", "???"), 72, theme=theme)

    badge_label = "Match nul · couleurs mixtes" if draw else f"Vainqueur · {winner_name}"
    badge = (
        f'<span style="display:inline-flex;align-items:center;gap:8px;padding:4px 10px;'
        f'border-radius:999px;background:{winner_col}24;color:{winner_col};'
        f'border:1px solid {winner_col}66">'
        f'<span style="width:6px;height:6px;border-radius:99px;background:{winner_col}"></span>'
        f'{html.escape(badge_label)}</span>'
    )

    strip = (
        f'<div class="llm-mono" style="font-size:10px;text-transform:uppercase;letter-spacing:0.22em;'
        f'color:{theme["muted"]};margin-bottom:10px;display:flex;justify-content:space-between;align-items:center">'
        f'<span>{html.escape(match.get("journee", ""))} · Premier League 2023/24</span>'
        f'{badge}</div>'
    )

    hero = (
        f'<div class="llm-hero" style="border-bottom:1px solid {theme["line"]}">'
        # Home
        f'<div style="display:flex;flex-direction:column;align-items:flex-start;gap:10px">'
        f'{home_crest}'
        f'<div class="llm-serif" style="font-size:36px;line-height:1;color:{theme["ink"]}">{html.escape(teams.get("home", ""))}</div>'
        f'<div class="llm-mono" style="font-size:11px;color:{theme["muted"]}">DOMICILE</div>'
        f'</div>'
        # Score
        f'<div style="display:flex;flex-direction:column;align-items:center;gap:6px">'
        f'<div class="llm-serif" style="font-size:96px;line-height:1;color:{theme["ink"]};'
        f'letter-spacing:-0.02em;font-variant-numeric:lining-nums;white-space:nowrap">'
        f'{h} <span style="font-size:48px;color:{theme["muted"]};font-style:italic">—</span> {a}</div>'
        f'<div class="llm-mono" style="font-size:10px;color:{theme["muted"]};letter-spacing:0.2em;'
        f'text-transform:uppercase">Temps plein</div>'
        f'</div>'
        # Away
        f'<div style="display:flex;flex-direction:column;align-items:flex-end;gap:10px">'
        f'{away_crest}'
        f'<div class="llm-serif" style="font-size:36px;line-height:1;color:{theme["ink"]};text-align:right">{html.escape(teams.get("away", ""))}</div>'
        f'<div class="llm-mono" style="font-size:11px;color:{theme["muted"]}">EXTÉRIEUR</div>'
        f'</div>'
        f'</div>'
    )

    meta = (
        f'<div style="display:flex;gap:28px;padding-top:16px;font-size:12px;color:{theme["inkSoft"]};'
        f'font-family:IBM Plex Mono, monospace;flex-wrap:wrap">'
        f'<div><span style="color:{theme["muted"]};margin-right:8px">DATE</span>{_fmt_date_long(match.get("date", ""))}</div>'
        f'<div><span style="color:{theme["muted"]};margin-right:8px">STADE</span>{html.escape(match.get("stadium", ""))}</div>'
        f'<div><span style="color:{theme["muted"]};margin-right:8px">ARBITRE</span>{html.escape(match.get("referee", ""))}</div>'
        f'</div>'
    )

    st.markdown(strip + hero + meta, unsafe_allow_html=True)


def _render_stats_and_summary(match: dict, theme: dict) -> None:
    stats = match.get("stats", {})

    if stats:
        bars = [
            stat_bar_html("Possession", stats.get("possession", {}).get("home", 0),
                          stats.get("possession", {}).get("away", 0), "%", theme),
            stat_bar_html("Tirs", stats.get("shots", {}).get("home", 0),
                          stats.get("shots", {}).get("away", 0), "", theme),
            stat_bar_html("Tirs cadrés", stats.get("shots_on_target", {}).get("home", 0),
                          stats.get("shots_on_target", {}).get("away", 0), "", theme),
            stat_bar_html("Corners", stats.get("corners", {}).get("home", 0),
                          stats.get("corners", {}).get("away", 0), "", theme),
            stat_bar_html("Fautes", stats.get("fouls", {}).get("home", 0),
                          stats.get("fouls", {}).get("away", 0), "", theme),
        ]
        stats_card = (
            f'<div class="llm-card" style="padding:24px 26px;display:flex;flex-direction:column;gap:18px">'
            f'<div class="llm-label">Statistiques</div>'
            f'{"".join(bars)}'
            f'</div>'
        )
    else:
        stats_card = (
            f'<div class="llm-card" style="padding:24px 26px;color:{theme["muted"]};font-size:13px">'
            f'Pas de statistiques disponibles pour ce match.</div>'
        )

    motm = match.get("man_of_the_match", "")
    motm_badge = (
        f'<div style="display:inline-flex;align-items:center;gap:6px;font-size:10px;'
        f'padding:4px 10px;border-radius:999px;background:{theme["llm"]}24;color:{theme["llm"]};'
        f'font-family:IBM Plex Mono,monospace;letter-spacing:0.06em">'
        f'{medal(12)} MOTM · {html.escape(motm)}</div>'
        if motm
        else ""
    )

    summary_card = (
        f'<div class="llm-card-alt" style="padding:24px 26px;display:flex;flex-direction:column;gap:16px">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap">'
        f'<div class="llm-label">Résumé — LLM</div>'
        f'{motm_badge}'
        f'</div>'
        f'<p class="llm-serif" style="font-size:18px;line-height:1.5;color:{theme["inkSoft"]};'
        f'font-style:italic;margin:0">{html.escape(match.get("summary", ""))}</p>'
        f'</div>'
    )

    st.markdown(
        f'<div class="llm-two-col">{stats_card}{summary_card}</div>',
        unsafe_allow_html=True,
    )


def _render_goals_table(match: dict, theme: dict) -> None:
    goals = match.get("goals", [])
    t_short = match.get("teams_short", {})

    rows = []
    for i, g in enumerate(sorted(goals, key=lambda x: x.get("minute", 0))):
        team_col = theme["home"] if g.get("team") == "home" else theme["away"]
        icon_fn = GOAL_ICON.get(g.get("type", ""), GOAL_ICON["open_play"])
        icon_svg = icon_fn(16)
        team_code = t_short.get(g.get("team", "home"), "???")
        assist = (
            f'<span><span style="opacity:0.6">passe · </span>{html.escape(g.get("assist", ""))}</span>'
            if g.get("assist")
            else f'<span style="opacity:0.5">—</span>'
        )
        border_top = f"border-top:1px solid {theme['lineSoft']}" if i > 0 else ""
        rows.append(
            f'<div style="display:grid;grid-template-columns:60px 24px 1.4fr 90px 1fr 90px;'
            f'align-items:center;gap:14px;padding:12px 0;{border_top}">'
            f'<div class="llm-serif" style="font-size:20px;color:{theme["ink"]};'
            f'font-variant-numeric:tabular-nums">{g.get("minute", 0)}\'</div>'
            f'<div style="color:{team_col}">{icon_svg}</div>'
            f'<div style="font-size:14px;color:{theme["ink"]};font-weight:500">{html.escape(g.get("scorer", ""))}</div>'
            f'<div class="llm-mono" style="font-size:10px;padding:3px 8px;border-radius:999px;'
            f'background:{team_col}24;color:{team_col};width:fit-content;letter-spacing:0.04em">{html.escape(team_code)}</div>'
            f'<div style="font-size:12px;color:{theme["muted"]}">{assist}</div>'
            f'<div class="llm-mono" style="font-size:10px;color:{theme["muted"]};letter-spacing:0.06em;'
            f'text-transform:uppercase;text-align:right">{html.escape(GOAL_LABEL.get(g.get("type", ""), ""))}</div>'
            f'</div>'
        )

    st.markdown(
        f'<div class="llm-card" style="padding:22px 24px">'
        f'<div class="llm-label" style="margin-bottom:12px">Buts · {len(goals)}</div>'
        f'<div>{"".join(rows)}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _card_pill(type_: str, theme: dict) -> str:
    col = "#E4B106" if type_ in ("yellow", "second_yellow") else "#B91B1B"
    border = f"border:1px dashed {theme['ink']};" if type_ == "second_yellow" else ""
    return (
        f'<span style="display:inline-block;width:11px;height:15px;border-radius:2px;'
        f'background:{col};flex-shrink:0;{border}"></span>'
    )


def _render_event_columns(match: dict, theme: dict) -> None:
    t_short = match.get("teams_short", {})

    # Cartons
    cards = match.get("cards", [])
    cards_rows = []
    for c in sorted(cards, key=lambda x: x.get("minute", 0)):
        team_code = t_short.get(c.get("team", "home"), "???")
        team_col = theme["home"] if c.get("team") == "home" else theme["away"]
        cards_rows.append(
            f'<div style="display:flex;align-items:center;gap:10px">'
            f'{_card_pill(c.get("type", "yellow"), theme)}'
            f'<div style="flex:1;font-size:13px;color:{theme["ink"]}">{html.escape(c.get("player", ""))}</div>'
            f'<div class="llm-mono" style="font-size:10px;color:{team_col}">{html.escape(team_code)}</div>'
            f'<div class="llm-mono" style="font-size:12px;color:{theme["muted"]};width:30px;text-align:right">{c.get("minute", 0)}\'</div>'
            f'</div>'
        )
    if not cards_rows:
        cards_rows.append(f'<div style="color:{theme["muted"]};font-size:12px">Aucun carton.</div>')

    # Substitutions
    subs = match.get("substitutions", [])
    subs_rows = []
    for i, s in enumerate(sorted(subs, key=lambda x: x.get("minute", 0))):
        team_code = t_short.get(s.get("team", "home"), "???")
        team_col = theme["home"] if s.get("team") == "home" else theme["away"]
        border = f"border-bottom:1px solid {theme['lineSoft']}" if i < len(subs) - 1 else ""
        subs_rows.append(
            f'<div style="display:flex;flex-direction:column;gap:2px;padding-bottom:6px;{border}">'
            f'<div style="display:flex;align-items:center;gap:8px">'
            f'<span style="color:{theme["good"]}">{arrow_up(11)}</span>'
            f'<div style="flex:1;font-size:12px;color:{theme["ink"]}">{html.escape(s.get("player_on", ""))}</div>'
            f'<div class="llm-mono" style="font-size:10px;color:{team_col}">{html.escape(team_code)}</div>'
            f'<div class="llm-mono" style="font-size:11px;color:{theme["muted"]};width:30px;text-align:right">{s.get("minute", 0)}\'</div>'
            f'</div>'
            f'<div style="display:flex;align-items:center;gap:8px">'
            f'<span style="color:{theme["muted"]};opacity:0.6">{arrow_down(11)}</span>'
            f'<div style="flex:1;font-size:12px;color:{theme["muted"]}">{html.escape(s.get("player_off", ""))}</div>'
            f'</div>'
            f'</div>'
        )
    if not subs_rows:
        subs_rows.append(f'<div style="color:{theme["muted"]};font-size:12px">Aucune substitution.</div>')

    # Moments clés
    km = match.get("key_moments", [])
    km_rows = []
    for i, k in enumerate(sorted(km, key=lambda x: x.get("minute", 0))):
        border = f"border-bottom:1px solid {theme['lineSoft']}" if i < len(km) - 1 else ""
        km_rows.append(
            f'<div style="display:flex;gap:10px;padding-bottom:8px;{border}">'
            f'<div class="llm-mono" style="font-size:11px;color:{theme["muted"]};width:30px;padding-top:2px;flex-shrink:0">{k.get("minute", 0)}\'</div>'
            f'<div style="font-size:12.5px;color:{theme["inkSoft"]};line-height:1.5">{html.escape(k.get("description", ""))}</div>'
            f'</div>'
        )
    if not km_rows:
        km_rows.append(f'<div style="color:{theme["muted"]};font-size:12px">Aucun moment clé.</div>')

    def _col(title: str, rows_html: str) -> str:
        return (
            f'<div class="llm-card" style="padding:18px 20px;display:flex;flex-direction:column;gap:14px">'
            f'<div class="llm-label">{html.escape(title)}</div>'
            f'<div style="display:flex;flex-direction:column;gap:10px;max-height:260px;overflow-y:auto">'
            f'{rows_html}</div>'
            f'</div>'
        )

    st.markdown(
        f'<div class="llm-three-col">'
        f'{_col(f"Cartons · {len(cards)}", "".join(cards_rows))}'
        f'{_col(f"Substitutions · {len(subs)}", "".join(subs_rows))}'
        f'{_col(f"Moments clés · {len(km)}", "".join(km_rows))}'
        f'</div>',
        unsafe_allow_html=True,
    )


def _render_gauges(match: dict, theme: dict) -> None:
    dark = theme["ink"] != "#17140D"
    llm = match.get("llm_score", {})
    # Priorité : web_score (scrapé depuis un site) > real_score (stats Opta) > rule_score (démo)
    web = match.get("web_score")
    real = match.get("real_score") or match.get("rule_score") or {}
    has_web = web is not None
    has_real = "real_score" in match

    llm_rating = llm.get("rating", 0.0)
    real_rating = (web or real).get("rating", 0.0)
    llm_col = rating_color(llm_rating, dark)
    real_col = rating_color(real_rating, dark)

    # LLM card (inchangée)
    llm_gauge = score_gauge_svg(llm_rating, llm_col, theme)
    justification = html.escape(llm.get("justification", ""))
    llm_caption = (
        f'<div class="llm-serif" style="font-size:14px;line-height:1.5;color:{theme["inkSoft"]};font-style:italic">'
        f'«{nbsp(justification)}»</div>'
        if justification
        else f'<div style="font-size:12px;color:{theme["muted"]}">Pas de justification fournie.</div>'
    )
    llm_card = _gauge_card("Note LLM · narrative", "Modèle", theme["llm"], llm_gauge, llm_caption, theme)

    # Real card — web_score en priorité, sinon real_score, sinon rule_score
    real_gauge = score_gauge_svg(real_rating, real_col, theme)
    breakdown = real.get("breakdown", {}) or {}
    raw = real.get("raw", {}) if has_real else {}

    if has_web:
        # web_score : juste afficher les stats brutes du site
        raw_web = web.get("raw", {})
        metric_label = html.escape(web.get("metric", ""))
        source = html.escape(web.get("source", "web"))

        stats_rows = []
        pretty = {
            "total_shots_on_target": "Tirs cadrés (total)",
            "home_shots_on_target": "Cadrés domicile",
            "away_shots_on_target": "Cadrés visiteur",
            "home_shots": "Tirs domicile",
            "away_shots": "Tirs visiteur",
            "home_corners": "Corners domicile",
            "away_corners": "Corners visiteur",
            "home_fouls": "Fautes domicile",
            "away_fouls": "Fautes visiteur",
            "ft_score": "Score final (source)",
        }
        for k in ("total_shots_on_target", "home_shots", "away_shots",
                  "home_corners", "away_corners", "home_fouls", "away_fouls", "ft_score"):
            if k not in raw_web:
                continue
            stats_rows.append(
                f'<div style="display:flex;align-items:baseline;justify-content:space-between;'
                f'padding:4px 0;border-bottom:1px solid {theme["lineSoft"]}">'
                f'<div class="llm-mono" style="font-size:10px;color:{theme["muted"]};'
                f'text-transform:uppercase;letter-spacing:0.06em">{html.escape(pretty.get(k, k))}</div>'
                f'<div class="llm-mono" style="font-size:12px;color:{theme["ink"]};font-variant-numeric:tabular-nums">{html.escape(str(raw_web[k]))}</div>'
                f'</div>'
            )
        real_caption = (
            f'<div style="display:flex;flex-direction:column;gap:2px">'
            f'<div style="font-size:11px;color:{theme["inkSoft"]};line-height:1.5;margin-bottom:6px">'
            f'<strong>{metric_label}</strong>'
            f'</div>'
            f'{"".join(stats_rows)}'
            f'<div style="font-size:10px;color:{theme["muted"]};margin-top:6px;font-family:IBM Plex Mono, monospace">'
            f'source · {source}</div>'
            f'</div>'
        )
        real_card = _gauge_card("Note web · tirs cadrés", "football-data.co.uk", theme["rule"], real_gauge, real_caption, theme)

    elif has_real:
        # Breakdown real_score : goals / sot / balance / intensity / tight (max composants documentés)
        maxes = {"goals": 4.0, "shots_on_target": 1.8, "balance": 1.8, "intensity": 1.4, "tight_score": 1.0}
        labels = {
            "goals": "buts",
            "shots_on_target": "tirs cadrés",
            "balance": "équilibre",
            "intensity": "intensité",
            "tight_score": "score serré",
        }
        breakdown_rows = []
        for k in ("goals", "shots_on_target", "balance", "intensity", "tight_score"):
            if k not in breakdown:
                continue
            v = breakdown[k]
            mx = maxes.get(k, 1.0)
            pct = min(float(v) / mx, 1.0) * 100 if mx else 0
            breakdown_rows.append(
                f'<div style="display:flex;align-items:center;gap:10px">'
                f'<div class="llm-mono" style="font-size:10px;color:{theme["muted"]};width:90px;'
                f'text-transform:uppercase;letter-spacing:0.04em">{html.escape(labels.get(k, k))}</div>'
                f'<div style="flex:1;height:2px;background:{theme["lineSoft"]};border-radius:1px;overflow:hidden">'
                f'<div style="width:{pct:.1f}%;height:100%;background:{theme["rule"]}"></div></div>'
                f'<div class="llm-mono" style="font-size:10px;color:{theme["inkSoft"]};width:44px;text-align:right">{v:.1f}/{mx:.1f}</div>'
                f'</div>'
            )
        real_caption = (
            f'<div style="display:flex;flex-direction:column;gap:6px">{"".join(breakdown_rows)}</div>'
            if breakdown_rows
            else f'<div style="font-size:12px;color:{theme["muted"]}">Pas de détail.</div>'
        )
        real_card = _gauge_card("Note réelle · stats Opta", "Événementiel", theme["rule"], real_gauge, real_caption, theme)
    elif "rule_score" in match:
        # Fallback sur rule_score pour les matchs démo sans web/real_score
        rule_breakdown = real.get("breakdown", {})
        rows = []
        for k, v in rule_breakdown.items():
            label = k.replace("_", " ")
            pct = min(float(v) / 5.0, 1.0) * 100
            rows.append(
                f'<div style="display:flex;align-items:center;gap:10px">'
                f'<div class="llm-mono" style="font-size:10px;color:{theme["muted"]};width:90px;'
                f'text-transform:uppercase;letter-spacing:0.04em">{html.escape(label)}</div>'
                f'<div style="flex:1;height:2px;background:{theme["lineSoft"]};border-radius:1px;overflow:hidden">'
                f'<div style="width:{pct:.1f}%;height:100%;background:{theme["rule"]}"></div></div>'
                f'<div class="llm-mono" style="font-size:10px;color:{theme["inkSoft"]};width:24px;text-align:right">{v}/5</div>'
                f'</div>'
            )
        rule_caption = (
            f'<div style="display:flex;flex-direction:column;gap:6px">{"".join(rows)}</div>'
            if rows else f'<div style="font-size:12px;color:{theme["muted"]}">Pas de détail.</div>'
        )
        real_card = _gauge_card("Note règles · barème", "Déterministe", theme["rule"], real_gauge, rule_caption, theme)
    else:
        real_card = _gauge_card("—", "N/A", theme["muted"], real_gauge,
                                f'<div style="font-size:12px;color:{theme["muted"]}">Pas de note de référence.</div>',
                                theme)

    st.markdown(f'<div class="llm-two-col">{llm_card}{real_card}</div>', unsafe_allow_html=True)


def nbsp(s: str) -> str:
    """Remplace l'espace avant une ponctuation française par un espace insécable."""
    for p in (":", ";", "!", "?", "»"):
        s = s.replace(" " + p, " " + p)
    s = s.replace("« ", "« ")
    return s


def _gauge_card(label: str, badge: str, color: str, gauge: str, caption: str, theme: dict) -> str:
    return (
        f'<div class="llm-card" style="padding:24px 26px;display:flex;flex-direction:column;gap:14px">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
        f'<div class="llm-label">{html.escape(label)}</div>'
        f'<div style="font-size:9px;padding:2px 8px;border-radius:999px;background:{color}22;color:{color};'
        f'font-family:IBM Plex Mono,monospace;letter-spacing:0.06em;text-transform:uppercase">{html.escape(badge)}</div>'
        f'</div>'
        f'<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap">'
        f'{gauge}'
        f'<div style="flex:1;min-width:180px">{caption}</div>'
        f'</div>'
        f'</div>'
    )
