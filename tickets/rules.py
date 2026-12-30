from tickets.models import Analysis, Category, Priority

KEYWORDS = {
    "fr": ["bonjour", "merci", "facture", "paiement"],
    "ar": ["مرحبا", "شكرا", "فاتورة", "الدفع"],
    "darija": ["salam", "labas", "chokran", "bghit"],
    "en": ["hello", "thanks", "invoice", "payment"]
}

class RuleClassifier:

    def classify(self, text: str, ticket_id: int) -> Analysis:
        text_lower = text.lower()

        if any(word in text_lower for word in [
            "facture", "paiement", "payment", "invoice",
            "payer", "pay", "débit", "debited"
        ]):
            category = Category.BILLING

        elif any(word in text_lower for word in [
            "piraté", "pirate", "hacked", "compte", "account"
        ]):
            category = Category.ACCOUNT

        elif any(word in text_lower for word in [
            "livraison", "colis", "shipping", "delivery"
        ]):
            category = Category.SHIPPING

        else:
            category = Category.OTHER

        if any(word in text_lower for word in [
            "débité deux fois",
            "piraté",
            "hacked",
            "charged twice"
        ]):
            priority = Priority.CRITICAL

        elif any(word in text_lower for word in [
            "urgent", "asap", "immédiatement"
        ]):
            priority = Priority.HIGH

        elif any(word in text_lower for word in [
            "problème", "erreur", "problem",
            "error", "crash", "échoué"
        ]):
            priority = Priority.MEDIUM

        else:
            priority = Priority.LOW

        return Analysis(
            ticket_id=ticket_id,
            category=category,
            priority=priority,
            text=text
        )