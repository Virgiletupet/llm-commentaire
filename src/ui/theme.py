"""Palettes et design tokens — correspond au handoff design (ui.jsx + README)."""
from __future__ import annotations

PALETTE_LIGHT = {
    "paper": "#F4EFE4",
    "paperAlt": "#EBE5D6",
    "ink": "#17140D",
    "inkSoft": "#433E32",
    "muted": "#7A7465",
    "line": "rgba(23,20,13,0.10)",
    "lineSoft": "rgba(23,20,13,0.06)",
    "surface": "#FBF8EF",
    "home": "#B91B3D",
    "away": "#0B7285",
    "llm": "#B5791A",
    "rule": "#4A5240",
    "good": "#4F7A3D",
    "warn": "#B5791A",
    "bad": "#9A2A2A",
}

PALETTE_DARK = {
    "paper": "#12110D",
    "paperAlt": "#1A1813",
    "ink": "#F4EFE4",
    "inkSoft": "#CFC8B6",
    "muted": "#8A8473",
    "line": "rgba(244,239,228,0.10)",
    "lineSoft": "rgba(244,239,228,0.05)",
    "surface": "#1E1C16",
    "home": "#E04E6E",
    "away": "#3FA2BC",
    "llm": "#D9A14B",
    "rule": "#8A9379",
    "good": "#7FA66A",
    "warn": "#D9A14B",
    "bad": "#C86464",
}


def theme(dark: bool = False) -> dict[str, str]:
    return dict(PALETTE_DARK if dark else PALETTE_LIGHT)


def rating_color(rating: float, dark: bool = False) -> str:
    """Couleur selon la note (échelle bad → good)."""
    t = theme(dark)
    if rating < 4:
        return t["bad"]
    if rating < 6:
        return "#C97A1E"
    if rating < 8:
        return "#6B8A3D"
    return t["good"]


def base_css(dark: bool = False) -> str:
    """CSS global à injecter en haut de l'app."""
    t = theme(dark)
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {{
    font-family: 'IBM Plex Sans', ui-sans-serif, system-ui, -apple-system, sans-serif;
    color: {t['ink']};
}}

.stApp {{
    background: {t['paper']} !important;
}}

/* Cacher le header Streamlit par défaut */
header[data-testid="stHeader"] {{
    background: transparent;
    height: 0;
}}

/* Retirer le padding par défaut du main container pour avoir plus de largeur */
.block-container {{
    padding-top: 1.5rem !important;
    padding-bottom: 6rem !important;
    max-width: 1240px !important;
}}

/* Sidebar styling */
[data-testid="stSidebar"] {{
    background: {t['paperAlt']} !important;
    border-right: 1px solid {t['line']};
}}

[data-testid="stSidebar"] * {{
    color: {t['ink']} !important;
}}

/* Typographie editoriale */
.llm-suptitle {{
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.22em;
    color: {t['muted']};
    font-family: 'IBM Plex Mono', monospace;
    font-weight: 500;
}}

.llm-label {{
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: {t['muted']};
    font-weight: 500;
}}

.llm-mono {{
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    color: {t['inkSoft']};
    letter-spacing: 0.04em;
}}

.llm-serif {{
    font-family: 'Instrument Serif', Georgia, serif;
    font-weight: 400;
    letter-spacing: -0.01em;
}}

/* Cards */
.llm-card {{
    background: {t['surface']};
    border: 1px solid {t['line']};
    border-radius: 14px;
    padding: 22px 24px;
}}

.llm-card-alt {{
    background: {t['paperAlt']};
    border: 1px solid {t['line']};
    border-radius: 14px;
    padding: 22px 24px;
}}

/* Boutons Streamlit neutralisés pour le look */
.stButton > button {{
    background: transparent;
    border: 1px solid {t['line']};
    color: {t['ink']};
    border-radius: 999px;
    font-family: 'IBM Plex Sans', sans-serif;
    font-weight: 500;
    padding: 6px 14px;
    transition: all 150ms ease;
}}

.stButton > button:hover {{
    border-color: {t['ink']};
    background: {t['ink']};
    color: {t['paper']};
}}

.stButton > button:focus:not(:active) {{
    border-color: {t['ink']};
    color: {t['ink']};
    background: transparent;
}}

/* Slider */
.stSlider > div > div > div {{
    background: {t['llm']} !important;
}}

/* Divider */
hr {{
    border-color: {t['line']} !important;
}}

/* Rendre les liens dans le markdown invisibles comme des cartes */
a.llm-card-link {{
    text-decoration: none;
    color: inherit;
    display: block;
}}

a.llm-card-link:hover {{
    text-decoration: none;
}}

/* Footer */
.llm-footer {{
    border-top: 1px solid {t['line']};
    padding-top: 24px;
    margin-top: 40px;
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: {t['muted']};
    font-family: 'IBM Plex Mono', monospace;
    display: flex;
    justify-content: space-between;
}}
</style>
"""
