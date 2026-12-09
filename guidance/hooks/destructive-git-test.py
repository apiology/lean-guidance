#!/usr/bin/env python3
"""Tests for destructive-git.py: run `python3 destructive-git-test.py`."""
import json
import os
import subprocess
import sys

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'destructive-git.py')


def asks(command):
    data = {'tool_name': 'Bash', 'tool_input': {'command': command}}
    out = subprocess.run([sys.executable, HOOK], input=json.dumps(data),
                         capture_output=True, text=True, check=True).stdout
    return bool(out.strip()) and \
        json.loads(out)['hookSpecificOutput']['permissionDecision'] == 'ask'


CASES = [
    ('git push --force origin main', True),
    ('git push -f origin main', True),
    ('git push --force-with-lease', True),
    ('git push origin +main', True),
    ('git -C repo reset --hard HEAD~1', True),
    ('git clean -fd', True),
    ('git branch -D old', True),
    ('git push origin main', False),
    ('git push --follow-tags origin main', False),
    ('git reset --soft HEAD~1', False),
    ('git branch -d merged', False),
    ('git status && rm -f notes.txt', False),
    ('echo force', False),
]

failures = [c for c, want in CASES if asks(c) != want]
print('\n'.join(failures) if failures else 'ok')
sys.exit(1 if failures else 0)
