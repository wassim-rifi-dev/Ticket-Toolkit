
import pytest

from tickets.cleaning import clean_text


@pytest.mark.parametrize(
    "input_text, expected",
    [
        # 1. Multiple spaces
        ("hello     world", "hello world"),

        # 2. Multiple exclamation marks
        ("hello!!!", "hello"),

        # 3. Uppercase
        ("HELLO WORLD", "hello world"),

        # 4. Mixed uppercase and lowercase
        ("HeLLo WoRLd", "hello world"),

        # 5. Empty text
        ("", ""),

        # 6. Only spaces
        ("       ", ""),

        # 7. Leading and trailing spaces
        ("  hello world  ", "hello world"),

        # 8. Multiple tabs and newlines
        ("hello\t\tworld\n\npython", "hello world python"),

        # 9. Punctuation between words
        ("hello, world!", "hello world"),

        # 10. Only punctuation
        ("!!! ??? ...", ""),
    ]
)

def test_clean_text(input_text, expected):
    assert clean_text(input_text) == expected

@pytest.mark.parametrize(
    "text, expected",
    [
        ("Salam  labas   3lik", "salam labas 3lik"),
        ("wach   kolchi   mzyan", "wach kolchi mzyan"),
        ("HELLO   WORLD", "hello world"),
        ("Python   is   awesome", "python is awesome"),
    ],
)

def test_normalize_multilingual_text(text, expected):
    assert normalize_text(text) == expected

@pytest.mark.parametrize(
    "phone, expected",
    [
        ("0612345678", "06******78"),
        ("0712345678", "07******78"),
        ("0611111111", "06******11"),
    ],
)

def test_mask_phones(phone, expected):
    assert mask_phones(phone) == expected