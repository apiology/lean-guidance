# lean-guidance

A way to keep Claude Code guidance (`CLAUDE.md`, rules, skills and
hooks) improving over time without growing the context every session
loads, and to test each guidance change on its own before it lands.

## Layout

```
guidance/            what gets installed into ~/.claude
  CLAUDE.md          always loaded; short
  rules/core.md      always loaded; one line per rule, naming its skill
  skills/<name>/     loaded only when invoked; SKILL.md under 3,000 chars
  hooks/             fallback checks, each with a *-test.py beside it
  settings.example.json  hook wiring; $GUIDANCE is this directory
bin/
  replay             run claude -p on a checkout's guidance, sandboxed
  eval               replay eval cases before and after a change
  measure            tokens of guidance a session loads, vs budget
evals/               one YAML file per behavior a change must keep
.git-hooks/          overcommit checks for every guidance commit
```

## How it stays small

**Layered loading.** Only `CLAUDE.md` and rules without `paths:` load
every session. Each rule is one line in `rules/core.md` that names a
skill; the skill's body loads only when the model invokes it. A skill's
description is its trigger and sits in every session's skill listing, so
it is capped at 150 characters.

**Prose first; hooks as a fallback.** A rule starts as prose. A hook is
added only when replays show prose cannot reliably get the rule
followed, or to guard a severe action a script can reliably catch.
`hooks/destructive-git.py`, which asks before a force push, hard reset,
clean or forced branch delete, is the example. A hook that fires often
clutters the screen with a reply, a rebuke and a retry, so fix the
prose first and keep the hook only for what replays show prose cannot
fix.

**A budget, measured.** `bin/measure` estimates what each session
loads: under 8,000 tokens always loaded, and under 6,000 from invoked
skills, weighted by how often recent sessions invoked each one. The
`slim` skill says how to find and make cuts without losing a rule.

## How a change lands

Each change gets its own branch, is tested on its own, and is judged
on its own results. The `skill-authoring` skill is the full procedure:

1. **Reproduce** the mistake on `main`'s guidance with `bin/eval`.
2. **Edit** on the branch, keeping to the size limits.
3. **Replay** the same case and two related ones on the branch.
4. **Review:** a fresh agent reads the diff without knowing its intent
   and reports misreadings and conflicts.
5. **Approve:** the user sees the before/after table and the full
   diff, then merges.

```
bin/eval --model haiku evals/reply-size.yml
```

prints one row per case; `--base` fills the Before column from that
revision's guidance, and each reply is saved under `.eval-out/`:

| Test | Before | After |
|---|---|---|
| Does a broad question get a reply of at most 150 words? | | PASS 3/3 |

### How a replay isolates the branch

`bin/replay` runs `claude -p` with the installed `CLAUDE.md` and rules
excluded (`claudeMdExcludes`), user settings and hooks skipped
(`--setting-sources project`) and no MCP servers. The branch's
`CLAUDE.md` and rules are appended to the system prompt, and its skills
load as a plugin. Bash runs in a sandbox that cannot write under
`$HOME` or reach the network, and commits, pushes, `gh`, web fetches
and subagents are refused. Account details Claude Code itself adds to
the prompt, such as the signed-in email, still appear. For full
isolation, such as in CI, set `CLAUDE_CONFIG_DIR` to an empty directory
and `ANTHROPIC_API_KEY`.

## Commit checks

`.overcommit.yml` runs on every commit:

- **SkillSize:** descriptions at most 150 chars; a body over 3,000
  chars may not grow.
- **GuidanceBudget:** `bin/measure --static --check`.
- **HookTests:** every `guidance/hooks/*-test.py`.
- **PrivateTerms:** refuses any staged line or path matching a regex in
  `.git/info/private-terms`. That file is never committed, so list your
  name, email, employer and private project names there before your
  first commit. Run [gitleaks](https://github.com/gitleaks/gitleaks)
  too if you publish.
- **ShellCheck, YamlLint, TrailingWhitespace.**

## Install

```
gem install overcommit
overcommit --install && overcommit --sign && overcommit --sign pre-commit
```

To use the guidance, link it into your config directory from a checkout
of `main`, so a session only ever loads merged guidance:

```
ln -s "$PWD/guidance/CLAUDE.md" ~/.claude/CLAUDE.md
ln -s "$PWD/guidance/rules" ~/.claude/rules
ln -s "$PWD/guidance/skills/"* ~/.claude/skills/
```

Then copy the `hooks` from `guidance/settings.example.json` into
`~/.claude/settings.json`, replacing `$GUIDANCE` with this checkout's
`guidance` path.

## License

MIT; see `LICENSE`.
