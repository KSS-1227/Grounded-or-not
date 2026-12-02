"""Deterministic tests for the checker decision logic."""

from app.checker import check_grounding
from app.models import Verdict


def lexical_scorer(claim: str, candidates: list[str]) -> list[float]:
    """Small deterministic scorer so tests do not download model weights."""
    claim_words = set(claim.lower().split())
    return [
        len(claim_words & set(candidate.lower().split())) / max(len(claim_words), 1)
        for candidate in candidates
    ]


def test_supported_claim() -> None:
    result = check_grounding(
        "Orders above $50 receive free shipping.",
        "Orders above $50 receive free shipping.",
        scorer=lexical_scorer,
    )
    assert result.results[0].verdict == Verdict.SUPPORTED
    assert result.results[0].evidence is not None


def test_unrelated_claim_is_unsupported() -> None:
    result = check_grounding(
        "Orders above $50 receive free shipping.",
        "The moon is made of cheese.",
        scorer=lexical_scorer,
    )
    assert result.results[0].verdict == Verdict.NOT_SUPPORTED


def test_mixed_answer_and_missing_fact() -> None:
    result = check_grounding(
        "Returns allowed within 30 days. Refunds take 5 business days.",
        "Returns allowed within 30 days. Refunds take 5 business days. Instant refunds are provided.",
        scorer=lexical_scorer,
    )
    assert [item.verdict for item in result.results] == [
        Verdict.SUPPORTED,
        Verdict.SUPPORTED,
        Verdict.NOT_SUPPORTED,
    ]
    assert result.missing_facts == []


def test_contradiction_is_detected() -> None:
    result = check_grounding(
        "Gift cards are non-refundable.",
        "Gift cards are refundable.",
        scorer=lexical_scorer,
    )
    assert result.results[0].verdict == Verdict.CONTRADICTED

