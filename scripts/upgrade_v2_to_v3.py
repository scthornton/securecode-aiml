#!/usr/bin/env python3
"""
Upgrade SecureCode v2.0 examples to v3.0 schema.

Changes:
1. Add grounding tier fields (grounding_tier, grounding_source, grounding_source_type)
2. Convert OWASP 2021 → OWASP LLM 2025 taxonomy
3. Convert quantitative business_impact claims to qualitative
4. Validate schema compliance

Usage:
    python upgrade_v2_to_v3.py --input securecode-v2/data --output v3-upgraded --validate
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, Tuple, List
from datetime import datetime
from collections import Counter

# OWASP 2021 → OWASP LLM 2025 mapping
OWASP_MAPPING = {
    # Traditional web app categories → AI/ML security categories
    "A01:2021-Broken Access Control": "LLM06: Excessive Agency",
    "A02:2021-Cryptographic Failures": "LLM10: Model Theft",
    "A03:2021-Injection": "LLM01: Prompt Injection",
    "A04:2021-Insecure Design": "LLM07: Insecure Plugin Design",
    "A05:2021-Security Misconfiguration": "LLM05: Supply Chain Vulnerabilities",
    "A06:2021-Vulnerable and Outdated Components": "LLM05: Supply Chain Vulnerabilities",
    "A07:2021-Identification and Authentication Failures": "LLM06: Excessive Agency",
    "A08:2021-Software and Data Integrity Failures": "LLM03: Training Data Poisoning",
    "A09:2021-Security Logging and Monitoring Failures": "LLM09: Overreliance",
    "A10:2021-Server-Side Request Forgery": "LLM02: Insecure Output Handling",

    # AI/ML specific categories (if already present in v2)
    "AI/ML Security Threats": "LLM01: Prompt Injection",  # Generic catch-all
}

# Category-based mapping fallback
CATEGORY_TO_OWASP_LLM = {
    "ai_ml_security": "LLM01: Prompt Injection",
    "ai_security": "LLM01: Prompt Injection",
    "prompt_injection": "LLM01: Prompt Injection",
    "injection": "LLM01: Prompt Injection",
    "xss": "LLM02: Insecure Output Handling",
    "sql_injection": "LLM02: Insecure Output Handling",
    "command_injection": "LLM02: Insecure Output Handling",
    "authentication": "LLM06: Excessive Agency",
    "authorization": "LLM06: Excessive Agency",
    "auth_failures": "LLM06: Excessive Agency",
    "cryptography": "LLM10: Model Theft",
    "dependencies": "LLM05: Supply Chain Vulnerabilities",
    "misconfiguration": "LLM05: Supply Chain Vulnerabilities",
    "logging": "LLM09: Overreliance",
    "ssrf": "LLM02: Insecure Output Handling",
    "design_flaws": "LLM07: Insecure Plugin Design",
    "integrity": "LLM03: Training Data Poisoning",
}

# Quantitative pattern conversions
QUANTITATIVE_CONVERSIONS = [
    # Dollar amounts
    (r'\$[\d,]+\.?[\d]*\s*(?:million|billion|thousand|M|B|K)?', 'significant financial'),
    (r'\$[\d,]+[MBK]?', 'substantial financial'),

    # Record counts
    (r'[\d,]+\s+(?:million|billion|thousand|M|B|K)?\s+(?:records|accounts|users|customers)', 'large-scale'),
    (r'[\d,]+(?:M|K)?\s+(?:records|accounts)', 'substantial'),

    # Percentages with specific numbers
    (r'\d+%\s+of\s+[\d,]+\s+(?:users|systems|accounts)', 'significant portion of'),

    # Time periods with numbers
    (r'[\d,]+\s+(?:hours|days|weeks|months)\s+of\s+(?:downtime|outage)', 'extended'),

    # Revenue/cost figures
    (r'[\d,]+\s+in\s+(?:revenue|losses|costs|fines|penalties)', 'substantial'),
]


class V2ToV3Upgrader:
    """Upgrade SecureCode v2.0 examples to v3.0 schema."""

    def __init__(self):
        self.stats = {
            'processed': 0,
            'upgraded': 0,
            'failed': 0,
            'grounding_tiers': Counter(),
            'owasp_mappings': Counter(),
            'quantitative_conversions': 0
        }

    def determine_grounding_tier(self, example: Dict) -> Tuple[str, str, str]:
        """
        Determine grounding tier based on example content.

        Returns: (tier, source, source_type)
        """
        context = example.get('context', {})
        cve = context.get('cve')
        incident = context.get('real_world_incident', '')
        year = context.get('year', 0)

        # T1: Has CVE reference
        if cve and cve != "null" and cve is not None:
            return 'T1', cve, 'cve_nvd'

        # T2: Real-world incident from 2023-2025 with specific company/date
        if incident and incident != 'NEEDS_HUMAN_REVIEW':
            # Check for specific company names, dates, or vendors
            incident_lower = incident.lower()
            t2_indicators = [
                'norton', 'lifelock', 'microsoft', 'google', 'meta', 'openai',
                'anthropic', 'chatgpt', 'bing', '2023', '2024', '2025',
                'attack', 'breach', 'incident', 'vulnerability'
            ]

            if any(indicator in incident_lower for indicator in t2_indicators):
                if year >= 2023:
                    return 'T2', f"{incident[:60]}...", 'vendor_advisory'

        # T3: Has real incident but older or less specific
        if incident and year < 2023 and year > 2015:
            return 'T3', 'Historical security incident', 'documented_incident'

        # T4: Generic or no clear grounding
        return 'T4', 'Synthetic example', 'synthetic'

    def map_owasp_category(self, example: Dict) -> str:
        """Map OWASP 2021 category to OWASP LLM 2025."""
        metadata = example.get('metadata', {})
        owasp_2021 = metadata.get('owasp_2021', '')
        category = metadata.get('category', '')
        subcategory = metadata.get('subcategory', '')

        # Try direct mapping first
        if owasp_2021 in OWASP_MAPPING:
            return OWASP_MAPPING[owasp_2021]

        # Try subcategory mapping
        if subcategory in CATEGORY_TO_OWASP_LLM:
            return CATEGORY_TO_OWASP_LLM[subcategory]

        # Try category mapping
        if category in CATEGORY_TO_OWASP_LLM:
            return CATEGORY_TO_OWASP_LLM[category]

        # Default fallback
        return "LLM01: Prompt Injection"  # Most common category

    def convert_quantitative_to_qualitative(self, text: str) -> Tuple[str, bool]:
        """
        Convert quantitative business impact claims to qualitative.

        Returns: (converted_text, was_modified)
        """
        if not text:
            return text, False

        original = text
        modified = False

        for pattern, replacement in QUANTITATIVE_CONVERSIONS:
            matches = list(re.finditer(pattern, text, re.IGNORECASE))
            if matches:
                for match in reversed(matches):  # Process from end to avoid offset issues
                    matched_text = match.group(0)

                    # Context-aware replacement
                    if 'aggregate' in text.lower() or 'total' in text.lower():
                        qualifier = 'substantial'
                    elif 'estimated' in text.lower() or 'approximately' in text.lower():
                        qualifier = 'significant'
                    else:
                        qualifier = replacement

                    # Replace the number with qualitative term
                    text = text[:match.start()] + qualifier + text[match.end():]
                    modified = True

        return text, modified

    def upgrade_example(self, example: Dict) -> Dict:
        """Upgrade a single v2.0 example to v3.0 schema."""
        upgraded = example.copy()

        # 1. Add grounding tier fields
        tier, source, source_type = self.determine_grounding_tier(example)
        upgraded['metadata']['grounding_tier'] = tier
        upgraded['metadata']['grounding_source'] = source
        upgraded['metadata']['grounding_source_type'] = source_type
        self.stats['grounding_tiers'][tier] += 1

        # 2. Map OWASP category
        owasp_llm_2025 = self.map_owasp_category(example)
        upgraded['metadata']['owasp_llm_2025'] = owasp_llm_2025
        self.stats['owasp_mappings'][owasp_llm_2025] += 1

        # Keep original for reference
        upgraded['metadata']['owasp_2021_original'] = example['metadata'].get('owasp_2021', '')

        # 3. Convert quantitative business impact to qualitative
        business_impact = upgraded.get('context', {}).get('business_impact', '')
        if business_impact:
            converted, was_modified = self.convert_quantitative_to_qualitative(business_impact)
            if was_modified:
                upgraded['context']['business_impact'] = converted
                self.stats['quantitative_conversions'] += 1

        # 4. Update metadata timestamp
        upgraded['metadata']['upgraded_to_v3'] = datetime.now().strftime("%Y-%m-%d")

        return upgraded

    def validate_v3_example(self, example: Dict) -> Tuple[bool, List[str]]:
        """Validate that example meets v3.0 schema requirements."""
        issues = []

        # Required v3.0 fields
        required_metadata = [
            'lang', 'category', 'subcategory', 'owasp_llm_2025',
            'grounding_tier', 'grounding_source', 'grounding_source_type'
        ]

        metadata = example.get('metadata', {})
        for field in required_metadata:
            if field not in metadata or not metadata[field]:
                issues.append(f"Missing required metadata field: {field}")

        # Validate grounding tier
        tier = metadata.get('grounding_tier')
        if tier not in ['T1', 'T2', 'T3', 'T4']:
            issues.append(f"Invalid grounding_tier: {tier}")

        # Validate OWASP LLM 2025 format
        owasp = metadata.get('owasp_llm_2025', '')
        if not owasp.startswith('LLM'):
            issues.append(f"Invalid owasp_llm_2025 format: {owasp}")

        # Validate conversations
        conversations = example.get('conversations', [])
        if len(conversations) != 4:
            issues.append(f"Expected 4 conversation turns, found {len(conversations)}")

        return len(issues) == 0, issues

    def process_file(self, input_file: Path, output_dir: Path) -> bool:
        """Process a single JSONL file."""
        try:
            output_file = output_dir / input_file.name
            upgraded_examples = []

            with open(input_file, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    try:
                        example = json.loads(line.strip())
                        self.stats['processed'] += 1

                        # Upgrade to v3.0
                        upgraded = self.upgrade_example(example)

                        # Validate
                        is_valid, issues = self.validate_v3_example(upgraded)
                        if not is_valid:
                            print(f"  Warning: {input_file.name}:{line_num} validation issues: {issues}")

                        upgraded_examples.append(upgraded)
                        self.stats['upgraded'] += 1

                    except json.JSONDecodeError as e:
                        print(f"  Error parsing {input_file.name}:{line_num}: {e}")
                        self.stats['failed'] += 1

            # Write upgraded examples
            with open(output_file, 'w') as f:
                for example in upgraded_examples:
                    f.write(json.dumps(example) + '\n')

            return True

        except Exception as e:
            print(f"Error processing {input_file}: {e}")
            self.stats['failed'] += 1
            return False


def main():
    parser = argparse.ArgumentParser(description='Upgrade SecureCode v2.0 to v3.0')
    parser.add_argument('--input', type=str, default='securecode-v2/data',
                        help='Input directory containing v2.0 JSONL files')
    parser.add_argument('--output', type=str, default='v3-upgraded',
                        help='Output directory for v3.0 files')
    parser.add_argument('--validate', action='store_true',
                        help='Run validation checks')
    parser.add_argument('--dry-run', action='store_true',
                        help='Show what would be done without writing files')

    args = parser.parse_args()

    input_dir = Path(args.input)
    output_dir = Path(args.output)

    if not input_dir.exists():
        print(f"Error: Input directory not found: {input_dir}")
        sys.exit(1)

    if not args.dry_run:
        output_dir.mkdir(exist_ok=True, parents=True)

    # Find all JSONL files (exclude archived duplicates)
    jsonl_files = [
        f for f in input_dir.glob("*.jsonl")
        if not str(f).endswith('_pre_') and 'archived' not in str(f)
    ]

    print(f"\n{'='*70}")
    print(f"SecureCode v2.0 → v3.0 Upgrade")
    print(f"{'='*70}\n")
    print(f"Input:  {input_dir}")
    print(f"Output: {output_dir}")
    print(f"Files:  {len(jsonl_files)}")
    print(f"Mode:   {'DRY RUN' if args.dry_run else 'LIVE'}\n")

    if args.dry_run:
        print("Dry run mode - no files will be written\n")

    upgrader = V2ToV3Upgrader()

    for i, jsonl_file in enumerate(jsonl_files, 1):
        print(f"[{i}/{len(jsonl_files)}] Processing {jsonl_file.name}...")

        if not args.dry_run:
            upgrader.process_file(jsonl_file, output_dir)

    # Print statistics
    print(f"\n{'='*70}")
    print(f"Upgrade Complete")
    print(f"{'='*70}\n")
    print(f"Processed:  {upgrader.stats['processed']} examples")
    print(f"Upgraded:   {upgrader.stats['upgraded']} examples")
    print(f"Failed:     {upgrader.stats['failed']} examples")
    print(f"Quantitative→Qualitative: {upgrader.stats['quantitative_conversions']} conversions")

    print(f"\nGrounding Tier Distribution:")
    for tier in ['T1', 'T2', 'T3', 'T4']:
        count = upgrader.stats['grounding_tiers'][tier]
        pct = (count / upgrader.stats['upgraded'] * 100) if upgrader.stats['upgraded'] > 0 else 0
        print(f"  {tier}: {count:4d} ({pct:5.1f}%)")

    print(f"\nOWASP LLM 2025 Categories:")
    for category, count in sorted(upgrader.stats['owasp_mappings'].items()):
        pct = (count / upgrader.stats['upgraded'] * 100) if upgrader.stats['upgraded'] > 0 else 0
        print(f"  {category:50s} {count:4d} ({pct:5.1f}%)")

    if args.dry_run:
        print(f"\n⚠️  DRY RUN MODE - No files were written")
    else:
        print(f"\n✓ Upgraded files written to: {output_dir}/")
        print(f"\nNext steps:")
        print(f"  1. Review upgraded examples: ls -lh {output_dir}/")
        print(f"  2. Validate schema: python scripts/validate_dataset.py {output_dir}/")
        print(f"  3. Merge with pilot examples")


if __name__ == '__main__':
    main()
