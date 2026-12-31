import csv, json
from pathlib import Path

def read_csv(path) :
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

def write_jsonl(path, analyses):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        for analyse in analyses:
            line = json.dumps(analyse, ensure_ascii=False)

            f.write(line + "\n")

def write_report(path, report):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)