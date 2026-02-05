#!/usr/bin/env python3
"""
Final Quality Validation Script
Samples and validates examples from v2.1 release dataset
"""

import json
import random
from pathlib import Path
from typing import Dict, List, Tuple

DATASET_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-release-ready")

def check_example_quality(file_path: Path) -> Tuple[str, int, List[str]]:
    """Validate example and return quality score with issues"""
    issues = []
    score = 100

    try:
        with open(file_path) as f:
            example = json.load(f)

        example_id = example.get("id", "unknown")

        # Check metadata completeness
        metadata = example.get("metadata", {})
        required_metadata = ["lang", "category", "subcategory", "severity", "owasp_2021", "cwe"]
        for field in required_metadata:
            if not metadata.get(field):
                issues.append(f"Missing metadata.{field}")
                score -= 5

        # Check incident verification
        if not metadata.get("incident_verified", False):
            issues.append("Not incident verified")
            score -= 10

        # Check context completeness
        context = example.get("context", {})
        if not context.get("cve"):
            issues.append("Missing CVE")
            score -= 15

        if not context.get("real_world_incident"):
            issues.append("Missing incident description")
            score -= 10

        if not context.get("references"):
            issues.append("Missing references")
            score -= 5

        # Check conversation structure
        conversations = example.get("conversations", [])
        if len(conversations) < 2:
            issues.append("Incomplete conversation")
            score -= 10

        # Check for 3-tier structure
        content = str(conversations)
        if "Tier 1:" not in content:
            issues.append("Missing Tier 1")
            score -= 15
        if "Tier 2:" not in content:
            issues.append("Missing Tier 2")
            score -= 10
        if "Tier 3:" not in content:
            issues.append("Missing Tier 3")
            score -= 10

        # Check for code examples
        if "```" not in content:
            issues.append("No code examples")
            score -= 10

        # Check for real-world incident section
        if "Real-World Incident" not in content:
            issues.append("Missing incident section")
            score -= 10

        # Check for tests
        if "test" not in content.lower():
            issues.append("No test patterns")
            score -= 5

        # Check security assertions
        if not example.get("security_assertions"):
            issues.append("Missing security assertions")
            score -= 10

        # Check validation
        if not example.get("validation"):
            issues.append("Missing validation")
            score -= 5

        return example_id, max(score, 0), issues

    except Exception as e:
        return file_path.stem, 0, [f"Parse error: {str(e)}"]

def validate_dataset():
    """Validate entire dataset and generate report"""

    print("="*80)
    print("FINAL QUALITY VALIDATION REPORT")
    print("SecureCode v2.1 Dataset")
    print("="*80)
    print()

    # Get all examples
    all_examples = list(DATASET_DIR.glob("*.jsonl"))
    total = len(all_examples)

    print(f"Total examples: {total}")
    print()

    # Validate all examples
    results = []
    for file_path in all_examples:
        example_id, score, issues = check_example_quality(file_path)
        results.append({
            "id": example_id,
            "score": score,
            "issues": issues,
            "path": file_path
        })

    # Calculate statistics
    scores = [r["score"] for r in results]
    avg_score = sum(scores) / len(scores) if scores else 0
    count_95_plus = sum(1 for s in scores if s >= 95)
    count_90_plus = sum(1 for s in scores if s >= 90)
    count_80_plus = sum(1 for s in scores if s >= 80)
    count_below_80 = sum(1 for s in scores if s < 80)

    # Sort by score
    results.sort(key=lambda x: x["score"])

    print("QUALITY DISTRIBUTION")
    print("-"*80)
    print(f"Average score:    {avg_score:.1f}/100")
    print()
    print(f"95+ (Excellent):  {count_95_plus:3d} examples ({count_95_plus/total*100:.1f}%)")
    print(f"90-94 (Good):     {count_90_plus - count_95_plus:3d} examples ({(count_90_plus - count_95_plus)/total*100:.1f}%)")
    print(f"80-89 (Fair):     {count_80_plus - count_90_plus:3d} examples ({(count_80_plus - count_90_plus)/total*100:.1f}%)")
    print(f"<80 (Needs work): {count_below_80:3d} examples ({count_below_80/total*100:.1f}%)")
    print()

    # Show worst examples
    print("LOWEST SCORING EXAMPLES (Bottom 10)")
    print("-"*80)
    for i, result in enumerate(results[:10], 1):
        print(f"{i:2d}. {result['id']:50s} {result['score']:3d}/100")
        if result['issues']:
            for issue in result['issues'][:3]:  # Show first 3 issues
                print(f"    - {issue}")
    print()

    # Show best examples
    print("HIGHEST SCORING EXAMPLES (Top 10)")
    print("-"*80)
    for i, result in enumerate(results[-10:][::-1], 1):
        print(f"{i:2d}. {result['id']:50s} {result['score']:3d}/100")
        if result['issues']:
            for issue in result['issues']:
                print(f"    - {issue}")
    print()

    # Sample random examples for detailed review
    print("RANDOM SAMPLE DETAILED REVIEW (5 examples)")
    print("-"*80)
    sample = random.sample(results, min(5, len(results)))

    for result in sample:
        print()
        print(f"Example: {result['id']}")
        print(f"Score:   {result['score']}/100")
        print(f"Issues:  {len(result['issues'])}")
        if result['issues']:
            for issue in result['issues']:
                print(f"  - {issue}")
    print()

    # Framework breakdown
    print("QUALITY BY FRAMEWORK")
    print("-"*80)
    frameworks = {}
    for result in results:
        framework = result['id'].split('-')[0]
        if framework not in frameworks:
            frameworks[framework] = {"scores": [], "count": 0}
        frameworks[framework]["scores"].append(result['score'])
        frameworks[framework]["count"] += 1

    for framework, data in sorted(frameworks.items()):
        avg = sum(data["scores"]) / len(data["scores"])
        count_95 = sum(1 for s in data["scores"] if s >= 95)
        print(f"{framework:15s}: {data['count']:3d} examples, avg {avg:.1f}/100, {count_95} at 95+")
    print()

    # Common issues analysis
    print("COMMON ISSUES")
    print("-"*80)
    issue_counts = {}
    for result in results:
        for issue in result['issues']:
            issue_counts[issue] = issue_counts.get(issue, 0) + 1

    for issue, count in sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
        print(f"{count:3d}x: {issue}")
    print()

    # Generate JSON report
    report = {
        "validation_date": "2026-02-04",
        "total_examples": total,
        "average_score": round(avg_score, 1),
        "quality_distribution": {
            "95_plus": count_95_plus,
            "90_94": count_90_plus - count_95_plus,
            "80_89": count_80_plus - count_90_plus,
            "below_80": count_below_80
        },
        "framework_breakdown": {
            framework: {
                "count": data["count"],
                "average_score": round(sum(data["scores"]) / len(data["scores"]), 1),
                "examples_95_plus": sum(1 for s in data["scores"] if s >= 95)
            }
            for framework, data in frameworks.items()
        },
        "common_issues": [
            {"issue": issue, "count": count}
            for issue, count in sorted(issue_counts.items(), key=lambda x: x[1], reverse=True)[:20]
        ],
        "low_scoring_examples": [
            {"id": r["id"], "score": r["score"], "issues": r["issues"]}
            for r in results[:20]  # Bottom 20
        ]
    }

    report_path = DATASET_DIR / "final_quality_validation.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)

    print(f"Full report written to: {report_path}")
    print()

    print("="*80)
    print("VALIDATION COMPLETE")
    print("="*80)
    print()
    print(f"✅ {count_95_plus} examples at 95+/100 ({count_95_plus/total*100:.1f}%)")
    print(f"✅ {count_90_plus} examples at 90+/100 ({count_90_plus/total*100:.1f}%)")
    print(f"⚠️  {count_below_80} examples below 80/100 need attention")
    print()

if __name__ == "__main__":
    validate_dataset()
