#!/usr/bin/env python3
"""
Qualitative Impact Converter for SecureCode v3.0

This script converts quantitative impact claims (dollar amounts, record counts)
to qualitative risk language, eliminating the need for citations while maintaining
impact narrative quality.

Conversion Examples:
  "$45M aggregate losses" → "Significant financial losses across multiple organizations"
  "2.3M customer records" → "Large-scale customer data exposure"
  "340% increase" → "Substantial increase"

Usage:
    python convert_to_qualitative.py pilot-examples/

Output:
    - Updates all .jsonl files in place
    - Creates .bak backups before modification
    - Generates conversion-report.md with changes made
"""

import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Tuple
from collections import defaultdict


# Quantitative to qualitative conversion patterns
CONVERSION_PATTERNS = [
    # Dollar amounts - ordered from most specific to least
    (r'\$[\d,]+\.[\d]+[MBK]?\s+(?:million|billion|thousand)?', 'substantial financial'),
    (r'\$[\d,]+[MBK]?\s+(?:million|billion|thousand)?', 'significant financial'),
    (r'\$[\d,]+', 'notable financial'),

    # Record counts
    (r'[\d,]+\.[\d]+[MBK]?\s+(?:million|billion|thousand)?\s+(?:records|customers|users|accounts)', 'large-scale data'),
    (r'[\d,]+[MBK]?\s+(?:million|billion|thousand)?\s+(?:records|customers|users|accounts)', 'substantial data'),
    (r'[\d,]+\s+(?:records|customers|users|accounts)', 'significant data'),

    # Percentages
    (r'[\d,]+%\s+(?:increase|decrease|growth|decline)', 'substantial change'),
    (r'[\d,]+%\s+(?:of|in)', 'significant proportion of'),

    # Company counts
    (r'[\d,]+\s+(?:companies|organizations|enterprises|vendors)', 'multiple organizations'),

    # Time periods
    (r'[\d,]+\s+(?:days|weeks|months|years)\s+(?:undetected|to detect|delayed)', 'extended period undetected'),
]

# Context-aware qualitative phrases
IMPACT_CONTEXTS = {
    'losses': 'significant financial losses',
    'fines': 'substantial regulatory penalties',
    'penalties': 'notable regulatory fines',
    'breach': 'serious security breach',
    'exposed': 'large-scale data exposure',
    'stolen': 'significant data theft',
    'compromised': 'extensive credential compromise',
    'spending': 'substantial unauthorized expenditure',
    'costs': 'significant remediation costs',
    'remediation': 'extensive remediation efforts',
    'lawsuits': 'substantial legal liability',
    'settlements': 'significant legal settlements',
    'churn': 'notable customer attrition',
    'downtime': 'extended service disruption',
    'records': 'large-scale record exposure',
    'customers': 'significant customer impact',
    'users': 'widespread user impact',
    'accounts': 'extensive account compromise',
}


def backup_file(file_path: Path) -> Path:
    """Create backup before modification."""
    backup_path = file_path.with_suffix('.jsonl.bak')
    shutil.copy2(file_path, backup_path)
    return backup_path


def convert_quantitative_to_qualitative(text: str) -> Tuple[str, List[str]]:
    """
    Convert quantitative claims to qualitative language.

    Returns:
        (converted_text, list_of_changes)
    """
    changes = []
    original = text

    # Apply conversion patterns
    for pattern, replacement in CONVERSION_PATTERNS:
        matches = list(re.finditer(pattern, text, re.IGNORECASE))
        for match in reversed(matches):  # Reverse to maintain indices
            original_text = match.group(0)

            # Context-aware replacement
            context_window = text[max(0, match.start() - 30):min(len(text), match.end() + 30)]
            context_replacement = replacement

            # Look for context keywords
            for keyword, qual_phrase in IMPACT_CONTEXTS.items():
                if keyword in context_window.lower():
                    context_replacement = qual_phrase
                    break

            # Construct qualitative replacement
            if 'aggregate' in context_window.lower():
                qual_text = context_replacement + ' across multiple organizations'
            elif 'average' in context_window.lower():
                qual_text = context_replacement + ' per affected entity'
            elif 'total' in context_window.lower():
                qual_text = context_replacement + ' collectively'
            else:
                qual_text = context_replacement

            # Replace
            text = text[:match.start()] + qual_text + text[match.end():]

            changes.append({
                'original': original_text,
                'replacement': qual_text,
                'context': context_window
            })

    # Clean up resulting text
    text = re.sub(r'\s+', ' ', text)  # Normalize whitespace
    text = text.strip()

    return text, changes


def convert_pilot_example(file_path: Path, create_backup: bool = True) -> Dict:
    """
    Convert quantitative claims in a single pilot example to qualitative.

    Returns:
        Dictionary with conversion status and changes
    """
    try:
        # Load example
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        # Create backup
        if create_backup:
            backup_path = backup_file(file_path)
        else:
            backup_path = None

        all_changes = []

        # Convert business_impact field
        context = example.get('context', {})
        if 'business_impact' in context:
            original_impact = context['business_impact']
            converted_impact, changes = convert_quantitative_to_qualitative(original_impact)

            if changes:
                context['business_impact'] = converted_impact
                all_changes.extend(changes)

        # Convert real_world_incident field (if it has quantitative claims)
        if 'real_world_incident' in context:
            original_incident = context['real_world_incident']
            converted_incident, changes = convert_quantitative_to_qualitative(original_incident)

            if changes:
                context['real_world_incident'] = converted_incident
                all_changes.extend(changes)

        # Convert impact field
        if 'impact' in context:
            original = context['impact']
            converted, changes = convert_quantitative_to_qualitative(original)

            if changes:
                context['impact'] = converted
                all_changes.extend(changes)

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


def convert_all_pilots(pilot_dir: Path, create_backups: bool = True) -> List[Dict]:
    """Convert all pilot examples in directory."""
    jsonl_files = list(pilot_dir.glob("*.jsonl"))

    # Filter out backup files
    jsonl_files = [f for f in jsonl_files if not f.name.endswith('.bak')]

    print(f"Found {len(jsonl_files)} pilot example files")

    if create_backups:
        print("Creating backups (.bak) before modification\n")

    results = []
    for file_path in sorted(jsonl_files):
        print(f"Processing: {file_path.name}...", end=" ")
        result = convert_pilot_example(file_path, create_backups)
        results.append(result)

        if result['status'] == 'success':
            if result['changes_count'] > 0:
                print(f"✅ Converted {result['changes_count']} quantitative claims")
            else:
                print("✅ No changes needed (already qualitative)")
        else:
            print(f"❌ Error: {result['error']}")

    return results


def generate_report(results: List[Dict]) -> str:
    """Generate markdown report of conversions."""
    md = []
    md.append("# Qualitative Impact Conversion Report")
    md.append("")
    md.append("## Summary")
    md.append("")

    # Count stats
    success_count = sum(1 for r in results if r['status'] == 'success')
    error_count = sum(1 for r in results if r['status'] == 'error')
    changed_count = sum(1 for r in results if r['status'] == 'success' and r['changes_count'] > 0)
    total_changes = sum(r['changes_count'] for r in results if r['status'] == 'success')

    md.append(f"- **Total files processed:** {len(results)}")
    md.append(f"- **Successfully converted:** {success_count}")
    md.append(f"- **Files with changes:** {changed_count}")
    md.append(f"- **Total quantitative claims converted:** {total_changes}")
    md.append(f"- **Errors:** {error_count}")
    md.append("")

    # Detailed conversions
    changed_files = [r for r in results if r['status'] == 'success' and r['changes_count'] > 0]

    if changed_files:
        md.append("## Detailed Conversions")
        md.append("")

        for result in changed_files:
            md.append(f"### {result['file']}")
            md.append("")
            md.append(f"**Total conversions:** {result['changes_count']}")
            md.append("")
            md.append("**Changes:**")
            md.append("")

            for i, change in enumerate(result['changes'], 1):
                md.append(f"{i}. **Original:** `{change['original']}`")
                md.append(f"   **Replacement:** `{change['replacement']}`")
                md.append(f"   **Context:** _{change['context']}_")
                md.append("")

    # Files without changes
    unchanged = [r for r in results if r['status'] == 'success' and r['changes_count'] == 0]
    if unchanged:
        md.append("## Files Without Changes")
        md.append("")
        md.append(f"**{len(unchanged)} files** already using qualitative language:")
        md.append("")
        for result in unchanged:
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
    md.append("1. Review converted text to ensure quality")
    md.append("2. Run audit_impact_claims.py to verify zero failures")
    md.append("3. If satisfied, delete .bak backup files")
    md.append("4. If not satisfied, restore from .bak files and re-run with adjustments")
    md.append("5. Proceed to syntax error fixes")
    md.append("")

    md.append("## Restore from Backup (if needed)")
    md.append("")
    md.append("```bash")
    md.append("# Restore all files from backup")
    md.append("for f in pilot-examples/*.jsonl.bak; do")
    md.append('    mv "$f" "${f%.bak}"')
    md.append("done")
    md.append("```")
    md.append("")

    return "\n".join(md)


def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python convert_to_qualitative.py pilot-examples/ [--no-backup]")
        print("\nThis script converts quantitative impact claims to qualitative language:")
        print("  - Dollar amounts → 'significant financial losses'")
        print("  - Record counts → 'large-scale data exposure'")
        print("  - Percentages → 'substantial change'")
        print("\nOptions:")
        print("  --no-backup    Skip creating .bak backup files")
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
    print("Qualitative Impact Converter")
    print(f"{'='*60}\n")
    print(f"Pilot directory: {pilot_dir}")
    print(f"Backup files: {'Yes (.bak)' if create_backups else 'No'}\n")

    # Convert all files
    results = convert_all_pilots(pilot_dir, create_backups)

    # Generate report
    report = generate_report(results)
    report_path = Path("conversion-report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"\n✅ Report saved: {report_path}")

    # Summary
    changed_count = sum(1 for r in results if r['status'] == 'success' and r['changes_count'] > 0)
    total_changes = sum(r['changes_count'] for r in results if r['status'] == 'success')

    print(f"\n{'='*60}")
    print(f"Conversion complete!")
    print(f"Converted {total_changes} quantitative claims in {changed_count} files")
    print(f"{'='*60}\n")

    if create_backups:
        print("💾 Backup files created - restore with:")
        print("   for f in pilot-examples/*.jsonl.bak; do mv \"$f\" \"${f%.bak}\"; done\n")


if __name__ == "__main__":
    main()
