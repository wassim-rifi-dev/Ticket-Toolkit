"""Lecture du CSV d'entrée et écriture des fichiers de sortie."""

import csv, json
from collections.abc import Iterable
from dataclasses import asdict
from pathlib import Path
from typing import Any

from tickets.models import Analysis

def read_csv(path: str | Path) -> dict[str, list[dict[str, str]]]:
    """Lit un CSV de tickets et sépare les lignes valides des invalides.

    Args:
        path: Chemin d'un CSV encodé en UTF-8, avec les colonnes id et text.

    Returns:
        Un dictionnaire avec les clés "valid_tickets" et "invalid_tickets".
        Une ligne est invalide si id est vide ou absent, ou si text est
        vide, absent ou composé uniquement d'espaces.
    """
    valid_tickets = []
    invalid_tickets = []

    with open(path, "r", encoding="utf-8") as f :
        reader = csv.DictReader(f)

        for ticket in reader :
            if ticket.get("id") and ticket.get("text") and ticket["text"].strip():
                valid_tickets.append(ticket)

            else :
                invalid_tickets.append(ticket)

    return {
        "valid_tickets": valid_tickets,
        "invalid_tickets": invalid_tickets
    }

def write_jsonl(path: Path, analyses: Iterable[Analysis]) -> None:
    """Écrit une analyse par ligne au format JSON Lines.

    Crée le dossier parent si besoin et écrase le fichier existant.

    Args:
        path: Fichier de sortie.
        analyses: Instances de dataclass à sérialiser.
    """
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        for analyse in analyses:
            line = json.dumps(asdict(analyse), ensure_ascii=False)

            f.write(line + "\n")

def write_report(path: Path, report: dict[str, Any]) -> None:
    """Écrit le rapport en JSON indenté.

    Crée le dossier parent si besoin et écrase le fichier existant.

    Args:
        path: Fichier de sortie.
        report: Données sérialisables en JSON.
    """
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)