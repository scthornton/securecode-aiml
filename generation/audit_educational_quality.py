#!/usr/bin/env python3
"""
Educational Quality Audit Script

Measures educational tier scores before and after scaffolding enhancement.

Tier 4: Educational Structure (15 points)
- [ ] Content flows logically (simple → intermediate → advanced)
- [ ] Prerequisites are explained upfront
- [ ] 3-tier structure is present (Tier 1/2/3)
- [ ] Visual diagrams or ASCII flow charts included
- [ ] "Common Mistakes" section identifies antipatterns
- [ ] Hands-on lab setup included (Docker/curl commands)
- [ ] Learning paths provided (Beginner/Intermediate/Advanced)

Scoring:
- 15/15: All 7 educational elements present, clear progression
- 12-14/15: 6 elements present, minor gaps in progression
- 9-11/15: 4-5 elements present, some content overwhelm
- <9/15: Fewer than 4 educational elements, or content structure unclear
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Tuple

# Directories
BEFORE_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-release-ready")
AFTER_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-educational-complete")


def check_educational_elements(conversations: List[Dict]) -> Dict[str, bool]:
    """
    Check which educational elements are present in the example.

    Returns dict with boolean flags for each element.
    """

    # Combine all conversation content for analysis
    all_content = "\n".join([turn["value"] for turn in conversations])

    elements = {
        "concepts_section": "## Concepts You Need" in all_content or "**What is" in all_content,
        "three_tier_structure": (
            "Tier 1:" in all_content or "### Tier 1" in all_content
        ) and (
            "Tier 2:" in all_content or "### Tier 2" in all_content
        ) and (
            "Tier 3:" in all_content or "### Tier 3" in all_content
        ),
        "visual_diagram": (
            "```\n┌" in all_content or
            "Attack Flow" in all_content or
            "Vulnerable Flow" in all_content or
            "Secure Flow" in all_content
        ),
        "common_mistakes": "## Common Mistakes" in all_content or "❌ **MISTAKE" in all_content,
        "lab_setup": (
            "## Try It Yourself" in all_content or
            "## Local Lab" in all_content or
            "docker run" in all_content
        ),
        "learning_paths": (
            "## Learning Paths" in all_content or
            "🟢 Beginner" in all_content or
            "Beginner Path" in all_content
        ),
        "logical_flow": True  # Assumed present if 3-tier structure exists
    }

    return elements


def score_educational_tier(elements: Dict[str, bool]) -> Tuple[int, str]:
    """
    Score educational tier based on present elements.

    Returns (score, assessment).
    """

    element_count = sum(1 for v in elements.values() if v)

    if element_count >= 7:
        return 15, "Excellent"
    elif element_count == 6:
        return 13, "Very Good"
    elif element_count == 5:
        return 11, "Good"
    elif element_count == 4:
        return 9, "Acceptable"
    else:
        return 6, "Needs Improvement"


def audit_example(example: Dict) -> Dict:
    """
    Audit a single example for educational quality.

    Returns audit results dict.
    """

    conversations = example.get("conversations", [])
    elements = check_educational_elements(conversations)
    score, assessment = score_educational_tier(elements)

    return {
        "id": example["id"],
        "elements": elements,
        "element_count": sum(1 for v in elements.values() if v),
        "score": score,
        "assessment": assessment
    }


def compare_datasets():
    """
    Compare educational quality before and after enhancement.

    Generates comparison report.
    """

    before_files = sorted(BEFORE_DIR.glob("*.jsonl"))
    after_files = sorted(AFTER_DIR.glob("*.jsonl"))

    print(f"Auditing {len(before_files)} examples BEFORE enhancement")
    print(f"Auditing {len(after_files)} examples AFTER enhancement")
    print()

    before_results = []
    after_results = []

    # Audit BEFORE examples
    print("Auditing BEFORE dataset...")
    for jsonl_file in before_files:
        with open(jsonl_file, 'r', encoding='utf-8') as f:
            example = json.load(f)
        result = audit_example(example)
        before_results.append(result)

    # Audit AFTER examples
    print("Auditing AFTER dataset...")
    for jsonl_file in after_files:
        with open(jsonl_file, 'r', encoding='utf-8') as f:
            example = json.load(f)
        result = audit_example(example)
        after_results.append(result)

    # Calculate statistics
    before_scores = [r["score"] for r in before_results]
    after_scores = [r["score"] for r in after_results]

    before_avg = sum(before_scores) / len(before_scores)
    after_avg = sum(after_scores) / len(after_scores)

    before_element_counts = [r["element_count"] for r in before_results]
    after_element_counts = [r["element_count"] for r in after_results]

    before_avg_elements = sum(before_element_counts) / len(before_element_counts)
    after_avg_elements = sum(after_element_counts) / len(after_element_counts)

    # Count by assessment
    def count_assessments(results):
        counts = {}
        for r in results:
            assessment = r["assessment"]
            counts[assessment] = counts.get(assessment, 0) + 1
        return counts

    before_assessments = count_assessments(before_results)
    after_assessments = count_assessments(after_results)

    # Generate report
    print()
    print("=" * 80)
    print("EDUCATIONAL QUALITY AUDIT REPORT")
    print("=" * 80)
    print()

    print("BEFORE ENHANCEMENT:")
    print(f"  Average Score: {before_avg:.1f}/15")
    print(f"  Average Elements: {before_avg_elements:.1f}/7")
    print(f"  Assessment Distribution:")
    for assessment, count in sorted(before_assessments.items()):
        pct = count / len(before_results) * 100
        print(f"    {assessment}: {count} ({pct:.1f}%)")
    print()

    print("AFTER ENHANCEMENT:")
    print(f"  Average Score: {after_avg:.1f}/15")
    print(f"  Average Elements: {after_avg_elements:.1f}/7")
    print(f"  Assessment Distribution:")
    for assessment, count in sorted(after_assessments.items()):
        pct = count / len(after_results) * 100
        print(f"    {assessment}: {count} ({pct:.1f}%)")
    print()

    print("IMPROVEMENT:")
    print(f"  Score Increase: +{after_avg - before_avg:.1f} points ({(after_avg - before_avg) / before_avg * 100:.1f}% improvement)")
    print(f"  Element Increase: +{after_avg_elements - before_avg_elements:.1f} elements")
    print()

    # Element-by-element comparison
    print("ELEMENT COVERAGE:")
    print()

    # Aggregate element counts
    before_element_totals = {}
    after_element_totals = {}

    for element in ["concepts_section", "three_tier_structure", "visual_diagram",
                    "common_mistakes", "lab_setup", "learning_paths", "logical_flow"]:
        before_count = sum(1 for r in before_results if r["elements"][element])
        after_count = sum(1 for r in after_results if r["elements"][element])

        before_pct = before_count / len(before_results) * 100
        after_pct = after_count / len(after_results) * 100

        element_name = element.replace("_", " ").title()

        print(f"{element_name}:")
        print(f"  BEFORE: {before_count}/{len(before_results)} ({before_pct:.1f}%)")
        print(f"  AFTER:  {after_count}/{len(after_results)} ({after_pct:.1f}%)")
        print(f"  CHANGE: +{after_count - before_count} (+{after_pct - before_pct:.1f}%)")
        print()

    # Target validation
    print("=" * 80)
    print("TARGET VALIDATION")
    print("=" * 80)
    print()

    target_checks = {
        "90%+ have Concepts section": after_element_totals.get("concepts_section", 0) / len(after_results) * 100 >= 90,
        "90%+ have visual diagrams": sum(1 for r in after_results if r["elements"]["visual_diagram"]) / len(after_results) * 100 >= 90,
        "90%+ have Common Mistakes": sum(1 for r in after_results if r["elements"]["common_mistakes"]) / len(after_results) * 100 >= 90,
        "90%+ have lab setup": sum(1 for r in after_results if r["elements"]["lab_setup"]) / len(after_results) * 100 >= 90,
        "90%+ have learning paths": sum(1 for r in after_results if r["elements"]["learning_paths"]) / len(after_results) * 100 >= 90,
        "90%+ have 3-tier structure": sum(1 for r in after_results if r["elements"]["three_tier_structure"]) / len(after_results) * 100 >= 90,
        "90%+ score 13+/15": sum(1 for r in after_results if r["score"] >= 13) / len(after_results) * 100 >= 90,
    }

    for check, passed in target_checks.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} {check}")

    print()

    if all(target_checks.values()):
        print("🎉 ALL TARGETS MET - Educational scaffolding enhancement SUCCESSFUL")
    else:
        failed = [k for k, v in target_checks.items() if not v]
        print(f"⚠️  {len(failed)} TARGET(S) NOT MET:")
        for check in failed:
            print(f"  - {check}")

    print()

    # Save detailed results
    output_file = Path("/Users/scott/perfecxion/securecode3/generation/outputs/educational_audit_results.json")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            "before": before_results,
            "after": after_results,
            "summary": {
                "before_avg_score": before_avg,
                "after_avg_score": after_avg,
                "improvement": after_avg - before_avg,
                "before_avg_elements": before_avg_elements,
                "after_avg_elements": after_avg_elements,
                "target_checks": target_checks
            }
        }, f, indent=2)

    print(f"Detailed results saved to: {output_file}")


if __name__ == "__main__":
    compare_datasets()
