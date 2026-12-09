#!/usr/bin/env python3
"""Stop hook: block a reply over 150 words outside code blocks and tables.

CLAUDE.md asks for replies of at most 150 words; this hook enforces it.
It blocks at most twice per prompt, so a reply that must be long (one
the user asked to see whole) is never trapped.
"""
import json
import os
import re
import sys
import tempfile

LIMIT = 150
BLOCKS = 2
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})')
# indented code, but not an indented list item
CODE = re.compile(r'^(    |\t)(?!\s*([-*+]|\d+[.)])\s)')
# a table row has a | outside inline code
TABLE = re.compile(r'^[^`]*\|')


def words(msg):
    """Words outside code blocks and tables; a link's URL is no word."""
    count, fence = 0, None
    for line in msg.splitlines():
        m = FENCE.match(line)
        if m and fence is None:
            fence = m.group(1)
            continue
        # a closing fence is the same character, at least as long, bare
        if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) \
                and not line.strip().strip(fence[0]):
            fence = None
            continue
        if fence or CODE.match(line) or TABLE.match(line):
            continue
        count += len(re.sub(r'\]\([^)\s]*\)', ']', line).split())
    return count


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)

    n = words(data.get('last_assistant_message') or '')
    prompt_id = data.get('prompt_id')
    if n <= LIMIT or not prompt_id:
        sys.exit(0)

    marker = os.path.join(tempfile.gettempdir(),
                          f"claude-reply-size-{prompt_id}")
    try:
        with open(marker) as f:
            blocks = len(f.read())
    except OSError:
        blocks = 0
    if blocks >= BLOCKS:
        sys.exit(0)
    with open(marker, 'a') as f:
        f.write('x')

    reason = (
        f"This reply is {n} words outside code blocks and tables, over "
        f"{LIMIT}. Cut each line the user does not need. If it is still "
        "over, send only the part that matters most and hold the rest "
        "for later replies. If the user asked to see this message whole, "
        "reply only `Hook: shown whole`.")
    json.dump({"decision": "block", "reason": reason}, sys.stdout)


main()
