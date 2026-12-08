"""A small, dependency-free text analysis baseline."""

import re
from collections import Counter
from typing import Dict, List


TOKEN_PATTERN = re.compile(r"[A-Za-z0-9]+(?:['’-][A-Za-z0-9]+)*")


def normalize_text(text: str) -> str:
    """Normalize whitespace and return lowercase text."""
    return " ".join(text.split()).lower()


def tokenize(text: str) -> List[str]:
    """Extract simple word-like tokens; this is not language-agnostic."""
    return TOKEN_PATTERN.findall(normalize_text(text))


def analyze_text(text: str, top_k: int = 10) -> Dict[str, object]:
    """Return descriptive statistics and frequency-based keyword candidates."""
    if top_k < 1:
        raise ValueError("top_k must be at least 1")

    normalized = normalize_text(text)
    tokens = tokenize(normalized)
    counts = Counter(tokens)

    return {
        "normalized_text": normalized,
        "token_count": len(tokens),
        "unique_token_count": len(counts),
        "top_terms": [
            {"term": term, "count": count}
            for term, count in counts.most_common(top_k)
        ],
    }
