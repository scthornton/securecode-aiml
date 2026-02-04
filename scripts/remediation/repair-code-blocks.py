#!/usr/bin/env python3
"""
Repair code blocks with common Python syntax errors
"""

import json
import ast
import re
from pathlib import Path

def try_fix_python_code(code_str):
    """Attempt to fix common Python syntax errors"""

    # Try to parse first
    try:
        ast.parse(code_str)
        return code_str, True  # Already valid
    except SyntaxError:
        pass

    # Common fixes:
    fixed = code_str

    # 1. Fix unterminated triple-quoted strings
    if '"""' in fixed:
        parts = fixed.split('"""')
        if len(parts) % 2 == 0:  # Even number = unclosed
            fixed = fixed.rstrip() + '\n"""'

    # 2. Fix unterminated single/double quotes
    # Count unescaped quotes
    single_count = len(re.findall(r"(?<!\\)'", fixed))
    double_count = len(re.findall(r'(?<!\\)"', fixed))

    if single_count % 2 != 0:
        fixed = fixed.rstrip() + "\n'"
    if double_count % 2 != 0:
        fixed = fixed.rstrip() + '\n"'

    # 3. Fix line continuation backslashes
    lines = fixed.split('\n')
    for i, line in enumerate(lines):
        if line.rstrip().endswith('\\') and i == len(lines) - 1:
            lines[i] = lines[i].rstrip('\\')
    fixed = '\n'.join(lines)

    # 4. Fix unmatched parentheses/brackets
    open_parens = fixed.count('(') - fixed.count(')')
    open_brackets = fixed.count('[') - fixed.count(']')
    open_braces = fixed.count('{') - fixed.count('}')

    if open_parens > 0:
        fixed += '\n' + ')' * open_parens
    if open_brackets > 0:
        fixed += '\n' + ']' * open_brackets
    if open_braces > 0:
        fixed += '\n' + '}' * open_braces

    # Try parsing again
    try:
        ast.parse(fixed)
        return fixed, True
    except:
        # If still failing, return original
        return code_str, False

def repair_file(filepath):
    """Repair code blocks in a single file"""
    try:
        with open(filepath) as f:
            data = json.load(f)

        improved = False
        conversations = data.get('conversations', [])

        for conv_idx, conv in enumerate(conversations):
            value = conv.get('value', '')

            # Extract and repair code blocks
            parts = value.split('```python')
            repaired_parts = [parts[0]]  # Keep opening

            for i, part in enumerate(parts[1:]):
                if '```' in part:
                    code, sep = part.split('```', 1)
                    fixed_code, was_fixed = try_fix_python_code(code)

                    if was_fixed:
                        repaired_parts.append(f'```python{fixed_code}```{sep}')
                        if code != fixed_code:
                            improved = True
                    else:
                        repaired_parts.append(f'```python{code}```{sep}')
                else:
                    repaired_parts.append(f'```python{part}')

            conv['value'] = ''.join(repaired_parts)

        if improved or conversations:  # Save even if no improvement
            with open(filepath, 'w') as f:
                json.dump(data, f)
            return True
        return False

    except Exception as e:
        return False

print("Repairing code blocks in all files...")
print()

repaired = 0
errors = 0

for filepath in sorted(Path('completed-examples').glob('*.jsonl')):
    try:
        if repair_file(filepath):
            repaired += 1
            if repaired <= 30:
                print(f"✓ {filepath.name}")
    except Exception as e:
        errors += 1

print()
print(f"{'='*70}")
print(f"Code Block Repair Complete")
print(f"Repaired: {repaired}")
print(f"Errors: {errors}")
print(f"{'='*70}")
