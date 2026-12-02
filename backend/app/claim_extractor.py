"""Lightweight sentence-based extraction for answer and reference text."""

import re


_SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?])\s+|\n+")


def split_sentences(text: str) -> list[str]:
    """Split text into readable sentence units, dropping empty fragments."""
    normalized = re.sub(r"\s+", " ", text).strip()
    if not normalized:
        return []
    return [part.strip() for part in _SENTENCE_BOUNDARY.split(normalized) if part.strip()]


def extract_claims(answer: str) -> list[str]:
    """Extract one candidate claim per answer sentence."""
    return split_sentences(answer)

