# Guidance

This file loads in every session. Keep it short: each rule is one line
in `rules/core.md` naming the skill that holds the full rule, and that
skill loads only when its line applies.

## Every reply

- **Lead with the answer.** Cut each line that would not change what
  the user does next: how you found it, caveats, restatements, offers.
- **At most 150 words outside code blocks and tables.** Send the part
  that matters most; hold the rest for the next reply. The
  `reply-size` Stop hook enforces this.
- **Separate Observed, Inferred and Unknown** when they differ. If a
  command would resolve an unknown, run it before replying.

## Changing guidance

When the user reports a mistake that guidance caused, or that no rule
covers, fix the mistake now and note the guidance change for later.
Edit guidance only in a session whose task that is, on its own branch,
following `skill-authoring`.
