// Club crests — original stylized emblems (not real club logos)
// Two-tone typographic shields keyed by team short code.

const CLUB_STYLES = {
  BUR: { primary: "#6C1D45", secondary: "#F1C75C", shape: "shield", motif: "stripes" },
  MCI: { primary: "#6CABDD", secondary: "#F4EFE4", shape: "round",  motif: "bars" },
  ARS: { primary: "#C8102E", secondary: "#F4EFE4", shape: "shield", motif: "band" },
  MUN: { primary: "#B01C2E", secondary: "#F4C244", shape: "round",  motif: "devil" },
  LIV: { primary: "#C8102E", secondary: "#F6EB61", shape: "shield", motif: "flame" },
  FUL: { primary: "#111111", secondary: "#F4EFE4", shape: "round",  motif: "band" },
  CHE: { primary: "#034694", secondary: "#F4EFE4", shape: "round",  motif: "lion" },
  SHU: { primary: "#E03A3E", secondary: "#F4EFE4", shape: "shield", motif: "stripes" },
  BRE: { primary: "#E30613", secondary: "#F4EFE4", shape: "round",  motif: "bee" },
  CRY: { primary: "#1B458F", secondary: "#C4122E", shape: "shield", motif: "band" },
  AVL: { primary: "#670E36", secondary: "#95BFE5", shape: "shield", motif: "band" },
};

// ─── Single crest ──────────────────────────────────────────────
// `scale` is a visual intensity — 1 = normal, 0.9 for inline usage.
function ClubCrest({ code, size = 44, theme }) {
  const s = CLUB_STYLES[code] || { primary: theme.ink, secondary: theme.paper, shape: "round", motif: "band" };
  const W = 64, H = 72;
  const id = `c-${code}`;

  // Shape path
  let shapePath;
  if (s.shape === "shield") {
    shapePath = "M 8 6 L 56 6 L 56 40 C 56 54 42 64 32 68 C 22 64 8 54 8 40 Z";
  } else {
    shapePath = "M 32 6 A 28 28 0 1 1 31.99 6 Z";
  }

  // Motif
  const motif = (() => {
    switch (s.motif) {
      case "stripes":
        return (
          <g>
            {[14, 22, 30, 38, 46].map(x => (
              <rect key={x} x={x} y={s.shape === "shield" ? 8 : 10} width="4" height={s.shape === "shield" ? 54 : 44}
                fill={s.secondary} opacity="0.9" />
            ))}
          </g>
        );
      case "bars":
        return (
          <g>
            <rect x="14" y="22" width="36" height="4" fill={s.secondary} />
            <rect x="14" y="32" width="36" height="4" fill={s.secondary} />
            <rect x="14" y="42" width="36" height="4" fill={s.secondary} />
          </g>
        );
      case "band":
        return (
          <g>
            <rect x="6" y="26" width={s.shape === "shield" ? 52 : 52} height="12" fill={s.secondary}
              transform={s.shape === "round" ? "" : ""} />
          </g>
        );
      case "devil":
        return (
          <g fill={s.secondary}>
            <path d="M24 22 L32 16 L40 22 L40 34 C40 42 32 48 32 48 C32 48 24 42 24 34 Z" />
            <path d="M29 28 L35 28 L34 32 L30 32 Z" fill={s.primary} />
          </g>
        );
      case "flame":
        return (
          <g fill={s.secondary}>
            <path d="M32 16 C26 22 22 28 24 36 C25 42 28 44 32 48 C36 44 39 42 40 36 C42 28 38 22 32 16 Z" />
            <path d="M32 26 C29 30 28 34 29 38 C30 41 32 44 32 44 C32 44 34 41 35 38 C36 34 35 30 32 26 Z" fill={s.primary} opacity="0.4" />
          </g>
        );
      case "lion":
        return (
          <g fill={s.secondary}>
            <circle cx="32" cy="30" r="8" />
            <path d="M22 24 L18 18 M42 24 L46 18 M20 32 L14 34 M44 32 L50 34" stroke={s.secondary} strokeWidth="2" fill="none" />
            <path d="M26 42 Q32 50 38 42" stroke={s.secondary} strokeWidth="2" fill="none" />
          </g>
        );
      case "bee":
        return (
          <g>
            <ellipse cx="32" cy="34" rx="14" ry="10" fill={s.secondary} />
            <rect x="24" y="28" width="3" height="12" fill={s.primary} />
            <rect x="30" y="26" width="3" height="16" fill={s.primary} />
            <rect x="36" y="28" width="3" height="12" fill={s.primary} />
            <path d="M20 26 L24 30 M44 26 L40 30" stroke={s.primary} strokeWidth="1.5" fill="none" />
          </g>
        );
      default:
        return null;
    }
  })();

  return (
    <svg viewBox={`0 0 ${W} ${H}`} width={size} height={size * (H / W)} style={{ flexShrink: 0, display: "block" }}>
      <defs>
        <clipPath id={id}>
          <path d={shapePath} />
        </clipPath>
      </defs>
      {/* Base */}
      <path d={shapePath} fill={s.primary} stroke={theme.ink} strokeOpacity="0.12" strokeWidth="0.8" />
      {/* Motif clipped to shape */}
      <g clipPath={`url(#${id})`}>{motif}</g>
      {/* Monogram */}
      <text x={W / 2} y={s.shape === "shield" ? 62 : 58}
        textAnchor="middle"
        fontFamily="'IBM Plex Mono', monospace"
        fontWeight="600"
        fontSize="8"
        fill={s.secondary}
        letterSpacing="0.12em">
        {code}
      </text>
    </svg>
  );
}

window.CLUB_STYLES = CLUB_STYLES;
window.ClubCrest = ClubCrest;
