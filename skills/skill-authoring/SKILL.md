---
name: skill-authoring
description: "Before editing a skill, rule or CLAUDE.md, or a mistake guidance caused: where a rule goes, how long, how to test the change."
---

# Changing guidance

- **One change per branch.** Branch from `main` for each change, so
  each is tested and judged on its own.
- **Edit before adding.** Search `CLAUDE.md`, the rules files and skills
  for the topic and edit what covers it. An exception or extension
  goes into the rule it changes, never a new entry beside it.
- **Generalize from the user's reason, not their wording.** Before
  saving, test the rule against their earlier decisions; if it would
  overturn one, ask instead.
- **New skill or rule, or a changed description:** first read
  `new-skill.md` beside this file.
- **Keep a skill body under 3,000 chars**; longer reference goes in a
  linked file the skill names.
- **State the rule as true now.** No origin story, dated incident or
  changelog; that goes in the commit message. Replace wrong guidance;
  never add a line saying it is superseded.
- **Every rule names its situation and action in plain words.** After
  compressing, reread each line cold: if you cannot say when it
  applies, restore the situation or cut the rule.

## Testing a change

Unless the change is only spelling, comments or whitespace:

1. **Reproduce.** To fix a mistake, replay it on `main` first:
   `eval` beside this file, as `eval --base main evals/<case>.yml`
   from your guidance repo, with the prompt that came
   just before the mistake. If no run reproduces it, ask to drop the
   change.
2. **Check size.** Run `overcommit --run`. Over a limit, cut filler
   anywhere in the skill while every sentence keeps its meaning.
3. **Replay the fix.** The mistake's case, 3 runs, plus two cases the
   change covers that its wording does not restate, 1 run each. All
   must do what the change intends. If no run invokes the skill, fix
   the rules line that points at it next. After each edit, redo steps 2-3.
4. **Independent review.** A fresh agent, given the `git diff` but not
   the intent, reports each item `reviewer-brief.md` lists. Fix the
   findings you agree with; if a fix changes behavior, redo 2-3.
5. **Ask for approval** as `approval-format.md` says, with no edit
   after the last check. Merge only on the user's yes.
