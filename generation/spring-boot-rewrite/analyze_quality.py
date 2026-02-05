#!/usr/bin/env python3
"""
Analyze SecureCode dataset for quality improvement opportunities.

Goal 1: Identify vulnerable code examples < 500 characters
Goal 2: Identify examples scoring 90-94/100 for enhancement
"""

import json
import glob
from pathlib import Path
from typing import Dict, List, Tuple
from collections import defaultdict

def analyze_example(filepath: str) -> Dict:
    """Analyze a single JSONL example."""
    with open(filepath, 'r') as f:
        data = json.load(f)

    # Extract vulnerable code
    vulnerable_code = ""
    for conv in data.get('conversations', []):
        if conv.get('from') == 'assistant' and 'Vulnerable Implementation' in conv.get('value', ''):
            # Extract code block
            value = conv.get('value', '')
            if '```java' in value:
                start = value.find('```java') + 7
                end = value.find('```', start)
                if end > start:
                    vulnerable_code = value[start:end].strip()
            break

    vulnerable_length = len(vulnerable_code)

    # Calculate quality score (simplified 5-tier framework)
    score = calculate_quality_score(data, vulnerable_code)

    return {
        'id': data.get('id', ''),
        'filepath': filepath,
        'category': data.get('metadata', {}).get('subcategory', ''),
        'severity': data.get('metadata', {}).get('severity', ''),
        'vulnerable_code_length': vulnerable_length,
        'quality_score': score,
        'has_tests': has_tests(data),
        'has_monitoring': has_monitoring(data),
        'has_ir_procedures': has_ir_procedures(data),
        'cve': data.get('context', {}).get('cve', ''),
        'framework': data.get('metadata', {}).get('lang', 'java')
    }

def calculate_quality_score(data: Dict, vulnerable_code: str) -> int:
    """
    Calculate quality score using 5-tier framework:
    - Correctness (40 points)
    - Security Hardening (20 points)
    - Real-World Grounding (15 points)
    - Educational Structure (15 points)
    - Production Ready (10 points)
    """
    score = 0

    # Correctness (40 points)
    correctness = 0
    if vulnerable_code and len(vulnerable_code) > 100:
        correctness += 10  # Has code
    if 'import' in vulnerable_code or 'package' in vulnerable_code:
        correctness += 10  # Proper imports
    if data.get('conversations'):
        # Check for secure implementations (Tier 1-3)
        for conv in data.get('conversations', []):
            if 'Tier 1' in conv.get('value', ''):
                correctness += 5
            if 'Tier 2' in conv.get('value', ''):
                correctness += 5
            if 'Tier 3' in conv.get('value', ''):
                correctness += 10
    score += min(correctness, 40)

    # Security Hardening (20 points)
    hardening = 0
    conversations = data.get('conversations', [])
    for conv in conversations:
        value = conv.get('value', '')
        if 'Secure Implementation' in value:
            hardening += 10
        if any(keyword in value for keyword in ['SECURE:', 'authentication', 'authorization', 'validation']):
            hardening += 5
        if 'SecurityConfig' in value or 'FilterChain' in value:
            hardening += 5
    score += min(hardening, 20)

    # Real-World Grounding (15 points)
    grounding = 0
    context = data.get('context', {})
    if context.get('cve'):
        grounding += 5
    if context.get('real_world_incident'):
        grounding += 5
    if context.get('references') and len(context.get('references', [])) > 0:
        grounding += 5
    score += min(grounding, 15)

    # Educational Structure (15 points)
    education = 0
    for conv in data.get('conversations', []):
        value = conv.get('value', '')
        if 'Concepts You Need' in value:
            education += 5
        if 'Attack Demonstration' in value:
            education += 5
        if 'Real-World Incident' in value:
            education += 5
    score += min(education, 15)

    # Production Ready (10 points)
    production = 0
    if has_tests(data):
        production += 3
    if has_monitoring(data):
        production += 2
    if has_ir_procedures(data):
        production += 2
    for conv in data.get('conversations', []):
        value = conv.get('value', '')
        if 'application.properties' in value or 'application.yml' in value:
            production += 1
        if '@Test' in value or 'test' in value.lower():
            production += 2
    score += min(production, 10)

    return min(score, 100)

def has_tests(data: Dict) -> bool:
    """Check if example has test cases."""
    for conv in data.get('conversations', []):
        value = conv.get('value', '')
        if '@Test' in value or 'Integration tests' in value:
            return True
    return False

def has_monitoring(data: Dict) -> bool:
    """Check if example has monitoring/alerting."""
    for conv in data.get('conversations', []):
        value = conv.get('value', '')
        if any(keyword in value for keyword in ['Prometheus', 'metrics', 'MeterRegistry', 'Counter', 'alert']):
            return True
    return False

def has_ir_procedures(data: Dict) -> bool:
    """Check if example has incident response procedures."""
    for conv in data.get('conversations', []):
        value = conv.get('value', '')
        if 'Incident Response' in value or 'IR:' in value or 'Detection' in value:
            return True
    return False

def main():
    # Find all JSONL files
    jsonl_files = glob.glob('/Users/scott/perfecxion/securecode3/generation/spring-boot-rewrite/rewritten/*.jsonl')

    print(f"Found {len(jsonl_files)} examples to analyze\n")

    # Analyze all examples
    results = []
    for filepath in jsonl_files:
        try:
            result = analyze_example(filepath)
            results.append(result)
        except Exception as e:
            print(f"Error analyzing {filepath}: {e}")

    # Sort by quality score
    results.sort(key=lambda x: x['quality_score'])

    # Goal 1: Short vulnerable code (<500 chars)
    print("="*80)
    print("GOAL 1: SHORT VULNERABLE CODE EXAMPLES (<500 characters)")
    print("="*80)
    print()

    short_examples = [r for r in results if r['vulnerable_code_length'] < 500 and r['vulnerable_code_length'] > 0]
    print(f"Found {len(short_examples)} examples with vulnerable code < 500 characters\n")

    print(f"{'ID':<50} {'Category':<25} {'Length':<8} {'Score'}")
    print("-"*120)
    for ex in short_examples[:15]:  # Top 15 shortest
        print(f"{ex['id']:<50} {ex['category']:<25} {ex['vulnerable_code_length']:<8} {ex['quality_score']}/100")

    print()
    print()

    # Goal 2: Examples in 90-94/100 range
    print("="*80)
    print("GOAL 2: EXAMPLES SCORING 90-94/100 (Need Polish)")
    print("="*80)
    print()

    polish_examples = [r for r in results if 90 <= r['quality_score'] <= 94]
    print(f"Found {len(polish_examples)} examples in 90-94/100 range\n")

    if len(polish_examples) > 0:
        print(f"{'ID':<50} {'Score':<8} {'Tests':<8} {'Monitor':<8} {'IR'}")
        print("-"*100)
        for ex in polish_examples:
            tests = 'Yes' if ex['has_tests'] else 'No'
            monitor = 'Yes' if ex['has_monitoring'] else 'No'
            ir = 'Yes' if ex['has_ir_procedures'] else 'No'
            print(f"{ex['id']:<50} {ex['quality_score']:<8} {tests:<8} {monitor:<8} {ir}")

    print()
    print()

    # Overall statistics
    print("="*80)
    print("OVERALL QUALITY DISTRIBUTION")
    print("="*80)
    print()

    score_buckets = defaultdict(int)
    for r in results:
        bucket = (r['quality_score'] // 5) * 5  # Round to nearest 5
        score_buckets[bucket] += 1

    print(f"{'Score Range':<20} {'Count':<10} {'Percentage'}")
    print("-"*50)
    total = len(results)
    for bucket in sorted(score_buckets.keys(), reverse=True):
        count = score_buckets[bucket]
        pct = (count / total) * 100
        print(f"{bucket}-{bucket+4}/100 {'':<10} {count:<10} {pct:.1f}%")

    avg_score = sum(r['quality_score'] for r in results) / len(results) if results else 0
    print()
    print(f"Average Quality Score: {avg_score:.1f}/100")

    print()
    print()

    # Gap analysis for low scorers
    print("="*80)
    print("GAP ANALYSIS: EXAMPLES BELOW 95/100")
    print("="*80)
    print()

    below_95 = [r for r in results if r['quality_score'] < 95]
    print(f"Found {len(below_95)} examples below 95/100 quality target\n")

    # Analyze common gaps
    missing_tests = sum(1 for r in below_95 if not r['has_tests'])
    missing_monitoring = sum(1 for r in below_95 if not r['has_monitoring'])
    missing_ir = sum(1 for r in below_95 if not r['has_ir_procedures'])

    print(f"Common gaps in examples below 95/100:")
    print(f"  - Missing tests: {missing_tests}/{len(below_95)} ({(missing_tests/len(below_95)*100):.1f}%)")
    print(f"  - Missing monitoring: {missing_monitoring}/{len(below_95)} ({(missing_monitoring/len(below_95)*100):.1f}%)")
    print(f"  - Missing IR procedures: {missing_ir}/{len(below_95)} ({(missing_ir/len(below_95)*100):.1f}%)")

    print()
    print()

    # Export detailed results
    print("="*80)
    print("EXPORTING DETAILED RESULTS")
    print("="*80)
    print()

    # Export short examples for Goal 1
    with open('/Users/scott/perfecxion/securecode3/generation/spring-boot-rewrite/short_examples.json', 'w') as f:
        json.dump(short_examples[:12], f, indent=2)
    print(f"Exported 12 short examples to: short_examples.json")

    # Export polish examples for Goal 2
    with open('/Users/scott/perfecxion/securecode3/generation/spring-boot-rewrite/polish_examples.json', 'w') as f:
        json.dump(polish_examples, f, indent=2)
    print(f"Exported {len(polish_examples)} polish examples to: polish_examples.json")

    # Export all results with scores
    with open('/Users/scott/perfecxion/securecode3/generation/spring-boot-rewrite/quality_analysis.json', 'w') as f:
        json.dump(results, f, indent=2)
    print(f"Exported full analysis to: quality_analysis.json")

    print()
    print("Analysis complete!")

if __name__ == '__main__':
    main()
