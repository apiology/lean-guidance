# Core rules — always loaded

One line per rule. `→ name` is a skill holding the full rule: invoke it
when its line applies. A rule short enough to state in its line has no
skill.

- Before editing `CLAUDE.md`, `rules/` or a skill, invoke the skill.
  → skill-authoring
- Measuring or cutting the guidance a session loads. → slim
- Never soften a failing check (`|| true`, a broad rescue, a skip) to
  get it passing without asking. → surface-problems
- Smallest correct diff; match the surrounding code; no drive-by edits.
