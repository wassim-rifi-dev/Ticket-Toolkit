from dataclasses import dataclass
from enum import StrEnum
from typing import Protocol

class Category(StrEnum):
    SHIPPING = "shipping"
    BILLING = "billing"
    ACCOUNT = "account"
    OTHER = "other"

class Priority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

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