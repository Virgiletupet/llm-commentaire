// Overview page — KPIs + histogram + match grid

function KPI({ label, value, sub, theme, accent }) {
  return (
    <div
      style={{
        background: theme.surface,
        border: `1px solid ${theme.line}`,
        borderRadius: 14,
        padding: "22px 24px",
        display: "flex",
        flexDirection: "column",
        gap: 6,
        minHeight: 120,
      }}
    >
      <div style={{
        fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
        color: theme.muted, fontWeight: 500,
      }}>{label}</div>
      <div style={{
        fontFamily: "'Instrument Serif', Georgia, serif",
        fontSize: 42, lineHeight: 1, color: accent || theme.ink,
        fontVariantNumeric: "lining-nums tabular-nums",
        marginTop: 4,
      }}>{value}</div>
      {sub && <div style={{ fontSize: 12, color: theme.inkSoft, marginTop: 2 }}>{sub}</div>}
    </div>
  );
}

function Histogram({ matches, theme }) {
  // Bins: 0-2, 2-4, 4-6, 6-8, 8-10
  const bins = [
    { label: "0–2", range: [0, 2], color: theme.bad },
    { label: "2–4", range: [2, 4], color: "#C97A1E" },
    { label: "4–6", range: [4, 6], color: "#B5791A" },
    { label: "6–8", range: [6, 8], color: "#6B8A3D" },
    { label: "8–10", range: [8, 10], color: theme.good },
  ];
  const counts = bins.map(b => matches.filter(m => m.llm_score.rating >= b.range[0] && m.llm_score.rating < (b.range[1] === 10 ? 10.01 : b.range[1])).length);
  const max = Math.max(...counts, 1);
  return (
    <div style={{
      background: theme.surface,
      border: `1px solid ${theme.line}`,
      borderRadius: 14,
      padding: "22px 24px",
      gridColumn: "span 2",
      display: "flex",
      flexDirection: "column",
      gap: 18,
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div style={{
          fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
          color: theme.muted, fontWeight: 500,
        }}>Distribution — note LLM</div>
        <div style={{ fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace" }}>
          n = {matches.length}
        </div>
      </div>
      <div style={{ display: "flex", alignItems: "flex-end", gap: 14, height: 120 }}>
        {bins.map((b, i) => (
          <div key={i} style={{ flex: 1, display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
            <div style={{ fontSize: 11, color: theme.inkSoft, fontFamily: "'IBM Plex Mono', monospace" }}>
              {counts[i]}
            </div>
            <div style={{
              width: "100%",
              height: (counts[i] / max) * 88 + 4,
              background: b.color,
              borderRadius: "3px 3px 0 0",
              opacity: counts[i] === 0 ? 0.18 : 0.82,
              transition: "height 300ms ease",
            }} />
            <div style={{ fontSize: 10, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.04em" }}>
              {b.label}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

function MatchCard({ match, onClick, theme }) {
  const h = match.final_score.home;
  const a = match.final_score.away;
  const winner = h > a ? "home" : a > h ? "away" : "draw";
  return (
    <div
      onClick={onClick}
      style={{
        background: theme.surface,
        border: `1px solid ${theme.line}`,
        borderRadius: 14,
        padding: "20px 22px",
        cursor: "pointer",
        transition: "transform 200ms ease, box-shadow 200ms ease, border-color 200ms ease",
        display: "flex",
        flexDirection: "column",
        gap: 18,
      }}
      onMouseEnter={(e) => {
        e.currentTarget.style.transform = "translateY(-2px)";
        e.currentTarget.style.boxShadow = "0 8px 24px rgba(23,20,13,0.08)";
        e.currentTarget.style.borderColor = "color-mix(in srgb, " + theme.ink + " 24%, transparent)";
      }}
      onMouseLeave={(e) => {
        e.currentTarget.style.transform = "translateY(0)";
        e.currentTarget.style.boxShadow = "none";
        e.currentTarget.style.borderColor = theme.line;
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div style={{
          fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
          color: theme.muted, fontFamily: "'IBM Plex Mono', monospace",
        }}>
          {match.journee} · {new Date(match.date).toLocaleDateString("fr-FR", { day: "2-digit", month: "short" })}
        </div>
        <div style={{
          fontSize: 10, padding: "3px 8px", borderRadius: 999,
          border: `1px solid ${ratingColor(match.llm_score.rating, theme)}`,
          color: ratingColor(match.llm_score.rating, theme),
          fontFamily: "'IBM Plex Mono', monospace",
          letterSpacing: "0.02em",
        }}>
          {fmt(match.llm_score.rating)}/10
        </div>
      </div>

      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 10 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10, flex: 1, minWidth: 0 }}>
          <ClubCrest code={match.teams_short.home} size={36} theme={theme} />
          <div style={{
            fontSize: 13, fontWeight: 500, color: theme.ink,
            overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap",
            opacity: winner === "away" ? 0.55 : 1,
          }}>{match.teams.home}</div>
        </div>
        <ScoreBig h={h} a={a} size={34} theme={theme} />
        <div style={{ display: "flex", alignItems: "center", gap: 10, flex: 1, minWidth: 0, justifyContent: "flex-end" }}>
          <div style={{
            fontSize: 13, fontWeight: 500, color: theme.ink, textAlign: "right",
            overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap",
            opacity: winner === "home" ? 0.55 : 1,
          }}>{match.teams.away}</div>
          <ClubCrest code={match.teams_short.away} size={36} theme={theme} />
        </div>
      </div>

      <div style={{ fontSize: 11, color: theme.muted, fontFamily: "'IBM Plex Mono', monospace", textAlign: "center" }}>
        {match.stadium.split(",")[0]}
      </div>

      {/* Twin bars: LLM vs Rule */}
      <div style={{ display: "flex", flexDirection: "column", gap: 6, marginTop: "auto" }}>
        <ScoreBar label="LLM" value={match.llm_score.rating} color={theme.llm} theme={theme} />
        <ScoreBar label="Règles" value={match.rule_score.rating} color={theme.rule} theme={theme} />
      </div>
    </div>
  );
}

function ScoreBar({ label, value, color, theme }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
      <div style={{
        fontSize: 10, color: theme.muted, width: 42,
        fontFamily: "'IBM Plex Mono', monospace", letterSpacing: "0.04em",
      }}>{label}</div>
      <div style={{ flex: 1, height: 3, background: theme.lineSoft, borderRadius: 2, overflow: "hidden" }}>
        <div style={{
          width: `${(value / 10) * 100}%`,
          height: "100%",
          background: color,
          transition: "width 400ms ease",
        }} />
      </div>
      <div style={{
        fontSize: 10, color: theme.inkSoft, width: 28, textAlign: "right",
        fontFamily: "'IBM Plex Mono', monospace",
      }}>{fmt(value)}</div>
    </div>
  );
}

function Filters({ teams, filter, setFilter, theme }) {
  return (
    <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "center" }}>
      <div style={{
        fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
        color: theme.muted, fontWeight: 500, marginRight: 4,
      }}>Équipes</div>
      {teams.map((t) => {
        const active = filter.teams.includes(t);
        return (
          <button key={t}
            onClick={() => setFilter({
              ...filter,
              teams: active ? filter.teams.filter(x => x !== t) : [...filter.teams, t],
            })}
            style={{
              fontSize: 11, padding: "5px 11px", borderRadius: 999,
              border: `1px solid ${active ? theme.ink : theme.line}`,
              background: active ? theme.ink : "transparent",
              color: active ? theme.paper : theme.inkSoft,
              cursor: "pointer",
              fontFamily: "inherit",
              transition: "all 150ms",
            }}>{t}</button>
        );
      })}
      <div style={{ width: 1, height: 20, background: theme.line, margin: "0 6px" }} />
      <div style={{
        fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
        color: theme.muted, fontWeight: 500,
      }}>Note min</div>
      <input
        type="range" min="0" max="10" step="0.5"
        value={filter.minRating}
        onChange={(e) => setFilter({ ...filter, minRating: parseFloat(e.target.value) })}
        style={{ width: 120, accentColor: theme.llm }}
      />
      <div style={{ fontSize: 11, color: theme.inkSoft, fontFamily: "'IBM Plex Mono', monospace", width: 26 }}>
        {fmt(filter.minRating)}
      </div>
    </div>
  );
}

function OverviewPage({ matches, onOpenMatch, theme }) {
  const [filter, setFilter] = React.useState({ teams: [], minRating: 0 });

  const allTeams = Array.from(new Set(
    MATCHES.flatMap(m => [m.teams.home, m.teams.away])
  )).sort();

  const filtered = matches.filter(m => {
    if (filter.teams.length > 0) {
      const has = filter.teams.some(t => m.teams.home === t || m.teams.away === t);
      if (!has) return false;
    }
    if (m.llm_score.rating < filter.minRating) return false;
    return true;
  });

  // KPIs computed on full dataset
  const total = matches.length;
  const avg = matches.reduce((s, m) => s + m.llm_score.rating, 0) / total;
  const best = matches.reduce((b, m) => m.llm_score.rating > b.llm_score.rating ? m : b, matches[0]);
  const motmCounts = {};
  matches.forEach(m => { motmCounts[m.man_of_the_match] = (motmCounts[m.man_of_the_match] || 0) + 1; });
  const topMotm = Object.entries(motmCounts).sort((a, b) => b[1] - a[1])[0];

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 28 }}>
      {/* Editorial headline */}
      <div style={{ display: "flex", flexDirection: "column", gap: 8, paddingTop: 8 }}>
        <div style={{
          fontSize: 10, textTransform: "uppercase", letterSpacing: "0.22em",
          color: theme.muted, fontWeight: 500, fontFamily: "'IBM Plex Mono', monospace",
        }}>Rapport d'analyse · Saison 2023/24</div>
        <h1 style={{
          fontFamily: "'Instrument Serif', Georgia, serif",
          fontSize: 48, lineHeight: 1.18, color: theme.ink,
          fontWeight: 400, letterSpacing: "-0.02em", margin: 0,
          maxWidth: 760,
        }}>
          La saison anglaise, <em style={{ color: theme.llm }}>commentée</em> par le modèle
          et <em style={{ color: theme.rule }}>notée</em> par les règles.
        </h1>
        <div style={{
          fontSize: 14, color: theme.inkSoft, maxWidth: 640, marginTop: 28, lineHeight: 1.5,
        }}>
          Chaque rencontre est résumée par un LLM à partir des commentaires officiels,
          puis confrontée à un score déterministe basé sur les événements du match.
          On cherche où les deux divergent.
        </div>
      </div>

      {/* KPIs */}
      <div style={{ display: "grid", gridTemplateColumns: "repeat(4, 1fr)", gap: 14 }}>
        <KPI label="Matchs analysés" value={total} sub="corpus actuel" theme={theme} />
        <KPI label="Note LLM moyenne" value={fmt(avg)} sub="sur 10" theme={theme} accent={theme.llm} />
        <KPI label="Meilleur match" value={`${best.final_score.home}–${best.final_score.away}`}
             sub={`${best.teams_short.home} vs ${best.teams_short.away} · ${fmt(best.llm_score.rating)}/10`}
             theme={theme} accent={theme.good} />
        <KPI label="Joueur · MOTM" value={topMotm[0].split(" ").slice(-1)[0]}
             sub={`${topMotm[1]} sélection${topMotm[1] > 1 ? "s" : ""}`} theme={theme} />
      </div>

      {/* Team rating evolution */}
      <TeamEvolution matches={matches} theme={theme} />

      {/* Histogram + small callout */}
      <div style={{ display: "grid", gridTemplateColumns: "2fr 1fr", gap: 14 }}>
        <Histogram matches={matches} theme={theme} />
        <div style={{
          background: theme.paperAlt,
          border: `1px solid ${theme.line}`,
          borderRadius: 14,
          padding: "22px 24px",
          display: "flex",
          flexDirection: "column",
          gap: 10,
        }}>
          <div style={{
            fontSize: 10, textTransform: "uppercase", letterSpacing: "0.14em",
            color: theme.muted, fontWeight: 500,
          }}>Écart LLM vs règles</div>
          <div style={{
            fontFamily: "'Instrument Serif', Georgia, serif",
            fontSize: 36, lineHeight: 1.05, color: theme.ink, fontStyle: "italic",
          }}>
            {fmt(matches.reduce((s, m) => s + Math.abs(m.llm_score.rating - m.rule_score.rating), 0) / total, 2)}
          </div>
          <div style={{ fontSize: 12, color: theme.inkSoft, lineHeight: 1.5 }}>
            Différence moyenne absolue entre la note narrative du modèle et le barème déterministe.
            Un écart modéré signale que le LLM valorise le récit autant que le résultat.
          </div>
        </div>
      </div>

      {/* Filters */}
      <div style={{
        borderTop: `1px solid ${theme.line}`,
        borderBottom: `1px solid ${theme.line}`,
        padding: "14px 0",
      }}>
        <Filters teams={allTeams} filter={filter} setFilter={setFilter} theme={theme} />
      </div>

      {/* Match grid */}
      <div>
        <div style={{
          display: "flex", justifyContent: "space-between", alignItems: "baseline",
          marginBottom: 14,
        }}>
          <div style={{
            fontSize: 10, textTransform: "uppercase", letterSpacing: "0.22em",
            color: theme.muted, fontWeight: 500, fontFamily: "'IBM Plex Mono', monospace",
          }}>Corpus · {filtered.length} match{filtered.length > 1 ? "s" : ""}</div>
          {filter.teams.length + (filter.minRating > 0 ? 1 : 0) > 0 && (
            <button
              onClick={() => setFilter({ teams: [], minRating: 0 })}
              style={{
                fontSize: 11, color: theme.muted, background: "none",
                border: "none", cursor: "pointer", textDecoration: "underline",
                fontFamily: "inherit",
              }}>Effacer les filtres</button>
          )}
        </div>
        <div style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fill, minmax(320px, 1fr))",
          gap: 14,
        }}>
          {filtered.map(m => (
            <MatchCard key={m.match_id} match={m} onClick={() => onOpenMatch(m.match_id)} theme={theme} />
          ))}
          {filtered.length === 0 && (
            <div style={{
              gridColumn: "1 / -1",
              padding: 48, textAlign: "center",
              border: `1px dashed ${theme.line}`, borderRadius: 14,
              color: theme.muted, fontSize: 13,
            }}>
              Aucun match ne correspond à ces filtres.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

window.OverviewPage = OverviewPage;
