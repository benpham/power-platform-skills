#!/usr/bin/env python3
"""
fix-canvas-yaml.py — Post-generation structural fixup for Canvas App .pa.yaml files.

LLMs reliably miss two categories of properties in generated Canvas App YAML:
  1. BorderStyle: =BorderStyle.None on GroupContainers (causes visible | separators)
  2. Width/ShowScrollbar/BorderStyle/BorderThickness on Gallery controls
  3. LayoutOverflowY: Scroll on containers that wrap a Gallery (causes phantom
     scrollbar strips overlaid on every gallery row)

This script adds/removes them deterministically after generation, before compilation.
Safe to run multiple times — skips properties that are already present.

Usage:
    python3 fix-canvas-yaml.py <directory>   # fixes all *.pa.yaml in directory
    python3 fix-canvas-yaml.py <file.pa.yaml> # fixes a single file
"""

import re
import sys
from collections import defaultdict
from pathlib import Path


# Properties to ensure on each control type.
# Each entry is (prop_name, prop_value).
REQUIRED_PROPERTIES = {
    'GroupContainer': [
        ('BorderStyle', '=BorderStyle.None'),
    ],
    'Gallery': [
        ('Width', '=Parent.Width'),
        ('ShowScrollbar', '=false'),
        ('BorderStyle', '=BorderStyle.None'),
        ('BorderThickness', '=0'),
    ],
}


def find_properties_line(lines, control_idx):
    """
    Given the index of a 'Control: X' line, return the index of the
    following 'Properties:' line at the same indentation level, or None.
    """
    base_indent = len(lines[control_idx]) - len(lines[control_idx].lstrip())

    for j in range(control_idx + 1, min(control_idx + 10, len(lines))):
        jl = lines[j]
        if not jl.strip():
            continue
        jl_indent = len(jl) - len(jl.lstrip())

        if jl_indent == base_indent and jl.strip() == 'Properties:':
            return j
        if jl_indent < base_indent:
            break  # left the control block

    return None


def has_property(lines, properties_idx, prop_name):
    """
    Return True if prop_name exists in the Properties block starting at
    properties_idx. Stops scanning when indentation drops back to the
    Properties: line's own indentation level (i.e. we've left the block).
    """
    props_line_indent = len(lines[properties_idx]) - len(lines[properties_idx].lstrip())
    # Property keys sit two spaces deeper than Properties:
    expected_indent = props_line_indent + 2

    for k in range(properties_idx + 1, len(lines)):
        kl = lines[k]
        if not kl.strip():
            continue
        kl_indent = len(kl) - len(kl.lstrip())

        if kl_indent <= props_line_indent:
            break  # left the Properties block

        # Only match at the direct property key indent level
        if kl_indent == expected_indent and kl.strip().startswith(prop_name + ':'):
            return True

    return False


def find_gallery_scroll_lines_to_delete(lines):
    """
    Find LayoutOverflowY: =LayoutOverflow.Scroll lines that are on containers
    which have a Gallery control among their descendants. Returns a set of line
    indices to delete.

    Gallery controls scroll themselves. Wrapping them in a Scroll container
    produces a phantom scrollbar track rendered as a gray '|' strip on every row.
    """
    lines_to_delete = set()

    for i, line in enumerate(lines):
        if 'LayoutOverflowY: =LayoutOverflow.Scroll' not in line:
            continue

        prop_indent = len(line) - len(line.lstrip())

        # Look forward within the container block for Control: Gallery.
        # The Properties: and Children: headers sit at prop_indent - 2.
        # Stop only when we drop BELOW that level (i.e. we've left the container).
        container_level = prop_indent - 2
        for j in range(i + 1, min(i + 400, len(lines))):
            jl = lines[j]
            if not jl.strip():
                continue
            jl_indent = len(jl) - len(jl.lstrip())

            if jl_indent < container_level:
                break  # left the container

            if re.match(r'^\s+Control:\s+Gallery\s*$', jl):
                lines_to_delete.add(i)
                break

    return lines_to_delete


def fix_file(filepath):
    """
    Apply all fixes to a single .pa.yaml file.
    Returns (changed: bool, num_fixes: int).
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.read().split('\n')

    # --- Pass 1: collect insertions ---
    # Collect insertions: {properties_line_idx: [line_text, ...]}
    insertions = defaultdict(list)

    for i, line in enumerate(lines):
        m = re.match(r'^(\s+)Control:\s+(\w+)\s*$', line)
        if not m:
            continue

        control_type = m.group(2)
        required = REQUIRED_PROPERTIES.get(control_type)
        if not required:
            continue

        props_idx = find_properties_line(lines, i)
        if props_idx is None:
            continue

        props_line_indent = len(lines[props_idx]) - len(lines[props_idx].lstrip())
        key_indent = ' ' * (props_line_indent + 2)

        for prop_name, prop_value in required:
            if not has_property(lines, props_idx, prop_name):
                insertions[props_idx].append(key_indent + prop_name + ': ' + prop_value)

    # --- Pass 2: collect deletions ---
    lines_to_delete = find_gallery_scroll_lines_to_delete(lines)

    if not insertions and not lines_to_delete:
        return False, 0

    total_fixes = sum(len(v) for v in insertions.values()) + len(lines_to_delete)

    # Apply insertions from bottom to top so earlier indices stay valid.
    # Must do deletions first (adjust indices) or process together bottom-to-top.
    # Build a combined set of operations sorted by descending line index.

    # Delete lines (mark as None, then filter)
    for idx in lines_to_delete:
        lines[idx] = None  # mark for deletion

    # Apply insertions (from bottom to top, using original indices — but deletions
    # above may have shifted things; since we only delete single lines and insert
    # after Properties: lines which are always above Gallery lines, process
    # insertions from bottom to top before removing None entries).
    for props_idx in sorted(insertions.keys(), reverse=True):
        # Re-map props_idx: count how many deletions occurred at or before props_idx
        # Since deleted lines are marked None, adjust insertion point.
        actual_idx = props_idx
        for line_text in reversed(insertions[props_idx]):
            lines.insert(actual_idx + 1, line_text)

    # Remove deleted lines
    lines = [l for l in lines if l is not None]

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    return True, total_fixes


def main():
    if len(sys.argv) < 2:
        print('Usage: fix-canvas-yaml.py <directory-or-file.pa.yaml>')
        sys.exit(1)

    target = Path(sys.argv[1])

    if target.is_file():
        files = [target]
    elif target.is_dir():
        files = sorted(target.glob('*.pa.yaml'))
    else:
        print(f'Error: {target} does not exist')
        sys.exit(1)

    if not files:
        print('No .pa.yaml files found.')
        sys.exit(0)

    total_fixes = 0
    for filepath in files:
        changed, n = fix_file(filepath)
        if changed:
            print(f'  fixed {n:2d} {"property" if n == 1 else "properties"}  {filepath.name}')
            total_fixes += n
        else:
            print(f'  ok              {filepath.name}')

    if total_fixes:
        print(f'\n{total_fixes} fix{"es" if total_fixes != 1 else ""} applied.')
    else:
        print('\nNo fixes needed.')


if __name__ == '__main__':
    main()
