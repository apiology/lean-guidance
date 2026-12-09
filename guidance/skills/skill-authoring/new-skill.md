# Adding a skill or rule, or changing a description

- **Put it where it applies.** One repo: that repo's `.claude/skills/`.
  One language or file type: a skill with `paths:` globs matching only
  those files. All projects: `skills/<name>/SKILL.md` plus a one-line
  pointer in an always-loaded rules file.
- **The description is the trigger, at most 150 chars**: the situation
  and the action. It loads in every session's skill listing, so every
  character costs context.
- **Prose first; a hook is a fallback.** Add a hook, with a test
  beside it in `hooks/`, only when replays show prose cannot reliably
  get a rule followed, or to guard a severe action a script can
  reliably catch. A hook that fires often shows the user a reply, a
  rebuke and a retry, so fix the prose before reaching for one.
