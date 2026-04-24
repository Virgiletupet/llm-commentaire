# Handoff — LLM Commentaire (Premier League 2023/24)

## Overview

Interface éditoriale d'analyse de matchs de Premier League, commentés par un LLM et notés en parallèle par un barème déterministe (« règles »). Le produit fournit deux vues :

1. **Corpus** — vue d'ensemble du dataset de matchs (KPIs, évolution des notes par équipe, histogramme, grille de matchs filtrable).
2. **Fiche match** — détail d'un match donné (hero, timeline du score, statistiques, résumé LLM, buts, cartons, remplacements, moments clés, jauges de notes LLM vs règles). La fiche **se teinte aux couleurs du club vainqueur** (mix 50/50 en cas de match nul).

Cible de reproduction : **Streamlit** (ou équivalent data-app). Les HTML fournis ici sont des **références design**, pas du code à copier-coller.

## About the Design Files

Les fichiers de ce bundle sont des **références design** créées en HTML/React pour prévisualiser le look & feel. La tâche est de **recréer ces designs dans l'environnement cible du projet** (Streamlit pour ce cas, avec des composants custom via `st.components.v1.html` ou équivalent si nécessaire) en reproduisant fidèlement la hiérarchie visuelle, la typographie, la palette et les interactions. Ne pas shipper le HTML brut.

## Fidelity

**High-fidelity (hifi)** — couleurs, typos, espacements, rayons, ombres et interactions sont finaux. Le développeur doit recréer l'UI au pixel près en utilisant les primitives Streamlit + composants custom là où nécessaire (SVG charts notamment).

## Screens / Views

### 1. Corpus (vue d'ensemble)

**Purpose** : donner un panorama du dataset, permettre d'explorer l'évolution des notes par équipe, filtrer les matchs et ouvrir une fiche.

**Layout** (max-width 1240px centré, padding horizontal 44px, padding vertical 36px top / 96px bottom) :

1. **Editorial headline**
   - Suptitle mono 10px uppercase letter-spacing 0.22em `"Rapport d'analyse · Saison 2023/24"`
   - H1 serif (Instrument Serif) 48px, line-height 1.18, max-width 760px, couleur `ink`. Deux mots mis en emphase italique : « commentée » en ochre `#B5791A`, « notée » en olive `#4A5240`.
   - Description 14px, couleur `inkSoft`, max-width 640px, marginTop 28px, line-height 1.5.

2. **KPIs (grille 4 colonnes, gap 14px)**
   Chaque carte : background `surface`, border 1px `line`, radius 14px, padding 22px/24px, minHeight 120px.
   - Label : 10px uppercase letter-spacing 0.14em `muted`
   - Value : serif 42px line-height 1 (lining-nums tabular-nums), marginTop 4px
   - Sub : 12px `inkSoft`, marginTop 2px
   - KPIs : Matchs analysés (n), Note LLM moyenne (ochre), Meilleur match (vert good), Joueur MOTM

3. **TeamEvolution (pleine largeur)**
   Carte `surface`, radius 14px, padding 22px/24px.
   - Header : label mono + titre serif 22px avec crest 28px + « N matchs » mono
   - Sélecteur d'équipes : chips rondes (crest 18px + code mono 3 lettres), état actif = fond `ink` + texte `paper`
   - SVG chart 820×260 viewBox : grille Y (0, 2, 4, 6, 8, 10), ligne pointillée moyenne LLM (ochre dashed 2 4), courbe LLM pleine 2.5px ochre, courbe règles 1.5px olive dashed 4 3
   - Points : LLM cercle 4.5px (grandit à 6px au hover), règles cercle 3px
   - Sous chaque point : « v OPP » ou « @ OPP » + score (vert/rouge/gris selon résultat) + journée (mono 8.5px)
   - Tooltip hover : rect 150×58 ink opacity 0.96, afficher journée+date, LLM, règles, score
   - Footer : légende + « Moy. LLM X · Moy. règles Y · Écart Z »

4. **Histogram + écart callout (grille 2fr/1fr, gap 14px)**
   - Histogramme 5 bins (0-2 / 2-4 / 4-6 / 6-8 / 8-10) avec couleurs graduées bad → good, hauteur max 88px, tooltip-like label dessus, labels mono dessous
   - Callout `paperAlt` : label + gros chiffre serif italic 36px (écart moyen absolu LLM vs règles) + description 12px

5. **Filters bar** (border-top/bottom 1px `line`, padding 14px/0)
   - Label mono « Équipes » + chips toggles (fond `ink` si actif), séparateur vertical 1×20px, label « Note min », slider 120px accent `llm`, valeur mono 2 décimales

6. **Match grid** (header « Corpus · N matchs » mono + bouton « Effacer les filtres » discret)
   - Grille `repeat(auto-fill, minmax(320px, 1fr))`, gap 14px
   - Voir composant **MatchCard** ci-dessous

7. **Footer** (border-top 1px, padding 24px/44px/40px) — mono 10px uppercase letter-spacing 0.1em muted, gauche « Mockup · design preview · non-production », droite « v0.1 — corpus 9 matchs »

**MatchCard** (carte de la grille, cliquable) :
- Background `surface`, border 1px `line`, radius 14px, padding 20px/22px, gap 18px
- Hover : `translateY(-2px)` + `box-shadow 0 8px 24px rgba(23,20,13,0.08)` + border plus dense, transition 200ms ease
- Top row : journée · date (mono 10px uppercase letter-spacing 0.14em muted) | badge note (bordure + texte couleur selon rating, mono 10px, padding 3/8, radius 999)
- Middle row : crest 36px + nom équipe (opacité 0.55 sur le perdant) — score serif 34px — nom équipe + crest 36px
- Stadium center mono 11px muted
- Twin bars : label mono « LLM »/« Règles » largeur 42px + barre 3px + valeur mono 1 décimale largeur 28px

### 2. Fiche match

**Purpose** : lecture détaillée d'une rencontre, comparaison des deux notes.

**Teinte vainqueur** : `paper`, `paperAlt`, `surface`, `line` sont blendés avec la couleur primaire du club vainqueur (ou le mix 50/50 si nul). Voir section Design Tokens → « Winner tinting ».

**Layout** :

1. **Hero**
   - Bouton « ← Retour aux matchs » discret (muted → ink au hover)
   - Strip haut : « [Journée] · Premier League 2023/24 » (mono 10px uppercase) + badge vainqueur à droite : pill avec point + « Vainqueur · [Club] » dans la couleur du club, ou « Match nul · couleurs mixtes »
   - Grille 1fr/auto/1fr, gap 40px, align-items center, padding-bottom 24px, border-bottom 1px `line`
   - Côté home : crest 72px, nom équipe serif 36px, « DOMICILE » mono 11px muted
   - Score central serif 96px + « TEMPS PLEIN » mono 10px letter-spacing 0.2em
   - Côté away : crest 72px, nom équipe serif 36px aligné droite, « EXTÉRIEUR » mono 11px muted
   - Meta-ligne sous : DATE, STADE, ARBITRE (mono 12px, label muted)

2. **ScoreTimeline** (SVG 820×220)
   - Carte `surface`
   - Header : label mono + légende home/away avec swatch 12×2 et code équipe
   - Grille X (0, 15, 30, 45, 60, 75, 90) et Y (0..maxGoals), labels axes mono 10px
   - Ligne verticale pointillée à 45e (mi-temps), label « MI-TEMPS » au-dessus
   - 2 courbes en escalier (step) construites à partir des buts cumulés : home couleur `home`, away couleur `away`, largeur 2
   - Chaque but : cercle 8 (stroke couleur équipe, fill surface) + cercle 3 plein au centre ; hover → tooltip ink 140×40 avec « minute' · Type », nom buteur couleur équipe
   - Si aucun but : placeholder avec icône whistle, serif italic 28px « Aucun but — 0–0 final » + explication 12px

3. **Stats + Résumé** (grille 1fr/1fr gap 14px)
   - Stats : `surface`, titre « Statistiques », 5 × `StatBar` (possession%, tirs, tirs cadrés, corners, fautes) — row tug-of-war 4px : [home% home] | [away% away], avec valeurs serif 14px en haut et label mono centré
   - Résumé : `paperAlt` card, header « Résumé — LLM » + badge MOTM ochre (icône medal + nom), paragraphe serif italic 18px line-height 1.5 `inkSoft`

4. **Buts** (tableau stylé)
   - Carte `surface`, header mono « Buts · N »
   - Grille par ligne : 60px/24px/1.4fr/90px/1fr/90px, align center, gap 14px, padding 12px/0, border-top 1px `lineSoft` (sauf 1re)
   - Col 1 : minute serif 20px lining-nums
   - Col 2 : icône type (ball / target / protractor / brain / facepalm) couleur équipe
   - Col 3 : nom buteur 14px font-weight 500
   - Col 4 : pill équipe (fond couleur équipe 18% opacity, texte couleur équipe, mono 10px radius 999)
   - Col 5 : passeur 12px muted (« passe · X »), ou em-dash si null
   - Col 6 : label type (mono 10px uppercase letter-spacing 0.06em) aligné droite

5. **Cartons / Substitutions / Moments clés** (grille 1fr/1fr/1fr gap 14px)
   Chaque `EventColumn` : carte `surface`, padding 18px/20px, header mono, contenu max-height 260px scrollable.
   - Cartons : pill 11×15 jaune/rouge + joueur + code équipe mono (couleur équipe) + minute mono
   - Subs : deux lignes par sub — flèche up verte + player_on + code équipe + minute, flèche down muted + player_off (opacité réduite)
   - Moments clés : minute mono 30px wide + description serif 12.5px line-height 1.5

6. **ScoreGauge ×2** (grille 1fr/1fr gap 14px)
   Chaque carte `surface`, padding 24px/26px.
   - Header : label mono + badge « Modèle » / « Déterministe » (couleur + 22 alpha)
   - SVG demi-jauge 180×110 : arc de fond `lineSoft` 10px round, arc de progression couleur rating 10px, ticks mono 0/2/4/6/8/10, chiffre serif 40px au centre + « SUR 10 » mono 9px
   - Caption LLM : serif italic 14px line-height 1.5 `inkSoft` en guillemets
   - Caption règles : liste de key/value — label mono 10px uppercase 90px wide + mini-bar 2px fill olive + valeur `X/5` mono

## Interactions & Behavior

- **Navigation** :
  - Click sur MatchCard → setView('detail') + setSelected(match_id)
  - Bouton « Retour » en fiche → setView('overview')
  - Toggle onglets « Corpus / Fiche » dans le header (si aucune fiche choisie, pré-sélectionne le 1er match)
- **Transitions** :
  - Background de la page : `transition: background 500ms ease`
  - MatchCard hover : 200ms ease sur transform + box-shadow + border-color
  - Bars/gauges : transition sur width/height 300–600ms ease
  - ScoreGauge arc : transition sur `d` 600ms ease
- **Tooltips SVG** :
  - Timeline : hover sur un but → tooltip ink
  - Évolution : hover sur un point → tooltip ink avec méta
- **Filtres** :
  - Chips équipes multi-sélection (XOR sur le click)
  - Slider note min 0–10 step 0.5
  - « Effacer les filtres » visible seulement si au moins un filtre est actif
- **Tweaks panel** (facultatif en prod Streamlit) : dark mode, palette accents (4 presets), densité compact/regular/comfy, affichage détail note règles
- **Dark mode** : toggle icône soleil/lune en haut à droite. Tout le thème bascule (paper, ink, line, muted, accents).

## State Management

État requis (React `useState` dans la démo — adapter à l'idiome Streamlit, probablement `st.session_state`) :

```ts
type AppState = {
  view: "overview" | "detail";
  selected: number | null;        // match_id
  dark: boolean;
  accent: "crimson-teal" | "amber-indigo" | "forest-wine" | "ink-only";
  density: "compact" | "regular" | "comfy";
  showRuleBreakdown: boolean;
  filter: {
    teams: string[];
    minRating: number;
  };
  evolutionTeam: string;           // dans TeamEvolution
};
```

Aucune fetch réseau dans la démo : toute la donnée est en dur. En prod, récupérer les matchs depuis la source (pipeline LLM du projet) avec le contrat de données défini dans `data.jsx`.

## Design Tokens

### Palette (light)

| Token | Hex | Usage |
|---|---|---|
| `paper` | `#F4EFE4` | Background global |
| `paperAlt` | `#EBE5D6` | Blocs accentués (résumé LLM, callout écart) |
| `surface` | `#FBF8EF` | Cartes (KPIs, match cards, timeline, stats, gauges) |
| `ink` | `#17140D` | Texte principal |
| `inkSoft` | `#433E32` | Texte secondaire / paragraphes |
| `muted` | `#7A7465` | Labels, meta |
| `line` | `rgba(23,20,13,0.10)` | Bordures |
| `lineSoft` | `rgba(23,20,13,0.06)` | Séparateurs fins |
| `home` | `#B91B3D` | Accent home (preset Crimson·Teal) |
| `away` | `#0B7285` | Accent away (preset Crimson·Teal) |
| `llm` | `#B5791A` | Note LLM (ochre) |
| `rule` | `#4A5240` | Note règles (olive) |
| `good` | `#4F7A3D` | Victoire, note ≥ 8 |
| `warn` | `#B5791A` | Note 4-6 |
| `bad` | `#9A2A2A` | Défaite, note < 4 |

### Palette (dark)

| Token | Hex |
|---|---|
| `paper` | `#12110D` |
| `paperAlt` | `#1A1813` |
| `surface` | `#1E1C16` |
| `ink` | `#F4EFE4` |
| `inkSoft` | `#CFC8B6` |
| `muted` | `#8A8473` |
| `line` | `rgba(244,239,228,0.10)` |
| `lineSoft` | `rgba(244,239,228,0.05)` |
| `home` | `#E04E6E` |
| `away` | `#3FA2BC` |
| `llm` | `#D9A14B` |
| `rule` | `#8A9379` |
| `good` | `#7FA66A` |
| `warn` | `#D9A14B` |
| `bad` | `#C86464` |

### Rating color scale

```
rating < 4     → bad (#9A2A2A light / #C86464 dark)
4 ≤ rating < 6 → #C97A1E
6 ≤ rating < 8 → #6B8A3D
rating ≥ 8     → good (#4F7A3D light / #7FA66A dark)
```

### Accent presets (Tweaks)

| Preset | home (light/dark) | away (light/dark) |
|---|---|---|
| crimson-teal | `#B91B3D` / `#E04E6E` | `#0B7285` / `#3FA2BC` |
| amber-indigo | `#B5791A` / `#D9A14B` | `#3C4A89` / `#8795D9` |
| forest-wine | `#7A1F2B` / `#C86464` | `#355E3B` / `#7FA66A` |
| ink-only | `#17140D` / `#F4EFE4` | `#7A7465` / `#8A8473` |

### Winner tinting (fiche match)

Sur la fiche, `paper`/`paperAlt`/`surface`/`line` sont mixés avec la couleur primaire du club gagnant via `color-mix(in srgb, <club> X%, <base>)` :

- paper : 7% (light) / 12% (dark)
- paperAlt : 12% (light) / 16% (dark)
- surface : 5% (light) / 9% (dark)
- line : 24%

Sur un match nul, le mix utilise `color-mix(in srgb, <home> 50%, <away>)` comme couleur de départ. Les accents `home`/`away` de la fiche passent aux couleurs réelles des clubs (voir `CLUB_STYLES` dans `crests.jsx`).

### Club primary colors

Voir `crests.jsx` — chaque code 3-lettres a `{ primary, secondary, shape, motif }`. Exemples : BUR `#6C1D45`, MCI `#6CABDD`, ARS `#C8102E`, MUN `#B01C2E`, LIV `#C8102E`, CHE `#034694`, etc. **Les crests de cette démo sont des emblèmes stylisés originaux, pas les vrais logos de clubs** (pour éviter les problèmes de droits). En prod, remplacer par les assets officiels si le projet y a droit.

### Typography

- `font-sans` : `'IBM Plex Sans', ui-sans-serif, system-ui, -apple-system, sans-serif`
- `font-serif` : `'Instrument Serif', 'Cormorant Garamond', Georgia, serif` — pour scores, chiffres KPI, titres éditoriaux, résumé
- `font-mono` : `'IBM Plex Mono', ui-monospace, monospace` — pour labels, meta, codes équipes

Import Google Fonts : `Instrument+Serif:ital@0;1 | IBM+Plex+Sans:wght@400;500;600 | IBM+Plex+Mono:wght@400;500`.

Règles générales : titres en `font-weight 500–600` (pas de bold), `letter-spacing -0.01em à -0.02em` sur les chiffres/titres, `lining-nums tabular-nums` sur les chiffres de scores et KPIs.

### Spacing

- Radius : 14px (cartes principales), 8px (boutons), 999px (pills, chips, badges)
- Gap : 14px (grilles internes), 28px (sections), 40px (hero)
- Padding cartes : 22px/24px (standard), 24px/26px (stats + gauge), 18px/20px (event columns)
- Page padding : 36px top / 96px bottom (regular), 28/80 (compact), 44/120 (comfy)

### Shadows

Une seule ombre utilisée (hover MatchCard) : `0 8px 24px rgba(23,20,13,0.08)`. Pas d'ombre lourde style "drop-shadow-xl".

## Data contract

Voir `data.jsx` pour la structure complète. En résumé :

```ts
type Match = {
  match_id: number;
  date: string;                      // "YYYY-MM-DD"
  stadium: string;
  referee: string;
  journee: string;                   // "J1"..."J38"
  teams: { home: string; away: string };
  teams_short: { home: string; away: string }; // codes 3 lettres
  final_score: { home: number; away: number };
  summary: string;                   // 3-5 phrases FR
  man_of_the_match: string;
  goals: Array<{
    minute: number;
    scorer: string;
    team: "home" | "away";
    assist: string | null;
    type: "open_play" | "penalty" | "free_kick" | "header" | "own_goal";
  }>;
  cards: Array<{
    minute: number;
    player: string;
    team: "home" | "away";
    type: "yellow" | "red" | "second_yellow";
  }>;
  substitutions: Array<{
    minute: number;
    team: "home" | "away";
    player_off: string;
    player_on: string;
  }>;
  key_moments: Array<{ minute: number; description: string }>;
  stats: {
    possession: { home: number; away: number };
    shots: { home: number; away: number };
    shots_on_target: { home: number; away: number };
    corners: { home: number; away: number };
    fouls: { home: number; away: number };
  };
  llm_score: { rating: number; justification: string };  // 0-10
  rule_score: {
    rating: number;                                       // 0-10
    breakdown: Record<string, number>;                    // values 0-5 each
  };
};
```

## Assets

- **Club crests** — inline SVG générés via `ClubCrest({ code, size, theme })` à partir de `CLUB_STYLES` dans `crests.jsx`. Shapes : `"shield"` ou `"round"`, motifs : `stripes | bars | band | devil | flame | lion | bee`. **Aucun asset externe.**
- **Icônes** — inline SVG dans `ui.jsx` (ball, target, protractor, brain, facepalm, card, arrowUp, arrowDown, bolt, sun, moon, arrowLeft, medal, whistle). 1.5px stroke, currentColor.
- **Fonts** — Google Fonts CSS URL dans le `<head>` du HTML.

## Files in this bundle

- `LLM Commentaire.html` — point d'entrée, App + shell, Tweaks wiring, logique winner-tinting
- `data.jsx` — dataset de 9 matchs (corpus démo)
- `ui.jsx` — primitives : PALETTE/DARK, TeamMark (legacy), ScoreBig, Icon, GOAL_ICON, GOAL_LABEL, ratingColor, fmt
- `crests.jsx` — CLUB_STYLES + composant ClubCrest
- `overview.jsx` — OverviewPage, KPI, Histogram, MatchCard, ScoreBar, Filters
- `evolution.jsx` — TeamEvolution (courbe multi-équipes chronologique)
- `detail.jsx` — DetailPage, Hero, ScoreTimeline, StatBar, ScoreGauge, CardPill, EventColumn
- `tweaks-panel.jsx` — shell de tweaks (panel + hooks), spécifique à cet environnement de prévisualisation ; ignorer lors de la reproduction Streamlit (remplacer par `st.sidebar` ou similaire)

## Implementation notes for Streamlit

- Layout global : `st.set_page_config(layout="wide")` + CSS custom injecté via `st.markdown(..., unsafe_allow_html=True)` pour charger Google Fonts et poser les variables CSS des tokens.
- Charts : utiliser `st.plotly_chart` ou `altair` pour la timeline et l'évolution ; pour les jauges et les step-charts custom, `st.components.v1.html` avec du SVG inline est la route la plus fidèle.
- Pour le winner-tinting, calculer côté Python le token `paper`/`paperAlt`/`surface`/`line` avec une fonction de mix HSL (ou convertir en RGB, lerp, re-hex) et les pousser via classes CSS dynamiques à chaque render de la fiche.
- Éviter les composants Streamlit par défaut pour les cartes (leur styling n'est pas aligné) ; préférer `st.markdown` avec HTML structuré.
- Transitions : Streamlit re-render pose souci pour les transitions douces — accepter qu'elles soient réduites, ou isoler la fiche dans un composant HTML custom stable.

## Known gotchas

- `color-mix()` CSS n'est pas supporté partout — prévoir un fallback Python qui pré-calcule les teintes.
- `Instrument Serif` charge lentement ; prévoir `font-display: swap` et serif fallback dans `font-family` pour éviter les FOUC de layout.
- Les codes équipes 3-lettres doivent être uniques par équipe ; si le projet a plusieurs équipes avec collisions potentielles, étendre la table `CLUB_STYLES`.
