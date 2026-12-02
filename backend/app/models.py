"""Typed API and domain models."""

from enum import StrEnum

from pydantic import BaseModel, Field


class Verdict(StrEnum):
    """Possible grounding outcomes for an answer claim."""

    SUPPORTED = "SUPPORTED"
    PARTIALLY_SUPPORTED = "PARTIALLY_SUPPORTED"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    CONTRADICTED = "CONTRADICTED"


class CheckRequest(BaseModel):
    """Text submitted for grounding analysis."""

    reference: str = Field(min_length=1, max_length=100_000)
    answer: str = Field(min_length=1, max_length=20_000)


class ClaimResult(BaseModel):
    """Grounding verdict and best matching reference evidence."""

    claim: str
    verdict: Verdict
    evidence: str | None
    score: float = Field(ge=0, le=1)


class CheckResponse(BaseModel):
    """Full analysis result, including coverage and omitted facts."""

    results: list[ClaimResult]
    coverage: float
    supported_claims: int
    unsupported_claims: int
    missing_facts: list[str]

