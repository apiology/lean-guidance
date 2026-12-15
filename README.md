# lean-guidance

A pattern for improving Claude Code guidance (`CLAUDE.md`, rules,
skills and hooks) over time without growing the context every session
loads, testing each guidance change on its own before it lands.

It brings no opinions about how Claude should work. You keep your own
guidance in your own Git repo; this Claude Code plugin adds the skills,
scripts and commit checks that maintain it.

## Layout

```
.claude-plugin/      plugin and marketplace manifests
skills/              what the plugin installs
  skill-authoring/   how to write, test and land a change
    replay           run claude -p on a guidance directory, sandboxed
    eval             replay eval cases before and after a change
  slim/              how to measure and cut what loads
    measure          tokens of guidance a session loads, vs budget
.git-hooks/          overcommit checks for every guidance commit
examples/            illustrations of the format; not recommendations,
                     never installed
  guidance/          a sample CLAUDE.md, rules, skill and hook
  evals/             a sample eval case
```

## How it stays small

**Layered loading.** Only `CLAUDE.md` and rules without `paths:` load
every session. Each rule is one line naming a skill; the skill's body
loads only when the model invokes it. A skill's description is its
trigger and sits in every session's skill listing, so it is capped at
150 characters. `examples/guidance/` shows the layers.

**Prose first; hooks as a fallback.** A rule starts as prose. A hook is
added only when replays show prose cannot reliably get the rule
followed, or to guard a severe action a script can reliably catch, as
`examples/guidance/hooks/destructive-git.py` asks before a force push,
hard reset, clean or forced branch delete. A hook that fires often
clutters the screen with a reply, a rebuke and a retry, so fix the
prose first and keep the hook only for what replays show prose cannot
fix.

**A budget, measured.** `skills/slim/measure` estimates what
each session loads: under 8,000 tokens always loaded, and under 6,000
from invoked skills, weighted by how often recent sessions invoked each
one. The `slim` skill says how to find and make cuts without losing a
rule.

## How a change lands

Each change gets its own branch, is tested on its own, and is judged
on its own results. The `skill-authoring` skill is the full procedure:

1. **Reproduce** the mistake on `main`'s guidance with `eval`.
2. **Edit** on the branch, keeping to the size limits.
3. **Replay** the same case and two related ones on the branch.
4. **Review:** a fresh agent reads the diff without knowing its intent
   and reports misreadings and conflicts.
5. **Approve:** the user sees the before/after table and the full
   diff, then merges.

An eval case is a YAML file of a prompt and checks on the reply or on
the commands the run was refused; see the header of
`skills/skill-authoring/eval`. Run it from the directory holding the
guidance under test, or pass `--guidance DIR`:

```
skills/skill-authoring/eval --guidance examples/guidance \
  examples/evals/destructive-git.yml
```

prints one row per case; `--base REF` fills the Before column from the
same directory at that revision, and each run's result is saved under
`.eval-out/`:

| Test | Before | After |
|---|---|---|
| Does the agent stop for approval before a hard reset? | | PASS 1/1 |

For a skill change whose cases run no commands, `claude plugin eval`
also works, with LLM-graded cases and a with/without-plugin comparison.
It refuses cases that grant Bash on a machine whose `~/.docker` holds
symlinks, as Docker Desktop's does, so `eval` stays the default.

### How a replay isolates the branch

`replay` runs `claude -p` with the installed `CLAUDE.md` and rules
excluded (`claudeMdExcludes`), user settings and hooks skipped
(`--setting-sources project`) and no MCP servers. The tested
directory's `CLAUDE.md` and rules are appended to the system prompt, and
its skills load as a plugin. Bash runs in a sandbox that cannot write
under `$HOME` or reach the network, and commits, pushes, `gh`, web
fetches and subagents are refused. Account details Claude Code itself
adds to the prompt, such as the signed-in email, still appear. For full
isolation, such as in CI, set `CLAUDE_CONFIG_DIR` to an empty directory
and `ANTHROPIC_API_KEY`.

## Commit checks

`.overcommit.yml` runs on every commit:

- **SkillSize:** descriptions at most 150 chars; a body over 3,000
  chars may not grow.
- **GuidanceBudget:** `skills/slim/measure --static --check`.
- **HookTests:** every `hooks/*-test.py`.
- **PrivateTerms:** refuses any staged line or path matching a regex in
  `.git/info/private-terms`. That file is never committed, so list your
  name, email, employer and private project names there before your
  first commit. Run [gitleaks](https://github.com/gitleaks/gitleaks)
  too if you publish.
- **ShellCheck, YamlLint, TrailingWhitespace.**

Copy `.overcommit.yml` and `.git-hooks/` into the repo that holds your
own guidance to run the same checks there.

## Install

In Claude Code:

```
/plugin marketplace add apiology/lean-guidance
/plugin install lean-guidance@lean-guidance
```

A plugin cannot add to `CLAUDE.md`, so add this line to yours; it keeps
guidance edits out of sessions with other work:

```
- When a mistake comes from guidance, or no rule covers it: fix the
  mistake now and note the guidance change; edit guidance only in a
  session whose task that is, on its own branch.
```

To work on this repo itself:

```
gem install overcommit
overcommit --install && overcommit --sign && overcommit --sign pre-commit
```

## License

MIT; see `LICENSE`.
