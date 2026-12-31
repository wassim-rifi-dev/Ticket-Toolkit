"""Enchaînement complet : lecture, nettoyage, classification, rapport."""

import sys
from pathlib import Path

from tickets.io import read_csv, write_jsonl, write_report
from tickets.cleaning import clean, mask_phones
from tickets.models import Classifier
from tickets.stats import build_report


def run(
    csv_path: str | Path, out_dir: str | Path, classifier: Classifier
) -> None:
    """Analyse un CSV de tickets et écrit les résultats.

    Produit results.jsonl et report.json dans out_dir, puis affiche un
    résumé sur la sortie standard.

    Args:
        csv_path: CSV d'entrée avec les colonnes id et text.
        out_dir: Dossier de sortie, créé si besoin.
        classifier: Objet exposant classify(text=..., ticket_id=...).

    Raises:
        SystemExit: Code 1 si le fichier d'entrée n'existe pas.
    """

    if not Path(csv_path).exists():
        print(f"Erreur : fichier introuvable : {csv_path}")
        sys.exit(1)

    print(f"Lecture de {csv_path} ...")

    data = read_csv(csv_path)

    valid_tickets = data["valid_tickets"]
    invalid_tickets = data["invalid_tickets"]

    total = len(valid_tickets) + len(invalid_tickets)

    cleaned_tickets = []
    ignored = 0

    for ticket in valid_tickets:
        text = ticket.get("text", "")

        cleaned_text = clean(text)

        if not cleaned_text or not cleaned_text.strip():
            ignored += 1
            continue

        ticket["text"] = mask_phones(cleaned_text)

        cleaned_tickets.append(ticket)

    invalid = len(invalid_tickets)

    analyses = []

    for ticket in cleaned_tickets:
        analyse = classifier.classify(
            text=ticket["text"],
            ticket_id=ticket["id"]
        )

        analyses.append(analyse)

    report = build_report(
        tickets=analyses,
        ignored=ignored,
        invalid=invalid
    )

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    result_path = out_dir / "results.jsonl"
    report_path = out_dir / "report.json"

    write_jsonl(path=result_path, analyses=analyses)
    write_report(path=report_path, report=report)

    print(
        f"{total} lignes lues · "
        f"{len(analyses)} analysées · "
        f"{ignored} vide ignorée · "
        f"{invalid} invalide"
    )

    categories = report["categories"]
    priorities = report["priorities"]
    critical_ids = report["critical_ids"]

    print(
        "Catégories : "
        + " · ".join(
            f"{name} {count}"
            for name, count in categories.items()
        )
    )

    print(
        "Priorités  : "
        + " · ".join(
            f"{name} {count}"
            for name, count in priorities.items()
        )
    )

    print(
        "Tickets CRITICAL : "
        + ", ".join(critical_ids)
    )

    print(f"Écrit : {result_path} ({len(analyses)} lignes)")
    print(f"Écrit : {report_path}")