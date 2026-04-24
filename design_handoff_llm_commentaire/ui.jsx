// Shared UI primitives and helpers for LLM Commentaire

// ─── Color system ──────────────────────────────────────────────
const PALETTE = {
  paper: "#F4EFE4",
  paperAlt: "#EBE5D6",
  ink: "#17140D",
  inkSoft: "#433E32",
  muted: "#7A7465",
  line: "rgba(23,20,13,0.10)",
  lineSoft: "rgba(23,20,13,0.06)",
  surface: "#FBF8EF",
  home: "#B91B3D",      // crimson
  away: "#0B7285",      // teal
  llm: "#B5791A",       // ochre
  rule: "#4A5240",      // olive
  good: "#4F7A3D",
  warn: "#B5791A",
  bad: "#9A2A2A",
};

const DARK = {
  paper: "#12110D",
  paperAlt: "#1A1813",
  ink: "#F4EFE4",
  inkSoft: "#CFC8B6",
  muted: "#8A8473",
  line: "rgba(244,239,228,0.10)",
  lineSoft: "rgba(244,239,228,0.05)",
  surface: "#1E1C16",
  home: "#E04E6E",
  away: "#3FA2BC",
  llm: "#D9A14B",
  rule: "#8A9379",
  good: "#7FA66A",
  warn: "#D9A14B",
  bad: "#C86464",
};

// ─── Typographic team mark ────────────────────────────────────
function TeamMark({ code, side = "home", size = 44, theme }) {
  const c = side === "home" ? theme.home : theme.away;
  const bg = side === "home"
    ? "color-mix(in srgb, " + c + " 14%, transparent)"
    : "color-mix(in srgb, " + c + " 14%, transparent)";
  return (
    <div
      style={{
        width: size,
        height: size,
        borderRadius: 999,
        background: bg,
        border: `1px solid ${c}`,
        color: c,
        display: "inline-flex",
        alignItems: "center",
        justifyContent: "center",
        fontFamily: "'IBM Plex Mono', ui-monospace, monospace",
        fontSize: size * 0.34,
        fontWeight: 600,
        letterSpacing: "0.04em",
        flexShrink: 0,
      }}
    >
      {code}
    </div>
  );
}

// ─── Score display (editorial serif) ──────────────────────────
function ScoreBig({ h, a, size = 72, theme }) {
  return (
    <div
      style={{
        display: "flex",
        alignItems: "baseline",
        gap: size * 0.25,
        fontFamily: "'Instrument Serif', 'Cormorant Garamond', Georgia, serif",
        fontSize: size,
        lineHeight: 1,
        color: theme.ink,
        fontWeight: 400,
        letterSpacing: "-0.02em",
        fontVariantNumeric: "lining-nums",
      }}
    >
      <span>{h}</span>
      <span style={{ fontSize: size * 0.5, color: theme.muted, fontStyle: "italic" }}>—</span>
      <span>{a}</span>
    </div>
  );
}

// ─── Icons (inline SVG, no emoji) ─────────────────────────────
const Icon = {
  ball: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <circle cx="12" cy="12" r="9" />
      <path d="M12 3l2.5 5-2.5 2-2.5-2L12 3zM3 11l5 1-1 3-3.5.5L3 11zm18 0l-1.5 4.5L16 15l-1-3 5-1zM8 20l1-3 3 1 2-1 1 3-3.5 1.5L8 20z" />
    </svg>
  ),
  target: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <circle cx="12" cy="12" r="9" />
      <circle cx="12" cy="12" r="5" />
      <circle cx="12" cy="12" r="1.5" fill="currentColor" />
    </svg>
  ),
  protractor: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <path d="M3 16h18" />
      <path d="M5 16a7 7 0 0 1 14 0" />
      <path d="M12 9v2M8 10.5l.7 1.4M16 10.5l-.7 1.4" />
    </svg>
  ),
  brain: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <path d="M9 5a3 3 0 0 0-3 3v1a3 3 0 0 0-2 2.8c0 1.3.8 2.4 2 2.8A3 3 0 0 0 9 18V5z" />
      <path d="M15 5a3 3 0 0 1 3 3v1a3 3 0 0 1 2 2.8c0 1.3-.8 2.4-2 2.8A3 3 0 0 1 15 18V5z" />
    </svg>
  ),
  facepalm: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <circle cx="12" cy="9" r="5" />
      <path d="M7 14c-1.5 1-3 3-3 6M17 14c1.5 1 3 3 3 6M9 9h.01M15 9h.01" />
      <path d="M9 12c1 1 4 1 6 0" />
    </svg>
  ),
  card: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 12} height={p.size || 16} fill={p.fill} stroke="none">
      <rect x="6" y="3" width="12" height="18" rx="1.5" />
    </svg>
  ),
  arrowUp: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 12} height={p.size || 12} fill="none" stroke="currentColor" strokeWidth="2">
      <path d="M12 19V5M5 12l7-7 7 7" />
    </svg>
  ),
  arrowDown: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 12} height={p.size || 12} fill="none" stroke="currentColor" strokeWidth="2">
      <path d="M12 5v14M5 12l7 7 7-7" />
    </svg>
  ),
  bolt: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="currentColor" stroke="none">
      <path d="M13 2L4 14h6l-1 8 9-12h-6l1-8z" />
    </svg>
  ),
  sun: (p) => (
    <svg viewBox="0 0 24 24" width={16} height={16} fill="none" stroke="currentColor" strokeWidth="1.5">
      <circle cx="12" cy="12" r="4" />
      <path d="M12 2v2M12 20v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M2 12h2M20 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4" />
    </svg>
  ),
  moon: (p) => (
    <svg viewBox="0 0 24 24" width={16} height={16} fill="none" stroke="currentColor" strokeWidth="1.5">
      <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" />
    </svg>
  ),
  arrowLeft: (p) => (
    <svg viewBox="0 0 24 24" width={14} height={14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <path d="M19 12H5M12 19l-7-7 7-7" />
    </svg>
  ),
  medal: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <circle cx="12" cy="15" r="5" />
      <path d="M8 12L5 4h4l3 6M16 12l3-8h-4l-3 6" />
    </svg>
  ),
  whistle: (p) => (
    <svg viewBox="0 0 24 24" width={p.size || 14} height={p.size || 14} fill="none" stroke="currentColor" strokeWidth="1.5">
      <path d="M3 13a5 5 0 0 0 10 0h8l-2-3-6 .5-2-2.5-3 .5-3 1.5-2 3z" />
      <circle cx="8" cy="13" r="1" fill="currentColor" />
    </svg>
  ),
};

const GOAL_ICON = {
  open_play: Icon.ball,
  penalty: Icon.target,
  free_kick: Icon.protractor,
  header: Icon.brain,
  own_goal: Icon.facepalm,
};

const GOAL_LABEL = {
  open_play: "Jeu",
  penalty: "Penalty",
  free_kick: "Coup franc",
  header: "Tête",
  own_goal: "C.S.C.",
};

// ─── Score rating color ───────────────────────────────────────
function ratingColor(r, theme) {
  if (r < 4) return theme.bad;
  if (r < 6) return "#C97A1E";
  if (r < 8) return "#6B8A3D";
  return theme.good;
}

// ─── Number formatting ────────────────────────────────────────
function fmt(n, d = 1) {
  return n.toFixed(d);
}

Object.assign(window, { PALETTE, DARK, TeamMark, ScoreBig, Icon, GOAL_ICON, GOAL_LABEL, ratingColor, fmt });
