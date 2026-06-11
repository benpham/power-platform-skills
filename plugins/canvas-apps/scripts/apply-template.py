#!/usr/bin/env python3
"""
apply-template.py — Apply substitutions to a screen template and write the result.

Reads a template file containing __TOKEN__ placeholders, substitutes the values
provided on stdin (as JSON), strips the leading documentation comment block,
and writes the result to the output path. This is the mechanical step that
turns a tokenized template into a valid .pa.yaml file.

Usage:
    apply-template.py <template_path> <output_path>

Stdin: JSON object mapping token names (without underscores) to substitution values.
       Values are inserted verbatim — do not URL-encode or escape.

Example:
    echo '{"SCREEN_NAME":"DashScreen","SCREEN_PREFIX":"DSH",...}' | \\
        apply-template.py templates/screens/dashboard.pa.yaml DashScreen.pa.yaml

Exit codes:
    0   Success
    1   Bad arguments or unreadable template
    2   Invalid JSON on stdin
    3   Unsubstituted tokens remain in output (missing values in input)
"""

import json
import re
import sys
from pathlib import Path


TOKEN_RE = re.compile(r'__([A-Z][A-Z0-9_]*)__')


def strip_leading_comments(text: str) -> str:
    """
    Remove the leading documentation comment block at the top of a template
    (lines starting with ##). The block ends at the first non-comment, non-blank
    line. Comments inside the YAML body are preserved.
    """
    lines = text.split('\n')
    end = 0
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped == '' or stripped.startswith('##'):
            end = i + 1
            continue
        break
    # Also skip a single blank line that typically follows the comment block
    while end < len(lines) and lines[end].strip() == '':
        end += 1
    return '\n'.join(lines[end:])


def apply_substitutions(text: str, subs: dict) -> str:
    """Replace every __TOKEN__ occurrence with subs[TOKEN]."""
    def replace(match):
        token = match.group(1)
        if token not in subs:
            return match.group(0)  # leave unsubstituted; caller will detect
        return str(subs[token])
    return TOKEN_RE.sub(replace, text)


def find_unsubstituted(text: str) -> list:
    """Return distinct token names still present in the text."""
    return sorted(set(TOKEN_RE.findall(text)))


def main():
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        sys.exit(1)

    template_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not template_path.is_file():
        print(f'Error: template not found: {template_path}', file=sys.stderr)
        sys.exit(1)

    try:
        subs = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f'Error: invalid JSON on stdin: {e}', file=sys.stderr)
        sys.exit(2)

    if not isinstance(subs, dict):
        print('Error: stdin JSON must be an object/dict', file=sys.stderr)
        sys.exit(2)

    template = template_path.read_text(encoding='utf-8')
    body = strip_leading_comments(template)
    substituted = apply_substitutions(body, subs)

    leftover = find_unsubstituted(substituted)
    if leftover:
        print(f'Error: unsubstituted tokens remain: {leftover}', file=sys.stderr)
        print('Provide values for all tokens listed in the template header.', file=sys.stderr)
        sys.exit(3)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(substituted, encoding='utf-8')
    print(f'Wrote {output_path} ({len(substituted.splitlines())} lines, {len(subs)} substitutions)')


if __name__ == '__main__':
    main()
