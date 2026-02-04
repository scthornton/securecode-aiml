#!/bin/bash
# Run validation and remediation pipeline after generation

set -e

cd /Users/scott/perfecxion/securecode3/generation

GENERATED_DIR="./outputs/v2-1-improved"
REMEDIATED_DIR="./outputs/v2-1-remediated"
VALIDATED_DIR="./outputs/v2-1-validated"

echo "======================================================"
echo "VALIDATION & REMEDIATION PIPELINE"
echo "======================================================"
echo ""

# Step 1: Count generated files
echo "Step 1: Generated examples"
GENERATED_COUNT=$(find "$GENERATED_DIR" -name "*.jsonl" | wc -l)
echo "  Total generated files: $GENERATED_COUNT"
echo ""

# Step 2: Run remediation to fix JSON and missing fields
echo "Step 2: Remediation (fixing JSON and missing fields)"
python3 scripts/remediate.py \
  --input-dir "$GENERATED_DIR" \
  --output-dir "$REMEDIATED_DIR"
echo ""

# Step 3: Count remediated files
echo "Step 3: Remediated examples"
REMEDIATED_COUNT=$(find "$REMEDIATED_DIR" -name "*.jsonl" | wc -l)
echo "  Total remediated files: $REMEDIATED_COUNT"
echo ""

# Step 4: Run strict validation
echo "Step 4: Strict validation pipeline"
python3 scripts/validate.py \
  --input-dir "$REMEDIATED_DIR" \
  --output-dir "$VALIDATED_DIR"
echo ""

# Step 5: Summary
echo "======================================================"
echo "PIPELINE COMPLETE"
echo "======================================================"
echo "Generated:   $GENERATED_COUNT"
echo "Remediated:  $REMEDIATED_COUNT"
echo ""
echo "Next steps:"
echo "1. Review validation results in $VALIDATED_DIR/validation_results.json"
echo "2. Check pass rate and failure categories"
echo "3. If pass rate < 90%, diagnose issues and refine prompts"
echo "4. If pass rate >= 90%, proceed to remediation phase"
echo ""
