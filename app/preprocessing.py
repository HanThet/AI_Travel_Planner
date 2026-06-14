import re


def clean_text(text: str) -> str:
    """
    Clean user input by removing extra spaces,
    line breaks, and tab spaces.
    """
    if not text:
        return ""

    text = re.sub(r"[\n\r\t]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def preprocess_destination(destination: str) -> str:
    return clean_text(destination)


def preprocess_interests(interests: str) -> str:
    return clean_text(interests)