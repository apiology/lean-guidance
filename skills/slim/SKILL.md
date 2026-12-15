---
name: slim
description: "/slim, or measuring or cutting the guidance a session loads: find what to cut and cut it without losing a rule."
---

# Slim: keep guidance inside its context budget

## 1. Measure

Run `measure` beside this file from the directory holding your
guidance (`CLAUDE.md`, `rules/`, `skills/`). It estimates tokens (chars / 4) for each part of the
guidance a session loads, weighting what loads only sometimes by how
often it did in recent sessions.

| Budget | Target |
|---|---|
| Always loaded (everything but invoked skills) | < 8,000 tok |
| Invoked skills, per session | < 6,000 tok |

## 2. Diagnose

Name one pattern per finding, safest first:

1. **Narrative:** origin stories, dated incidents, changelog prose.
   Cut in place.
2. **Duplicate:** the same rule stated in two places.
3. **Misplaced:** guidance for one repo or language loaded globally.
   Scope it with `paths:` or move it to that repo.
4. **Procedure:** step-by-step instructions in an always-loaded file.
   Move them to a skill and leave a one-line pointer in an
   always-loaded rules file.
5. **Oversized:** a skill body over 3,000 chars. Split it into a short
   `SKILL.md` plus reference files.

## 3. Act

Make each cut on its own branch and test it as `skill-authoring` says,
then re-measure.

## Rules

- **Never cut content without confirming a copy exists** in a rule or
  skill still reachable by name.
- **Quality before savings.** A cut that keeps a rule from loading
  when it is needed is a regression. Replay a case the rule covers
  before counting the saving.
