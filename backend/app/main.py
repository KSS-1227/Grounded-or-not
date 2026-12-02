"""FastAPI application exposing the grounding checker."""

import logging
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.checker import check_grounding
from app.models import CheckRequest, CheckResponse

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

app = FastAPI(title="Grounded or Not API", version="1.0.0")
allowed_origins = [
    origin.strip()
    for origin in os.getenv("FRONTEND_ORIGIN", "http://localhost:3000").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/health")
def health() -> dict[str, str]:
    """Return process health without loading the ML model."""
    return {"status": "ok"}


@app.post("/api/check", response_model=CheckResponse)
def check(request: CheckRequest) -> CheckResponse:
    """Return claim-level verdicts for the submitted answer."""
    try:
        return check_grounding(request.reference, request.answer)
    except Exception as error:  # Model initialization and inference can fail.
        logger.exception("Grounding check failed")
        raise HTTPException(status_code=503, detail="Grounding model is unavailable") from error

