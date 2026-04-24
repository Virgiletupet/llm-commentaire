"""SVG charts — timeline du score, histogramme, jauges, barres de stats."""
from __future__ import annotations

import html
from math import cos, pi, sin
from typing import Any

from .icons import GOAL_ICON, GOAL_LABEL, whistle
from .theme import rating_color


def _fmt(n: float, d: int = 1) -> str:
    return f"{n:.{d}f}"


# ─── Score timeline (step chart) ────────────────────────────────────────


def score_timeline_svg(match: dict[str, Any], theme: dict) -> str:
    """Step chart du score cumulé (home/away) sur 0–95 minutes.

    Si aucun but : placeholder éditorial.
    """
    goals = match.get("goals", []) or []
    if not goals:
        icon = whistle(28)
        return (
            f'<div class="llm-card" style="padding:56px 24px;text-align:center;'
            f'display:flex;flex-direction:column;align-items:center;gap:10px;">'
            f'<div style="color:{theme["muted"]};opacity:0.6">{icon}</div>'
            f'<div class="llm-serif" style="font-size:28px;color:{theme["ink"]};font-style:italic">'
            f'Aucun but — 0–0 final</div>'
            f'<div style="font-size:12px;color:{theme["muted"]};max-width:360px;line-height:1.5">'
            f'Pas de courbe à afficher. Les événements hors-but (occasions, cartons, arrêts) '
            f'restent consultables ci-dessous.</div>'
            f'</div>'
        )

    W, H = 820, 220
    PL, PR, PT, PB = 40, 20, 20, 34
    final = match.get("final_score", {})
    max_goals = max(final.get("home", 0), final.get("away", 0), 1)
    inner_w = W - PL - PR
    inner_h = H - PT - PB

    def x_for(minute: float) -> float:
        return PL + (minute / 95) * inner_w

    def y_for(g: float) -> float:
        return PT + inner_h - (g / max_goals) * inner_h

    def steps(team: str) -> list[tuple[float, float]]:
        team_goals = sorted(
            (g for g in goals if g.get("team") == team), key=lambda g: g.get("minute", 0)
        )
        pts: list[tuple[float, float]] = [(0.0, 0.0)]
        for g in team_goals:
            prev = pts[-1][1]
            pts.append((g["minute"], prev))
            pts.append((g["minute"], prev + 1))
        pts.append((95.0, pts[-1][1]))
        return pts

    def path_from(pts) -> str:
        return " ".join(
            f"{'M' if i == 0 else 'L'}{x_for(p[0]):.1f},{y_for(p[1]):.1f}"
            for i, p in enumerate(pts)
        )

    home_pts = steps("home")
    away_pts = steps("away")

    t_short = match.get("teams_short", {})
    short_home = t_short.get("home", "HOME")
    short_away = t_short.get("away", "AWAY")

    # Grid lines
    grid = []
    for m in (0, 15, 30, 45, 60, 75, 90):
        grid.append(
            f'<line x1="{x_for(m):.1f}" x2="{x_for(m):.1f}" y1="{PT}" y2="{PT + inner_h}" '
            f'stroke="{theme["lineSoft"]}" stroke-width="1"/>'
        )
    for i in range(max_goals + 1):
        grid.append(
            f'<line x1="{PL}" x2="{W - PR}" y1="{y_for(i):.1f}" y2="{y_for(i):.1f}" '
            f'stroke="{theme["lineSoft"]}" stroke-width="1"/>'
        )

    # Axis labels
    y_labels = []
    for i in range(max_goals + 1):
        y_labels.append(
            f'<text x="{PL - 10}" y="{y_for(i) + 4:.1f}" fill="{theme["muted"]}" '
            f'font-size="10" text-anchor="end" font-family="IBM Plex Mono, monospace">{i}</text>'
        )
    x_labels = []
    for m in (0, 15, 30, 45, 60, 75, 90):
        x_labels.append(
            f'<text x="{x_for(m):.1f}" y="{H - 12}" fill="{theme["muted"]}" '
            f'font-size="10" text-anchor="middle" font-family="IBM Plex Mono, monospace">{m}\'</text>'
        )

    # Half-time marker
    half = (
        f'<line x1="{x_for(45):.1f}" x2="{x_for(45):.1f}" y1="{PT}" y2="{PT + inner_h}" '
        f'stroke="{theme["muted"]}" stroke-width="1" stroke-dasharray="3 3" opacity="0.5"/>'
        f'<text x="{x_for(45):.1f}" y="{PT - 6}" fill="{theme["muted"]}" font-size="9" '
        f'text-anchor="middle" font-family="IBM Plex Mono, monospace" letter-spacing="0.1em">MI-TEMPS</text>'
    )

    # Markers on each goal
    markers = []
    counters = {"home": 0, "away": 0}
    for g in sorted(goals, key=lambda x: x.get("minute", 0)):
        team = g.get("team", "home")
        counters[team] += 1
        cx = x_for(g["minute"])
        cy = y_for(counters[team])
        col = theme["home"] if team == "home" else theme["away"]
        # Tooltip SVG natif : <title>
        label_type = html.escape(GOAL_LABEL.get(g.get("type", ""), ""))
        scorer = html.escape(g.get("scorer", ""))
        tooltip = f"{g.get('minute')}' · {label_type} — {scorer}"
        markers.append(
            f'<g><title>{tooltip}</title>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" fill="{theme["surface"]}" '
            f'stroke="{col}" stroke-width="2"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="{col}"/>'
            f'</g>'
        )

    legend_home = (
        f'<div style="display:flex;align-items:center;gap:6px">'
        f'<span style="width:12px;height:2px;background:{theme["home"]}"></span>'
        f'<span style="color:{theme["inkSoft"]}">{html.escape(short_home)}</span></div>'
    )
    legend_away = (
        f'<div style="display:flex;align-items:center;gap:6px">'
        f'<span style="width:12px;height:2px;background:{theme["away"]}"></span>'
        f'<span style="color:{theme["inkSoft"]}">{html.escape(short_away)}</span></div>'
    )

    svg = (
        f'<svg viewBox="0 0 {W} {H}" style="width:100%;height:auto;display:block">'
        f'{"".join(grid)}{"".join(y_labels)}{"".join(x_labels)}{half}'
        f'<path d="{path_from(away_pts)}" fill="none" stroke="{theme["away"]}" stroke-width="2"/>'
        f'<path d="{path_from(home_pts)}" fill="none" stroke="{theme["home"]}" stroke-width="2"/>'
        f'{"".join(markers)}'
        f'</svg>'
    )

    return (
        f'<div class="llm-card" style="padding:22px 24px">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:12px">'
        f'<div class="llm-label">Évolution du score</div>'
        f'<div style="display:flex;gap:18px;font-size:11px;font-family:IBM Plex Mono,monospace">'
        f'{legend_home}{legend_away}</div></div>'
        f'{svg}</div>'
    )


# ─── Stat bar tug-of-war ─────────────────────────────────────────────────


def stat_bar_html(label: str, home: float, away: float, unit: str, theme: dict) -> str:
    total = (home + away) or 1
    p_home = (home / total) * 100
    p_away = 100 - p_home
    return (
        f'<div style="display:flex;flex-direction:column;gap:6px">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
        f'<div class="llm-serif" style="font-size:14px;color:{theme["ink"]};font-variant-numeric:tabular-nums">{home}{unit}</div>'
        f'<div class="llm-label">{html.escape(label)}</div>'
        f'<div class="llm-serif" style="font-size:14px;color:{theme["ink"]};font-variant-numeric:tabular-nums">{away}{unit}</div>'
        f'</div>'
        f'<div style="display:flex;height:4px;border-radius:2px;overflow:hidden;background:{theme["lineSoft"]}">'
        f'<div style="width:{p_home:.1f}%;background:{theme["home"]};transition:width 500ms ease"></div>'
        f'<div style="width:{p_away:.1f}%;background:{theme["away"]};transition:width 500ms ease"></div>'
        f'</div></div>'
    )


# ─── Score gauge (demi-cercle) ───────────────────────────────────────────


def score_gauge_svg(rating: float, color: str, theme: dict) -> str:
    W, H = 180, 110
    cx, cy, r = W / 2, H - 10, 70
    start = pi
    angle = start - (rating / 10) * pi
    lx = cx + r * cos(angle)
    ly = cy + r * sin(angle)
    large = 1 if rating / 10 > 0.5 else 0
    bg_path = f"M {cx - r} {cy} A {r} {r} 0 0 1 {cx + r} {cy}"
    fg_path = f"M {cx - r} {cy} A {r} {r} 0 {large} 1 {lx:.1f} {ly:.1f}"

    ticks = []
    for v in (0, 2, 4, 6, 8, 10):
        a = start - (v / 10) * pi
        xi = cx + (r - 6) * cos(a)
        yi = cy + (r - 6) * sin(a)
        xo = cx + (r - 1) * cos(a)
        yo = cy + (r - 1) * sin(a)
        ticks.append(
            f'<path d="M {xi:.1f} {yi:.1f} L {xo:.1f} {yo:.1f}" stroke="{theme["muted"]}" '
            f'stroke-width="1" opacity="0.6"/>'
        )

    return (
        f'<svg viewBox="0 0 {W} {H}" style="width:180px;height:110px;flex-shrink:0">'
        f'<path d="{bg_path}" fill="none" stroke="{theme["lineSoft"]}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="{fg_path}" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round"/>'
        f'{"".join(ticks)}'
        f'<text x="{cx}" y="{cy - 10}" text-anchor="middle" font-family="Instrument Serif, Georgia, serif" '
        f'font-size="40" fill="{theme["ink"]}" font-variant-numeric="lining-nums">{_fmt(rating)}</text>'
        f'<text x="{cx}" y="{cy + 6}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
        f'font-size="9" fill="{theme["muted"]}" letter-spacing="0.1em">SUR 10</text>'
        f'</svg>'
    )


# ─── Histogramme des notes LLM ───────────────────────────────────────────


def histogram_html(matches: list[dict], theme: dict) -> str:
    bins = [
        ("0–2", 0, 2, theme["bad"]),
        ("2–4", 2, 4, "#C97A1E"),
        ("4–6", 4, 6, "#B5791A"),
        ("6–8", 6, 8, "#6B8A3D"),
        ("8–10", 8, 10.01, theme["good"]),
    ]
    counts = []
    for _, lo, hi, _ in bins:
        c = sum(1 for m in matches if lo <= m.get("llm_score", {}).get("rating", 0) < hi)
        counts.append(c)
    mx = max(counts + [1])

    bars = []
    for (label, _, _, color), c in zip(bins, counts):
        height = (c / mx) * 88 + 4
        opacity = 0.18 if c == 0 else 0.82
        bars.append(
            f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'<div style="font-size:11px;color:{theme["inkSoft"]};font-family:IBM Plex Mono,monospace">{c}</div>'
            f'<div style="width:100%;height:{height:.0f}px;background:{color};'
            f'border-radius:3px 3px 0 0;opacity:{opacity};transition:height 300ms ease"></div>'
            f'<div style="font-size:10px;color:{theme["muted"]};font-family:IBM Plex Mono,monospace;'
            f'letter-spacing:0.04em">{label}</div>'
            f'</div>'
        )

    return (
        f'<div class="llm-card" style="display:flex;flex-direction:column;gap:18px">'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
        f'<div class="llm-label">Distribution — note LLM</div>'
        f'<div class="llm-mono" style="font-size:11px;color:{theme["muted"]}">n = {len(matches)}</div>'
        f'</div>'
        f'<div style="display:flex;align-items:flex-end;gap:14px;height:120px">{"".join(bars)}</div>'
        f'</div>'
    )


# ─── Mini barre d'une note (pour MatchCard) ──────────────────────────────


def score_bar_html(label: str, value: float, color: str, theme: dict) -> str:
    pct = max(0, min(value, 10)) / 10 * 100
    return (
        f'<div style="display:flex;align-items:center;gap:10px">'
        f'<div class="llm-mono" style="font-size:10px;color:{theme["muted"]};width:42px">{html.escape(label)}</div>'
        f'<div style="flex:1;height:3px;background:{theme["lineSoft"]};border-radius:2px;overflow:hidden">'
        f'<div style="width:{pct:.1f}%;height:100%;background:{color}"></div></div>'
        f'<div class="llm-mono" style="font-size:10px;color:{theme["inkSoft"]};width:28px;text-align:right">{_fmt(value)}</div>'
        f'</div>'
    )
