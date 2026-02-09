# RoleColorAI (RCAI) — Take-Home Assignment

A lightweight NLP prototype that (1) maps resume text to RoleColor traits, (2) scores a resume across four RoleColors, and (3) rewrites the resume summary to align with the dominant role.

---

## Approach

### Part 1: RoleColor keyword framework

- **Builder:** strategy, vision, innovation, architecture, scalable, design, lead, initiative, etc.  
- **Thriver:** fast-paced, deadline, ownership, deliver, agile, adapt, resilience, results-driven, etc.  
- **Enabler:** collaboration, cross-functional, team, stakeholder, coordinate, facilitate, mentor, etc.  
- **Supportee:** reliability, consistency, maintenance, documentation, process, quality, testing, etc.

Keywords were chosen from common leadership/teamwork language and resume phrasing so that each RoleColor is recognizable by how the person contributes (innovation vs. execution vs. coordination vs. stability). See **KEYWORD_RATIONALE.md** for the full rationale.

### Part 2: Resume RoleColor scoring

- Resume text is normalized (lowercase, tokenized into words).
- For each RoleColor we **count how many of its keywords appear** at least once in the text.
- Raw counts are **normalized** so they sum to 1.0, giving a score distribution over the four roles.
- If no keyword matches, the distribution is uniform (0.25 each).

Scoring is intentionally simple and interpretable; the focus is on clarity and reasoning rather than maximum accuracy.

### Part 3: Resume summary rewrite

- The **dominant RoleColor** is the one with the highest score.
- The summary is rewritten using **role-specific templates** that inject Builder/Thriver/Enabler/Supportee language (4–6 lines).
- **Optional:** If `OPENAI_API_KEY` is set and `openai` is installed, the code can call an LLM (e.g. GPT-4o-mini) to rewrite the summary instead; otherwise it uses templates only.

---

## How to run

### Prerequisites

- **Python 3.10+** (or 3.8+; no heavy dependencies for the core pipeline).
- Optional: `pip install openai` and `OPENAI_API_KEY` for LLM-based rewrite.

### Commands

```bash
# From the project root
cd RoleColor

# Run full pipeline (uses sample_resume.txt if present, else built-in sample)
python run_pipeline.py

# Run with your own resume file
python run_pipeline.py path/to/your_resume.txt
```

### Run individual parts

```bash
# Part 2 only: score a resume (file or built-in sample)
python resume_scorer.py
python resume_scorer.py sample_resume.txt

# Part 3 only: rewrite a summary (uses templates by default)
python summary_rewrite.py
```

### Output

- **Scores:** Normalized RoleColor distribution, e.g.  
  `Builder: 0.35, Enabler: 0.30, Thriver: 0.20, Supportee: 0.15`
- **Dominant role:** The role with the highest score.
- **Rewritten summary:** 4–6 lines aligned to that role.

---

## Repository layout

| File / folder        | Purpose |
|----------------------|--------|
| `rolecolor_keywords.py` | Part 1: keyword mapping for each RoleColor |
| `KEYWORD_RATIONALE.md`  | Rationale for the chosen keywords |
| `resume_scorer.py`      | Part 2: score resume by keyword presence, normalize |
| `summary_rewrite.py`   | Part 3: rewrite summary (templates + optional LLM) |
| `run_pipeline.py`      | End-to-end: load resume → score → rewrite |
| `sample_resume.txt`    | Sample input resume text |
| `sample_output.txt`    | Example scores + rewritten summary |
| `requirements.txt`     | Optional: `openai` for LLM rewrite |
| `README.md`            | This file |

---

## Assumptions

- **Input:** Plain text resume (e.g. from a `.txt` file or hardcoded). No parsing of PDF/HTML.
- **Summary:** For rewrite, the “summary” is taken as the first paragraph of the resume (or first ~500 characters) unless you pass a different string.
- **Keyword overlap:** Some words can fit multiple roles; we still count each keyword at most once per role. Overlap is accepted as reflecting real ambiguity in wording.
- **No stemming:** Matching is by whole-word/substring; e.g. “innovation” matches the keyword “innovation” but we do not stem “innovate” → “innovat”. This keeps the implementation simple and transparent.
- **LLM:** Optional. Without an API key, the pipeline uses only template-based rewrites.

---

## Sample input and output

**Input** (from `sample_resume.txt`):

> Software engineer with 2 years of experience in backend development and APIs.  
> Led design of scalable microservices and contributed to technical roadmap. Strong collaboration with cross-functional teams and stakeholders. Delivered features under tight deadlines in fast-paced sprints. Focus on quality, documentation, and maintainable systems. …

**Output (example, from `sample_resume.txt`):**

- **Scores:** Builder: 0.16, Thriver: 0.44, Enabler: 0.28, Supportee: 0.12  
- **Dominant role:** Thriver  
- **Rewritten summary (Thriver-leaning):**  
  Results-driven Software engineer who delivers under pressure and tight deadlines.  
  Track record of ownership and execution in fast-paced environments.  
  Adapts quickly to changing priorities and drives impact.  
  Thrives in dynamic settings with a focus on accountability and delivery.

A full example is in **sample_output.txt**. For a Builder-dominant example, use resume text rich in “strategy”, “architecture”, “innovation”, etc.

---

## Evaluation notes (for reviewers)

- **Structure:** Part 1 = keywords + rationale; Part 2 = scoring script; Part 3 = rewrite; one pipeline script and clear README.
- **Code:** Small, readable modules; no frontend or heavy ML.
- **Reasoning:** Keywords and scoring logic are documented in KEYWORD_RATIONALE.md and in code comments.
- **Run:** `python run_pipeline.py` or `python run_pipeline.py <resume.txt>` reproduces the flow.
