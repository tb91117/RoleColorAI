"""
Part 3: Resume Summary Rewrite
=============================
Rewrites a resume summary to align with the dominant RoleColor.
Supports template-based rewrite and optional LLM (OpenAI).
"""

import os
from typing import Optional

from resume_scorer import get_dominant_role, score_resume


# ---------------------------------------------------------------------------
# Template-based rewrite: role-specific sentence starters and focus phrases
# that nudge the summary toward the dominant RoleColor (4–6 lines).
# ---------------------------------------------------------------------------

REWRITE_TEMPLATES = {
    "Builder": [
        "Strategic {role} with a strong focus on system architecture, scalable solutions, and long-term product thinking.",
        "Proven ability to design and build solutions that support growth and innovation.",
        "Drives technical vision and leads initiatives from concept to delivery.",
        "Comfortable owning roadmap and translating strategy into execution.",
    ],
    "Thriver": [
        "Results-driven {role} who delivers under pressure and tight deadlines.",
        "Track record of ownership and execution in fast-paced environments.",
        "Adapts quickly to changing priorities and drives impact.",
        "Thrives in dynamic settings with a focus on accountability and delivery.",
    ],
    "Enabler": [
        "Collaborative {role} who excels at cross-functional coordination and stakeholder alignment.",
        "Bridges technical and business teams to execute plans and unblock delivery.",
        "Strong focus on communication, partnership, and enabling team success.",
        "Facilitates consensus and keeps teams aligned and moving forward.",
    ],
    "Supportee": [
        "Reliable {role} with a focus on quality, consistency, and stable delivery.",
        "Ensures robust processes, documentation, and maintainable systems.",
        "Detail-oriented with a commitment to operational excellence.",
        "Prioritizes maintainability, testing, and long-term system health.",
    ],
}


def extract_role_title_from_summary(summary: str) -> str:
    """
    Heuristic: use first noun phrase as role (e.g. 'Software engineer').
    Fallback: 'professional'.
    """
    summary = summary.strip()
    if not summary:
        return "professional"
    # First sentence, first few words (e.g. "Software engineer with 2 years...")
    first_sentence = summary.split(".")[0].strip()
    words = first_sentence.split()
    if not words:
        return "professional"
    # Take first 1–3 words if they look like a title (no numbers)
    title_words = []
    for w in words:
        if w.isdigit() or w.lower() in ("with", "and", "in", "at"):
            break
        title_words.append(w)
        if len(title_words) >= 3:
            break
    return " ".join(title_words) if title_words else "professional"


def rewrite_summary_with_templates(
    summary: str, dominant_role: Optional[str] = None
) -> str:
    """
    Rewrite the resume summary to align with the dominant RoleColor using
    predefined templates. Produces 4–6 lines.
    """
    if dominant_role is None:
        scores = score_resume(summary)
        dominant_role = get_dominant_role(scores)

    template_lines = REWRITE_TEMPLATES.get(dominant_role, REWRITE_TEMPLATES["Builder"])
    role_title = extract_role_title_from_summary(summary)

    lines = [line.format(role=role_title) for line in template_lines]
    return "\n\n".join(lines)


def rewrite_summary_with_llm(
    summary: str, dominant_role: str, api_key: Optional[str] = None
) -> Optional[str]:
    """
    Optional: use OpenAI API to rewrite the summary in 4–6 lines
    aligned to the given RoleColor. Set OPENAI_API_KEY or pass api_key.
    """
    try:
        from openai import OpenAI
    except ImportError:
        return None

    key = api_key or os.environ.get("OPENAI_API_KEY")
    if not key:
        return None

    client = OpenAI(api_key=key)
    role_descriptions = {
        "Builder": "Drive innovation, vision, and strategy.",
        "Thriver": "Perform under pressure and adapt quickly.",
        "Enabler": "Connect people, execute plans, and bridge gaps.",
        "Supportee": "Ensure reliability, consistency, and stability.",
    }
    desc = role_descriptions.get(dominant_role, role_descriptions["Builder"])

    prompt = f"""Rewrite this resume summary in 4–6 lines so it clearly reflects the "{dominant_role}" role: {desc}

Original summary:
{summary}

Write only the rewritten summary, no preamble."""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200,
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return None


def rewrite_summary(
    summary: str,
    dominant_role: Optional[str] = None,
    use_llm: bool = False,
    api_key: Optional[str] = None,
) -> str:
    """
    Main entry: rewrite summary to the dominant RoleColor.
    If use_llm=True and OpenAI is configured, use LLM; otherwise use templates.
    """
    if dominant_role is None:
        scores = score_resume(summary)
        dominant_role = get_dominant_role(scores)

    if use_llm:
        llm_result = rewrite_summary_with_llm(summary, dominant_role, api_key)
        if llm_result:
            return llm_result

    return rewrite_summary_with_templates(summary, dominant_role)


if __name__ == "__main__":
    sample_summary = (
        "Software engineer with 2 years of experience in backend development and APIs."
    )
    scores = score_resume(sample_summary)
    dominant = get_dominant_role(scores)
    print("Dominant RoleColor:", dominant)
    print("\nRewritten summary (template-based):\n")
    print(rewrite_summary(sample_summary, dominant_role=dominant))
