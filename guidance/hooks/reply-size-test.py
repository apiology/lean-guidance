#!/usr/bin/env python3
"""Tests for reply-size.py: run `python3 reply-size-test.py`."""
import json
import os
import subprocess
import sys
import uuid

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reply-size.py')


def blocked(last, prompt_id=None):
    data = {'last_assistant_message': last,
            'prompt_id': prompt_id or str(uuid.uuid4())}
    out = subprocess.run([sys.executable, HOOK], input=json.dumps(data),
                         capture_output=True, text=True, check=True).stdout
    return bool(out.strip()) and json.loads(out).get('decision') == 'block'


SHORT = 'Answer\n\n' + 'word ' * 140
CASES = [
    ('long', 'Answer\n\n' + 'word ' * 151, True),
    ('short', SHORT, False),
    ('code blocks do not count', SHORT + '\n```\n' + 'cat ' * 100 + '\n```\n', False),
    ('an unclosed fence does not count', SHORT + '\n```\n' + 'cat ' * 100, False),
    ('indented code does not count', SHORT + '\n\n' + '    code line here\n' * 30, False),
    ('tables do not count', SHORT + '\n\n| a | b |\n|---|---|\n' + '| x y z | w |\n' * 30, False),
    ('nested list items count', SHORT + '\n\n- a\n' + '    - six words in a nested item\n' * 30, True),
    ('URLs do not count', SHORT + ' [a](https://example.com/a/b/c)' * 5, False),
]

failures = [name for name, last, want in CASES if blocked(last) != want]
pid = str(uuid.uuid4())
if [blocked('word ' * 200, pid) for _ in range(3)] != [True, True, False]:
    failures.append('blocks at most twice per prompt')

print('\n'.join(failures) if failures else 'ok')
sys.exit(1 if failures else 0)
