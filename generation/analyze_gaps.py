#!/usr/bin/env python3
"""
Analyze dataset for ungrounded examples and incomplete Spring Boot templates.
"""

import json
import os
from pathlib import Path
from collections import defaultdict

# Configuration
DATASET_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-production-ready")

def load_jsonl(filepath):
    """Load a single JSONL file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return None

def check_grounding(data, filepath):
    """
    Check if example is properly grounded.
    Returns: (is_grounded, missing_fields, details)
    """
    missing = []
    details = {}

    # Check both metadata and context sections
    metadata = data.get('metadata', {})
    context = data.get('context', {})

    # CVE is in context
    cve = context.get('cve')
    if not cve or cve == '' or cve is None:
        missing.append('cve')
    details['cve'] = cve

    # CWE is in metadata
    cwe = metadata.get('cwe')
    if not cwe or cwe == '' or cwe is None:
        missing.append('cwe')
    details['cwe'] = cwe

    # grounding_tier is in metadata
    grounding_tier = metadata.get('grounding_tier')
    if not grounding_tier or grounding_tier not in ['T1', 'T2', 'T3']:
        missing.append('grounding_tier')
    details['grounding_tier'] = grounding_tier

    # Extract other useful info
    details['framework'] = metadata.get('lang', 'unknown')
    details['category'] = metadata.get('category', 'unknown')
    details['subcategory'] = metadata.get('subcategory', 'unknown')

    is_grounded = len(missing) == 0
    return is_grounded, missing, details

def analyze_spring_boot_completeness(data, filepath):
    """
    Analyze Spring Boot template for completeness.
    Returns: (is_complete, issues, details)
    """
    issues = []
    details = {}

    # Get conversations
    conversations = data.get('conversations', [])
    if len(conversations) < 4:
        issues.append('Missing conversations (need 4)')
        return False, issues, details

    # Check vulnerable code (conversations[1])
    vulnerable_code = conversations[1]['value'] if len(conversations) > 1 else ''

    # Heuristics for placeholder code
    if len(vulnerable_code) < 500:
        issues.append('Vulnerable code too short (<500 chars)')

    if 'TODO' in vulnerable_code or 'PLACEHOLDER' in vulnerable_code:
        issues.append('Contains TODO/PLACEHOLDER markers')

    # Check for generic patterns
    if 'generic' in vulnerable_code.lower() or 'example' in vulnerable_code.lower():
        if vulnerable_code.lower().count('generic') > 2 or vulnerable_code.lower().count('example') > 3:
            issues.append('Too many generic/example references')

    # Spring Boot examples have structure:
    # conversations[0] = user request
    # conversations[1] = vulnerable code
    # conversations[2] = follow-up question
    # conversations[3] = production guidance (with Tier 1/2/3)

    # Check vulnerable code (conversations[1])
    vulnerable_code = conversations[1]['value'] if len(conversations) > 1 else ''

    # Check production guidance (conversations[3]) for tier structure
    production = conversations[3]['value'] if len(conversations) > 3 else ''

    tier_markers = ['### Tier 1:', '### Tier 2:', '### Tier 3:']
    has_all_tiers = all(marker in production for marker in tier_markers)
    if not has_all_tiers:
        issues.append('Missing Tier 1/2/3 structure in production guidance')

    # Check vulnerable code quality
    secure_code = ''  # Not used for Spring Boot

    # Check for specific security tests
    if 'test' not in production.lower():
        issues.append('No testing section in production guidance')

    # Check for monitoring
    if 'monitor' not in production.lower() and 'metrics' not in production.lower():
        issues.append('No monitoring section in production guidance')

    # Check for incident response
    if 'incident' not in production.lower() and 'response' not in production.lower():
        issues.append('No incident response in production guidance')

    # Extract details
    details['vulnerable_code_length'] = len(vulnerable_code)
    details['secure_code_length'] = len(secure_code)
    details['production_length'] = len(production)
    details['has_tier_structure'] = has_all_tiers
    details['vulnerability_focus'] = data.get('context', {}).get('vulnerability_focus', 'unknown')
    details['category'] = data.get('metadata', {}).get('category', 'unknown')

    is_complete = len(issues) == 0
    return is_complete, issues, details

def main():
    print("=" * 80)
    print("DATASET GAP ANALYSIS")
    print("=" * 80)

    # Task 1: Find ungrounded examples
    print("\n[Task 1] Analyzing grounding status for all 219 examples...")

    all_files = sorted(DATASET_DIR.glob("*.jsonl"))
    ungrounded = []
    grounded = []

    for filepath in all_files:
        data = load_jsonl(filepath)
        if data is None:
            continue

        is_grounded, missing, details = check_grounding(data, filepath)

        if not is_grounded:
            ungrounded.append({
                'file': filepath.name,
                'missing': missing,
                'details': details
            })
        else:
            grounded.append(filepath.name)

    print(f"\n✅ Grounded examples: {len(grounded)}/219")
    print(f"⚠️  Ungrounded examples: {len(ungrounded)}/219")

    # Task 2: Analyze Spring Boot templates
    print("\n[Task 2] Analyzing Spring Boot template completeness...")

    spring_files = sorted(DATASET_DIR.glob("spring_boot-*.jsonl"))

    # Group by category
    by_category = defaultdict(list)
    for filepath in spring_files:
        # Extract category from filename: spring_boot-{category}-{number}.jsonl
        # Example: spring_boot-auth_failures-000001.jsonl -> auth_failures
        # Pattern: spring_boot-{anything_before_digits}-{digits}.jsonl
        stem = filepath.stem  # e.g., "spring_boot-auth_failures-000001"

        # Remove "spring_boot-" prefix
        if stem.startswith('spring_boot-'):
            remainder = stem[12:]  # "auth_failures-000001"
            # Split on '-' and remove trailing number parts
            parts = remainder.split('-')
            # Find where the digits start
            category_parts = []
            for part in parts:
                if part.isdigit():
                    break
                category_parts.append(part)
            category = '_'.join(category_parts) if category_parts else 'unknown'
            by_category[category].append(filepath)
        else:
            by_category['unknown'].append(filepath)

    complete_categories = {}
    incomplete_categories = {}

    for category, files in sorted(by_category.items()):
        print(f"\n  Analyzing category: {category} ({len(files)} files)")

        category_issues = []
        category_complete = []

        for filepath in files:
            data = load_jsonl(filepath)
            if data is None:
                continue

            is_complete, issues, details = analyze_spring_boot_completeness(data, filepath)

            if is_complete:
                category_complete.append({
                    'file': filepath.name,
                    'details': details
                })
            else:
                category_issues.append({
                    'file': filepath.name,
                    'issues': issues,
                    'details': details
                })

        # Determine if category is complete overall
        completion_rate = len(category_complete) / len(files) if files else 0

        if completion_rate >= 0.7:  # 70% threshold
            complete_categories[category] = {
                'files': [f.name for f in files],
                'complete_count': len(category_complete),
                'total_count': len(files),
                'completion_rate': completion_rate
            }
        else:
            incomplete_categories[category] = {
                'files': [f.name for f in files],
                'complete_count': len(category_complete),
                'total_count': len(files),
                'completion_rate': completion_rate,
                'issues_detail': category_issues
            }

    print(f"\n✅ Complete categories: {len(complete_categories)}")
    print(f"⚠️  Incomplete categories: {len(incomplete_categories)}")

    # Generate reports
    print("\n" + "=" * 80)
    print("GENERATING REPORTS")
    print("=" * 80)

    # Report 1: Ungrounded Examples
    report_file = Path("/Users/scott/perfecxion/securecode3/generation/UNGROUNDED-EXAMPLES.md")
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("# Ungrounded Examples (Need CVE/CWE Research)\n\n")
        f.write(f"Total Found: {len(ungrounded)}/219\n\n")

        f.write("## Quick Summary\n\n")
        for i, item in enumerate(ungrounded, 1):
            f.write(f"{i}. **{item['file']}** - Missing: {', '.join(item['missing'])}\n")

        f.write("\n## Detailed Analysis\n\n")
        for i, item in enumerate(ungrounded, 1):
            f.write(f"### Example {i}: {item['file']}\n\n")
            f.write(f"- **Framework:** {item['details'].get('framework', 'unknown')}\n")
            f.write(f"- **Category:** {item['details'].get('category', 'unknown')}\n")
            f.write(f"- **Vulnerability Type:** {item['details'].get('vulnerability_focus', 'unknown')}\n")
            f.write(f"- **Missing Fields:** {', '.join(item['missing'])}\n")
            f.write(f"- **Current CVE:** {item['details'].get('cve', 'NULL')}\n")
            f.write(f"- **Current CWE:** {item['details'].get('cwe', 'NULL')}\n")
            f.write(f"- **Current Grounding Tier:** {item['details'].get('grounding_tier', 'NULL')}\n")
            f.write("\n**Needs:**\n")
            if 'cve' in item['missing']:
                f.write("- [ ] CVE ID (if specific vulnerability exists)\n")
            if 'cwe' in item['missing']:
                f.write("- [ ] CWE ID (weakness pattern)\n")
            if 'grounding_tier' in item['missing']:
                f.write("- [ ] Grounding Tier (T1/T2/T3)\n")
            f.write("- [ ] 2-3 primary source references\n\n")

        f.write("## Research Requirements\n\n")
        f.write("Each ungrounded example needs:\n")
        f.write("- [ ] CVE ID (if specific vulnerability exists)\n")
        f.write("- [ ] CWE ID (if pattern-based)\n")
        f.write("- [ ] Grounding Tier (T1 = primary sources)\n")
        f.write("- [ ] 2-3 primary source references\n\n")
        f.write(f"**Total research effort:** ~{len(ungrounded) * 15} minutes ({len(ungrounded)} examples × 15 min each)\n")

    print(f"✅ Created: {report_file}")

    # Report 2: Spring Boot Template Status
    report_file = Path("/Users/scott/perfecxion/securecode3/generation/SPRING-BOOT-TEMPLATE-STATUS.md")
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("# Spring Boot Template Status\n\n")
        f.write(f"**Total Categories:** {len(complete_categories) + len(incomplete_categories)}\n")
        f.write(f"**Total Files:** {len(spring_files)}\n\n")

        f.write(f"## Complete Templates ({len(complete_categories)} categories)\n\n")
        for i, (category, info) in enumerate(sorted(complete_categories.items()), 1):
            f.write(f"### {i}. ✅ {category}\n\n")
            f.write(f"- **Files:** {len(info['files'])} examples\n")
            f.write(f"- **Completion Rate:** {info['completion_rate']*100:.0f}%\n")
            f.write(f"- **Status:** COMPLETE\n")
            f.write(f"- **Files:** {', '.join(info['files'])}\n\n")

        f.write(f"## Incomplete/Placeholder Templates ({len(incomplete_categories)} categories)\n\n")
        for i, (category, info) in enumerate(sorted(incomplete_categories.items()), 1):
            f.write(f"### {i}. ⚠️  {category}\n\n")
            f.write(f"- **Files:** {len(info['files'])} examples\n")
            f.write(f"- **Completion Rate:** {info['completion_rate']*100:.0f}%\n")
            f.write(f"- **Status:** INCOMPLETE - Needs enhancement\n\n")

            f.write("**Common Issues Found:**\n")
            all_issues = set()
            for detail in info['issues_detail']:
                all_issues.update(detail['issues'])
            for issue in sorted(all_issues):
                f.write(f"- {issue}\n")
            f.write("\n")

            f.write("**Files with Issues:**\n")
            for detail in info['issues_detail'][:3]:  # Show first 3
                f.write(f"- `{detail['file']}`: {', '.join(detail['issues'][:2])}\n")
            if len(info['issues_detail']) > 3:
                f.write(f"- ...and {len(info['issues_detail']) - 3} more\n")
            f.write("\n")

            f.write("**Enhancement Needed:**\n")
            f.write("- [ ] Specific vulnerability demonstration (concrete exploit)\n")
            f.write("- [ ] Complete Tier 1/2/3 structure\n")
            f.write("- [ ] Tailored test suite\n")
            f.write("- [ ] Specific monitoring/alerting\n")
            f.write("- [ ] Concrete incident response\n\n")

        f.write("## Summary\n\n")
        f.write(f"**Complete:** {len(complete_categories)}/{len(complete_categories) + len(incomplete_categories)} categories ")
        f.write(f"({len(complete_categories)/(len(complete_categories) + len(incomplete_categories))*100:.0f}%)\n")
        f.write(f"**Incomplete:** {len(incomplete_categories)}/{len(complete_categories) + len(incomplete_categories)} categories ")
        f.write(f"({len(incomplete_categories)/(len(complete_categories) + len(incomplete_categories))*100:.0f}%)\n")
        f.write(f"**Total Spring Boot Examples:** {len(spring_files)}\n\n")

        effort_hours = len(incomplete_categories) * 1.5  # 1.5 hours per category
        f.write(f"**Estimated Effort to Complete:** {effort_hours:.0f}-{effort_hours*1.5:.0f} hours\n")

    print(f"✅ Created: {report_file}")

    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
    print(f"\n📊 Summary:")
    print(f"   Ungrounded examples: {len(ungrounded)}/219")
    print(f"   Complete Spring Boot categories: {len(complete_categories)}")
    print(f"   Incomplete Spring Boot categories: {len(incomplete_categories)}")
    print(f"\n📁 Reports saved to:")
    print(f"   - UNGROUNDED-EXAMPLES.md")
    print(f"   - SPRING-BOOT-TEMPLATE-STATUS.md")

if __name__ == '__main__':
    main()
