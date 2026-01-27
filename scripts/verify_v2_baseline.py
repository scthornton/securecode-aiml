#!/usr/bin/env python3
"""
Baseline Verification Script for SecureCode v2.0

This script loads the actual SecureCode v2.0 dataset and generates comprehensive
statistics to verify what the dataset actually contains vs what's claimed.

Usage:
    python verify_v2_baseline.py /path/to/securecode-v2.0/

Output:
    - baseline-report.json: Full statistics report
    - baseline-report.md: Human-readable markdown report
"""

import json
import sys
from pathlib import Path
from collections import Counter, defaultdict
from typing import Dict, List, Any
from datetime import datetime


def load_dataset(dataset_path: Path) -> List[Dict[str, Any]]:
    """Load all JSONL files from dataset directory."""
    examples = []

    if dataset_path.is_file():
        # Single file
        files = [dataset_path]
    else:
        # Directory - find all .jsonl files
        files = list(dataset_path.glob("**/*.jsonl"))

    print(f"Found {len(files)} JSONL files")

    for file_path in files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        example = json.loads(line)
                        example['_source_file'] = str(file_path)
                        examples.append(example)
                    except json.JSONDecodeError as e:
                        print(f"JSON error in {file_path}:{line_num}: {e}")
        except Exception as e:
            print(f"Error reading {file_path}: {e}")

    print(f"Loaded {len(examples)} examples total")
    return examples


def count_by_field(examples: List[Dict], field_path: str) -> Dict[str, int]:
    """Count occurrences of values in a nested field."""
    counts = Counter()

    for ex in examples:
        value = ex
        for key in field_path.split('.'):
            if isinstance(value, dict):
                value = value.get(key)
            else:
                value = None
                break

        if value is not None:
            if isinstance(value, list):
                counts['_list'] += 1
            else:
                counts[str(value)] += 1
        else:
            counts['_missing'] += 1

    return dict(counts)


def count_turns(examples: List[Dict]) -> Dict[str, Any]:
    """Analyze conversation turn structure."""
    turn_counts = Counter()
    formats = Counter()
    role_patterns = Counter()

    for ex in examples:
        if 'conversations' in ex:
            formats['conversations'] += 1
            convs = ex['conversations']
            turn_counts[len(convs)] += 1

            # Get role pattern
            roles = tuple(c.get('from', 'unknown') for c in convs)
            role_patterns[roles] += 1

        elif 'messages' in ex:
            formats['messages'] += 1
            msgs = ex['messages']
            turn_counts[len(msgs)] += 1

            # Get role pattern
            roles = tuple(m.get('role', 'unknown') for m in msgs)
            role_patterns[roles] += 1

        else:
            formats['unknown'] += 1
            turn_counts['_no_conversations'] += 1

    return {
        'formats': dict(formats),
        'turn_distribution': dict(turn_counts),
        'role_patterns': {str(k): v for k, v in role_patterns.most_common(10)}
    }


def avg_field_length(examples: List[Dict], field: str) -> float:
    """Calculate average length of a field (for lists/strings)."""
    lengths = []

    for ex in examples:
        value = ex.get(field)
        if value:
            if isinstance(value, (list, str)):
                lengths.append(len(value))

    return sum(lengths) / len(lengths) if lengths else 0


def analyze_schema_keys(examples: List[Dict]) -> Dict[str, Any]:
    """Analyze what keys are present across all examples."""
    all_keys = set()
    key_presence = defaultdict(int)

    for ex in examples:
        keys = set(ex.keys())
        all_keys.update(keys)
        for key in keys:
            key_presence[key] += 1

    total = len(examples)
    key_coverage = {
        key: {
            'count': count,
            'percent': round(count / total * 100, 1)
        }
        for key, count in key_presence.items()
    }

    return {
        'unique_keys': sorted(all_keys),
        'key_coverage': key_coverage
    }


def find_nested_keys(examples: List[Dict], prefix: str = "") -> set:
    """Recursively find all nested keys in examples."""
    keys = set()

    for ex in examples:
        if isinstance(ex, dict):
            for key, value in ex.items():
                full_key = f"{prefix}.{key}" if prefix else key
                keys.add(full_key)
                if isinstance(value, dict):
                    keys.update(find_nested_keys([value], full_key))

    return keys


def analyze_securecode_v2(dataset_path: Path) -> Dict[str, Any]:
    """Load v2.0 and generate comprehensive statistics."""
    print(f"\n{'='*60}")
    print(f"SecureCode v2.0 Baseline Verification")
    print(f"{'='*60}\n")
    print(f"Dataset path: {dataset_path}")
    print(f"Analysis started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    examples = load_dataset(dataset_path)

    if not examples:
        return {
            'error': 'No examples loaded',
            'dataset_path': str(dataset_path)
        }

    # Get schema information
    schema_info = analyze_schema_keys(examples)
    all_nested_keys = find_nested_keys(examples)

    # Analyze turn structure
    turn_analysis = count_turns(examples)

    # Sample first example for detailed inspection
    sample = examples[0].copy()
    if '_source_file' in sample:
        del sample['_source_file']

    report = {
        'metadata': {
            'dataset_path': str(dataset_path),
            'analysis_date': datetime.now().isoformat(),
            'total_examples': len(examples)
        },

        'schema': {
            'top_level_keys': schema_info['unique_keys'],
            'all_nested_keys': sorted(all_nested_keys),
            'key_coverage': schema_info['key_coverage']
        },

        'turn_structure': turn_analysis,

        'distributions': {
            'languages': count_by_field(examples, 'lang') or count_by_field(examples, 'metadata.lang'),
            'categories': count_by_field(examples, 'category') or count_by_field(examples, 'metadata.category'),
            'subcategories': count_by_field(examples, 'subcategory') or count_by_field(examples, 'metadata.subcategory'),
            'severity': count_by_field(examples, 'severity') or count_by_field(examples, 'metadata.severity'),
            'owasp_2021': count_by_field(examples, 'owasp_2021') or count_by_field(examples, 'metadata.owasp_2021')
        },

        'statistics': {
            'has_conversations_field': sum(1 for ex in examples if 'conversations' in ex),
            'has_messages_field': sum(1 for ex in examples if 'messages' in ex),
            'has_metadata_section': sum(1 for ex in examples if 'metadata' in ex),
            'has_context_section': sum(1 for ex in examples if 'context' in ex),
            'has_validation_section': sum(1 for ex in examples if 'validation' in ex),
            'has_cve_field': sum(1 for ex in examples if ex.get('context', {}).get('cve') or ex.get('cve')),
            'avg_conversation_length': avg_field_length(examples, 'conversations')
        },

        'sample_example': sample
    }

    return report


def generate_markdown_report(report: Dict[str, Any]) -> str:
    """Generate human-readable markdown report."""
    md = []
    md.append("# SecureCode v2.0 Baseline Verification Report")
    md.append("")
    md.append(f"**Analysis Date:** {report['metadata']['analysis_date']}")
    md.append(f"**Dataset Path:** {report['metadata']['dataset_path']}")
    md.append(f"**Total Examples:** {report['metadata']['total_examples']}")
    md.append("")

    # Schema section
    md.append("## Schema Analysis")
    md.append("")
    md.append("### Top-Level Keys")
    md.append("")
    for key in report['schema']['top_level_keys']:
        coverage = report['schema']['key_coverage'].get(key, {})
        percent = coverage.get('percent', 0)
        count = coverage.get('count', 0)
        md.append(f"- `{key}`: {count} examples ({percent}%)")
    md.append("")

    md.append("### All Nested Keys (Flattened)")
    md.append("")
    for key in sorted(report['schema']['all_nested_keys'])[:30]:  # Limit to first 30
        md.append(f"- `{key}`")
    if len(report['schema']['all_nested_keys']) > 30:
        md.append(f"- ... and {len(report['schema']['all_nested_keys']) - 30} more")
    md.append("")

    # Turn structure
    md.append("## Turn Structure Analysis")
    md.append("")
    md.append("### Formats")
    md.append("")
    for format_type, count in report['turn_structure']['formats'].items():
        md.append(f"- **{format_type}**: {count} examples")
    md.append("")

    md.append("### Turn Distribution")
    md.append("")
    for turn_count, count in sorted(report['turn_structure']['turn_distribution'].items()):
        md.append(f"- **{turn_count} turns**: {count} examples")
    md.append("")

    md.append("### Common Role Patterns (Top 10)")
    md.append("")
    for pattern, count in list(report['turn_structure']['role_patterns'].items())[:10]:
        md.append(f"- `{pattern}`: {count} examples")
    md.append("")

    # Distributions
    md.append("## Content Distribution")
    md.append("")

    for dist_name, dist_data in report['distributions'].items():
        if dist_data and dist_data != {'_missing': report['metadata']['total_examples']}:
            md.append(f"### {dist_name.replace('_', ' ').title()}")
            md.append("")
            for value, count in sorted(dist_data.items(), key=lambda x: x[1], reverse=True):
                percent = round(count / report['metadata']['total_examples'] * 100, 1)
                md.append(f"- **{value}**: {count} ({percent}%)")
            md.append("")

    # Statistics
    md.append("## Key Statistics")
    md.append("")
    for stat_name, stat_value in report['statistics'].items():
        label = stat_name.replace('_', ' ').title()
        if isinstance(stat_value, float):
            md.append(f"- **{label}**: {stat_value:.2f}")
        else:
            percent = round(stat_value / report['metadata']['total_examples'] * 100, 1)
            md.append(f"- **{label}**: {stat_value} ({percent}%)")
    md.append("")

    # Sample
    md.append("## Sample Example")
    md.append("")
    md.append("```json")
    md.append(json.dumps(report['sample_example'], indent=2)[:2000])  # Limit to 2000 chars
    if len(json.dumps(report['sample_example'])) > 2000:
        md.append("... (truncated)")
    md.append("```")
    md.append("")

    # Findings
    md.append("## Key Findings")
    md.append("")

    # Determine format
    if report['turn_structure']['formats'].get('conversations', 0) > 0:
        md.append("✅ Dataset uses `conversations` format (not `messages`)")
    elif report['turn_structure']['formats'].get('messages', 0) > 0:
        md.append("⚠️ Dataset uses `messages` format (needs conversion to `conversations`)")
    md.append("")

    # Check multi-turn
    single_turn = report['turn_structure']['turn_distribution'].get('1', 0) + \
                  report['turn_structure']['turn_distribution'].get('2', 0)
    multi_turn = report['metadata']['total_examples'] - single_turn

    if multi_turn > report['metadata']['total_examples'] * 0.5:
        md.append(f"✅ Dataset is primarily multi-turn ({multi_turn} examples, {round(multi_turn/report['metadata']['total_examples']*100, 1)}%)")
    else:
        md.append(f"⚠️ Dataset is primarily single-turn ({single_turn} examples, {round(single_turn/report['metadata']['total_examples']*100, 1)}%)")
    md.append("")

    # Check AI/ML coverage
    ai_ml_count = sum(v for k, v in report['distributions']['categories'].items()
                      if 'ai' in k.lower() or 'ml' in k.lower())
    if ai_ml_count > 0:
        md.append(f"✅ Dataset includes AI/ML security examples ({ai_ml_count} examples)")
    else:
        md.append("⚠️ Dataset does NOT include AI/ML security category")
    md.append("")

    # Check OWASP coverage
    if report['distributions']['owasp_2021'] and \
       report['distributions']['owasp_2021'] != {'_missing': report['metadata']['total_examples']}:
        md.append(f"✅ Dataset includes OWASP mappings ({len([k for k in report['distributions']['owasp_2021'].keys() if k != '_missing'])} categories)")
    else:
        md.append("⚠️ Dataset does NOT include OWASP mappings")
    md.append("")

    return "\n".join(md)


def main():
    if len(sys.argv) < 2:
        print("Usage: python verify_v2_baseline.py /path/to/securecode-v2.0/")
        print("\nThis script analyzes the actual SecureCode v2.0 dataset to verify:")
        print("  - Schema structure (keys, fields, nesting)")
        print("  - Turn structure (single vs multi-turn conversations)")
        print("  - Content distribution (languages, categories, OWASP coverage)")
        print("  - Format (messages vs conversations)")
        sys.exit(1)

    dataset_path = Path(sys.argv[1])

    if not dataset_path.exists():
        print(f"Error: Path does not exist: {dataset_path}")
        sys.exit(1)

    # Run analysis
    report = analyze_securecode_v2(dataset_path)

    # Save JSON report
    json_output = Path("baseline-report.json")
    with open(json_output, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f"\n✅ JSON report saved: {json_output}")

    # Save markdown report
    md_report = generate_markdown_report(report)
    md_output = Path("baseline-report.md")
    with open(md_output, 'w', encoding='utf-8') as f:
        f.write(md_report)
    print(f"✅ Markdown report saved: {md_output}")

    print(f"\n{'='*60}")
    print("Analysis complete!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
