import re

def clean(text: str) -> str :
    text = text.lower()

    text = re.sub(r"\s+", text)

    text = re.sub(r"([!?.,;:])\1+", r"\1", text)

    return text.strip()