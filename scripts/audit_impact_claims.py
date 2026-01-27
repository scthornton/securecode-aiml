#!/usr/bin/env python3
"""
Impact Citation Audit for SecureCode v3.0 Pilot Examples

This script audits all impact claims in pilot examples to ensure quantitative
claims (dollar amounts, breach sizes) are properly cited. Flags uncited
quantitative claims for review.

Citation Rules:
  1. Quantitative claims (dollars, record counts) MUST have impact_sources
  2. Qualitative claims (risk drivers, potential impact) do NOT need sources
  3. All impact_sources must include: type, title, publisher, date, url_or_id

Usage:
    python audit_impact_claims.py pilot-examples/

Output:
    - impact-audit-report.md with findings
    - impact-audit-report.json with detailed results
"""

import json
import sys
import re
from pathlib import Path
from typing import Dict, List, Tuple
from collections import Counter, defaultdict


# Patterns for quantitative claims
QUANTITATIVE_PATTERNS = [
    r'\$[\d,]+\s*(?:million|billion|thousand|M|B|K)?',  # Dollar amounts
    r'[\d,]+\s*(?:million|billion|thousand)\s+(?:dollars|records|users|customers|accounts)',
    r'[\d,]+\s*(?:M|B|K)\s+(?:records|users|customers|accounts)',
    r'[\d,]+%\s+(?:increase|decrease|loss|breach)',  # Percentages with impact context
    r'[\d,]+\s+(?:companies|organizations|enterprises)\s+(?:affected|impacted|breached)',
]

# Patterns for qualitative risk language (acceptable without citation)
QUALITATIVE_PATTERNS = [
    r'potential\s+(?:impact|loss|damage)',
    r'risk\s+(?:of|drivers|factors)',
    r'could\s+(?:result|lead|cause)',
    r'may\s+(?:result|lead|cause)',
    r'common\s+consequences',
    r'typical\s+(?:impact|damage)',
]


def find_quantitative_claims(text: str) -> List[str]:
    """Find all quantitative impact claims in text."""
    claims = []

    for pattern in QUANTITATIVE_PATTERNS:
        matches = re.finditer(pattern, text, re.IGNORECASE)
        for match in matches:
            # Get 50 chars context around the match
            start = max(0, match.start() - 50)
            end = min(len(text), match.end() + 50)
            context = text[start:end].strip()
            claims.append({
                'claim': match.group(0),
                'context': context,
                'pattern': pattern
            })

    return claims


def is_qualitative(text: str) -> bool:
    """Check if text uses qualitative language."""
    for pattern in QUALITATIVE_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return True
    return False


def has_valid_impact_sources(example: Dict) -> Tuple[bool, List[str]]:
    """
    Check if example has valid impact_sources field.

    Returns:
        (is_valid, issues) tuple
    """
    context = example.get('context', {})
    impact_sources = context.get('impact_sources', [])

    if not impact_sources:
        return False, ['No impact_sources field present']

    if not isinstance(impact_sources, list):
        return False, ['impact_sources must be a list']

    issues = []
    required_fields = ['type', 'title', 'publisher', 'date', 'url_or_id']

    for i, source in enumerate(impact_sources):
        if not isinstance(source, dict):
            issues.append(f"Source {i+1}: Not a dictionary")
            continue

        for field in required_fields:
            if field not in source:
                issues.append(f"Source {i+1}: Missing '{field}' field")
            elif not source[field] or source[field].strip() == '':
                issues.append(f"Source {i+1}: Empty '{field}' field")

    return len(issues) == 0, issues


def audit_pilot_example(file_path: Path) -> Dict:
    """
    Audit a single pilot example for impact citation compliance.

    Returns:
        Dictionary with audit results
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        result = {
            'file': file_path.name,
            'status': 'pass',
            'issues': [],
            'quantitative_claims': [],
            'has_sources': False,
            'source_valid': False,
            'is_qualitative': False
        }

        # Get business_impact field
        context = example.get('context', {})
        business_impact = context.get('business_impact', '')

        if not business_impact:
            result['issues'].append("No business_impact field found")
            result['status'] = 'warning'
            return result

        # Check if qualitative
        result['is_qualitative'] = is_qualitative(business_impact)

        # Find quantitative claims
        quant_claims = find_quantitative_claims(business_impact)
        result['quantitative_claims'] = quant_claims

        # Check impact_sources validity
        has_sources, source_issues = has_valid_impact_sources(example)
        result['has_sources'] = 'impact_sources' in context
        result['source_valid'] = has_sources

        # Determine compliance
        if quant_claims and not has_sources:
            result['status'] = 'fail'
            result['issues'].append(
                f"Found {len(quant_claims)} quantitative claim(s) but no impact_sources field"
            )
            result['issues'].extend([f"  - {c['claim']}" for c in quant_claims])

        elif quant_claims and not result['source_valid']:
            result['status'] = 'fail'
            result['issues'].append(
                f"Found {len(quant_claims)} quantitative claim(s) but impact_sources is invalid"
            )
            result['issues'].extend([f"  - {c['claim']}" for c in quant_claims])
            result['issues'].extend([f"  - {issue}" for issue in source_issues])

        elif not quant_claims and not result['is_qualitative']:
            result['status'] = 'warning'
            result['issues'].append("No clear quantitative or qualitative language found")

        return result

    except Exception as e:
        return {
            'file': file_path.name,
            'status': 'error',
            'issues': [str(e)],
            'quantitative_claims': [],
            'has_sources': False,
            'source_valid': False,
            'is_qualitative': False
        }


def audit_all_pilots(pilot_dir: Path) -> List[Dict]:
    """Audit all pilot examples in directory."""
    jsonl_files = list(pilot_dir.glob("*.jsonl"))
    print(f"Found {len(jsonl_files)} pilot example files")

    results = []
    for file_path in sorted(jsonl_files):
        print(f"Auditing: {file_path.name}...", end=" ")
        result = audit_pilot_example(file_path)
        results.append(result)

        if result['status'] == 'pass':
            print("✅ Pass")
        elif result['status'] == 'warning':
            print("⚠️  Warning")
        elif result['status'] == 'fail':
            print("❌ Fail")
        else:
            print(f"❌ Error")

    return results


def generate_report(results: List[Dict]) -> str:
    """Generate markdown report of impact citation audit."""
    md = []
    md.append("# Impact Citation Audit Report")
    md.append("")
    md.append("## Summary")
    md.append("")

    # Count by status
    status_counts = Counter(r['status'] for r in results)
    total = len(results)

    md.append(f"- **Total files audited:** {total}")
    md.append(f"- **✅ Pass:** {status_counts['pass']} ({round(status_counts['pass']/total*100, 1)}%)")
    md.append(f"- **⚠️  Warning:** {status_counts['warning']} ({round(status_counts['warning']/total*100, 1)}%)")
    md.append(f"- **❌ Fail:** {status_counts['fail']} ({round(status_counts['fail']/total*100, 1)}%)")
    md.append(f"- **❌ Error:** {status_counts['error']} ({round(status_counts['error']/total*100, 1)}%)")
    md.append("")

    # Citation coverage stats
    has_sources_count = sum(1 for r in results if r['has_sources'])
    valid_sources_count = sum(1 for r in results if r['source_valid'])
    quant_claims_count = sum(1 for r in results if r['quantitative_claims'])

    md.append("## Citation Coverage")
    md.append("")
    md.append(f"- **Examples with impact_sources field:** {has_sources_count}/{total} ({round(has_sources_count/total*100, 1)}%)")
    md.append(f"- **Examples with valid impact_sources:** {valid_sources_count}/{total} ({round(valid_sources_count/total*100, 1)}%)")
    md.append(f"- **Examples with quantitative claims:** {quant_claims_count}/{total} ({round(quant_claims_count/total*100, 1)}%)")
    md.append("")

    # Failed examples (critical)
    failed = [r for r in results if r['status'] == 'fail']
    if failed:
        md.append("## ❌ Failed Examples (Require Immediate Attention)")
        md.append("")
        md.append("These examples have quantitative impact claims without proper citations:")
        md.append("")

        for result in failed:
            md.append(f"### {result['file']}")
            md.append("")
            md.append("**Issues:**")
            for issue in result['issues']:
                md.append(f"- {issue}")
            md.append("")

            if result['quantitative_claims']:
                md.append("**Quantitative claims found:**")
                for claim in result['quantitative_claims']:
                    md.append(f"- `{claim['claim']}`")
                    md.append(f"  - Context: _{claim['context']}_")
                md.append("")

    # Warning examples
    warnings = [r for r in results if r['status'] == 'warning']
    if warnings:
        md.append("## ⚠️  Warning Examples (Review Recommended)")
        md.append("")

        for result in warnings:
            md.append(f"### {result['file']}")
            md.append("")
            for issue in result['issues']:
                md.append(f"- {issue}")
            md.append("")

    # Passing examples
    passed = [r for r in results if r['status'] == 'pass']
    if passed:
        md.append("## ✅ Passing Examples")
        md.append("")
        md.append(f"**{len(passed)} examples** have proper impact citation:")
        md.append("")

        for result in passed:
            qual_note = " (qualitative)" if result['is_qualitative'] else ""
            sources_note = f" [{len(result.get('quantitative_claims', []))} claims cited]" if result['quantitative_claims'] else ""
            md.append(f"- `{result['file']}`{qual_note}{sources_note}")
        md.append("")

    # Recommendations
    md.append("## Recommendations")
    md.append("")

    if status_counts['fail'] > 0:
        md.append("### Critical Actions Required")
        md.append("")
        md.append("For each failed example:")
        md.append("1. **Option A:** Add `impact_sources` field with proper citations")
        md.append("   ```json")
        md.append('   "impact_sources": [')
        md.append('     {')
        md.append('       "type": "cve_nvd|vendor_advisory|news_article|research_paper",')
        md.append('       "title": "Source title",')
        md.append('       "publisher": "Publisher name",')
        md.append('       "date": "YYYY-MM-DD",')
        md.append('       "url_or_id": "https://... or CVE-YYYY-NNNNN"')
        md.append('     }')
        md.append('   ]')
        md.append("   ```")
        md.append("")
        md.append("2. **Option B:** Convert quantitative claims to qualitative language")
        md.append("   - Replace: \"Losses exceeded $45 million\"")
        md.append("   - With: \"Potential impact: Significant financial losses, data exfiltration of PII\"")
        md.append("")

    if status_counts['warning'] > 0:
        md.append("### Review Recommended")
        md.append("")
        md.append("- Check business_impact fields for clarity")
        md.append("- Ensure either quantitative (with sources) or qualitative language is used")
        md.append("- Fill in missing business_impact fields")
        md.append("")

    # Next steps
    md.append("## Next Steps")
    md.append("")
    md.append("1. Fix all failed examples (critical)")
    md.append("2. Review warning examples")
    md.append("3. Re-run audit to verify fixes: `python audit_impact_claims.py pilot-examples/`")
    md.append("4. Proceed to OWASP remapping: `python remap_owasp_2025.py pilot-examples/`")
    md.append("")

    return "\n".join(md)


def main():
    if len(sys.argv) < 2:
        print("Usage: python audit_impact_claims.py pilot-examples/")
        print("\nThis script audits impact claims in pilot examples:")
        print("  - Checks if quantitative claims have proper citations")
        print("  - Validates impact_sources field structure")
        print("  - Flags uncited claims for review")
        sys.exit(1)

    pilot_dir = Path(sys.argv[1])

    if not pilot_dir.exists():
        print(f"Error: Directory does not exist: {pilot_dir}")
        sys.exit(1)

    if not pilot_dir.is_dir():
        print(f"Error: Not a directory: {pilot_dir}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print("Impact Citation Audit")
    print(f"{'='*60}\n")
    print(f"Pilot directory: {pilot_dir}\n")

    # Audit all files
    results = audit_all_pilots(pilot_dir)

    # Save JSON results
    json_output = Path("impact-audit-report.json")
    with open(json_output, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n✅ JSON report saved: {json_output}")

    # Generate markdown report
    report = generate_report(results)
    report_path = Path("impact-audit-report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f"✅ Markdown report saved: {report_path}")

    # Summary
    print(f"\n{'='*60}")
    status_counts = Counter(r['status'] for r in results)
    print(f"Audit complete: {status_counts['pass']} pass, {status_counts['warning']} warning, {status_counts['fail']} fail")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
