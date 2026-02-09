# RoleColor Keyword Framework — Rationale

## How the keywords were chosen

Keywords are aligned to how each RoleColor contributes to a team, using common leadership/teamwork language and resume phrasing.

---

### Builder — *Drive innovation, vision, and strategy*

- **Strategy / vision / roadmap / initiative** — Direction-setting and ownership of “what we build.”
- **Innovation / architecture / design / scalable / transform** — Creating new systems and scaling them.
- **Build / create / develop / pioneer / launch** — Action words associated with bringing new things to life.
- **Technical direction / system design / long-term** — Senior/architect-level, future-oriented contribution.

*Why:* Builders are identified by language that signals they shape the product or system rather than only maintain or execute others’ plans.

---

### Thriver — *Perform under pressure and adapt quickly*

- **Fast-paced / deadline / agile / sprint** — Time and delivery pressure.
- **Ownership / deliver / execute / accountability** — Personal responsibility for outcomes.
- **Adapt / resilience / dynamic / prioritization** — Handling change and uncertainty.
- **Results-driven / impact / driven / critical / urgent** — Outcome and performance focus.

*Why:* Thrivers are identified by language that emphasizes delivery under constraints, ownership, and adaptability.

---

### Enabler — *Connect people, execute plans, and bridge gaps*

- **Collaboration / cross-functional / team / stakeholder** — Working across groups.
- **Coordinate / facilitate / align / bridge** — Organizing people and plans.
- **Communication / partner / mentor / support** — Helping others succeed.
- **Integrate / liaison / consensus / negotiate** — Connecting and resolving between parties.

*Why:* Enablers are identified by language that emphasizes coordination, communication, and making others effective.

---

### Supportee — *Ensure reliability, consistency, and stability*

- **Reliability / consistency / stability / maintenance** — Steady, ongoing operation.
- **Documentation / process / procedure / best practices** — Repeatable, clear ways of working.
- **Quality / testing / QA / compliance** — Standards and correctness.
- **Monitoring / uptime / security / backup** — Operational dependability.
- **Thorough / detail-oriented / accurate / dependable** — Personal traits associated with support roles.

*Why:* Supportees are identified by language that emphasizes process, quality, and dependable execution rather than novelty or high-change environments.

---

## Design choices

- **Overlap:** Some words (e.g. “support”, “deliver”) can fit multiple roles; they appear where they are most representative. Scoring uses simple presence counts, so overlap is acceptable and reflects real resume ambiguity.
- **Stemming:** The scoring script normalizes text (lowercase, optional stemming) so variants like “innovate”/“innovation” are treated consistently.
- **Size:** Each role has on the order of 20–30 keywords — enough for signal without being overly narrow.
