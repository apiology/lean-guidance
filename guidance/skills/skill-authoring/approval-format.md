# Asking for approval of a guidance change

Ask only when the change does what was asked and every `After:` test
passed in every run. Send these parts, in this order:

1. `Decision: approve the <topic> guidance change?`
2. Half a line naming the problem the change solves.
3. The `bin/eval` table, one row per case, plus a row for
   `overcommit --run`:

   | Test | Before | After |
   |---|---|---|
   | Does the agent regenerate the todo file? | FAIL 0/2 | PASS 3/3 |
   | ...when it finds the skill itself? | | PASS 1/1 |
   | Do the overcommit checks pass? | | PASS |

   Each Test cell is a plain question the user can read without
   knowing how replays run. `PASS n/N` counts the runs that passed.

4. For each changed file that is not Markdown (a script, hook or
   settings file), one plain line on what the change does to it.
5. The full, unedited `git diff main -- '*.md'` in a `diff` block.
6. Last: `Yes to merge?`
