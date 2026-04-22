# LLM Commentaire — Analyse de matchs de Premier League

Pipeline d'analyse de commentaires de matchs de football (English Premier League) par LLM : extraction de faits, résumé, scoring et affichage.

## Dataset

[English Premier League - Match Commentary](https://www.kaggle.com/datasets/pranavkarnani/english-premier-league-match-commentary) (Kaggle — pranavkarnani).

Commentaires minute-par-minute de matchs de Premier League, idéal pour tester des tâches de résumé, d'extraction d'événements (buts, cartons, substitutions) et de scoring narratif.

### Téléchargement

```bash
# Via l'API Kaggle (nécessite un token ~/.kaggle/kaggle.json)
pip install kaggle
kaggle datasets download -d pranavkarnani/english-premier-league-match-commentary -p data/raw/ --unzip
```

Alternative : téléchargement manuel du ZIP depuis la page Kaggle puis extraction dans `data/raw/`.

## Pipeline

```
data/raw/*.csv
      │
      ▼
pipeline.load_data       → DataFrame des commentaires
      │
      ▼
pipeline.preprocess      → texte chronologique par match
      │
      ▼
llm.analyze_match        → JSON structuré {résumé, buts, cartons, subs, moments clés}
      │
      ├── llm.score_match          → note LLM /10 + justification
      └── scoring.compute          → note déterministe /10 (règles)
      │
      ▼
display.print_match_report   + export JSON
```

## Structure

```
.
├── data/raw/              # CSV Kaggle (ignoré par git)
├── src/
│   ├── pipeline/          # load_data.py, preprocess.py
│   ├── llm/               # client.py, prompts.py, analyze.py
│   ├── scoring/           # compute.py (scoring déterministe)
│   ├── display/           # show.py
│   └── main.py            # CLI
├── notebooks/             # Exploration
├── tests/
├── .env.example           # Template variables d'environnement
└── requirements.txt
```

## Installation

```bash
python -m venv .venv
# Windows :
.venv\Scripts\activate
# Unix :
source .venv/bin/activate

pip install -r requirements.txt

cp .env.example .env
# Éditer .env et y coller la clé ANTHROPIC_API_KEY
```

## Utilisation

```bash
python -m src.main --match-id <ID> --rule-based --out results/match_<ID>.json
```

## Tests

```bash
pytest tests/
```

## Contributeurs

Projet collaboratif — UTT 2025, Semestre 4.
