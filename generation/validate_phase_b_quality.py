#!/usr/bin/env python3
"""
Validate Phase B quality improvements by rescoring regenerated examples
"""

import json
import sys
from pathlib import Path

# Import the analyzer from phase_b_analyzer.py
sys.path.insert(0, str(Path(__file__).parent))
from phase_b_analyzer import PhaseB_Analyzer

def main():
    # Rescore Phase B regenerated examples
    input_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-b-regenerated"
    output_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/phase-b-quality-validation"

    # Create flat list of all regenerated examples
    phase_b_dir = Path(input_dir)
    all_examples = []

    for framework_dir in phase_b_dir.iterdir():
        if framework_dir.is_dir():
            for example_file in framework_dir.glob("*.jsonl"):
                # Load and add to list
                with open(example_file, 'r') as f:
                    example = json.load(f)
                    example['_source_file'] = example_file.name
                    example['_framework'] = framework_dir.name

                    # Extract category from filename
                    parts = example_file.stem.split('-')
                    if len(parts) >= 2:
                        example['_category'] = parts[1]
                    else:
                        example['_category'] = 'unknown'

                    all_examples.append(example)

    print(f"Loaded {len(all_examples)} regenerated examples")

    # Create analyzer instance and score examples
    analyzer = PhaseB_Analyzer(input_dir)
    analyzer.examples = all_examples

    print("\nRescoring examples...")
    scores = []
    for i, example in enumerate(all_examples, 1):
        if i % 20 == 0:
            print(f"  Processed {i}/{len(all_examples)}...")

        score_result = analyzer.score_example(example)
        scores.append(score_result)

    # Calculate statistics
    total_scores = [s['scores']['total'] for s in scores]
    rw_scores = [s['scores']['real_world_grounding'] for s in scores]
    sec_scores = [s['scores']['security_hardening'] for s in scores]
    edu_scores = [s['scores']['educational_structure'] for s in scores]

    avg_total = sum(total_scores) / len(total_scores)
    avg_rw = sum(rw_scores) / len(rw_scores)
    avg_sec = sum(sec_scores) / len(sec_scores)
    avg_edu = sum(edu_scores) / len(edu_scores)

    # Convert to 100-point scale
    avg_total_100 = (avg_total / 50) * 100
    avg_rw_100 = (avg_rw / 15) * 100
    avg_sec_100 = (avg_sec / 20) * 100
    avg_edu_100 = (avg_edu / 15) * 100

    # Generate report
    print(f"\n{'='*60}")
    print("Phase B Quality Validation Results")
    print(f"{'='*60}")
    print(f"\nTotal Examples Rescored: {len(all_examples)}")
    print(f"\nAverage Scores:")
    print(f"  Real-World Grounding: {avg_rw:.1f}/15 ({avg_rw_100:.1f}%)")
    print(f"  Security Hardening:   {avg_sec:.1f}/20 ({avg_sec_100:.1f}%)")
    print(f"  Educational Structure: {avg_edu:.1f}/15 ({avg_edu_100:.1f}%)")
    print(f"  TOTAL:                 {avg_total:.1f}/50 ({avg_total_100:.1f}/100)")

    # Distribution
    excellent = sum(1 for s in total_scores if s >= 47.5)  # 95+
    good = sum(1 for s in total_scores if 45 <= s < 47.5)  # 90-95
    acceptable = sum(1 for s in total_scores if 42.5 <= s < 45)  # 85-90
    needs_work = sum(1 for s in total_scores if s < 42.5)  # <85

    print(f"\nQuality Distribution:")
    print(f"  Excellent (95+):     {excellent:3d} ({excellent/len(total_scores)*100:.1f}%)")
    print(f"  Good (90-95):        {good:3d} ({good/len(total_scores)*100:.1f}%)")
    print(f"  Acceptable (85-90):  {acceptable:3d} ({acceptable/len(total_scores)*100:.1f}%)")
    print(f"  Needs Work (<85):    {needs_work:3d} ({needs_work/len(total_scores)*100:.1f}%)")

    # Compare to Phase A baseline (estimated)
    print(f"\n{'='*60}")
    print("Improvement vs Phase A Baseline")
    print(f"{'='*60}")
    print(f"  Educational Structure: 7/15 → {avg_edu:.1f}/15 (+{avg_edu-7:.1f} pts, +{(avg_edu-7)/15*100:.1f}%)")
    print(f"  Security Hardening:    17/20 → {avg_sec:.1f}/20 (+{avg_sec-17:.1f} pts, +{(avg_sec-17)/20*100:.1f}%)")
    print(f"  Total Quality:         34/50 → {avg_total:.1f}/50 (+{avg_total-34:.1f} pts, +{(avg_total-34)/50*100:.1f}%)")
    print(f"  100-Point Scale:       68/100 → {avg_total_100:.1f}/100 (+{avg_total_100-68:.1f} pts)")

    # Save detailed results
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    results_file = output_path / "phase-b-quality-validation.json"
    with open(results_file, 'w') as f:
        json.dump({
            'total_examples': len(all_examples),
            'average_scores': {
                'real_world_grounding': avg_rw,
                'security_hardening': avg_sec,
                'educational_structure': avg_edu,
                'total': avg_total,
                'total_100_scale': avg_total_100
            },
            'distribution': {
                'excellent_95plus': excellent,
                'good_90to95': good,
                'acceptable_85to90': acceptable,
                'needs_work_below85': needs_work
            },
            'improvement_vs_baseline': {
                'educational_structure_delta': avg_edu - 7,
                'security_hardening_delta': avg_sec - 17,
                'total_delta': avg_total - 34,
                'total_100_scale_delta': avg_total_100 - 68
            },
            'detailed_scores': scores
        }, f, indent=2)

    print(f"\n✓ Results saved to: {results_file}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
