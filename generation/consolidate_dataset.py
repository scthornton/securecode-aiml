#!/usr/bin/env python3
"""
Dataset Consolidation: Merge Phase A, B, and C into v2-1-enhanced
Creates unified dataset with quality validation and comprehensive reporting
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime
from collections import defaultdict

# Configuration
PHASE_A_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-a-fixed")
PHASE_B_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-b-regenerated")
PHASE_C_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-c-regenerated")
OUTPUT_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-enhanced")

def load_jsonl(filepath: Path) -> Optional[Dict]:
    """Load a JSONL file"""
    try:
        with open(filepath, 'r') as f:
            return json.loads(f.read().strip())
    except Exception as e:
        print(f"Error loading {filepath}: {e}")
        return None

def validate_example(example: Dict, source_phase: str) -> Dict:
    """Validate example structure and completeness"""

    issues = []
    quality_score = 0

    # Tier 1: Correctness (40 points)
    tier1_score = 0

    # Check required fields
    if "id" in example:
        tier1_score += 5
    else:
        issues.append("Missing 'id' field")

    if "metadata" in example and isinstance(example["metadata"], dict):
        tier1_score += 5
    else:
        issues.append("Missing or invalid 'metadata'")

    if "conversations" in example and isinstance(example["conversations"], list):
        tier1_score += 10
        # Check conversation structure
        if len(example["conversations"]) >= 2:
            tier1_score += 5
        else:
            issues.append("Insufficient conversation turns (need 2+)")
    else:
        issues.append("Missing or invalid 'conversations'")

    # Check code blocks in conversations
    has_code = False
    if "conversations" in example:
        for conv in example["conversations"]:
            if "value" in conv and "```" in conv["value"]:
                has_code = True
                tier1_score += 15
                break
    if not has_code:
        issues.append("No code blocks found in conversations")

    # Tier 2: Security Hardening (20 points)
    tier2_score = 0

    if "context" in example:
        context = example["context"]
        if "real_world_incident" in context:
            tier2_score += 5
        if "impact" in context:
            tier2_score += 5
        if "references" in context and len(context.get("references", [])) > 0:
            tier2_score += 5
    else:
        issues.append("Missing 'context' field")

    # Check for defense-in-depth indicators
    if "conversations" in example:
        text = json.dumps(example["conversations"])
        if "defense" in text.lower() or "monitoring" in text.lower():
            tier2_score += 5

    # Tier 3: Real-World Grounding (15 points)
    tier3_score = 0

    if "context" in example:
        context = example["context"]

        # Check grounding tier
        metadata = example.get("metadata", {})
        grounding_tier = metadata.get("grounding_tier", "T0")
        if grounding_tier in ["T1", "T2", "T3"]:
            tier3_score += 5

        # Check references
        references = context.get("references", [])
        if len(references) > 0:
            tier3_score += 5
            # Check reference quality
            for ref in references:
                if "date_published" in ref:
                    tier3_score += 2
                    break

        # Check impact metrics
        if context.get("impact") and any(char.isdigit() for char in str(context.get("impact", ""))):
            tier3_score += 3

    # Tier 4: Educational (15 points)
    tier4_score = 0

    if "conversations" in example:
        text = json.dumps(example["conversations"])

        # Check for tier structure
        if "Tier 1" in text and "Tier 2" in text:
            tier4_score += 10

        # Check for explanations
        if "what this fixes" in text.lower() or "how this works" in text.lower():
            tier4_score += 5

    # Tier 5: Production Ready (10 points)
    tier5_score = 0

    if "conversations" in example:
        text = json.dumps(example["conversations"])

        # Check for monitoring
        if "monitoring" in text.lower() or "alerting" in text.lower():
            tier5_score += 3

        # Check for testing
        if "test" in text.lower():
            tier5_score += 3

        # Check for deployment considerations
        if "deploy" in text.lower() or "production" in text.lower():
            tier5_score += 2

        # Check for incident response
        if "incident" in text.lower():
            tier5_score += 2

    # Calculate total quality score
    quality_score = tier1_score + tier2_score + tier3_score + tier4_score + tier5_score

    return {
        "quality_score": quality_score,
        "tier_scores": {
            "tier1_correctness": tier1_score,
            "tier2_security": tier2_score,
            "tier3_grounding": tier3_score,
            "tier4_educational": tier4_score,
            "tier5_production": tier5_score
        },
        "issues": issues,
        "source_phase": source_phase
    }

def collect_all_examples() -> Dict[str, List[Path]]:
    """Collect all examples from Phase A, B, and C"""

    examples = defaultdict(list)

    # Phase B (regenerated) - highest priority
    if PHASE_B_DIR.exists():
        for framework_dir in PHASE_B_DIR.iterdir():
            if framework_dir.is_dir():
                for example_file in framework_dir.glob("*.jsonl"):
                    example_id = example_file.stem
                    examples[example_id].append(("phase_b", example_file))

    # Phase C (regenerated) - highest priority
    if PHASE_C_DIR.exists():
        for framework_dir in PHASE_C_DIR.iterdir():
            if framework_dir.is_dir():
                for example_file in framework_dir.glob("*.jsonl"):
                    example_id = example_file.stem
                    examples[example_id].append(("phase_c", example_file))

    # Phase A (fixed only, if not regenerated)
    if PHASE_A_DIR.exists():
        for example_file in PHASE_A_DIR.glob("*.jsonl"):
            example_id = example_file.stem
            if example_id not in examples:  # Only if not already regenerated
                examples[example_id].append(("phase_a", example_file))

    return examples

def consolidate_dataset():
    """Main consolidation function"""

    print("=" * 80)
    print("DATASET CONSOLIDATION: v2-1-enhanced")
    print("=" * 80)

    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Collect all examples
    print("\nCollecting examples from all phases...")
    all_examples = collect_all_examples()

    print(f"Found {len(all_examples)} unique examples")

    # Statistics tracking
    stats = {
        "total": 0,
        "phase_b_regenerated": 0,
        "phase_c_regenerated": 0,
        "phase_a_fixed_only": 0,
        "frameworks": defaultdict(int),
        "categories": defaultdict(int),
        "quality_distribution": {
            "95_100": 0,
            "90_94": 0,
            "85_89": 0,
            "80_84": 0,
            "below_80": 0
        },
        "average_quality": 0,
        "validation_results": []
    }

    total_quality = 0

    # Process each example
    print("\nProcessing examples...")
    for example_id, sources in all_examples.items():
        # Choose best source (prioritize Phase C > Phase B > Phase A)
        sources_sorted = sorted(sources, key=lambda x: {"phase_c": 0, "phase_b": 1, "phase_a": 2}[x[0]])
        source_phase, source_file = sources_sorted[0]

        # Load example
        example = load_jsonl(source_file)
        if not example:
            continue

        # Validate example
        validation = validate_example(example, source_phase)

        # Update statistics
        stats["total"] += 1
        if source_phase == "phase_b":
            stats["phase_b_regenerated"] += 1
        elif source_phase == "phase_c":
            stats["phase_c_regenerated"] += 1
        else:
            stats["phase_a_fixed_only"] += 1

        # Extract framework and category
        framework = example_id.split('-')[0]
        category = example.get("metadata", {}).get("category", "unknown")
        stats["frameworks"][framework] += 1
        stats["categories"][category] += 1

        # Track quality
        quality = validation["quality_score"]
        total_quality += quality

        if quality >= 95:
            stats["quality_distribution"]["95_100"] += 1
        elif quality >= 90:
            stats["quality_distribution"]["90_94"] += 1
        elif quality >= 85:
            stats["quality_distribution"]["85_89"] += 1
        elif quality >= 80:
            stats["quality_distribution"]["80_84"] += 1
        else:
            stats["quality_distribution"]["below_80"] += 1

        # Save validation result
        stats["validation_results"].append({
            "id": example_id,
            "quality_score": quality,
            "tier_scores": validation["tier_scores"],
            "issues": validation["issues"],
            "source_phase": source_phase
        })

        # Write to output directory
        framework_dir = OUTPUT_DIR / framework
        framework_dir.mkdir(exist_ok=True)

        output_file = framework_dir / f"{example_id}.jsonl"
        with open(output_file, 'w') as f:
            json.dump(example, f, indent=2)

        if stats["total"] % 10 == 0:
            print(f"  Processed {stats['total']} examples...")

    # Calculate average quality
    stats["average_quality"] = total_quality / stats["total"] if stats["total"] > 0 else 0

    # Save consolidated report
    report = {
        "consolidation_date": datetime.now().isoformat(),
        "summary": {
            "total_examples": stats["total"],
            "phase_b_regenerated": stats["phase_b_regenerated"],
            "phase_c_regenerated": stats["phase_c_regenerated"],
            "phase_a_fixed_only": stats["phase_a_fixed_only"],
            "average_quality_score": round(stats["average_quality"], 2)
        },
        "frameworks": dict(stats["frameworks"]),
        "categories": dict(stats["categories"]),
        "quality_distribution": stats["quality_distribution"],
        "validation_results": stats["validation_results"]
    }

    report_file = OUTPUT_DIR / "CONSOLIDATED-QUALITY-REPORT.json"
    with open(report_file, 'w') as f:
        json.dump(report, f, indent=2)

    # Print summary
    print("\n" + "=" * 80)
    print("CONSOLIDATION COMPLETE")
    print("=" * 80)
    print(f"\nTotal Examples: {stats['total']}")
    print(f"  Phase B Regenerated: {stats['phase_b_regenerated']}")
    print(f"  Phase C Regenerated: {stats['phase_c_regenerated']}")
    print(f"  Phase A Fixed Only: {stats['phase_a_fixed_only']}")
    print(f"\nAverage Quality Score: {stats['average_quality']:.2f}/100")
    print(f"\nQuality Distribution:")
    print(f"  95-100: {stats['quality_distribution']['95_100']} ({stats['quality_distribution']['95_100']/stats['total']*100:.1f}%)")
    print(f"  90-94:  {stats['quality_distribution']['90_94']} ({stats['quality_distribution']['90_94']/stats['total']*100:.1f}%)")
    print(f"  85-89:  {stats['quality_distribution']['85_89']} ({stats['quality_distribution']['85_89']/stats['total']*100:.1f}%)")
    print(f"  80-84:  {stats['quality_distribution']['80_84']} ({stats['quality_distribution']['80_84']/stats['total']*100:.1f}%)")
    print(f"  <80:    {stats['quality_distribution']['below_80']} ({stats['quality_distribution']['below_80']/stats['total']*100:.1f}%)")
    print(f"\nFrameworks:")
    for framework, count in sorted(stats['frameworks'].items(), key=lambda x: x[1], reverse=True):
        print(f"  {framework}: {count}")
    print(f"\nOutput: {OUTPUT_DIR}")
    print(f"Report: {report_file}")

if __name__ == "__main__":
    consolidate_dataset()
