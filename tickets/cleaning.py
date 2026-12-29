import re

def clean(text: str) -> str :
    text = text.lower()

    text = re.sub(r"\s+", text)

    text = re.sub(r"([!?.,;:])\1+", r"\1", text)

    return text.strip()

def mask_phones(text: str) -> str:
    return re.sub(
        r"\b(0[5-7]\d)(\d{6})(\d{2})\b",
        r"\1******\3",
        text
    )