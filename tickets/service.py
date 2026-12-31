from tickets.io import read_csv, write_jsonl, write_report
from tickets.cleaning import clean, mask_phones
from tickets.rules import RuleClassifier
from tickets.stats import build_report

def run(csv_path, out_dir, classifier) :
    classifier = RuleClassifier()

    valid_tickets, invalid_tickets = read_csv(csv_path)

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

    write_jsonl(path=out_dir, analyses=analyses)
    write_report(path=out_dir, report=report)