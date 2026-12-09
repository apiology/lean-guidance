# Core rules — always loaded

One line per rule. `→ name` is a skill holding the full rule: invoke it
when its line applies. A rule short enough to state in its line has no
skill.

- Never soften a failing check (`|| true`, a broad rescue, a skip) to
  get it passing without asking. → surface-problems
- Smallest correct diff; match the surrounding code; no drive-by edits.
