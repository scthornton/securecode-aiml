#!/usr/bin/env python3
"""
Syntax Error Fixer for SecureCode v3.0

This script fixes common syntax errors in code blocks:
  - Removes unicode characters (✓, →, ┌, etc.)
  - Fixes unterminated strings
  - Removes non-code content from code blocks (tables, headers, separators)
  - Fixes leading zeros in numeric literals

Usage:
    python fix_syntax_errors.py pilot-examples/

Output:
    - Updates all .jsonl files in place
    - Creates .bak backups before modification
    - Generates syntax-fix-report.md with changes made
"""

import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Tuple


# Unicode characters that cause syntax errors
UNICODE_FIXES = [
    ('✓', 'OK'),  # U+2713 Check mark
    ('✗', 'FAIL'),  # U+2717 Ballot X
    ('→', '->'),  # U+2192 Rightwards arrow
    ('←', '<-'),  # U+2190 Leftwards arrow
    ('┌', '+'),  # U+250C Box drawing
    ('├', '+'),  # U+251C Box drawing
    ('└', '+'),  # U+2514 Box drawing
    ('│', '|'),  # U+2502 Box drawing
    ('─', '-'),  # U+2500 Box drawing
    ('┐', '+'),  # U+2510 Box drawing
    ('┘', '+'),  # U+2518 Box drawing
    ('┤', '+'),  # U+2524 Box drawing
    ('═', '='),  # U+2550 Box drawing double
    ('║', '|'),  # U+2551 Box drawing double
    ('•', '*'),  # U+2022 Bullet
    ('…', '...'),  # U+2026 Horizontal ellipsis
]

# Patterns for non-code content to remove
NON_CODE_PATTERNS = [
    r'^={3,}.*={3,}$',  # Separator lines (===)
    r'^\s*Step \d+:.*$',  # Step descriptions
    r'^\s*Phase \d+:.*$',  # Phase descriptions
    r'^\s*\|\s+.*\s+\|.*$',  # Table rows
]


def backup_file(file_path: Path) -> Path:
    """Create backup before modification."""
    backup_path = file_path.with_suffix('.jsonl.bak2')
    shutil.copy2(file_path, backup_path)
    return backup_path


def fix_unicode_chars(code: str) -> Tuple[str, List[str]]:
    """Replace unicode characters with ASCII equivalents."""
    changes = []
    for unicode_char, ascii_equiv in UNICODE_FIXES:
        if unicode_char in code:
            count = code.count(unicode_char)
            code = code.replace(unicode_char, ascii_equiv)
            changes.append(f"Replaced {count}x '{unicode_char}' with '{ascii_equiv}'")
    return code, changes


def remove_non_code_lines(code: str) -> Tuple[str, List[str]]:
    """Remove lines that are clearly not code."""
    lines = code.split('\n')
    original_count = len(lines)
    cleaned_lines = []
    removed = []

    for line in lines:
        # Check if line matches non-code patterns
        is_non_code = False
        for pattern in NON_CODE_PATTERNS:
            if re.match(pattern, line):
                is_non_code = True
                removed.append(f"Removed: {line[:60]}")
                break

        if not is_non_code:
            cleaned_lines.append(line)

    code = '\n'.join(cleaned_lines)
    changes = removed if removed else []

    return code, changes


def fix_unterminated_strings(code: str) -> Tuple[str, List[str]]:
    """Attempt to fix unterminated string literals."""
    changes = []

    # Look for unterminated strings - simplified approach
    # Count quotes on each line
    lines = code.split('\n')
    fixed_lines = []

    for i, line in enumerate(lines):
        # Count single and double quotes
        single_quotes = line.count("'") - line.count("\\'")
        double_quotes = line.count('"') - line.count('\\"')

        # If odd number of quotes, try to fix
        if single_quotes % 2 != 0:
            # Add closing quote at end of line
            line = line.rstrip() + "'"
            changes.append(f"Line {i+1}: Added closing single quote")

        if double_quotes % 2 != 0:
            # Add closing quote at end of line
            line = line.rstrip() + '"'
            changes.append(f"Line {i+1}: Added closing double quote")

        fixed_lines.append(line)

    return '\n'.join(fixed_lines), changes


def fix_leading_zeros(code: str) -> Tuple[str, List[str]]:
    """Fix leading zeros in decimal literals (Python)."""
    changes = []

    # Pattern: number starting with 0 followed by digits (not 0x, 0o, 0b)
    pattern = r'\b0(\d{2,})\b'

    def replacement(match):
        original = match.group(0)
        fixed = match.group(1).lstrip('0') or '0'
        changes.append(f"Fixed leading zeros: {original} -> {fixed}")
        return fixed

    code = re.sub(pattern, replacement, code)
    return code, changes


def fix_code_block(code: str, language: str) -> Tuple[str, List[str]]:
    """Apply all syntax fixes to a code block."""
    all_changes = []

    # 1. Fix unicode characters
    code, changes = fix_unicode_chars(code)
    all_changes.extend(changes)

    # 2. Remove non-code lines
    code, changes = remove_non_code_lines(code)
    all_changes.extend(changes)

    # 3. Fix unterminated strings (risky, might break things)
    # code, changes = fix_unterminated_strings(code)
    # all_changes.extend(changes)

    # 4. Fix leading zeros (Python only)
    if language == 'python':
        code, changes = fix_leading_zeros(code)
        all_changes.extend(changes)

    return code, all_changes


def extract_code_blocks(conversations: List[Dict], lang: str) -> List[Tuple[int, int, str]]:
    """
    Extract code blocks from conversations.

    Returns:
        List of (turn_index, block_index, code) tuples
    """
    code_blocks = []

    for turn_idx, conv in enumerate(conversations):
        value = conv.get('value', '')

        # Find code blocks with ```language markers
        pattern = rf'```(?:{lang}|python|javascript|typescript)?\s*\n(.*?)\n```'
        matches = list(re.finditer(pattern, value, re.DOTALL))

        for block_idx, match in enumerate(matches):
            code_blocks.append((turn_idx, block_idx, match.group(1)))

    return code_blocks


def fix_pilot_example(file_path: Path, create_backup: bool = True) -> Dict:
    """
    Fix syntax errors in a single pilot example.

    Returns:
        Dictionary with fix status and changes
    """
    try:
        # Load example
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            example = json.loads(content)

        # Create backup
        if create_backup:
            backup_path = backup_file(file_path)
        else:
            backup_path = None

        all_changes = []
        lang = example.get('metadata', {}).get('lang', 'python')

        # Get conversations
        conversations = example.get('conversations', [])

        # Process each conversation turn
        for turn_idx, conv in enumerate(conversations):
            value = conv.get('value', '')

            # Find and fix code blocks
            pattern = rf'```(?:{lang}|python|javascript|typescript)?\s*\n(.*?)\n```'

            def fix_block(match):
                original_code = match.group(1)
                fixed_code, changes = fix_code_block(original_code, lang)

                if changes:
                    all_changes.append({
                        'turn': turn_idx + 1,
                        'changes': changes
                    })

                return f"```{lang}\n{fixed_code}\n```"

            value = re.sub(pattern, fix_block, value, flags=re.DOTALL)
            conv['value'] = value

        # Save if changes were made
        if all_changes:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(example, f, indent=2, ensure_ascii=False)

        return {
            'status': 'success',
            'file': file_path.name,
            'changes_count': len(all_changes),
            'changes': all_changes,
            'backup': str(backup_path) if backup_path else None
        }

    except Exception as e:
        return {
            'status': 'error',
            'file': file_path.name,
            'error': str(e),
            'changes_count': 0,
            'changes': []
        }


def fix_all_pilots(pilot_dir: Path, create_backups: bool = True) -> List[Dict]:
    """Fix syntax errors in all pilot examples."""
    jsonl_files = list(pilot_dir.glob("*.jsonl"))

    # Filter out backup files
    jsonl_files = [f for f in jsonl_files if not f.name.endswith('.bak') and not f.name.endswith('.bak2')]

    print(f"Found {len(jsonl_files)} pilot example files")

    if create_backups:
        print("Creating backups (.bak2) before modification\n")

    results = []
    for file_path in sorted(jsonl_files):
        print(f"Processing: {file_path.name}...", end=" ")
        result = fix_pilot_example(file_path, create_backups)
        results.append(result)

        if result['status'] == 'success':
            if result['changes_count'] > 0:
                print(f"✅ Fixed {result['changes_count']} code blocks")
            else:
                print("✅ No syntax issues found")
        else:
            print(f"❌ Error: {result['error']}")

    return results


def generate_report(results: List[Dict]) -> str:
    """Generate markdown report of syntax fixes."""
    md = []
    md.append("# Syntax Error Fix Report")
    md.append("")
    md.append("## Summary")
    md.append("")

    # Count stats
    success_count = sum(1 for r in results if r['status'] == 'success')
    error_count = sum(1 for r in results if r['status'] == 'error')
    fixed_count = sum(1 for r in results if r['status'] == 'success' and r['changes_count'] > 0)
    total_fixes = sum(r['changes_count'] for r in results if r['status'] == 'success')

    md.append(f"- **Total files processed:** {len(results)}")
    md.append(f"- **Successfully fixed:** {success_count}")
    md.append(f"- **Files with fixes:** {fixed_count}")
    md.append(f"- **Total code blocks fixed:** {total_fixes}")
    md.append(f"- **Errors:** {error_count}")
    md.append("")

    # Detailed fixes
    fixed_files = [r for r in results if r['status'] == 'success' and r['changes_count'] > 0]

    if fixed_files:
        md.append("## Detailed Fixes")
        md.append("")

        for result in fixed_files:
            md.append(f"### {result['file']}")
            md.append("")
            md.append(f"**Total code blocks fixed:** {result['changes_count']}")
            md.append("")

            for block in result['changes']:
                md.append(f"**Turn {block['turn']}:**")
                for change in block['changes']:
                    md.append(f"- {change}")
                md.append("")

    # Files without fixes
    clean_files = [r for r in results if r['status'] == 'success' and r['changes_count'] == 0]
    if clean_files:
        md.append("## Files Without Syntax Issues")
        md.append("")
        md.append(f"**{len(clean_files)} files** had clean code blocks:")
        md.append("")
        for result in clean_files:
            md.append(f"- `{result['file']}`")
        md.append("")

    # Errors
    errors = [r for r in results if r['status'] == 'error']
    if errors:
        md.append("## Errors")
        md.append("")
        for result in errors:
            md.append(f"- **{result['file']}**: {result['error']}")
        md.append("")

    # Next steps
    md.append("## Next Steps")
    md.append("")
    md.append("1. Run validate_dataset.py to verify syntax errors are fixed")
    md.append("2. Review code blocks manually if validation still shows failures")
    md.append("3. If satisfied, delete .bak2 backup files")
    md.append("4. If not satisfied, restore from .bak2 and re-run")
    md.append("")

    return "\n".join(md)


def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python fix_syntax_errors.py pilot-examples/ [--no-backup]")
        print("\nThis script fixes common syntax errors in code blocks:")
        print("  - Unicode characters (✓, →, ┌) → ASCII equivalents")
        print("  - Non-code lines (tables, headers) → Removed")
        print("  - Leading zeros in numbers → Fixed")
        print("\nOptions:")
        print("  --no-backup    Skip creating .bak2 backup files")
        sys.exit(1)

    pilot_dir = Path(sys.argv[1])
    create_backups = '--no-backup' not in sys.argv

    if not pilot_dir.exists():
        print(f"Error: Directory does not exist: {pilot_dir}")
        sys.exit(1)

    if not pilot_dir.is_dir():
        print(f"Error: Not a directory: {pilot_dir}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print("Syntax Error Fixer")
    print(f"{'='*60}\n")
    print(f"Pilot directory: {pilot_dir}")
    print(f"Backup files: {'Yes (.bak2)' if create_backups else 'No'}\n")

    # Fix all files
    results = fix_all_pilots(pilot_dir, create_backups)

    # Generate report
    report = generate_report(results)
    report_path = Path("syntax-fix-report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"\n✅ Report saved: {report_path}")

    # Summary
    fixed_count = sum(1 for r in results if r['status'] == 'success' and r['changes_count'] > 0)
    total_fixes = sum(r['changes_count'] for r in results if r['status'] == 'success')

    print(f"\n{'='*60}")
    print(f"Syntax fixes complete!")
    print(f"Fixed {total_fixes} code blocks in {fixed_count} files")
    print(f"{'='*60}\n")

    if create_backups:
        print("💾 Backup files created - restore with:")
        print("   for f in pilot-examples/*.jsonl.bak2; do mv \"$f\" \"${f%.bak2}\"; done\n")


if __name__ == "__main__":
    main()
