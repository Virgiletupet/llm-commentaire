// Detail page — fiche match

function Hero({ match, onBack, theme }) {
  const h = match.final_score.home;
  const a = match.final_score.away;
  const draw = h === a;
  const winnerSide = draw ? null : (h > a ? "home" : "away");
  const winnerCol = draw ? theme.winnerTint : (winnerSide === "home" ? theme.home : theme.away);
  const winnerName = draw ? null : (winnerSide === "home" ? match.teams.home : match.teams.away);

  return (
    <div>
      <button
        onClick={onBack}
        style={{
          display: "inline-flex", alignItems: "center", gap: 6,
          background: "none", border: "none", cursor: "pointer",
          color: theme.muted, fontSize: 12, padding: "6px 0",
          fontFamily: "inherit", marginBottom: 18,
        }}
        onMouseEnter={(e) => { e.currentTarget.style.color = theme.ink; }}
        onMouseLeave={(e) => { e.currentTarget.style.color = theme.muted; }}
      >
        <Icon.arrowLeft />
        <span style={{ letterSpacing: "0.06em" }}>Retour aux matchs</span>
      </button>

      <div style={{
        fontSize: 10, textTransform: "uppercase", letterSpacing: "0.22em",
        color: theme.muted, fontFamily: "'IBM Plex Mono', monospace",
        marginBottom: 10,
        display: "flex", justifyContent: "space-between", alignItems: "center",
      }}>
        <span>{match.journee} · Premier League 2023/24</span>
        <span style={{
          display: "inline-flex", alignItems: "center", gap: 8,
          padding: "4px 10px", borderRadius: 999,
          background: `color-mix(in srgb, ${winnerCol || theme.ink} 14%, transparent)`,
          color: winnerCol || theme.ink,
          border: `1px solid color-mix(in srgb, ${winnerCol || theme.ink} 40%, transparent)`,
        }}>
          <span style={{
            width: 6, height: 6, borderRadius: 99,
            background: winnerCol || theme.ink,
          }} />
          {draw ? "Match nul · couleurs mixtes" : `Vainqueur · ${winnerName}`}
        </span>
      </div>

      <div style={{
        display: "grid",
        gridTemplateColumns: "1fr auto 1fr",
        alignItems: "center",
        gap: 40,
        paddingBottom: 24,
        borderBottom: `1px solid ${theme.line}`,
      }}>
        {/* Home */}
        <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-start", gap: 10 }}>
          <ClubCrest code={match.teams_short.home} size={72} theme={theme} />
          <div style={{
            fontFamily: "'Instrument Serif', Georgia, serif",
            fontSize: 36, lineHeight: 1, color: theme.ink, letterSpacing: "-0.01em",
          }}>{match.teams.home}</div>
          <div style={{ fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace" }}>DOMICILE</div>
        </div>

        {/* Score */}
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
          <ScoreBig h={match.final_score.home} a={match.final_score.away} size={96} theme={theme} />
          <div style={{ fontSize: 10, color: theme.muted, letterSpacing: "0.2em", textTransform: "uppercase", fontFamily: "'IBM Plex Mono', monospace" }}>
            Temps plein
          </div>
        </div>

        {/* Away */}
        <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-end", gap: 10 }}>
          <ClubCrest code={match.teams_short.away} size={72} theme={theme} />
          <div style={{
            fontFamily: "'Instrument Serif', Georgia, serif",
            fontSize: 36, lineHeight: 1, color: theme.ink, letterSpacing: "-0.01em",
            textAlign: "right",
          }}>{match.teams.away}</div>
          <div style={{ fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace" }}>EXTÉRIEUR</div>
        </div>
      </div>

      <div style={{
        display: "flex", gap: 28, paddingTop: 16,
        fontSize: 12, color: theme.inkSoft, fontFamily: "'IBM Plex Mono', monospace",
      }}>
        <div><span style={{ color: theme.muted, marginRight: 8 }}>DATE</span>
          {new Date(match.date).toLocaleDateString("fr-FR", { day: "2-digit", month: "long", year: "numeric" })}</div>
        <div><span style={{ color: theme.muted, marginRight: 8 }}>STADE</span>{match.stadium}</div>
        <div><span style={{ color: theme.muted, marginRight: 8 }}>ARBITRE</span>{match.referee}</div>
      </div>
    </div>
  );
}

// ─── Score timeline (custom SVG step chart) ────────────────────
function ScoreTimeline({ match, theme }) {
  const W = 820, H = 220;
  const PL = 40, PR = 20, PT = 20, PB = 34;
  const maxGoals = Math.max(match.final_score.home, match.final_score.away, 1);
  const innerW = W - PL - PR;
  const innerH = H - PT - PB;

  const [hover, setHover] = React.useState(null);

  const xFor = (minute) => PL + (minute / 95) * innerW;
  const yFor = (goals) => PT + innerH - (goals / maxGoals) * innerH;

  // Build cumulative step paths
  function buildSteps(team) {
    const goals = match.goals.filter(g => g.team === team).sort((a, b) => a.minute - b.minute);
    const pts = [[0, 0]];
    goals.forEach(g => {
      const prev = pts[pts.length - 1][1];
      pts.push([g.minute, prev]);
      pts.push([g.minute, prev + 1]);
    });
    pts.push([95, pts[pts.length - 1][1]]);
    return pts;
  }

  if (match.goals.length === 0) {
    return (
      <div style={{
        background: theme.surface,
        border: `1px solid ${theme.line}`,
        borderRadius: 14,
        padding: "56px 24px",
        textAlign: "center",
        display: "flex", flexDirection: "column", alignItems: "center", gap: 10,
      }}>
        <div style={{ color: theme.muted, opacity: 0.6 }}><Icon.whistle size={28} /></div>
        <div style={{
          fontFamily: "'Instrument Serif', Georgia, serif",
          fontSize: 28, color: theme.ink, fontStyle: "italic",
        }}>Aucun but — 0–0 final</div>
        <div style={{ fontSize: 12, color: theme.muted, maxWidth: 360, lineHeight: 1.5 }}>
          Pas de courbe à afficher. Les événements hors-but (occasions, cartons, arrêts)
          restent consultables ci-dessous.
        </div>
      </div>
    );
  }

  const homePts = buildSteps("home");
  const awayPts = buildSteps("away");

  const stepPath = (pts) => pts.map((p, i) => `${i === 0 ? "M" : "L"}${xFor(p[0])},${yFor(p[1])}`).join(" ");

  return (
    <div style={{
      background: theme.surface,
      border: `1px solid ${theme.line}`,
      borderRadius: 14,
      padding: "22px 24px",
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 12 }}>
        <div style={{
          fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
          color: theme.muted, fontWeight: 500,
        }}>Évolution du score</div>
        <div style={{ display: "flex", gap: 18, fontSize: 11, fontFamily: "'IBM Plex Mono', monospace" }}>
          <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
            <span style={{ width: 12, height: 2, background: theme.home }} />
            <span style={{ color: theme.inkSoft }}>{match.teams_short.home}</span>
          </div>
          <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
            <span style={{ width: 12, height: 2, background: theme.away }} />
            <span style={{ color: theme.inkSoft }}>{match.teams_short.away}</span>
          </div>
        </div>
      </div>

      <svg viewBox={`0 0 ${W} ${H}`} style={{ width: "100%", height: "auto", display: "block" }}>
        {/* Grid */}
        {[0, 15, 30, 45, 60, 75, 90].map(m => (
          <line key={m} x1={xFor(m)} x2={xFor(m)} y1={PT} y2={PT + innerH}
            stroke={theme.lineSoft} strokeWidth="1" />
        ))}
        {Array.from({ length: maxGoals + 1 }).map((_, i) => (
          <line key={i} x1={PL} x2={W - PR} y1={yFor(i)} y2={yFor(i)}
            stroke={theme.lineSoft} strokeWidth="1" />
        ))}
        {/* Y labels */}
        {Array.from({ length: maxGoals + 1 }).map((_, i) => (
          <text key={i} x={PL - 10} y={yFor(i) + 4}
            fill={theme.muted} fontSize="10"
            textAnchor="end" fontFamily="'IBM Plex Mono', monospace">{i}</text>
        ))}
        {/* X labels */}
        {[0, 15, 30, 45, 60, 75, 90].map(m => (
          <text key={m} x={xFor(m)} y={H - 12}
            fill={theme.muted} fontSize="10"
            textAnchor="middle" fontFamily="'IBM Plex Mono', monospace">{m}'</text>
        ))}
        {/* Half-time line */}
        <line x1={xFor(45)} x2={xFor(45)} y1={PT} y2={PT + innerH}
          stroke={theme.muted} strokeWidth="1" strokeDasharray="3 3" opacity="0.5" />
        <text x={xFor(45)} y={PT - 6} fill={theme.muted} fontSize="9"
          textAnchor="middle" fontFamily="'IBM Plex Mono', monospace" letterSpacing="0.1em">MI-TEMPS</text>

        {/* Step paths */}
        <path d={stepPath(awayPts)} fill="none" stroke={theme.away} strokeWidth="2" />
        <path d={stepPath(homePts)} fill="none" stroke={theme.home} strokeWidth="2" />

        {/* Goal markers */}
        {match.goals.map((g, i) => {
          const cumul = match.goals.filter(x => x.team === g.team && x.minute <= g.minute).length;
          const cx = xFor(g.minute);
          const cy = yFor(cumul);
          const col = g.team === "home" ? theme.home : theme.away;
          return (
            <g key={i}
              onMouseEnter={() => setHover({ ...g, cx, cy })}
              onMouseLeave={() => setHover(null)}
              style={{ cursor: "pointer" }}
            >
              <circle cx={cx} cy={cy} r="8" fill={theme.surface} stroke={col} strokeWidth="2" />
              <circle cx={cx} cy={cy} r="3" fill={col} />
            </g>
          );
        })}

        {/* Tooltip */}
        {hover && (() => {
          const IconC = GOAL_ICON[hover.type] || Icon.ball;
          const flip = hover.cx > W - 160;
          const tx = flip ? hover.cx - 150 : hover.cx + 10;
          const ty = Math.max(hover.cy - 44, PT + 4);
          const col = hover.team === "home" ? theme.home : theme.away;
          return (
            <g>
              <rect x={tx} y={ty} width="140" height="40" rx="6"
                fill={theme.ink} opacity="0.95" />
              <text x={tx + 10} y={ty + 15} fill={theme.paper} fontSize="10"
                fontFamily="'IBM Plex Mono', monospace" letterSpacing="0.04em">
                {hover.minute}' · {GOAL_LABEL[hover.type]}
              </text>
              <text x={tx + 10} y={ty + 30} fill={col} fontSize="11" fontWeight="600"
                fontFamily="system-ui">
                {hover.scorer}
              </text>
            </g>
          );
        })()}
      </svg>
    </div>
  );
}

// ─── Tug-of-war stat bars ─────────────────────────────────────
function StatBar({ label, h, a, unit = "", theme }) {
  const total = h + a || 1;
  const pH = (h / total) * 100;
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
      <div style={{
        display: "flex", justifyContent: "space-between", alignItems: "baseline",
      }}>
        <div style={{
          fontSize: 14, color: theme.ink,
          fontFamily: "'Instrument Serif', Georgia, serif",
          fontVariantNumeric: "tabular-nums",
        }}>{h}{unit}</div>
        <div style={{
          fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
          color: theme.muted, fontWeight: 500,
        }}>{label}</div>
        <div style={{
          fontSize: 14, color: theme.ink,
          fontFamily: "'Instrument Serif', Georgia, serif",
          fontVariantNumeric: "tabular-nums",
        }}>{a}{unit}</div>
      </div>
      <div style={{ display: "flex", height: 4, borderRadius: 2, overflow: "hidden", background: theme.lineSoft }}>
        <div style={{
          width: `${pH}%`, background: theme.home, transition: "width 500ms ease",
        }} />
        <div style={{
          width: `${100 - pH}%`, background: theme.away, transition: "width 500ms ease",
        }} />
      </div>
    </div>
  );
}

// ─── Score gauge (semi-circle, custom SVG) ─────────────────────
function ScoreGauge({ rating, label, color, caption, theme, badge }) {
  const W = 180, H = 110;
  const cx = W / 2, cy = H - 10, r = 70;
  const start = Math.PI, end = 0;
  const angle = start - (rating / 10) * Math.PI;
  const lx = cx + r * Math.cos(angle);
  const ly = cy + r * Math.sin(angle);
  const large = rating / 10 > 0.5 ? 1 : 0;
  const bgPath = `M ${cx - r} ${cy} A ${r} ${r} 0 0 1 ${cx + r} ${cy}`;
  const fgPath = `M ${cx - r} ${cy} A ${r} ${r} 0 ${large} 1 ${lx} ${ly}`;
  const tickPath = (val) => {
    const a = start - (val / 10) * Math.PI;
    const i = r - 6, o = r - 1;
    return `M ${cx + i * Math.cos(a)} ${cy + i * Math.sin(a)} L ${cx + o * Math.cos(a)} ${cy + o * Math.sin(a)}`;
  };

  return (
    <div style={{
      background: theme.surface,
      border: `1px solid ${theme.line}`,
      borderRadius: 14,
      padding: "24px 26px",
      display: "flex",
      flexDirection: "column",
      gap: 14,
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div style={{
          fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
          color: theme.muted, fontWeight: 500,
        }}>{label}</div>
        {badge && <div style={{
          fontSize: 9, padding: "2px 8px", borderRadius: 999,
          background: color + "22", color,
          fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.06em",
          textTransform: "uppercase",
        }}>{badge}</div>}
      </div>

      <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
        <svg viewBox={`0 0 ${W} ${H}`} style={{ width: 180, height: 110, flexShrink: 0 }}>
          <path d={bgPath} fill="none" stroke={theme.lineSoft} strokeWidth="10" strokeLinecap="round" />
          <path d={fgPath} fill="none" stroke={color} strokeWidth="10" strokeLinecap="round"
            style={{ transition: "all 600ms ease" }} />
          {[0, 2, 4, 6, 8, 10].map(v => (
            <path key={v} d={tickPath(v)} stroke={theme.muted} strokeWidth="1" opacity="0.6" />
          ))}
          <text x={cx} y={cy - 10} textAnchor="middle"
            fontFamily="'Instrument Serif', Georgia, serif"
            fontSize="40" fill={theme.ink}
            fontVariantNumeric="lining-nums">
            {fmt(rating)}
          </text>
          <text x={cx} y={cy + 6} textAnchor="middle"
            fontFamily="'IBM Plex Mono', monospace"
            fontSize="9" fill={theme.muted} letterSpacing="0.1em">
            SUR 10
          </text>
        </svg>
        <div style={{ flex: 1, minWidth: 0 }}>
          {caption}
        </div>
      </div>
    </div>
  );
}

function CardPill({ type, theme }) {
  const col = type === "yellow" ? "#E4B106" : type === "red" ? "#B91B1B" : "#E4B106";
  return <span style={{
    display: "inline-block", width: 11, height: 15, borderRadius: 2,
    background: col, flexShrink: 0,
    border: type === "second_yellow" ? `1px dashed ${theme.ink}` : "none",
  }} />;
}

function EventColumn({ title, children, theme }) {
  return (
    <div style={{
      background: theme.surface,
      border: `1px solid ${theme.line}`,
      borderRadius: 14,
      padding: "18px 20px",
      display: "flex",
      flexDirection: "column",
      gap: 14,
      minHeight: 0,
    }}>
      <div style={{
        fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
        color: theme.muted, fontWeight: 500,
      }}>{title}</div>
      <div style={{
        display: "flex", flexDirection: "column", gap: 10,
        maxHeight: 260, overflowY: "auto",
      }}>
        {children}
      </div>
    </div>
  );
}

function DetailPage({ match, onBack, theme }) {
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 28 }}>
      <Hero match={match} onBack={onBack} theme={theme} />

      {/* Score timeline */}
      <ScoreTimeline match={match} theme={theme} />

      {/* Stats + Summary */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 14 }}>
        <div style={{
          background: theme.surface,
          border: `1px solid ${theme.line}`,
          borderRadius: 14,
          padding: "24px 26px",
          display: "flex",
          flexDirection: "column",
          gap: 18,
        }}>
          <div style={{
            fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
            color: theme.muted, fontWeight: 500,
          }}>Statistiques</div>
          <StatBar label="Possession" h={match.stats.possession.home} a={match.stats.possession.away} unit="%" theme={theme} />
          <StatBar label="Tirs" h={match.stats.shots.home} a={match.stats.shots.away} theme={theme} />
          <StatBar label="Tirs cadrés" h={match.stats.shots_on_target.home} a={match.stats.shots_on_target.away} theme={theme} />
          <StatBar label="Corners" h={match.stats.corners.home} a={match.stats.corners.away} theme={theme} />
          <StatBar label="Fautes" h={match.stats.fouls.home} a={match.stats.fouls.away} theme={theme} />
        </div>

        <div style={{
          background: theme.paperAlt,
          border: `1px solid ${theme.line}`,
          borderRadius: 14,
          padding: "24px 26px",
          display: "flex",
          flexDirection: "column",
          gap: 16,
          position: "relative",
        }}>
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
            <div style={{
              fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
              color: theme.muted, fontWeight: 500,
            }}>Résumé — LLM</div>
            <div style={{
              display: "inline-flex", alignItems: "center", gap: 6,
              fontSize: 10, padding: "4px 10px", borderRadius: 999,
              background: theme.llm + "18", color: theme.llm,
              fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.06em",
            }}>
              <Icon.medal size={12} />
              MOTM · {match.man_of_the_match}
            </div>
          </div>
          <p style={{
            fontFamily: "'Instrument Serif', Georgia, serif",
            fontSize: 18, lineHeight: 1.5, color: theme.inkSoft,
            fontStyle: "italic", margin: 0, textWrap: "pretty",
          }}>
            {match.summary}
          </p>
        </div>
      </div>

      {/* Goals table */}
      {match.goals.length > 0 && (
        <div style={{
          background: theme.surface,
          border: `1px solid ${theme.line}`,
          borderRadius: 14,
          padding: "22px 24px",
        }}>
          <div style={{
            fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
            color: theme.muted, fontWeight: 500, marginBottom: 12,
          }}>Buts · {match.goals.length}</div>
          <div>
            {match.goals.map((g, i) => {
              const IconC = GOAL_ICON[g.type] || Icon.ball;
              const col = g.team === "home" ? theme.home : theme.away;
              return (
                <div key={i} style={{
                  display: "grid",
                  gridTemplateColumns: "60px 24px 1.4fr 90px 1fr 90px",
                  alignItems: "center", gap: 14,
                  padding: "12px 0",
                  borderTop: i === 0 ? "none" : `1px solid ${theme.lineSoft}`,
                }}>
                  <div style={{
                    fontFamily: "'Instrument Serif', Georgia, serif",
                    fontSize: 20, color: theme.ink, fontVariantNumeric: "tabular-nums",
                  }}>{g.minute}'</div>
                  <div style={{ color: col }}><IconC size={16} /></div>
                  <div style={{ fontSize: 14, color: theme.ink, fontWeight: 500 }}>{g.scorer}</div>
                  <div style={{
                    fontSize: 10, padding: "3px 8px", borderRadius: 999,
                    background: col + "18", color: col, width: "fit-content",
                    fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.04em",
                  }}>
                    {g.team === "home" ? match.teams_short.home : match.teams_short.away}
                  </div>
                  <div style={{ fontSize: 12, color: theme.muted }}>
                    {g.assist ? <span><span style={{ opacity: 0.6 }}>passe · </span>{g.assist}</span> : <span style={{ opacity: 0.5 }}>—</span>}
                  </div>
                  <div style={{
                    fontSize: 10, color: theme.muted,
                    fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.06em",
                    textTransform: "uppercase", textAlign: "right",
                  }}>{GOAL_LABEL[g.type]}</div>
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* Three columns: cards, subs, key moments */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: 14 }}>
        <EventColumn title={`Cartons · ${match.cards.length}`} theme={theme}>
          {match.cards.length === 0 && <div style={{ color: theme.muted, fontSize: 12 }}>Aucun carton.</div>}
          {match.cards.map((c, i) => (
            <div key={i} style={{ display: "flex", alignItems: "center", gap: 10 }}>
              <CardPill type={c.type} theme={theme} />
              <div style={{ flex: 1, fontSize: 13, color: theme.ink }}>{c.player}</div>
              <div style={{
                fontSize: 10, color: c.team === "home" ? theme.home : theme.away,
                fontFamily: "'IBM Plex Mono', monospace",
              }}>
                {c.team === "home" ? match.teams_short.home : match.teams_short.away}
              </div>
              <div style={{
                fontSize: 12, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace",
                width: 30, textAlign: "right",
              }}>{c.minute}'</div>
            </div>
          ))}
        </EventColumn>

        <EventColumn title={`Substitutions · ${match.substitutions.length}`} theme={theme}>
          {match.substitutions.map((s, i) => (
            <div key={i} style={{ display: "flex", flexDirection: "column", gap: 2, paddingBottom: 6, borderBottom: i === match.substitutions.length - 1 ? "none" : `1px solid ${theme.lineSoft}` }}>
              <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                <span style={{ color: theme.good }}><Icon.arrowUp size={11} /></span>
                <div style={{ flex: 1, fontSize: 12, color: theme.ink }}>{s.player_on}</div>
                <div style={{ fontSize: 10, color: s.team === "home" ? theme.home : theme.away, fontFamily: "'IBM Plex Mono', monospace" }}>
                  {s.team === "home" ? match.teams_short.home : match.teams_short.away}
                </div>
                <div style={{ fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace", width: 30, textAlign: "right" }}>{s.minute}'</div>
              </div>
              <div style={{ display: "flex", alignItems: "center", gap: 8, paddingLeft: 0 }}>
                <span style={{ color: theme.muted, opacity: 0.6 }}><Icon.arrowDown size={11} /></span>
                <div style={{ flex: 1, fontSize: 12, color: theme.muted }}>{s.player_off}</div>
              </div>
            </div>
          ))}
        </EventColumn>

        <EventColumn title={`Moments clés · ${match.key_moments.length}`} theme={theme}>
          {match.key_moments.map((k, i) => (
            <div key={i} style={{ display: "flex", gap: 10, paddingBottom: 8, borderBottom: i === match.key_moments.length - 1 ? "none" : `1px solid ${theme.lineSoft}` }}>
              <div style={{
                fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace",
                width: 30, paddingTop: 2, flexShrink: 0,
              }}>{k.minute}'</div>
              <div style={{ fontSize: 12.5, color: theme.inkSoft, lineHeight: 1.5 }}>
                {k.description}
              </div>
            </div>
          ))}
        </EventColumn>
      </div>

      {/* Footer: comparison gauges */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 14 }}>
        <ScoreGauge
          rating={match.llm_score.rating}
          label="Note LLM · narrative"
          color={ratingColor(match.llm_score.rating, theme)}
          badge="Modèle"
          theme={theme}
          caption={
            <div style={{
              fontFamily: "'Instrument Serif', Georgia, serif",
              fontSize: 14, lineHeight: 1.5, color: theme.inkSoft, fontStyle: "italic",
            }}>
              "{match.llm_score.justification}"
            </div>
          }
        />
        <ScoreGauge
          rating={match.rule_score.rating}
          label="Note règles · barème"
          color={ratingColor(match.rule_score.rating, theme)}
          badge="Déterministe"
          theme={theme}
          caption={
            <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
              {Object.entries(match.rule_score.breakdown).map(([k, v]) => (
                <div key={k} style={{ display: "flex", alignItems: "center", gap: 10 }}>
                  <div style={{
                    fontSize: 10, color: theme.muted, width: 90,
                    fontFamily: "'IBM Plex Mono', monospace", textTransform: "uppercase", letterSpacing: "0.04em",
                  }}>{k.replace(/_/g, " ")}</div>
                  <div style={{ flex: 1, height: 2, background: theme.lineSoft, borderRadius: 1, overflow: "hidden" }}>
                    <div style={{ width: `${(v / 5) * 100}%`, height: "100%", background: theme.rule }} />
                  </div>
                  <div style={{ fontSize: 10, color: theme.inkSoft, fontFamily: "'IBM Plex Mono', monospace", width: 24, textAlign: "right" }}>{v}/5</div>
                </div>
              ))}
            </div>
          }
        />
      </div>
    </div>
  );
}

window.DetailPage = DetailPage;
