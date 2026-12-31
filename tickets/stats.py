from collections import Counter

def build_report(tickets, ignored, invalid) :
    categories = Counter(
        ticket["category"] for ticket in tickets
    )

    priorities = Counter(
        ticket["priority"] for ticket in tickets
    )

    critical_ids = [
        ticket["id"] for ticket in tickets 
        if ticket["priority"] == "CRITICAL"
    ]

    return{
        "total": len(tickets) + ignored + invalid,
        "ignored": ignored,
        "invalid": invalid,
        "categories": dict(categories),
        "priorities": dict(priorities),
        "critical_ids": critical_ids
    }