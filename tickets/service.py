import sys
from tickets.io import read_csv, write_jsonl, write_report
from tickets.cleaning import clean, mask_phones
from tickets.stats import build_report
from pathlib import Path

def run(csv_path, out_dir, classifier) :
    if not Path(csv_path).exists():
        print(f"Erreur : fichier introuvable : {csv_path}")
        sys.exit(1)

    print(f"Lecture de {csv_path} ...")

    data = read_csv(csv_path)

    valid_tickets = data["valid_tickets"]
    invalid_tickets = data["invalid_tickets"]

    cleaned_tickets = []

    for ticket in valid_tickets :
        text = ticket.get("text")

        ticket["text"] = clean(text)
        ticket["text"] = mask_phones(ticket["text"])

        cleaned_tickets.append(ticket)

    analyses = []

    for ticket in cleaned_tickets:
        analyse = classifier.classify(
            text=ticket["text"],
            ticket_id=ticket["id"]
        )

        analyses.append(analyse)

    ignored = len(valid_tickets) - len(cleaned_tickets)
    invalid = len(invalid_tickets)

    report = build_report(tickets=analyses, ignored=ignored, invalid=invalid)

    out_dir = Path(out_dir)

    result_path = out_dir / "results.json"
    report_path = out_dir / "report.json"

    write_jsonl(path=result_path, analyses=analyses)
    write_report(path=report_path, report=report)