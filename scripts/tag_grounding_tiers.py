#!/usr/bin/env python3
"""
Grounding Tier Tagger for SecureCode v3.0 Pilot Examples

This script adds grounding_tier and grounding_source fields to all pilot examples
based on the source type (CVE, vendor advisory, research paper, etc.).

Grounding Tiers:
  T1: CVE/Official Advisory (Gold Standard)
  T2: Reputable Security Disclosures
  T3: Peer-Reviewed Research
  T4: Synthetic Scenarios (Not used in pilots)

Usage:
    python tag_grounding_tiers.py pilot-examples/

Output:
    - Updates all .jsonl files in place
    - Generates grounding-tier-report.md with statistics
"""

import json
import sys
import re
from pathlib import Path
from typing import Dict, List, Tuple
from collections import Counter


# Filename pattern to tier mapping
TIER_MAPPINGS = {
    # T1: Official CVEs
    r'langgrinch-cve-2025-68664': {
        'tier': 'T1',
        'source_pattern': 'CVE-2025-68664',
        'source_type': 'CVE'
    },
    r'llamaindex-sql-injection': {
        'tier': 'T1',
        'source_pattern': 'CVE-2025-1793',
        'source_type': 'CVE'
    },
    r'mcp-cve-2025-6514': {
        'tier': 'T1',
        'source_pattern': 'CVE-2025-6514',
        'source_type': 'CVE'
    },

    # T2: Vendor advisories and security research
    r'lakera-mcp-rce': {
        'tier': 'T2',
        'source_pattern': 'Lakera Security Blog: MCP OAuth Command Injection',
        'source_type': 'Vendor Advisory'
    },
    r'policy-puppetry': {
        'tier': 'T2',
        'source_pattern': 'Security Research: XML Policy Bypass Techniques',
        'source_type': 'Security Research'
    },
    r'promptguard-bypass': {
        'tier': 'T2',
        'source_pattern': 'Meta PromptGuard Security Analysis',
        'source_type': 'Vendor Advisory'
    }
}


def infer_tier(filename: str, mappings: Dict) -> Tuple[str, str, str]:
    """
    Infer grounding tier from filename.

    Returns:
        (tier, source, source_type) tuple
    """
    for pattern, info in mappings.items():
        if re.search(pattern, filename):
            return info['tier'], info['source_pattern'], info['source_type']

    # Default to T2 if no match (conservative)
    return 'T2', 'Unknown source - needs manual review', 'Unknown'


def extract_cve_from_context(example: Dict) -> str:
    """Extract CVE ID from context section if present."""
    context = example.get('context', {})

    # Check direct CVE field
    cve = context.get('cve')
    if cve and cve != 'null':
        return cve

    # Check real_world_incident text
    incident = context.get('real_world_incident', '')
    cve_match = re.search(r'CVE-\d{4}-\d{4,}', incident)
    if cve_match:
        return cve_match.group(0)

    return None


def tag_pilot_example(file_path: Path) -> Dict[str, any]:
    """
    Add grounding_tier and grounding_source fields to a single pilot example.

    Returns:
        Dictionary with update status and tier information
    """
    try:
        # Load example
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        # Infer tier from filename
        tier, source_pattern, source_type = infer_tier(file_path.name, TIER_MAPPINGS)

        # Try to extract more specific source from CVE field
        cve_id = extract_cve_from_context(example)
        if cve_id:
            source_pattern = cve_id
            tier = 'T1'  # Override to T1 if CVE found
            source_type = 'CVE'

        # Add/update metadata fields
        if 'metadata' not in example:
            example['metadata'] = {}

        example['metadata']['grounding_tier'] = tier
        example['metadata']['grounding_source'] = source_pattern
        example['metadata']['grounding_source_type'] = source_type

        # Save updated example
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(example, f, indent=2, ensure_ascii=False)

        return {
            'status': 'success',
            'file': file_path.name,
            'tier': tier,
            'source': source_pattern,
            'source_type': source_type
        }

    except Exception as e:
        return {
            'status': 'error',
            'file': file_path.name,
            'error': str(e)
        }


def tag_all_pilots(pilot_dir: Path) -> List[Dict]:
    """Tag all pilot examples in directory."""
    jsonl_files = list(pilot_dir.glob("*.jsonl"))
    print(f"Found {len(jsonl_files)} pilot example files")

    results = []
    for file_path in sorted(jsonl_files):
        print(f"Processing: {file_path.name}...", end=" ")
        result = tag_pilot_example(file_path)
        results.append(result)

        if result['status'] == 'success':
            print(f"✅ Tagged as {result['tier']} ({result['source_type']})")
        else:
            print(f"❌ Error: {result['error']}")

    return results


def generate_report(results: List[Dict]) -> str:
    """Generate markdown report of grounding tier tagging."""
    md = []
    md.append("# Grounding Tier Tagging Report")
    md.append("")
    md.append("## Summary")
    md.append("")

    # Count by status
    success_count = sum(1 for r in results if r['status'] == 'success')
    error_count = sum(1 for r in results if r['status'] == 'error')

    md.append(f"- **Total files processed:** {len(results)}")
    md.append(f"- **Successfully tagged:** {success_count}")
    md.append(f"- **Errors:** {error_count}")
    md.append("")

    # Count by tier
    tier_counts = Counter(r['tier'] for r in results if r['status'] == 'success')
    md.append("## Grounding Tier Distribution")
    md.append("")

    total = success_count
    for tier in ['T1', 'T2', 'T3', 'T4']:
        count = tier_counts[tier]
        percent = round(count / total * 100, 1) if total > 0 else 0
        md.append(f"- **{tier}**: {count} examples ({percent}%)")
    md.append("")

    # Count by source type
    source_type_counts = Counter(r['source_type'] for r in results if r['status'] == 'success')
    md.append("## Source Type Distribution")
    md.append("")
    for source_type, count in source_type_counts.most_common():
        percent = round(count / total * 100, 1) if total > 0 else 0
        md.append(f"- **{source_type}**: {count} examples ({percent}%)")
    md.append("")

    # Detailed file listing
    md.append("## Detailed File Listing")
    md.append("")
    md.append("| File | Tier | Source Type | Source |")
    md.append("|------|------|-------------|--------|")

    for result in sorted(results, key=lambda r: (r.get('tier', 'Z'), r.get('file', ''))):
        if result['status'] == 'success':
            file_name = result['file']
            tier = result['tier']
            source_type = result['source_type']
            source = result['source'][:50] + '...' if len(result['source']) > 50 else result['source']
            md.append(f"| `{file_name}` | {tier} | {source_type} | {source} |")
    md.append("")

    # Errors section
    if error_count > 0:
        md.append("## Errors")
        md.append("")
        for result in results:
            if result['status'] == 'error':
                md.append(f"- **{result['file']}**: {result['error']}")
        md.append("")

    # Compliance check
    md.append("## Compliance Check")
    md.append("")

    t4_count = tier_counts['T4']
    t4_percent = round(t4_count / total * 100, 1) if total > 0 else 0

    if t4_percent <= 10:
        md.append(f"✅ **T4 Compliance**: {t4_percent}% (≤10% required)")
    else:
        md.append(f"❌ **T4 Compliance**: {t4_percent}% (EXCEEDS 10% limit)")
    md.append("")

    t1_count = tier_counts['T1']
    t1_percent = round(t1_count / total * 100, 1) if total > 0 else 0

    if t1_percent >= 60:
        md.append(f"✅ **T1 Target**: {t1_percent}% (≥60% target)")
    else:
        md.append(f"⚠️ **T1 Target**: {t1_percent}% (Below 60% target)")
    md.append("")

    # Next steps
    md.append("## Next Steps")
    md.append("")
    md.append("1. Review any files marked as 'Unknown source - needs manual review'")
    md.append("2. For T2 examples, add impact_sources field with citations")
    md.append("3. Verify CVE IDs are accurate and current")
    md.append("4. Run audit_impact_claims.py to check citation coverage")
    md.append("")

    return "\n".join(md)


def main():
    if len(sys.argv) < 2:
        print("Usage: python tag_grounding_tiers.py pilot-examples/")
        print("\nThis script adds grounding_tier and grounding_source fields to pilot examples:")
        print("  T1: Official CVE advisories (gold standard)")
        print("  T2: Vendor security advisories and research")
        print("  T3: Peer-reviewed academic research")
        print("  T4: Synthetic scenarios (not used in pilots)")
        sys.exit(1)

    pilot_dir = Path(sys.argv[1])

    if not pilot_dir.exists():
        print(f"Error: Directory does not exist: {pilot_dir}")
        sys.exit(1)

    if not pilot_dir.is_dir():
        print(f"Error: Not a directory: {pilot_dir}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print("Grounding Tier Tagger")
    print(f"{'='*60}\n")
    print(f"Pilot directory: {pilot_dir}\n")

    # Tag all files
    results = tag_all_pilots(pilot_dir)

    # Generate report
    report = generate_report(results)
    report_path = Path("grounding-tier-report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"\n✅ Report saved: {report_path}")
    print(f"\n{'='*60}")
    print("Tagging complete!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
