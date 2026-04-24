# Prompt — Mockup visuel de l'interface (pour Claude.ai / artifacts)

> Ce prompt produit un **mockup visuel interactif** de l'interface du projet
> `llm-commentaire` sous forme de composant React + Tailwind + Recharts, que
> Claude.ai rendra comme un **artifact prévisualisable** dans la conversation.
> Pas de lien avec le code Python du projet : ici on cherche le *look & feel*
> qu'on reproduira ensuite en Streamlit.
>
> Colle tout le contenu entre `---BEGIN PROMPT---` et `---END PROMPT---` dans
> une conversation claude.ai (ou Claude Desktop avec artifacts activés).

---BEGIN PROMPT---

# Mission

Tu es designer produit pour une **interface d'analyse de matchs de Premier
League anglaise** basée sur des commentaires analysés par LLM. Conçois un
**mockup visuel haute fidélité** sous forme d'un **unique artifact React** que
je puisse prévisualiser, screenshot, et donner à mon équipe comme référence
visuelle pour la reproduction en Streamlit.

Le résultat doit ressembler à un produit **éditorial sport premium** (pense
*The Athletic*, *Apple Sports*, *FotMob*), pas à un dashboard Streamlit par
défaut.

## Contraintes techniques

- Livre **un seul composant React** (TypeScript ou JS, peu importe) en artifact.
- Utilise **Tailwind CSS** pour tout le style (classes inline, pas de CSS
  custom sauf si indispensable).
- Utilise **Recharts** pour les graphiques (déjà disponible dans les
  artifacts Claude).
- Utilise **lucide-react** pour les icônes (déjà disponible).
- Pas d'appel réseau ni d'API : toute la donnée doit être **en dur** dans le
  composant (constantes en haut du fichier) pour que le mockup soit autonome.
- Responsive : lisible de 1440px à 1024px au minimum.

## Contrat de données (fake data à mettre en dur)

Le composant doit afficher **5 matchs d'exemple** avec données plausibles de
Premier League 2023-24. Structure par match :

```ts
type Match = {
  match_id: number;
  date: string;             // ISO "2023-08-11"
  stadium: string;
  referee: string;
  teams: { home: string; away: string };
  final_score: { home: number; away: number };
  summary: string;          // 3-5 phrases FR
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
    possession: { home: number; away: number };   // %
    shots: { home: number; away: number };
    shots_on_target: { home: number; away: number };
    corners: { home: number; away: number };
    fouls: { home: number; away: number };
  };
  llm_score: { rating: number; justification: string };
  rule_score: { rating: number; breakdown: Record<string, number> };
};
```

Exemples de matchs à inclure (vraies confrontations 2023-24) :
- Burnley 0–3 Manchester City (2023-08-11, Turf Moor) — match d'ouverture
- Arsenal 2–1 Manchester United (2023-09-03, Emirates)
- Liverpool 4–3 Fulham (2023-12-03, Anfield) — match à rebondissements
- Chelsea 4–4 Manchester City (2023-11-12, Stamford Bridge)
- Sheffield United 0–0 Brentford (2024-02-10, Bramall Lane) — match plat

Mets des buteurs réels, des minutes cohérentes, des résumés en français, des
notes LLM entre 3 et 9 pour avoir de la variété.

## Structure de l'interface (2 vues, switch par onglets)

### Vue 1 — « Tous les matchs »

- **Header** : titre "LLM Commentaire" + sous-titre "Premier League 2023-24" +
  badge du nombre de matchs analysés.
- **Rangée de KPIs** (4 cartes) :
  - Nombre total de matchs analysés
  - Note LLM moyenne (sur 10)
  - Match le mieux noté (nom + score)
  - Joueur le plus souvent élu MOTM
- **Graphique** (à droite ou dessous) : *histogramme* des notes LLM (bar chart
  Recharts) avec tooltip.
- **Filtres** (chips horizontales ou sidebar compacte) : équipe (multi), note
  minimale (slider visuel).
- **Grille de cartes matchs** (3 colonnes desktop, 1 colonne mobile) :
  - Logo ou badge coloré par équipe (cercles avec initiales si pas de logo)
  - `Home  1 — 2  Away` grand et centré
  - Date + stade en sous-titre
  - Barres colorées discrètes des 2 notes (LLM en bleu primary, règles en
    gris ardoise)
  - Hover : légère élévation + accent
  - Click → bascule sur la vue 2 avec le match sélectionné

### Vue 2 — « Fiche match » (détail)

#### a. Hero header
Bandeau large avec :
- Nom équipe home (gauche, couleur rouge accent)
- Gros score `3 — 0` au centre
- Nom équipe away (droite, couleur bleu ciel)
- Ligne du dessous : date · stade · arbitre (en `muted`)
- Bouton "← Retour" discret en haut à gauche

#### b. Graphique d'évolution du score (central, vedette)
**Line chart Recharts** avec :
- Axe X = minute (0 à 95), grille discrète
- 2 courbes en **escalier** (`type="step"`) : buts cumulés home + away
- Points visibles sur chaque but, hover tooltip custom : minute, buteur, type
  avec icône (⚽ / 🎯 / 📐 / 🧠)
- Ligne verticale discrète à la 45e minute (mi-temps)
- Légende en haut à droite
- Couleurs : home = rouge accent, away = bleu ciel

Si 0 but : afficher un placeholder élégant "Match sans buts — 0-0 final" avec
une icône neutre, pas un chart vide.

#### c. Stats comparées (barres horizontales "tug-of-war")
Pour chaque stat (possession, tirs, tirs cadrés, corners, fautes) :
- Une barre horizontale divisée en 2 parts (home/away) proportionnelles
- Valeurs numériques aux extrémités
- Label au centre
- Couleurs home/away cohérentes avec le header

Style *FotMob* — c'est plus parlant qu'une table.

#### d. Résumé LLM
Bloc avec fond `bg-slate-50` dark `dark:bg-slate-800/50`, padding généreux,
typo légèrement italique. Titre "Résumé" en caps small.

Badge MOTM distinctif (médaille 🥇 + nom) collé au bloc résumé.

#### e. Buteurs (tableau)
Table stylée — pas un tableau HTML brut :
- Colonnes : Minute · Buteur · Équipe · Passeur · Type
- Icône à gauche de chaque ligne selon `type` :
  - `open_play` ⚽
  - `penalty` 🎯
  - `free_kick` 📐
  - `header` 🧠
  - `own_goal` 🤦
- Pastille colorée pour l'équipe (rouge home / bleu away)
- Lignes alternées très légères (`bg-slate-50/50`)

#### f. Cartons · Substitutions · Moments clés
3 colonnes côte à côte avec petites cartes :
- Cartons : icône carton colorée (🟨/🟥) + joueur + minute
- Substitutions : flèche ↑↓ verte/rouge + noms + minute
- Moments clés : icône ⚡ + description + minute

Chaque carte scrollable si longue (max-height).

#### g. Notes comparées (footer fort)
2 cartes côte à côte, grandes :
- **Note LLM** (gauche) : gros chiffre "7.5 / 10", jauge circulaire (PieChart
  Recharts avec 2 segments) ou semi-circle gauge colorée selon la note :
  - < 4 → rouge
  - 4-6 → orange
  - 6-8 → vert olive
  - > 8 → vert vif
  Caption en dessous : justification du LLM.
- **Note règles** (droite) : même visuel, caption = breakdown (goals: 4,
  score_diff: 2, key_moments: 3, ...).

## Design system (à implémenter tel quel)

### Palette Tailwind (utilise des classes arbitraires si besoin)

```
bg general     : bg-[#FAFAF7]  (light) / bg-slate-950 (dark)
surface carte  : bg-white       (light) / bg-slate-900 (dark)
primary (LLM)  : #1E3A8A        (bleu Premier League)
accent / home  : #E11D48        (rouge rosé)
away           : #0EA5E9        (bleu ciel)
muted text     : #6B7280
success        : #16A34A
warning        : #D97706
danger         : #DC2626
border subtle  : slate-200/50
```

### Typographie
- Sans-serif système (`font-sans`)
- Titres en `font-semibold`, **pas** `font-bold` (plus élégant)
- Tracking légèrement resserré sur les scores (`tracking-tight`)
- Body text en `text-slate-700 dark:text-slate-300`

### Espacement
- Padding généreux (`p-6` / `p-8` pour les cartes)
- Gap cohérent entre sections (`gap-6` / `gap-8`)
- Radius large (`rounded-2xl` pour cartes principales, `rounded-xl` pour
  secondaires)
- Ombres subtiles (`shadow-sm`, pas de `shadow-xl` tape-à-l'œil)

### Interactions
- Hover sur cartes matchs : `hover:shadow-md hover:-translate-y-0.5
  transition-all`
- Boutons primary : `bg-[#1E3A8A] hover:bg-[#1E3A8A]/90`
- Transitions douces (200-300ms)
- Pointer cursor sur les éléments cliquables

### Dark mode
Supporte `dark:` proprement (toggle en haut à droite avec icône lucide
`Sun`/`Moon`). Utilise le preset dark de Tailwind.

## Livrable

- **Un seul fichier** `.tsx` rendu comme artifact `application/vnd.ant.react`.
- Utilise `useState` pour gérer :
  - onglet actif (`"overview" | "detail"`)
  - match sélectionné (index ou null)
  - dark mode (`boolean`)
- Code lisible, composants découpés (`<MatchCard>`, `<ScoreTimeline>`,
  `<StatBar>`, `<ScoreGauge>`, etc.).
- Commentaires en français courts et pertinents (pas de sur-documentation).
- Pas de warnings console.

## Critères de succès

Quand je lance l'artifact, je dois :
1. Voir la vue "Tous les matchs" avec 5 cartes, KPIs, et histogramme des notes.
2. Cliquer sur un match → transition vers la fiche détail.
3. Voir le graphique d'évolution du score s'animer (ou au moins se rendre).
4. Pouvoir toggler le dark mode et voir tout s'adapter proprement.
5. Retourner à l'accueil via le bouton "← Retour".

**Objectif final** : donner à mon équipe un mockup que je peux screenshot et
épingler en réunion pour dire "on vise ça en Streamlit". Ça doit donner envie.

---END PROMPT---

## Comment l'utiliser

1. Ouvre une conversation sur https://claude.ai (ou Claude Desktop).
2. Colle tout le bloc entre `---BEGIN PROMPT---` et `---END PROMPT---`.
3. Claude génère un artifact React que tu peux prévisualiser dans la bulle.
4. Screenshot les 2 vues (overview + détail), partage avec ton binôme.
5. Itère : "ajoute un filtre par journée", "teste une palette plus sombre",
   "remplace les emojis par des icônes lucide", etc.

## Pistes d'itération

- Ajouter une **vue radar** (Recharts RadarChart) pour comparer home vs away
  sur les 5 stats principales.
- Mode **présentation** plein écran pour la démo orale.
- Export PNG d'une fiche match (via `html-to-image`).
- Page "palmarès" : top 10 matchs les mieux notés de la saison.
