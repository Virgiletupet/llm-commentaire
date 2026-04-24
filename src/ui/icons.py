"""SVG icons inline (portage de ui.jsx → Icon object)."""
from __future__ import annotations


def _svg(body: str, size: int = 14, fill: str = "none", stroke_width: str = "1.5") -> str:
    return (
        f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" '
        f'fill="{fill}" stroke="currentColor" stroke-width="{stroke_width}" '
        f'style="display:inline-block;vertical-align:middle">{body}</svg>'
    )


def ball(size: int = 14) -> str:
    return _svg(
        '<circle cx="12" cy="12" r="9"/>'
        '<path d="M12 3l2.5 5-2.5 2-2.5-2L12 3zM3 11l5 1-1 3-3.5.5L3 11zm18 0l-1.5 4.5L16 15l-1-3 5-1zM8 20l1-3 3 1 2-1 1 3-3.5 1.5L8 20z"/>',
        size,
    )


def target(size: int = 14) -> str:
    return _svg(
        '<circle cx="12" cy="12" r="9"/>'
        '<circle cx="12" cy="12" r="5"/>'
        '<circle cx="12" cy="12" r="1.5" fill="currentColor"/>',
        size,
    )


def protractor(size: int = 14) -> str:
    return _svg(
        '<path d="M3 16h18"/>'
        '<path d="M5 16a7 7 0 0 1 14 0"/>'
        '<path d="M12 9v2M8 10.5l.7 1.4M16 10.5l-.7 1.4"/>',
        size,
    )


def brain(size: int = 14) -> str:
    return _svg(
        '<path d="M9 5a3 3 0 0 0-3 3v1a3 3 0 0 0-2 2.8c0 1.3.8 2.4 2 2.8A3 3 0 0 0 9 18V5z"/>'
        '<path d="M15 5a3 3 0 0 1 3 3v1a3 3 0 0 1 2 2.8c0 1.3-.8 2.4-2 2.8A3 3 0 0 1 15 18V5z"/>',
        size,
    )


def facepalm(size: int = 14) -> str:
    return _svg(
        '<circle cx="12" cy="9" r="5"/>'
        '<path d="M7 14c-1.5 1-3 3-3 6M17 14c1.5 1 3 3 3 6M9 9h.01M15 9h.01"/>'
        '<path d="M9 12c1 1 4 1 6 0"/>',
        size,
    )


def arrow_up(size: int = 12) -> str:
    return _svg('<path d="M12 19V5M5 12l7-7 7 7"/>', size, stroke_width="2")


def arrow_down(size: int = 12) -> str:
    return _svg('<path d="M12 5v14M5 12l7 7 7-7"/>', size, stroke_width="2")


def arrow_left(size: int = 14) -> str:
    return _svg('<path d="M19 12H5M12 19l-7-7 7-7"/>', size)


def sun(size: int = 16) -> str:
    return _svg(
        '<circle cx="12" cy="12" r="4"/>'
        '<path d="M12 2v2M12 20v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M2 12h2M20 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/>',
        size,
    )


def moon(size: int = 16) -> str:
    return _svg('<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>', size)


def medal(size: int = 14) -> str:
    return _svg(
        '<circle cx="12" cy="15" r="5"/>'
        '<path d="M8 12L5 4h4l3 6M16 12l3-8h-4l-3 6"/>',
        size,
    )


def whistle(size: int = 14) -> str:
    return _svg(
        '<path d="M3 13a5 5 0 0 0 10 0h8l-2-3-6 .5-2-2.5-3 .5-3 1.5-2 3z"/>'
        '<circle cx="8" cy="13" r="1" fill="currentColor"/>',
        size,
    )


GOAL_ICON = {
    "open_play": ball,
    "penalty": target,
    "free_kick": protractor,
    "header": brain,
    "own_goal": facepalm,
}

GOAL_LABEL = {
    "open_play": "Jeu",
    "penalty": "Penalty",
    "free_kick": "Coup franc",
    "header": "Tête",
    "own_goal": "C.S.C.",
}
