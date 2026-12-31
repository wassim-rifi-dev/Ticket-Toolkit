# Ticket Toolkit
CLI Python qui nettoie, classe et résume des tickets de support (sans IA).

## Installation
```
python -m venv .venv ; activation ; pip install -r requirements.txt
```

## Utilisation
```
python -m tickets analyze data/tickets.csv
```

## Architecture
```
Schéma + rôle de chaque module + Protocol Classifier.
```

## Tests
```
pytest -q  (nombre de tests, durée)
```

## Prochaine étape
```
Remplacer RuleClassifier par un classificateur LLM (Phase 1).
```