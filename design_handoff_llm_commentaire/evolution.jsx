// Team rating evolution chart — shows LLM & rule rating for a selected team
// across its matches in chronological order.

function TeamEvolution({ matches, theme }) {
  // All teams that appear in >= 2 matches
  const teamCounts = {};
  matches.forEach(m => {
    teamCounts[m.teams.home] = (teamCounts[m.teams.home] || 0) + 1;
    teamCounts[m.teams.away] = (teamCounts[m.teams.away] || 0) + 1;
  });
  const eligibleTeams = Object.entries(teamCounts)
    .filter(([, n]) => n >= 2)
    .map(([t]) => t)
    .sort();

  const [team, setTeam] = React.useState(eligibleTeams[0] || null);
  const [hover, setHover] = React.useState(null);

  if (!team) return null;

  const teamMatches = matches
    .filter(m => m.teams.home === team || m.teams.away === team)
    .sort((a, b) => a.date.localeCompare(b.date));

  const shortFor = (full) => {
    const m = matches.find(m => m.teams.home === full || m.teams.away === full);
    if (!m) return full.slice(0, 3).toUpperCase();
    return m.teams.home === full ? m.teams_short.home : m.teams_short.away;
  };
  const teamCode = shortFor(team);

  // Layout
  const W = 820, H = 260;
  const PL = 48, PR = 28, PT = 28, PB = 54;
  const innerW = W - PL - PR;
  const innerH = H - PT - PB;
  const n = teamMatches.length;
  const xFor = (i) => n === 1 ? PL + innerW / 2 : PL + (i / (n - 1)) * innerW;
  const yFor = (v) => PT + innerH - (v / 10) * innerH;

  const llmPts = teamMatches.map((m, i) => [xFor(i), yFor(m.llm_score.rating)]);
  const rulePts = teamMatches.map((m, i) => [xFor(i), yFor(m.rule_score.rating)]);

  const toSmooth = (pts) => {
    if (pts.length === 0) return "";
    if (pts.length === 1) {
      return `M ${pts[0][0]} ${pts[0][1]}`;
    }
    let d = `M ${pts[0][0]} ${pts[0][1]}`;
    for (let i = 1; i < pts.length; i++) {
      const p0 = pts[i - 1], p1 = pts[i];
      const cx = (p0[0] + p1[0]) / 2;
      d += ` C ${cx} ${p0[1]} ${cx} ${p1[1]} ${p1[0]} ${p1[1]}`;
    }
    return d;
  };

  const llmAvg = teamMatches.reduce((s, m) => s + m.llm_score.rating, 0) / n;
  const ruleAvg = teamMatches.reduce((s, m) => s + m.rule_score.rating, 0) / n;

  return (
    <div style={{
      background: theme.surface,
      border: `1px solid ${theme.line}`,
      borderRadius: 14,
      padding: "22px 24px",
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: 16, marginBottom: 14 }}>
        <div>
          <div style={{
            fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
            color: theme.muted, fontWeight: 500,
          }}>Évolution des notes</div>
          <div style={{
            fontFamily: "'Instrument Serif', Georgia, serif", fontSize: 22,
            color: theme.ink, marginTop: 4, display: "flex", alignItems: "center", gap: 12,
          }}>
            <ClubCrest code={teamCode} size={28} theme={theme} />
            {team}
            <span style={{
              fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace",
              letterSpacing: "0.08em", textTransform: "uppercase", marginLeft: 4,
            }}>{n} match{n > 1 ? "s" : ""}</span>
          </div>
        </div>

        {/* Team selector */}
        <div style={{ display: "flex", flexWrap: "wrap", gap: 6, justifyContent: "flex-end", maxWidth: 440 }}>
          {eligibleTeams.map(t => {
            const active = t === team;
            const code = shortFor(t);
            return (
              <button key={t} onClick={() => setTeam(t)}
                style={{
                  display: "inline-flex", alignItems: "center", gap: 6,
                  padding: "4px 8px 4px 4px",
                  borderRadius: 999,
                  background: active ? theme.ink : "transparent",
                  color: active ? theme.paper : theme.inkSoft,
                  border: `1px solid ${active ? theme.ink : theme.line}`,
                  cursor: "pointer",
                  fontSize: 11,
                  fontFamily: "inherit",
                  transition: "all 150ms",
                }}>
                <ClubCrest code={code} size={18} theme={theme} />
                <span style={{ fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.04em" }}>
                  {code}
                </span>
              </button>
            );
          })}
        </div>
      </div>

      <svg viewBox={`0 0 ${W} ${H}`} style={{ width: "100%", height: "auto", display: "block" }}
        onMouseLeave={() => setHover(null)}>
        {/* Y grid */}
        {[0, 2, 4, 6, 8, 10].map(v => (
          <g key={v}>
            <line x1={PL} x2={W - PR} y1={yFor(v)} y2={yFor(v)}
              stroke={theme.lineSoft} strokeWidth="1" />
            <text x={PL - 10} y={yFor(v) + 4}
              fill={theme.muted} fontSize="10" textAnchor="end"
              fontFamily="'IBM Plex Mono', monospace">{v}</text>
          </g>
        ))}

        {/* Average lines */}
        <line x1={PL} x2={W - PR} y1={yFor(llmAvg)} y2={yFor(llmAvg)}
          stroke={theme.llm} strokeWidth="1" strokeDasharray="2 4" opacity="0.45" />
        <text x={W - PR - 4} y={yFor(llmAvg) - 4}
          fill={theme.llm} fontSize="9" textAnchor="end"
          fontFamily="'IBM Plex Mono', monospace" letterSpacing="0.04em">
          MOY. LLM {fmt(llmAvg)}
        </text>

        {/* Curves */}
        <path d={toSmooth(rulePts)} fill="none" stroke={theme.rule} strokeWidth="1.5" opacity="0.7" strokeDasharray="4 3" />
        <path d={toSmooth(llmPts)} fill="none" stroke={theme.llm} strokeWidth="2.5" />

        {/* Points and X labels */}
        {teamMatches.map((m, i) => {
          const isHome = m.teams.home === team;
          const opp = isHome ? m.teams_short.away : m.teams_short.home;
          const scoreStr = isHome
            ? `${m.final_score.home}–${m.final_score.away}`
            : `${m.final_score.away}–${m.final_score.home}`;
          const won = isHome
            ? m.final_score.home > m.final_score.away
            : m.final_score.away > m.final_score.home;
          const lost = isHome
            ? m.final_score.home < m.final_score.away
            : m.final_score.away < m.final_score.home;
          const resultCol = won ? theme.good : lost ? theme.bad : theme.muted;
          const x = xFor(i);
          return (
            <g key={m.match_id}
              onMouseEnter={() => setHover(i)}
              style={{ cursor: "pointer" }}
            >
              {/* Hover hit area */}
              <rect x={x - 24} y={PT} width="48" height={innerH} fill="transparent" />
              {/* Rule point */}
              <circle cx={x} cy={yFor(m.rule_score.rating)} r="3"
                fill={theme.surface} stroke={theme.rule} strokeWidth="1.5" opacity="0.7" />
              {/* LLM point */}
              <circle cx={x} cy={yFor(m.llm_score.rating)} r={hover === i ? 6 : 4.5}
                fill={theme.surface} stroke={theme.llm} strokeWidth="2" style={{ transition: "r 140ms" }} />
              {/* X labels */}
              <text x={x} y={H - 32}
                fill={theme.inkSoft} fontSize="10" textAnchor="middle"
                fontFamily="'IBM Plex Mono', monospace" letterSpacing="0.04em">
                {isHome ? "v " : "@ "}{opp}
              </text>
              <text x={x} y={H - 18}
                fill={resultCol} fontSize="9.5" textAnchor="middle"
                fontFamily="'IBM Plex Mono', monospace" letterSpacing="0.04em">
                {scoreStr}
              </text>
              <text x={x} y={H - 6}
                fill={theme.muted} fontSize="8.5" textAnchor="middle"
                fontFamily="'IBM Plex Mono', monospace">
                {m.journee}
              </text>
            </g>
          );
        })}

        {/* Hover tooltip */}
        {hover != null && (() => {
          const m = teamMatches[hover];
          const x = xFor(hover);
          const y = yFor(m.llm_score.rating);
          const flip = x > W - 170;
          const tx = flip ? x - 160 : x + 10;
          const ty = Math.max(y - 52, PT + 4);
          return (
            <g>
              <rect x={tx} y={ty} width="150" height="58" rx="6"
                fill={theme.ink} opacity="0.96" />
              <text x={tx + 10} y={ty + 14} fill={theme.paper} fontSize="10"
                fontFamily="'IBM Plex Mono', monospace" letterSpacing="0.04em" opacity="0.6">
                {m.journee} · {new Date(m.date).toLocaleDateString("fr-FR", { day: "2-digit", month: "short" })}
              </text>
              <text x={tx + 10} y={ty + 30} fill={theme.llm} fontSize="12" fontWeight="600"
                fontFamily="'IBM Plex Mono', monospace">
                LLM {fmt(m.llm_score.rating)}
              </text>
              <text x={tx + 74} y={ty + 30} fill={theme.rule} fontSize="12"
                fontFamily="'IBM Plex Mono', monospace">
                RÈGLES {fmt(m.rule_score.rating)}
              </text>
              <text x={tx + 10} y={ty + 48} fill={theme.paper} fontSize="10"
                fontFamily="system-ui" opacity="0.85">
                {m.teams_short.home} {m.final_score.home}–{m.final_score.away} {m.teams_short.away}
              </text>
            </g>
          );
        })()}
      </svg>

      {/* Legend + summary */}
      <div style={{
        display: "flex", justifyContent: "space-between", alignItems: "center",
        paddingTop: 4, borderTop: `1px solid ${theme.lineSoft}`, marginTop: 6,
      }}>
        <div style={{ display: "flex", gap: 18, fontSize: 11, fontFamily: "'IBM Plex Mono', monospace" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
            <span style={{ width: 16, height: 2, background: theme.llm }} />
            <span style={{ color: theme.inkSoft }}>LLM</span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
            <span style={{ width: 16, height: 2, background: theme.rule, opacity: 0.7,
              backgroundImage: `repeating-linear-gradient(90deg, ${theme.rule} 0 4px, transparent 4px 7px)` }} />
            <span style={{ color: theme.inkSoft }}>Règles</span>
          </div>
        </div>
        <div style={{
          fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace",
          letterSpacing: "0.04em",
        }}>
          Moy. LLM <span style={{ color: theme.llm }}>{fmt(llmAvg)}</span> ·
          Moy. règles <span style={{ color: theme.rule, marginLeft: 6 }}>{fmt(ruleAvg)}</span> ·
          Écart <span style={{ color: theme.inkSoft, marginLeft: 6 }}>{fmt(Math.abs(llmAvg - ruleAvg), 2)}</span>
        </div>
      </div>
    </div>
  );
}

window.TeamEvolution = TeamEvolution;
