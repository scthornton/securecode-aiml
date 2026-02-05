#!/usr/bin/env python3
"""Extract examples scoring below 85/100 from quality audit report."""

import re
from pathlib import Path

def extract_low_quality_examples():
    """Parse audit report and extract examples below 85/100."""
    report_path = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-production-ready/INDEPENDENT_QUALITY_AUDIT_REPORT.md")

    with open(report_path, 'r') as f:
        content = f.read()

    # Split into individual example sections
    sections = re.split(r'^### EXAMPLE: ', content, flags=re.MULTILINE)

    critical = []  # Below 80
    high_priority = []  # 80-84

    for section in sections[1:]:  # Skip header
        lines = section.split('\n')
        example_name = lines[0].strip()

        # Find OVERALL QUALITY score
        for line in lines:
            if line.startswith('OVERALL QUALITY:'):
                match = re.search(r'(\d+)/100', line)
                if match:
                    score = int(match.group(1))

                    # Extract tier scores and issues
                    tier_info = {}
                    current_tier = None
                    for detail_line in lines:
                        if detail_line.startswith('TIER'):
                            tier_match = re.match(r'TIER (\d+) - (.*?): (\d+)/(\d+)', detail_line)
                            if tier_match:
                                tier_num = int(tier_match.group(1))
                                tier_name = tier_match.group(2)
                                tier_score = int(tier_match.group(3))
                                tier_max = int(tier_match.group(4))
                                current_tier = tier_num
                                tier_info[current_tier] = {
                                    'name': tier_name,
                                    'score': tier_score,
                                    'max': tier_max,
                                    'issues': []
                                }
                        elif detail_line.startswith('Issues:') and current_tier:
                            issues_text = detail_line.replace('Issues:', '').strip()
                            if issues_text != 'None found by heuristic checks.':
                                tier_info[current_tier]['issues'].append(issues_text)

                    example_data = {
                        'name': example_name,
                        'score': score,
                        'tiers': tier_info
                    }

                    if score < 80:
                        critical.append(example_data)
                    elif score < 85:
                        high_priority.append(example_data)
                    break

    return critical, high_priority

def print_results(critical, high_priority):
    """Print categorized results."""
    print("=" * 80)
    print(f"CRITICAL - Below 80/100 ({len(critical)} examples)")
    print("=" * 80)

    for example in sorted(critical, key=lambda x: x['score']):
        print(f"\n{example['name']}: {example['score']}/100")
        for tier_num in sorted(example['tiers'].keys()):
            tier = example['tiers'][tier_num]
            if tier['score'] < tier['max']:
                print(f"  Tier {tier_num} ({tier['name']}): {tier['score']}/{tier['max']}")
                for issue in tier['issues']:
                    print(f"    - {issue}")

    print("\n" + "=" * 80)
    print(f"HIGH PRIORITY - 80-84/100 ({len(high_priority)} examples)")
    print("=" * 80)

    for example in sorted(high_priority, key=lambda x: x['score']):
        print(f"\n{example['name']}: {example['score']}/100")
        for tier_num in sorted(example['tiers'].keys()):
            tier = example['tiers'][tier_num]
            if tier['score'] < tier['max']:
                print(f"  Tier {tier_num} ({tier['name']}): {tier['score']}/{tier['max']}")
                for issue in tier['issues']:
                    print(f"    - {issue}")

    print("\n" + "=" * 80)
    print(f"TOTAL EXAMPLES BELOW 85: {len(critical) + len(high_priority)}")
    print("=" * 80)

if __name__ == "__main__":
    critical, high_priority = extract_low_quality_examples()
    print_results(critical, high_priority)
