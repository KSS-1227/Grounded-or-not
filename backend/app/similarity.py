"""Local semantic similarity using sentence-transformers."""

from functools import lru_cache

MODEL_NAME = "sentence-transformers/paraphrase-MiniLM-L3-v2"


@lru_cache(maxsize=1)
def _load_model() -> object:
    """Load and cache the embedding model on first analysis request."""
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(MODEL_NAME)


def cosine_scores(query: str, candidates: list[str]) -> list[float]:
    """Return cosine similarity between one query and candidate sentences."""
    if not candidates:
        return []
    import numpy as np

    model = _load_model()
    vectors = model.encode([query, *candidates], normalize_embeddings=True)
    similarities = np.dot(vectors[1:], vectors[0])
    return [float(np.clip(value, 0.0, 1.0)) for value in similarities]

