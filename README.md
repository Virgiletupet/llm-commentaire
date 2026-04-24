# LLM Commentaire — Analyse de matchs de Premier League

Pipeline qui prend les commentaires minute-par-minute d'un match de Premier League, les fait analyser par un LLM (Groq — Llama 3.3 70B, gratuit), puis produit :

- Un **résumé** du match en français
- L'**extraction structurée** des faits (buts, cartons, substitutions, moments clés) en JSON
- Une **note sur 10** (qualité/intensité du match) calculée par deux méthodes (LLM + règles)

## Dataset

[English Premier League — Match Commentary](https://www.kaggle.com/datasets/pranavkarnani/english-premier-league-match-commentary) (saison 2023-2024, 303 matchs).

Téléchargé automatiquement via `kagglehub` (dataset public, pas de token Kaggle requis).

## Installation

```bash
# 1. Cloner le repo
git clone https://github.com/Virgiletupet/llm-commentaire.git
cd llm-commentaire

# 2. Créer un environnement Python virtuel
python -m venv .venv

# Windows :
.venv\Scripts\activate
# Mac/Linux :
source .venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Récupérer une clé Groq gratuite
# https://console.groq.com/keys (login Google/GitHub, sans CB)

# 5. Configurer la clé
cp .env.example .env
# Puis éditer .env et coller la clé
```

## Utilisation

### Interface graphique (Streamlit)

```bash
streamlit run app.py
```

Ouvre [http://localhost:8501](http://localhost:8501) — interface éditoriale avec deux vues :

- **Corpus** : KPIs, histogramme des notes LLM, grille de matchs filtrable par équipe et note minimale.
- **Fiche match** (clic sur une carte) : score, timeline d'évolution, stats tug-of-war (possession, tirs, corners, fautes), résumé LLM + MOTM, tableau des buteurs avec icônes par type, cartons / substitutions / moments clés, jauges comparées (note LLM vs règles).

Toggle clair/sombre dans la sidebar. Dataset de 9 matchs de démo fourni dans `results/matches.json` — le design suit le handoff fourni dans `design_handoff_llm_commentaire/`.

### CLI (analyse d'un match via LLM)

```bash
# Analyser un match précis
python -m src.main --match-id 93323

# Avec note déterministe en plus et export JSON
python -m src.main --match-id 93323 --rule-based --out results/match_93323.json
```

## Structure

```
app.py                    # point d'entrée Streamlit
src/
  load_data.py            # télécharger + charger dataset Kaggle
  analyze.py              # appel LLM Groq
  scoring.py              # note déterministe
  main.py                 # CLI d'analyse
  storage.py              # read/write results/matches.json
  ui/
    theme.py              # palettes light/dark + CSS
    crests.py             # blasons SVG des clubs
    icons.py              # icônes SVG
    charts.py             # timeline, histogram, gauges, stat bars
    overview.py           # vue corpus
    detail.py             # fiche match
results/
  matches.json            # stockage des analyses (9 matchs de démo inclus)
notebooks/
  01_explore.ipynb
design_handoff_llm_commentaire/  # référence design (React/HTML)
prompts/
  ui-design.md            # prompt qui a produit le handoff
```

## Contributeurs

Projet collaboratif — UTT 2025, Semestre 4.
