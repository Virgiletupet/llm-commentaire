"""Blasons de clubs (SVG inline), portage de crests.jsx du handoff design."""
from __future__ import annotations

CLUB_STYLES: dict[str, dict] = {
    # Clubs présents dans le handoff design
    "BUR": {"primary": "#6C1D45", "secondary": "#F1C75C", "shape": "shield", "motif": "stripes"},
    "MCI": {"primary": "#6CABDD", "secondary": "#F4EFE4", "shape": "round", "motif": "bars"},
    "ARS": {"primary": "#C8102E", "secondary": "#F4EFE4", "shape": "shield", "motif": "band"},
    "MUN": {"primary": "#B01C2E", "secondary": "#F4C244", "shape": "round", "motif": "devil"},
    "LIV": {"primary": "#C8102E", "secondary": "#F6EB61", "shape": "shield", "motif": "flame"},
    "FUL": {"primary": "#111111", "secondary": "#F4EFE4", "shape": "round", "motif": "band"},
    "CHE": {"primary": "#034694", "secondary": "#F4EFE4", "shape": "round", "motif": "lion"},
    "SHU": {"primary": "#E03A3E", "secondary": "#F4EFE4", "shape": "shield", "motif": "stripes"},
    "BRE": {"primary": "#E30613", "secondary": "#F4EFE4", "shape": "round", "motif": "bee"},
    "CRY": {"primary": "#1B458F", "secondary": "#C4122E", "shape": "shield", "motif": "band"},
    "AVL": {"primary": "#670E36", "secondary": "#95BFE5", "shape": "shield", "motif": "band"},
    # Clubs restants de la Premier League 2023-24
    "BOU": {"primary": "#DA291C", "secondary": "#000000", "shape": "round", "motif": "stripes"},
    "BHA": {"primary": "#0057B8", "secondary": "#FFCD00", "shape": "round", "motif": "stripes"},
    "EVE": {"primary": "#003399", "secondary": "#F4EFE4", "shape": "shield", "motif": "band"},
    "LUT": {"primary": "#F78F1E", "secondary": "#0C2340", "shape": "round", "motif": "band"},
    "NEW": {"primary": "#241F20", "secondary": "#F4EFE4", "shape": "shield", "motif": "stripes"},
    "NFO": {"primary": "#DD0000", "secondary": "#F4EFE4", "shape": "round", "motif": "flame"},
    "TOT": {"primary": "#132257", "secondary": "#F4EFE4", "shape": "round", "motif": "bars"},
    "WHU": {"primary": "#7A263A", "secondary": "#1BB1E7", "shape": "shield", "motif": "band"},
    "WOL": {"primary": "#FDB913", "secondary": "#231F20", "shape": "round", "motif": "bars"},
}

# Table de normalisation : noms possibles → code 3 lettres
TEAM_CODES: dict[str, str] = {
    "arsenal": "ARS",
    "aston villa": "AVL",
    "bournemouth": "BOU",
    "afc bournemouth": "BOU",
    "brentford": "BRE",
    "brighton": "BHA",
    "brighton & hove albion": "BHA",
    "brighton and hove albion": "BHA",
    "burnley": "BUR",
    "chelsea": "CHE",
    "crystal palace": "CRY",
    "everton": "EVE",
    "fulham": "FUL",
    "liverpool": "LIV",
    "luton": "LUT",
    "luton town": "LUT",
    "manchester city": "MCI",
    "man city": "MCI",
    "manchester united": "MUN",
    "man united": "MUN",
    "man utd": "MUN",
    "newcastle": "NEW",
    "newcastle united": "NEW",
    "nottingham forest": "NFO",
    "nott'm forest": "NFO",
    "sheffield united": "SHU",
    "sheffield utd": "SHU",
    "tottenham": "TOT",
    "tottenham hotspur": "TOT",
    "west ham": "WHU",
    "west ham united": "WHU",
    "wolves": "WOL",
    "wolverhampton": "WOL",
    "wolverhampton wanderers": "WOL",
}


def team_code(name: str) -> str:
    """Convertit un nom d'équipe en code 3 lettres (BUR, MCI, etc.)."""
    if not name:
        return "???"
    key = name.strip().lower()
    if key in TEAM_CODES:
        return TEAM_CODES[key]
    # Fallback : 3 premières lettres alphabétiques
    cleaned = "".join(c for c in name.upper() if c.isalpha())
    return cleaned[:3] or "???"


def _motif_svg(motif: str, primary: str, secondary: str, shape: str) -> str:
    if motif == "stripes":
        y = 8 if shape == "shield" else 10
        h = 54 if shape == "shield" else 44
        return "".join(
            f'<rect x="{x}" y="{y}" width="4" height="{h}" fill="{secondary}" opacity="0.9"/>'
            for x in (14, 22, 30, 38, 46)
        )
    if motif == "bars":
        return (
            f'<rect x="14" y="22" width="36" height="4" fill="{secondary}"/>'
            f'<rect x="14" y="32" width="36" height="4" fill="{secondary}"/>'
            f'<rect x="14" y="42" width="36" height="4" fill="{secondary}"/>'
        )
    if motif == "band":
        return f'<rect x="6" y="26" width="52" height="12" fill="{secondary}"/>'
    if motif == "devil":
        return (
            f'<g fill="{secondary}">'
            f'<path d="M24 22 L32 16 L40 22 L40 34 C40 42 32 48 32 48 C32 48 24 42 24 34 Z"/>'
            f'<path d="M29 28 L35 28 L34 32 L30 32 Z" fill="{primary}"/>'
            f'</g>'
        )
    if motif == "flame":
        return (
            f'<g fill="{secondary}">'
            f'<path d="M32 16 C26 22 22 28 24 36 C25 42 28 44 32 48 C36 44 39 42 40 36 C42 28 38 22 32 16 Z"/>'
            f'<path d="M32 26 C29 30 28 34 29 38 C30 41 32 44 32 44 C32 44 34 41 35 38 C36 34 35 30 32 26 Z" fill="{primary}" opacity="0.4"/>'
            f'</g>'
        )
    if motif == "lion":
        return (
            f'<g fill="{secondary}">'
            f'<circle cx="32" cy="30" r="8"/>'
            f'<path d="M22 24 L18 18 M42 24 L46 18 M20 32 L14 34 M44 32 L50 34" stroke="{secondary}" stroke-width="2" fill="none"/>'
            f'<path d="M26 42 Q32 50 38 42" stroke="{secondary}" stroke-width="2" fill="none"/>'
            f'</g>'
        )
    if motif == "bee":
        return (
            f'<ellipse cx="32" cy="34" rx="14" ry="10" fill="{secondary}"/>'
            f'<rect x="24" y="28" width="3" height="12" fill="{primary}"/>'
            f'<rect x="30" y="26" width="3" height="16" fill="{primary}"/>'
            f'<rect x="36" y="28" width="3" height="12" fill="{primary}"/>'
            f'<path d="M20 26 L24 30 M44 26 L40 30" stroke="{primary}" stroke-width="1.5" fill="none"/>'
        )
    return ""


def club_crest(code: str, size: int = 44, *, theme: dict) -> str:
    """Retourne un SVG inline (string) d'un blason de club."""
    style = CLUB_STYLES.get(
        code,
        {"primary": theme["ink"], "secondary": theme["paper"], "shape": "round", "motif": "band"},
    )
    W, H = 64, 72
    shape = style["shape"]
    if shape == "shield":
        shape_path = "M 8 6 L 56 6 L 56 40 C 56 54 42 64 32 68 C 22 64 8 54 8 40 Z"
    else:
        shape_path = "M 32 6 A 28 28 0 1 1 31.99 6 Z"

    motif = _motif_svg(style["motif"], style["primary"], style["secondary"], shape)
    text_y = 62 if shape == "shield" else 58
    clip_id = f"c-{code}"
    height = int(size * (H / W))

    return (
        f'<svg viewBox="0 0 {W} {H}" width="{size}" height="{height}" '
        f'style="flex-shrink:0;display:block">'
        f'<defs><clipPath id="{clip_id}"><path d="{shape_path}"/></clipPath></defs>'
        f'<path d="{shape_path}" fill="{style["primary"]}" stroke="{theme["ink"]}" '
        f'stroke-opacity="0.12" stroke-width="0.8"/>'
        f'<g clip-path="url(#{clip_id})">{motif}</g>'
        f'<text x="{W/2}" y="{text_y}" text-anchor="middle" '
        f'font-family="IBM Plex Mono, monospace" font-weight="600" font-size="8" '
        f'fill="{style["secondary"]}" letter-spacing="0.12em">{code}</text>'
        f'</svg>'
    )


def primary_color(code: str) -> str | None:
    """Couleur primaire d'un club (pour le tinting de la fiche)."""
    style = CLUB_STYLES.get(code)
    return style["primary"] if style else None
