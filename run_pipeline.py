"""
RoleColorAI pipeline: load resume → score RoleColors → rewrite summary.
Run with: python run_pipeline.py [path/to/resume.txt]
If no path given, uses sample_resume.txt or built-in sample.
"""

import sys
from pathlib import Path

from resume_scorer import (
    get_dominant_role,
    load_resume_from_file,
    print_score_distribution,
    score_resume,
)
from summary_rewrite import rewrite_summary


def main() -> None:
    if len(sys.argv) > 1:
        resume_path = sys.argv[1]
        if not Path(resume_path).exists():
            print(f"File not found: {resume_path}")
            sys.exit(1)
        text = load_resume_from_file(resume_path)
        print(f"Loaded resume from: {resume_path}\n")
    else:
        sample_path = Path(__file__).parent / "sample_resume.txt"
        if sample_path.exists():
            text = load_resume_from_file(str(sample_path))
            print(f"Loaded resume from: sample_resume.txt\n")
        else:
            text = """
Software engineer with 2 years of experience in backend development and APIs.
Led design of scalable microservices. Strong collaboration with cross-functional
teams. Delivered features under tight deadlines. Focus on quality and documentation.
Experience with system architecture and long-term technical roadmap.
"""
            print("Using built-in sample resume.\n")

    # Part 2: Score
    scores = score_resume(text)
    print("=== RoleColor score distribution ===")
    print_score_distribution(scores)
    dominant = get_dominant_role(scores)
    print(f"Dominant role: {dominant}\n")

    # Part 3: Rewrite summary (use first paragraph or first 2–3 sentences as summary)
    summary = text.strip().split("\n\n")[0].strip() or text[:500].strip()
    rewritten = rewrite_summary(summary, dominant_role=dominant)
    print("=== Original summary ===")
    print(summary)
    print("\n=== Rewritten summary (aligned to dominant RoleColor) ===")
    print(rewritten)


if __name__ == "__main__":
    main()
