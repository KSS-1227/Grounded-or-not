"""Claim grounding evaluation and missing-fact analysis."""

import re
from collections.abc import Callable

from app.claim_extractor import extract_claims, split_sentences
from app.models import CheckResponse, ClaimResult, Verdict
from app.similarity import cosine_scores

ScoreFunction = Callable[[str, list[str]], list[float]]

_NEGATION = re.compile(r"\b(no|not|never|non-refundable|cannot|can't|won't|without)\b", re.I)
_WORD = re.compile(r"[a-z0-9]+", re.I)


def _token_overlap(left: str, right: str) -> float:
    """Calculate a small lexical coverage signal to complement embeddings."""
    left_words = set(_WORD.findall(left.lower()))
    right_words = set(_WORD.findall(right.lower()))
    if not left_words:
        return 0.0
    return len(left_words & right_words) / len(left_words)


def _opposite_polarity(claim: str, evidence: str) -> bool:
    """Recognize simple explicit polarity conflicts when topic overlap is high."""
    return bool(_NEGATION.search(claim)) != bool(_NEGATION.search(evidence))


def check_grounding(
    reference: str,
    answer: str,
    *,
    supported_threshold: float = 0.72,
    partial_threshold: float = 0.42,
    scorer: ScoreFunction = cosine_scores,
) -> CheckResponse:
    """Evaluate each extracted answer claim against the reference sentences."""
    references = split_sentences(reference)
    claims = extract_claims(answer)
    output: list[ClaimResult] = []

    for claim in claims:
        scores = scorer(claim, references) if references else []
        best_index = max(range(len(scores)), key=scores.__getitem__) if scores else None
        score = scores[best_index] if best_index is not None else 0.0
        evidence = references[best_index] if best_index is not None else None
        overlap = _token_overlap(claim, evidence or "")

        if evidence and score >= partial_threshold and overlap >= 0.35 and _opposite_polarity(claim, evidence):
            verdict = Verdict.CONTRADICTED
        elif score >= supported_threshold and overlap >= 0.45:
            verdict = Verdict.SUPPORTED
        elif score >= partial_threshold and overlap >= 0.25:
            verdict = Verdict.PARTIALLY_SUPPORTED
        else:
            verdict = Verdict.NOT_SUPPORTED

        output.append(ClaimResult(claim=claim, verdict=verdict, evidence=evidence, score=score))

    supported = sum(item.verdict == Verdict.SUPPORTED for item in output)
    unsupported = sum(
        item.verdict in {Verdict.NOT_SUPPORTED, Verdict.CONTRADICTED} for item in output
    )
    coverage = round(100 * supported / len(output), 1) if output else 0.0
    answer_sentences = extract_claims(answer)
    missing = [
        fact
        for fact in references
        if not any(_token_overlap(fact, claim) >= 0.45 for claim in answer_sentences)
    ]
    return CheckResponse(
        results=output,
        coverage=coverage,
        supported_claims=supported,
        unsupported_claims=unsupported,
        missing_facts=missing,
    )

