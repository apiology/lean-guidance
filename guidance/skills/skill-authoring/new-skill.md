# Adding a skill or rule, or changing a description

- **Put it where it applies.** One repo: that repo's `.claude/skills/`.
  One language or file type: a skill with `paths:` globs matching only
  those files. All projects: `skills/<name>/SKILL.md` plus a one-line
  pointer in `rules/core.md`.
- **The description is the trigger, at most 150 chars**: the situation
  and the action. It loads in every session's skill listing, so every
  character costs context.
- **A rule that a script can check becomes a hook.** Prose that keeps
  failing is a sign the check belongs in `hooks/`, with a test beside
  it.
