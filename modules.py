from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol

class Category(StrEnum):
    TECHNICAL = "technical"
    BILLING = "billing"
    ACCOUNT = "account"
    GENERAL = "general"
    OTHER = "other"

class Priority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

@dataclass
class Ticket:
    id: str
    subject: str
    description: str
    category: Category
    priority: Priority

class Classifier(Protocol):
    def classify(self, ticket: Ticket) -> Ticket:
        ...