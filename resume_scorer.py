"""
Part 2: Resume RoleColor Scoring
================================
Scores plain resume text across all four RoleColors using keyword presence.
Outputs a normalized score distribution.
"""

import re
from typing import Optional

from rolecolor_keywords import ROLECOLOR_KEYWORDS


def normalize_text(text: str) -> str:
    """Lowercase and collapse whitespace for consistent matching."""
    return " ".join(text.lower().split())


def tokenize(text: str) -> set[str]:
    """
    Extract tokens: lowercase alphanumeric sequences (words).
    Keeps multi-word phrases by also storing normalized bigrams for compound terms.
    """
    normalized = normalize_text(text)
    # Words: consecutive letters/numbers
    words = set(re.findall(r"[a-z0-9]+", normalized))
    # Add full lowercased text for substring matching of phrases like "cross-functional"
    return words


def count_keyword_matches(text: str, keywords: list[str]) -> int:
    """
    Count how many of the keywords appear in the text (at least once).
    Uses normalized text and word-boundary-friendly matching for single words,
    and substring for multi-word keywords.
    """
    normalized = normalize_text(text)
    tokens = tokenize(text)
    count = 0
    for kw in keywords:
        kw_lower = kw.lower().strip()
        if not kw_lower:
            continue
        # Single word: match as whole token
        if " " not in kw_lower:
            if kw_lower in tokens:
                count += 1
            # also check as substring for stem-like matching (e.g. "innovat" in "innovation")
            elif kw_lower in normalized:
                count += 1
        else:
            # Phrase: check if phrase appears in normalized text
            if kw_lower in normalized:
                count += 1
    return count


def score_resume(text: str) -> dict[str, float]:
    """
    Score resume across all four RoleColors using keyword presence.
    Returns normalized score distribution (sum = 1.0).
    """
    raw_scores = {}
    for role, keywords in ROLECOLOR_KEYWORDS.items():
        raw_scores[role] = float(count_keyword_matches(text, keywords))

    total = sum(raw_scores.values())
    if total == 0:
        # No keyword hits: uniform distribution
        return {role: 0.25 for role in raw_scores}

    return {
        role: round(score / total, 2)
        for role, score in raw_scores.items()
    }


def print_score_distribution(scores: dict[str, float]) -> None:
    """Pretty-print the normalized score distribution."""
    for role, score in scores.items():
        print(f"{role}: {score:.2f}")
    print()
    print(f"(Sum: {sum(scores.values()):.2f})")


def load_resume_from_file(path: str) -> str:
    """Load resume text from a .txt file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def get_dominant_role(scores: dict[str, float]) -> str:
    """Return the RoleColor with the highest score."""
    return max(scores, key=scores.get)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        resume_path = sys.argv[1]
        text = load_resume_from_file(resume_path)
        print(f"Loaded resume from: {resume_path}\n")
    else:
        text = """
    Software engineer with 2 years of experience in backend development and APIs.
    Led design of scalable microservices. Strong collaboration with cross-functional
    teams. Delivered features under tight deadlines. Focus on quality and documentation.
    """
        print("Using built-in sample resume.\n")

    scores = score_resume(text)
    print("RoleColor score distribution:")
    print_score_distribution(scores)
    print(f"Dominant role: {get_dominant_role(scores)}")
