from models import Analysis

KEYWORDS = {
    "fr": ["bonjour", "merci", "facture", "paiement"],
    "ar": ["مرحبا", "شكرا", "فاتورة", "الدفع"],
    "darija": ["salam", "labas", "chokran", "bghit"],
    "en": ["hello", "thanks", "invoice", "payment"]
}

class RuleClassifier:

    def classify(self, text: str, ticket_id: int) -> Analysis:
        text_lower = text.lower()

        language = "other"

        for lang, words in KEYWORDS.items():
            if any(word.lower() in text_lower for word in words):
                language = lang
                break

        if any(word in text_lower for word in [
            "facture", "paiement", "invoice", "payment"
        ]):
            category = "billing"

        elif any(word in text_lower for word in [
            "erreur", "crash", "error", "bug"
        ]):
            category = "bug"

        else:
            category = "other"

        if any(word in text_lower for word in [
            "débité deux fois", "piraté", "hacked", "charged twice"
        ]):
            priority = "CRITICAL"

        elif any(word in text_lower for word in [
            "urgent", "asap", "immédiatement"
        ]):
            priority = "HIGH"

        elif any(word in text_lower for word in [
            "problème", "erreur", "problem", "error"
        ]):
            priority = "MEDIUM"

        else:
            priority = "LOW"

        return Analysis(
            ticket_id=ticket_id,
            category=category,
            priority=priority,
            text=text
        )