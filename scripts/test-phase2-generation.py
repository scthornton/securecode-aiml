#!/usr/bin/env python3
"""
Quick test of Phase 2 generation - test 2 examples (1 DeepSeek, 1 OpenAI)
"""

import json
import os
import sys
import subprocess
from pathlib import Path

print("=" * 70)
print("Quick Phase 2 Generation Test (2 examples)")
print("=" * 70)
print()

# Load test specs
specs_file = Path("scripts/phase2-example-specs.json")
if not specs_file.exists():
    print(f"❌ {specs_file} not found")
    sys.exit(1)

with open(specs_file) as f:
    specs = json.load(f)

# Test 1: DeepSeek (LLM09 - Misinformation, least important)
# Test 2: OpenAI (LLM03 - Training Data Poisoning)

print("Testing:")
print("  1. DeepSeek (LLM09 - Misinformation) - should work")
print("  2. OpenAI (LLM03 - Training Data Poisoning) - should work")
print("  3. Claude (LLM01 - Prompt Injection) - may be skipped if key not set")
print()
print("=" * 70)
print()

# Run script with environment
env = os.environ.copy()
result = subprocess.run([
    sys.executable,
    "scripts/phase2-automated-generation.py"
], env=env, capture_output=True, text=True, timeout=120)

print(result.stdout)
if result.stderr:
    print("STDERR:", result.stderr)

print()
if result.returncode == 0:
    print("✅ Script executed successfully")
else:
    print(f"⚠️  Script exited with code {result.returncode}")

# Check if any examples were generated
completed_dir = Path("completed-examples")
if completed_dir.exists():
    examples = list(completed_dir.glob("*.jsonl"))
    print(f"\n✅ Generated files: {len(examples)}")
    for ex in sorted(examples)[-5:]:  # Show last 5
        print(f"   - {ex.name}")
