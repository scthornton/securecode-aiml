#!/usr/bin/env python3
"""Validate automated fixes and identify remaining work"""

import sys
sys.path.insert(0, '.')
from audit_code_completeness_fixed import audit_example
from pathlib import Path

input_dir = Path('outputs/v2-1-code-complete-final')
example_files = sorted(input_dir.glob('*.jsonl'))

stats = {'total': 0, 'passed': 0, 'failed': 0, 'total_issues': 0}
failing_examples = []

for file_path in example_files:
    stats['total'] += 1
    result = audit_example(file_path)

    if result['pass']:
        stats['passed'] += 1
    else:
        stats['failed'] += 1
        stats['total_issues'] += result['total_issues']
        failing_examples.append((result['file'], result['total_issues'], result.get('framework', '')))

need_to_pass = int(stats['total'] * 0.9)
need_to_fix = need_to_pass - stats['passed']

print('After Automated Fixes:')
print(f"  Passed:  {stats['passed']}/{stats['total']} ({stats['passed']/stats['total']*100:.1f}%)")
print(f"  Failed:  {stats['failed']} examples with {stats['total_issues']} total issues")
print(f"  To reach 90%: {need_to_pass} passing examples needed")
print(f"  Must fix: {need_to_fix} more examples")
print()

failing_examples.sort(key=lambda x: -x[1])
print(f'Top {min(need_to_fix, len(failing_examples))} Examples To Fix (Priority Order):')
for i in range(min(need_to_fix, len(failing_examples))):
    file, issues, framework = failing_examples[i]
    print(f'  {i+1:2d}. [{framework:15s}] {file:50s} ({issues:2d} issues)')

print()
print('All Failing Examples by Framework:')
frameworks = {}
for file, issues, framework in failing_examples:
    if framework not in frameworks:
        frameworks[framework] = []
    frameworks[framework].append((file, issues))

for fw, examples in sorted(frameworks.items(), key=lambda x: -len(x[1])):
    print(f'\n{fw} ({len(examples)} examples):')
    for file, issues in examples[:10]:  # Show first 10
        print(f'  - {file} ({issues} issues)')
    if len(examples) > 10:
        print(f'  ... and {len(examples) - 10} more')
