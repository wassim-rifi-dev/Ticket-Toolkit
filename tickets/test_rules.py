from tickets.rules import RuleClassifier
from tickets.models import Category, Priority


def test_rule_classifier():

    classifier = RuleClassifier()

    tickets = [
        (1, "Je veux ma facture", Category.BILLING, Priority.LOW),
        (2, "Mon paiement a échoué", Category.BILLING, Priority.MEDIUM),
        (3, "Je suis débité deux fois", Category.BILLING, Priority.CRITICAL),
        (4, "Mon compte a été piraté", Category.ACCOUNT, Priority.CRITICAL),
        (5, "URGENT ! Je ne peux plus payer", Category.BILLING, Priority.HIGH),
        (6, "Application crash", Category.OTHER, Priority.MEDIUM),
        (7, "I have an error", Category.OTHER, Priority.MEDIUM),
        (8, "Hello, I need some information", Category.OTHER, Priority.LOW),
    ]

    for ticket_id, text, expected_category, expected_priority in tickets:

        result = classifier.classify(text, ticket_id)

        assert result.ticket_id == ticket_id
        assert result.category == expected_category
        assert result.priority == expected_priority
        assert result.text == text