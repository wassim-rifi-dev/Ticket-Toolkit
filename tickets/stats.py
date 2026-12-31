"""Calcul des statistiques du rapport."""

from collections import Counter
from typing import Any

from tickets.models import Analysis

def build_report(
    tickets: list[Analysis], ignored: int, invalid: int
) -> dict[str, Any]:
    """Résume les analyses d'un lot de tickets.

    Args:
        tickets: Analyses produites par le classificateur.
        ignored: Nombre de tickets dont le texte est vide après nettoyage.
        invalid: Nombre de lignes CSV rejetées à la lecture.

    Returns:
        Un dictionnaire avec les clés total, ignored, invalid, categories,
        priorities et critical_ids. Les catégories et priorités sans aucun
        ticket sont absentes.
    """
    categories = Counter(
        ticket.category for ticket in tickets
    )

    priorities = Counter(
        ticket.priority for ticket in tickets
    )

    critical_ids = [
        ticket.ticket_id for ticket in tickets 
        if ticket.priority == "critical"
    ]

    return{
        "total": len(tickets) + ignored + invalid,
        "ignored": ignored,
        "invalid": invalid,
        "categories": dict(categories),
        "priorities": dict(priorities),
        "critical_ids": critical_ids
    }