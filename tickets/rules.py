from models import Analysis

KEYWORDS = {
    "fr": ["bonjour", "merci", "facture", "paiement"],
    "ar": ["مرحبا", "شكرا", "فاتورة", "الدفع"],
    "darija": ["salam", "labas", "chokran", "bghit"],
    "en": ["hello", "thanks", "invoice", "payment"]
}

class RuleClassifier:

    def classify(self, text: str) -> Analysis:
        text_lower = text.lower()

        language = "other"
        category = "other"
        priority = "normal"

        for lang, words in KEYWORDS.items():
            if any(word in text_lower for word in words):
                language = lang
                break

        if any(word in text_lower for word in ["facture", "paiement", "invoice", "payment"]):
            category = "billing"

        elif any(word in text_lower for word in ["erreur", "crash", "error", "bug"]):
            category = "bug"

        if any(word in text_lower for word in ["urgent", "immédiatement", "asap", "critical"]):
            priority = "high"

        return Analysis(
            language=language,
            category=category,
            priority=priority
        )