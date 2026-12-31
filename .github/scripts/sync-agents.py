#!/usr/bin/env python3
# Purpose: Put the shared rules of therepos/.github into a repo's AGENTS.md
# =============================================================================
# Usage:
#   python3 sync-agents.py <master AGENTS.md> [repo folder]   replace the shared block; add what is missing
# =============================================================================

import os
import re
import sys

BEGIN = re.compile(r'<!-- BEGIN shared\b.*-->')
END = '<!-- END shared -->'


def block_of(lines, name):
    """The lines from the BEGIN marker to the END marker, or None when the file has no block."""
    start = [i for i, s in enumerate(lines) if BEGIN.fullmatch(s.strip())]
    end = [i for i, s in enumerate(lines) if s.strip() == END]
    if not start and not end:
        return None
    if len(start) != 1 or len(end) != 1 or end[0] < start[0]:
        sys.exit(f'{name}: needs one BEGIN shared line and one END shared line after it')
    return start[0], end[0]


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit('Usage: sync-agents.py <master AGENTS.md> [repo folder]')
    repo = sys.argv[2] if len(sys.argv) == 3 else '.'
    with open(sys.argv[1], encoding='utf-8') as fh:
        master = fh.read().split('\n')
    found = block_of(master, sys.argv[1])
    if not found:
        sys.exit(f'{sys.argv[1]}: no shared block')
    shared = master[found[0]:found[1] + 1]
    if len(shared) < 5:
        sys.exit(f'{sys.argv[1]}: the shared block is empty')

    path = os.path.join(repo, 'AGENTS.md')
    if os.path.exists(path):
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
    else:
        text = '# Agent rules\n'
    lines = text.rstrip('\n').split('\n')
    # The title used to be "# Agent instructions": rename it wherever it is still there.
    if lines and lines[0].strip() == '# Agent instructions':
        lines[0] = '# Agent rules'
    here = block_of(lines, path)
    if here:
        lines[here[0]:here[1] + 1] = shared
    else:
        # Under the intro: before the first "## " heading, or at the end when there is none.
        at = next((i for i, s in enumerate(lines) if s.startswith('## ')), len(lines))
        head = lines[:at]
        while head and not head[-1].strip():
            head.pop()
        tail = lines[at:]
        lines = head + [''] + shared + ([''] + tail if tail else [])
    new = '\n'.join(lines) + '\n'
    if new != text:
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(new)
        print('AGENTS.md: shared rules updated')

    claude = os.path.join(repo, 'CLAUDE.md')
    if not os.path.exists(claude):
        with open(claude, 'w', encoding='utf-8') as fh:
            fh.write('@AGENTS.md\n')
        print('CLAUDE.md: added')


main()
