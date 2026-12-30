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
    id: int
    text: str

@dataclass
class Analysis:
    ticket_id: int
    category: Category
    priority: Priority
    text: str

class Classifier(Protocol) :
    def classify(ticket: Ticket) -> Analysis:
        ...