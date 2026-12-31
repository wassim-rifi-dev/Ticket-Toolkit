# Ticket Toolkit

CLI Python qui nettoie, classe et résume des tickets de support, sans IA : la classification repose sur des mots-clés.

## Installation

Python 3.11 ou plus est nécessaire (`StrEnum`). Le projet a été testé avec Python 3.15.3.

Windows (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Linux / macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Utilisation

```bash
python -m tickets analyze data/tickets.csv
```

Les fichiers sont écrits dans `data/out` par défaut. L'option `--out` change le dossier :

```bash
python -m tickets analyze data/tickets.csv --out resultats
```

L'aide de la commande :

```bash
python -m tickets analyze --help
```

### Format d'entrée

Un CSV encodé en UTF-8 avec les colonnes `id` et `text` :

```csv
id,text
1,"Je n'arrive pas à payer ma facture"
2,"Mon compte a été débité deux fois"
```

### Exemple de sortie

Résultat sur [data/tickets.csv](data/tickets.csv) (sous Windows) :

```text
Lecture de data/tickets.csv ...
32 lignes lues · 30 analysées · 0 vide ignorée · 2 invalide
Catégories : billing 5 · account 4 · shipping 3 · other 18
Priorités  : low 26 · critical 2 · medium 2
Tickets CRITICAL : 2, 7
Écrit : data\out\results.jsonl (30 lignes)
Écrit : data\out\report.json
```

Si le fichier d'entrée n'existe pas, la commande affiche une erreur et se termine avec le code 1.

## Fichiers produits

### `results.jsonl`

Un objet JSON par ligne, un par ticket analysé. Extrait :

```json
{"ticket_id": "1", "category": "billing", "priority": "low", "text": "je n'arrive pas à payer ma facture"}
{"ticket_id": "2", "category": "billing", "priority": "critical", "text": "mon compte a été débité deux fois"}
{"ticket_id": "5", "category": "other", "priority": "medium", "text": "mon application affiche une erreur"}
```

| Champ | Contenu |
|---|---|
| `ticket_id` | Identifiant lu dans le CSV (chaîne de caractères) |
| `category` | `billing`, `account`, `shipping` ou `other` |
| `priority` | `low`, `medium`, `high` ou `critical` |
| `text` | Texte nettoyé, et non le texte d'origine |

Le nettoyage met le texte en minuscules, retire la ponctuation `! ? . , ; :` et réduit les espaces multiples. Les numéros de 10 chiffres collés commençant par `05`, `06` ou `07` sont masqués (`0612345678` devient `06******78`). Un numéro écrit avec des espaces ou l'indicatif `+212` n'est pas masqué.

### `report.json`

```json
{
  "total": 32,
  "ignored": 0,
  "invalid": 2,
  "categories": {
    "billing": 5,
    "account": 4,
    "shipping": 3,
    "other": 18
  },
  "priorities": {
    "low": 26,
    "critical": 2,
    "medium": 2
  },
  "critical_ids": [
    "2",
    "7"
  ]
}
```

| Champ | Contenu |
|---|---|
| `total` | Nombre de lignes lues, hors en-tête |
| `ignored` | Tickets dont le texte est vide après nettoyage (par exemple `!!!`) |
| `invalid` | Lignes sans `id`, ou dont `text` est absent, vide ou composé d'espaces |
| `categories` | Nombre de tickets par catégorie |
| `priorities` | Nombre de tickets par priorité |
| `critical_ids` | Identifiants des tickets `critical` |

Une catégorie ou une priorité sans aucun ticket n'apparaît pas dans le rapport.

## Architecture

```text
tickets.csv
    │
    ▼
io.read_csv ──► lignes invalides (comptées)
    │
    ▼
cleaning.clean + cleaning.mask_phones
    │
    ▼
Classifier.classify  (RuleClassifier)
    │
    ▼
stats.build_report
    │
    ▼
io.write_jsonl / io.write_report ──► results.jsonl, report.json
```

`service.run` enchaîne toutes ces étapes.

| Module | Rôle |
|---|---|
| [tickets/\_\_main\_\_.py](tickets/__main__.py) | Point d'entrée : lit les arguments et lance l'analyse avec `RuleClassifier` |
| [tickets/service.py](tickets/service.py) | Orchestre la lecture, le nettoyage, la classification et l'écriture, puis affiche le résumé |
| [tickets/io.py](tickets/io.py) | Lit le CSV, écrit le JSONL et le rapport JSON |
| [tickets/cleaning.py](tickets/cleaning.py) | Nettoie le texte et masque les numéros de téléphone |
| [tickets/rules.py](tickets/rules.py) | `RuleClassifier` : déduit la catégorie et la priorité à partir de mots-clés |
| [tickets/stats.py](tickets/stats.py) | Calcule les statistiques du rapport |
| [tickets/models.py](tickets/models.py) | `Category`, `Priority`, `Ticket`, `Analysis` et le protocole `Classifier` |

### Le protocole `Classifier`

`service.run` reçoit le classificateur en paramètre. Tout objet qui fournit la méthode suivante peut remplacer `RuleClassifier` :

```python
def classify(self, text: str, ticket_id: str) -> Analysis: ...
```

La déclaration actuelle dans `models.py` (`classify(ticket: Ticket)`) ne correspond pas encore à cet appel.

### Règles de classification

La première règle qui correspond l'emporte :

- **Catégorie** : `billing`, puis `account`, puis `shipping`, sinon `other`.
- **Priorité** : `critical`, puis `high`, puis `medium`, sinon `low`.

### Limites

- Les mots-clés utilisés sont uniquement en français et en anglais. Le dictionnaire `KEYWORDS` de `rules.py`, qui contient aussi de l'arabe et de la darija, n'est pas encore utilisé. Les 10 tickets en arabe de l'exemple sont tous classés `other` / `low`, y compris un compte piraté.
- La darija n'est reconnue que si le message contient un mot-clé français ou anglais (`facture`, `compte`, `colis`…).
- La recherche porte sur des fragments de texte : `pay` est aussi trouvé à l'intérieur d'un mot plus long.

## Tests

```bash
pytest -q
```

Résultat (Python 3.15.3, pytest 9.2.0) :

```text
....................                                                     [100%]
20 passed in 0.15s
```

| Fichier | Tests | Ce qui est vérifié |
|---|---|---|
| `test_cleaning.py` | 17 | Nettoyage du texte et masquage des numéros |
| `test_rules.py` | 1 | Catégorie et priorité sur 8 exemples |
| `test_service.py` | 2 | Création des fichiers et gestion d'une ligne invalide |

## Prochaine étape

- Aligner le protocole `Classifier` sur la signature réellement utilisée.
- Remplacer `RuleClassifier` par un classificateur LLM (Phase 1), notamment pour l'arabe et la darija.
