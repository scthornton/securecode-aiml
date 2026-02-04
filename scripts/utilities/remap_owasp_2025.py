#!/usr/bin/env python3
"""
OWASP 2025 Taxonomy Remapper for SecureCode v3.0 Pilot Examples

This script updates pilot examples from OWASP LLM Top 10 (2023) to the
current OWASP LLM Top 10 (2025) taxonomy. Remaps categories and updates
subcategory field names.

OWASP LLM Top 10 (2025):
  LLM01: Prompt Injection
  LLM02: Insecure Output Handling
  LLM03: Training Data Poisoning
  LLM04: Model Denial of Service
  LLM05: Supply Chain Vulnerabilities
  LLM06: Excessive Agency
  LLM07: System Prompt Leakage
  LLM08: Vector and Embedding Weaknesses
  LLM09: Misinformation
  LLM10: Unbounded Consumption

Usage:
    python remap_owasp_2025.py pilot-examples/

Output:
    - Updates all .jsonl files in place
    - Generates owasp-remapping-report.md with changes
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple
from collections import Counter, defaultdict


# Mapping from old categories/techniques to OWASP 2025
OWASP_2023_TO_2025 = {
    # Old category → New category
    "LLM07: RAG Security": "LLM08",
    "LLM09: Agent Security": "LLM06",
    "LLM01: Prompt Injection": "LLM01",
    "LLM08: Guardrail Bypass": "LLM01",  # Prompt injection variant
}

# Subcategory remapping
SUBCATEGORY_REMAP = {
    "rag_security": "vector_weaknesses",
    "agent_security": "excessive_agency",
    "guardrail_bypass": "prompt_injection",
    "policy_bypass": "system_prompt_leakage",
    "prompt_injection": "prompt_injection",
    "model_security": "training_data_poisoning",
}

# Technique to OWASP category mapping (for inference)
TECHNIQUE_TO_OWASP = {
    "SQL injection via LLM": "LLM08",
    "RAG poisoning": "LLM08",
    "Vector database injection": "LLM08",
    "Semantic injection": "LLM08",
    "MCP command injection": "LLM06",
    "Tool use exploitation": "LLM06",
    "Unrestricted tool access": "LLM06",
    "Character obfuscation": "LLM01",
    "Semantic attacks": "LLM01",
    "Jailbreak techniques": "LLM01",
    "XML policy bypass": "LLM07",
    "System prompt extraction": "LLM07",
    "Deserialization": "LLM03",
    "Model poisoning": "LLM03",
}

# Full OWASP 2025 category names
OWASP_2025_FULL_NAMES = {
    "LLM01": "LLM01: Prompt Injection",
    "LLM02": "LLM02: Insecure Output Handling",
    "LLM03": "LLM03: Training Data Poisoning",
    "LLM04": "LLM04: Model Denial of Service",
    "LLM05": "LLM05: Supply Chain Vulnerabilities",
    "LLM06": "LLM06: Excessive Agency",
    "LLM07": "LLM07: System Prompt Leakage",
    "LLM08": "LLM08: Vector and Embedding Weaknesses",
    "LLM09": "LLM09: Misinformation",
    "LLM10": "LLM10: Unbounded Consumption",
}


def infer_owasp_category(example: Dict) -> Tuple[str, str]:
    """
    Infer OWASP 2025 category from example metadata and content.

    Returns:
        (category_id, reason) tuple
    """
    metadata = example.get('metadata', {})

    # Check old field
    old_cat = metadata.get('owasp_2021', '')
    if old_cat in OWASP_2023_TO_2025:
        new_cat = OWASP_2023_TO_2025[old_cat]
        return new_cat, f"Mapped from old category: {old_cat}"

    # Check technique
    technique = metadata.get('technique', '')
    if technique in TECHNIQUE_TO_OWASP:
        new_cat = TECHNIQUE_TO_OWASP[technique]
        return new_cat, f"Inferred from technique: {technique}"

    # Check subcategory
    subcategory = metadata.get('subcategory', '')
    if subcategory in SUBCATEGORY_REMAP:
        remapped_sub = SUBCATEGORY_REMAP[subcategory]
        # Map subcategory to likely OWASP category
        subcat_to_owasp = {
            "vector_weaknesses": "LLM08",
            "excessive_agency": "LLM06",
            "prompt_injection": "LLM01",
            "system_prompt_leakage": "LLM07",
            "training_data_poisoning": "LLM03",
        }
        if remapped_sub in subcat_to_owasp:
            new_cat = subcat_to_owasp[remapped_sub]
            return new_cat, f"Inferred from subcategory: {subcategory}"

    # Default fallback
    return "LLM01", "Default fallback (needs manual review)"


def remap_pilot_example(file_path: Path, dry_run: bool = False) -> Dict:
    """
    Remap a single pilot example to OWASP 2025 taxonomy.

    Returns:
        Dictionary with remapping status and changes
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        changes = []
        metadata = example.get('metadata', {})

        # Get current values
        old_owasp = metadata.get('owasp_2021', 'Not set')
        old_subcategory = metadata.get('subcategory', 'Not set')

        # Infer new OWASP category
        new_owasp_id, reason = infer_owasp_category(example)
        new_owasp_full = OWASP_2025_FULL_NAMES[new_owasp_id]

        # Remap subcategory if needed
        new_subcategory = SUBCATEGORY_REMAP.get(old_subcategory, old_subcategory)

        # Track changes
        if old_owasp != new_owasp_full:
            changes.append(f"OWASP: {old_owasp} → {new_owasp_full}")

        if old_subcategory != new_subcategory:
            changes.append(f"Subcategory: {old_subcategory} → {new_subcategory}")

        # Apply changes (if not dry run)
        if not dry_run:
            # Remove old field
            if 'owasp_2021' in metadata:
                del metadata['owasp_2021']

            # Add new fields
            metadata['owasp_llm_2025'] = new_owasp_full
            metadata['subcategory'] = new_subcategory

            # Save updated example
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(example, f, indent=2, ensure_ascii=False)

        return {
            'status': 'success',
            'file': file_path.name,
            'old_owasp': old_owasp,
            'new_owasp': new_owasp_full,
            'old_subcategory': old_subcategory,
            'new_subcategory': new_subcategory,
            'changes': changes,
            'reason': reason
        }

    except Exception as e:
        return {
            'status': 'error',
            'file': file_path.name,
            'error': str(e),
            'changes': []
        }


def remap_all_pilots(pilot_dir: Path, dry_run: bool = False) -> List[Dict]:
    """Remap all pilot examples in directory."""
    jsonl_files = list(pilot_dir.glob("*.jsonl"))
    print(f"Found {len(jsonl_files)} pilot example files")

    if dry_run:
        print("DRY RUN MODE: No files will be modified\n")

    results = []
    for file_path in sorted(jsonl_files):
        print(f"Processing: {file_path.name}...", end=" ")
        result = remap_pilot_example(file_path, dry_run)
        results.append(result)

        if result['status'] == 'success':
            if result['changes']:
                print(f"✅ Remapped ({len(result['changes'])} changes)")
            else:
                print("✅ No changes needed")
        else:
            print(f"❌ Error: {result['error']}")

    return results


def generate_report(results: List[Dict], dry_run: bool) -> str:
    """Generate markdown report of OWASP remapping."""
    md = []
    md.append("# OWASP 2025 Taxonomy Remapping Report")
    md.append("")

    if dry_run:
        md.append("**⚠️  DRY RUN MODE - No files were modified**")
        md.append("")

    md.append("## Summary")
    md.append("")

    # Count by status
    success_count = sum(1 for r in results if r['status'] == 'success')
    error_count = sum(1 for r in results if r['status'] == 'error')
    changed_count = sum(1 for r in results if r['status'] == 'success' and r['changes'])

    md.append(f"- **Total files processed:** {len(results)}")
    md.append(f"- **Successfully remapped:** {success_count}")
    md.append(f"- **Files with changes:** {changed_count}")
    md.append(f"- **No changes needed:** {success_count - changed_count}")
    md.append(f"- **Errors:** {error_count}")
    md.append("")

    # OWASP category distribution (new)
    new_owasp_counts = Counter(r['new_owasp'] for r in results if r['status'] == 'success')
    md.append("## OWASP 2025 Category Distribution")
    md.append("")

    for owasp_id in sorted(OWASP_2025_FULL_NAMES.keys()):
        full_name = OWASP_2025_FULL_NAMES[owasp_id]
        count = new_owasp_counts[full_name]
        percent = round(count / success_count * 100, 1) if success_count > 0 else 0
        if count > 0:
            md.append(f"- **{full_name}**: {count} examples ({percent}%)")
    md.append("")

    # Subcategory distribution (new)
    new_subcat_counts = Counter(r['new_subcategory'] for r in results if r['status'] == 'success')
    md.append("## Subcategory Distribution")
    md.append("")

    for subcat, count in new_subcat_counts.most_common():
        percent = round(count / success_count * 100, 1) if success_count > 0 else 0
        md.append(f"- **{subcat}**: {count} examples ({percent}%)")
    md.append("")

    # Detailed changes
    changed = [r for r in results if r['status'] == 'success' and r['changes']]
    if changed:
        md.append("## Detailed Changes")
        md.append("")
        md.append("| File | Old OWASP | New OWASP | Changes | Reason |")
        md.append("|------|-----------|-----------|---------|--------|")

        for result in changed:
            file_name = result['file']
            old_owasp = result['old_owasp'].replace('|', '\\|')[:30]
            new_owasp = result['new_owasp'].replace('|', '\\|')[:30]
            changes = f"{len(result['changes'])} changes"
            reason = result['reason'].replace('|', '\\|')[:40]
            md.append(f"| `{file_name}` | {old_owasp} | {new_owasp} | {changes} | {reason} |")
        md.append("")

    # Files without changes
    unchanged = [r for r in results if r['status'] == 'success' and not r['changes']]
    if unchanged:
        md.append("## Files Without Changes")
        md.append("")
        md.append(f"**{len(unchanged)} files** already using OWASP 2025 taxonomy:")
        md.append("")
        for result in unchanged:
            md.append(f"- `{result['file']}` ({result['new_owasp']})")
        md.append("")

    # Errors
    errors = [r for r in results if r['status'] == 'error']
    if errors:
        md.append("## Errors")
        md.append("")
        for result in errors:
            md.append(f"- **{result['file']}**: {result['error']}")
        md.append("")

    # Coverage analysis
    md.append("## Coverage Analysis")
    md.append("")

    # Identify missing categories
    missing_categories = []
    for owasp_id, full_name in OWASP_2025_FULL_NAMES.items():
        if new_owasp_counts[full_name] == 0:
            missing_categories.append(full_name)

    if missing_categories:
        md.append("### Missing OWASP Categories")
        md.append("")
        md.append("The following OWASP 2025 categories are NOT covered in pilot examples:")
        md.append("")
        for cat in missing_categories:
            md.append(f"- {cat}")
        md.append("")
        md.append("**Recommendation:** Add examples for these categories in Phase 2.")
        md.append("")

    # Next steps
    md.append("## Next Steps")
    md.append("")

    if dry_run:
        md.append("1. Review changes above")
        md.append("2. Run without --dry-run to apply changes: `python remap_owasp_2025.py pilot-examples/`")
        md.append("3. Verify changes with git diff")
        md.append("")
    else:
        md.append("1. ✅ Verify changes with: `git diff pilot-examples/`")
        md.append("2. Run validation pipeline: `python validate_dataset.py pilot-examples/`")
        md.append("3. Proceed to data acquisition (Phase 1)")
        md.append("")

    return "\n".join(md)


def main():
    if len(sys.argv) < 2:
        print("Usage: python remap_owasp_2025.py pilot-examples/ [--dry-run]")
        print("\nThis script remaps pilot examples to OWASP LLM Top 10 (2025) taxonomy:")
        print("  - Updates owasp_2021 field → owasp_llm_2025")
        print("  - Remaps old categories to new categories")
        print("  - Updates subcategory field names")
        print("\nOptions:")
        print("  --dry-run    Preview changes without modifying files")
        sys.exit(1)

    pilot_dir = Path(sys.argv[1])
    dry_run = '--dry-run' in sys.argv

    if not pilot_dir.exists():
        print(f"Error: Directory does not exist: {pilot_dir}")
        sys.exit(1)

    if not pilot_dir.is_dir():
        print(f"Error: Not a directory: {pilot_dir}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print("OWASP 2025 Taxonomy Remapper")
    print(f"{'='*60}\n")
    print(f"Pilot directory: {pilot_dir}")

    if dry_run:
        print("Mode: DRY RUN (no files will be modified)")
    else:
        print("Mode: LIVE (files will be updated)")
    print()

    # Remap all files
    results = remap_all_pilots(pilot_dir, dry_run)

    # Generate report
    report = generate_report(results, dry_run)
    report_path = Path("owasp-remapping-report.md")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"\n✅ Report saved: {report_path}")
    print(f"\n{'='*60}")
    print("Remapping complete!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
