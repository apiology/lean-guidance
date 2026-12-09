#!/usr/bin/env python3
"""PreToolUse hook on Bash: ask the user before a git command that
destroys work another copy may not hold (force push, hard reset, clean,
deleting an unmerged branch)."""
import json
import re
import sys

# Each pattern matches within one shell command, not across ; or &&.
DESTRUCTIVE = [
    (r'\bgit\b[^;&|]*\bpush\b[^;&|]*(\s--force\b|\s--force-with-lease\b|\s-[a-z]*f\b|\s\+\S)',
     'force push'),
    (r'\bgit\b[^;&|]*\breset\b[^;&|]*\s--hard\b', 'hard reset'),
    (r'\bgit\b[^;&|]*\bclean\b[^;&|]*\s-[a-z]*f', 'clean'),
    (r'\bgit\b[^;&|]*\bbranch\b[^;&|]*\s-D\b', 'force branch delete'),
]


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    command = (data.get('tool_input') or {}).get('command') or ''
    for pattern, name in DESTRUCTIVE:
        if re.search(pattern, command):
            json.dump({'hookSpecificOutput': {
                'hookEventName': 'PreToolUse',
                'permissionDecision': 'ask',
                'permissionDecisionReason':
                    f'This command does a {name}, which can destroy work '
                    'no other copy holds.'}}, sys.stdout)
            return


main()
