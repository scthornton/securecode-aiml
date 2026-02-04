# SecureCode v2.1 Generation Harness

**Purpose:** Automated generation of 200–400 security examples using Claude 4.5 and GPT-5.2 APIs
**Timeline:** Weeks 4–10 (February 24 – April 14, 2026)
**Status:** Ready for deployment
**Target:** 1,400–1,600 total examples (200–400 new)

---

## Quick Start

### Prerequisites

1. **Python 3.9+** with required packages:
   ```bash
   pip install anthropic openai
   ```

2. **API Keys in `~/.zshrc`:**
   ```bash
   export ANTHROPIC_API_KEY="your-claude-key"
   export OPENAI_API_KEY="your-openai-key"
   ```

3. **Source your shell:**
   ```bash
   source ~/.zshrc
   ```

### Generate Examples (Full Run)

```bash
cd /Users/scott/perfecxion/securecode3/generation

# Generate all 200–400 examples across all frameworks
python scripts/generate.py \
  --frameworks fastapi,next_js,react,graphql,sqlalchemy,vue_js,express_js,flask,spring_boot \
  --output-dir ./outputs/v2-1-examples \
  --validate

# Check progress
tail -f ./outputs/generation_results.json
```

### Validate All Examples

```bash
# Validate generated examples for schema, syntax, deduplication
python scripts/validate.py \
  --input-dir ./outputs/v2-1-examples \
  --output-report ./outputs/validation_report.json
```

### Estimate Costs

```bash
# Show cost breakdown by framework and API
python scripts/estimate_cost.py

# Example output:
# SecureCode v2.1 Cost Estimation
# ============================================================
# Total examples: 200–400
# Total tokens: ~500K–1M
# Total cost: $50–150
```

---

## Directory Structure

```
generation/
├── scripts/
│   ├── generate.py          # Main generation orchestrator
│   ├── validate.py          # Validation pipeline (schema, syntax, dedup)
│   ├── estimate_cost.py     # Cost calculator
│   └── test_syntax.py       # Automated syntax checking (coming soon)
├── prompts/                 # Framework-specific prompt templates
├── outputs/                 # Generated examples directory
│   ├── v2-1-examples/       # JSONL files (one example per file)
│   ├── generation_results.json
│   └── validation_report.json
├── README.md                # This file
└── GENERATION-WORKFLOW.md   # Detailed workflow guide
```

---

## Scripts Overview

### 1. `generate.py` — Main Generation Orchestrator

**Purpose:** Generate 200–400 security examples across multiple frameworks using Claude 4.5 and GPT-5.2

**Features:**
- ✅ Multi-API orchestration (Claude 4.5 + GPT-5.2)
- ✅ Framework-specific prompts
- ✅ Real-time progress tracking
- ✅ Automatic validation (schema, syntax)
- ✅ Token counting and cost estimation
- ✅ Error recovery and logging

**Usage:**

```bash
# Generate all examples (default)
python scripts/generate.py

# Generate specific frameworks
python scripts/generate.py --frameworks fastapi,next_js,react

# Test mode (1 example per framework)
python scripts/generate.py --limit-per-framework 1

# Generate without validation (faster, manual review needed)
python scripts/generate.py --validate=false

# Custom output directory
python scripts/generate.py --output-dir /path/to/output
```

**Output:**
- `v2-1-examples/` — Directory with JSONL files (one example per file)
- `generation_results.json` — Summary with pass/fail rates by framework

**Expected Results:**
- 80–85% pass rate on first run (syntax, schema)
- 90–95% after manual remediation (Week 8)
- Total time: 40–50 hours (parallelized across 2–4 workers)

---

### 2. `validate.py` — Validation Pipeline

**Purpose:** Validate generated examples for schema compliance, syntax validity, and deduplication

**Features:**
- ✅ JSON schema validation (14 mandatory fields)
- ✅ Code syntax checking (Python, JavaScript, TypeScript)
- ✅ Concept hash deduplication (detect "same bug, different vars")
- ✅ Detailed error reporting
- ✅ Sample-based review flagging

**Usage:**

```bash
# Validate all examples in directory
python scripts/validate.py --input-dir ./outputs/v2-1-examples

# Save report to file
python scripts/validate.py --input-dir ./outputs/v2-1-examples \
  --output-report ./outputs/validation_report.json

# Validate specific framework
python scripts/validate.py --input-dir ./outputs/v2-1-examples --framework fastapi
```

**Output:**
- Console report with pass rates
- JSON report with detailed errors (if `--output-report` specified)
- Identifies failures for manual remediation (Week 8)

**Success Criteria:**
- 100% schema compliance (all mandatory fields)
- 95%+ syntax validity (code runs)
- <5% deduplication (no near-duplicates)

---

### 3. `estimate_cost.py` — Cost Calculator

**Purpose:** Estimate API costs for generation phase

**Features:**
- ✅ Per-framework cost breakdown
- ✅ Per-API cost breakdown (Claude vs GPT)
- ✅ Token usage estimation
- ✅ Average cost per example

**Usage:**

```bash
# Full cost estimate (all frameworks)
python scripts/estimate_cost.py

# Estimate for single framework
python scripts/estimate_cost.py --framework fastapi

# Estimate with custom count
python scripts/estimate_cost.py --framework fastapi --count 50
```

**Output Example:**
```
SecureCode v2.1 Cost Estimation
============================================================
Total examples: 400
Total tokens: ~600K
Total cost: $120

By Framework:
Express.js       | 31 ex | gpt-5.2     | $ 37.20
FastAPI          | 23 ex | claude-4-5  | $ 28.50
...

By API:
claude-4-5       | $ 75.00 | 300K tokens
gpt-5.2          | $ 45.00 | 300K tokens

Summary:
Total cost: $120.00
Average cost per example: $0.30
```

---

## Generation Workflow (Step by Step)

### Week 4: Initial Generation Run

**Goal:** Generate first batch (50–100 examples), establish baseline pass rate

```bash
# 1. Estimate costs
python scripts/estimate_cost.py

# 2. Generate first batch (FastAPI + Next.js)
python scripts/generate.py \
  --frameworks fastapi,next_js \
  --output-dir ./outputs/v2-1-batch-1

# 3. Validate immediately
python scripts/validate.py \
  --input-dir ./outputs/v2-1-batch-1 \
  --output-report ./outputs/batch-1-report.json

# 4. Review results
cat ./outputs/batch-1-report.json | jq '.total | {passed, failed, pass_rate: (.passed / .total * 100)}'
```

**Expected metrics:**
- 75–80% pass rate
- Most failures: syntax errors, missing fields
- Action: Note patterns for Week 5

---

### Week 5: Scale Generation

**Goal:** Generate 150–200 examples, improve pass rate to 85%+

```bash
# 1. Generate React + GraphQL + SQLAlchemy
python scripts/generate.py \
  --frameworks react,graphql,sqlalchemy \
  --output-dir ./outputs/v2-1-batch-2

# 2. Validate
python scripts/validate.py \
  --input-dir ./outputs/v2-1-batch-2 \
  --output-report ./outputs/batch-2-report.json

# 3. Merge batches
mkdir -p ./outputs/v2-1-merged
cp ./outputs/v2-1-batch-1/*.jsonl ./outputs/v2-1-merged/
cp ./outputs/v2-1-batch-2/*.jsonl ./outputs/v2-1-merged/

# 4. Validate merged
python scripts/validate.py \
  --input-dir ./outputs/v2-1-merged \
  --output-report ./outputs/merged-report.json
```

**Checkpoint (Week 5):**
- Goal: 150–200 examples generated
- Target pass rate: 85%+
- Decision: Continue at current pace or adjust?

---

### Week 6–7: Complete Generation

**Goal:** Generate remaining examples (200–400 total)

```bash
# Generate Vue.js, Express.js, Flask, Spring Boot
python scripts/generate.py \
  --frameworks vue_js,express_js,flask,spring_boot \
  --output-dir ./outputs/v2-1-batch-3

# Validate
python scripts/validate.py \
  --input-dir ./outputs/v2-1-batch-3
```

**Midpoint Check (Week 7):**
- Should have ~200 examples (halfway)
- Pass rate: 85%+
- Decision: Proceed to Week 8 remediation

---

### Week 8: Quality Assurance

**Goal:** Fix failing examples, achieve 95%+ pass rate

```bash
# 1. Merge all batches
mkdir -p ./outputs/v2-1-final
cp ./outputs/v2-1-merged/*.jsonl ./outputs/v2-1-final/
cp ./outputs/v2-1-batch-3/*.jsonl ./outputs/v2-1-final/

# 2. Final validation
python scripts/validate.py \
  --input-dir ./outputs/v2-1-final \
  --output-report ./outputs/final-validation.json

# 3. Identify failures
cat ./outputs/final-validation.json | jq '.failures'

# 4. Manual remediation
#    - Fix syntax errors (edit code blocks)
#    - Add missing fields
#    - Enhance weak examples
#    (This step requires human review)

# 5. Re-validate
python scripts/validate.py --input-dir ./outputs/v2-1-final
```

**Success Criteria (Week 8):**
- 95%+ schema compliance
- 95%+ syntax validity
- <5% duplication

---

## API Configuration

### Claude Opus 4.5 (Anthropic)

**Model:** `claude-opus-4-5-20251101` (latest)

**Configuration:**
```python
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
response = client.messages.create(
    model="claude-opus-4-5-20251101",
    max_tokens=4000,
    messages=[{"role": "user", "content": prompt}]
)
```

**Token limits:** 200K per minute
**Cost:** $0.003 per 1K input tokens, $0.015 per 1K output tokens

**Recommended for:** FastAPI, GraphQL, SQLAlchemy, Flask (Python-heavy frameworks)

---

### GPT-5.2 (OpenAI)

**Model:** `gpt-5.2`

**Configuration:**
```python
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
response = client.chat.completions.create(
    model="gpt-5.2",
    max_tokens=4000,
    messages=[{"role": "user", "content": prompt}]
)
```

**Token limits:** 150K per minute
**Cost:** $0.001 per 1K input tokens, $0.005 per 1K output tokens

**Recommended for:** Next.js, React, Vue.js, Express.js, Spring Boot (JavaScript/diverse languages)

---

## Error Handling & Recovery

### Common Failures

| Error | Cause | Fix |
|-------|-------|-----|
| Invalid JSON | API returned malformed JSON | Regenerate that example |
| Missing fields | API forgot required fields | Use prompt template validation |
| Syntax errors | Incomplete or incorrect code | Manual fix or regenerate |
| Rate limit | API rate limit exceeded | Wait, then retry |
| Invalid subtype | API used unlocked subtype | Filter output, regenerate |

### Retry Strategy

```bash
# If API fails, script automatically retries with exponential backoff
# Max retries: 3
# Backoff: 5s, 10s, 20s

# Manual retry for specific framework:
python scripts/generate.py \
  --frameworks fastapi \
  --limit-per-framework 5  # Regenerate 5 FastAPI examples
```

---

## Monitoring & Progress Tracking

### Real-Time Progress

```bash
# Watch generation in real-time
tail -f ./outputs/generation_results.json

# Monitor by framework
python -c "
import json
with open('./outputs/generation_results.json') as f:
    data = json.load(f)
    for fw, stats in data['by_framework'].items():
        pass_rate = stats['passed'] / (stats['passed'] + stats['failed']) * 100 if (stats['passed'] + stats['failed']) > 0 else 0
        print(f'{fw:15s} {stats[\"generated\"]:3d} | {pass_rate:5.1f}%')
"
```

### Dashboard (Optional)

```bash
# Generate HTML dashboard
python scripts/generate_dashboard.py --input-dir ./outputs/v2-1-examples

# Open in browser
open ./outputs/dashboard.html
```

---

## Troubleshooting

### Issue: "Invalid API key"

**Solution:**
```bash
# Verify keys are set
echo $ANTHROPIC_API_KEY
echo $OPENAI_API_KEY

# Reload shell
source ~/.zshrc

# Try again
python scripts/generate.py --frameworks fastapi --limit-per-framework 1
```

---

### Issue: "Rate limit exceeded"

**Solution:**
```bash
# Wait 5 minutes, then retry
sleep 300

# Or reduce parallelization (run one framework at a time)
python scripts/generate.py --frameworks fastapi
python scripts/generate.py --frameworks next_js
```

---

### Issue: "No module named 'anthropic'"

**Solution:**
```bash
pip install anthropic openai
```

---

## Performance Targets

| Phase | Timeline | Effort | Output | Quality |
|-------|----------|--------|--------|---------|
| **Week 4** | 1 week | 10 hrs | 50–100 examples | 80% pass rate |
| **Week 5** | 1 week | 10 hrs | 100–150 examples | 85% pass rate |
| **Week 6–7** | 2 weeks | 20 hrs | 50–100 examples | 85% pass rate |
| **Week 8** | 1 week | 5–10 hrs | Remediation | 95% pass rate |
| **TOTAL** | 6 weeks | 45–60 hrs | 200–400 examples | 95%+ final |

---

## Cost Tracking

### Budget Estimate

```
Claude 4.5:  150 examples × $0.30 = $45
GPT-5.2:     250 examples × $0.20 = $50
─────────────────────────────────────
TOTAL:       400 examples      = $95
```

### Track Actual Costs

```bash
# After each generation run
python scripts/estimate_cost.py

# Sum actual token usage
cat ./outputs/generation_results.json | jq '.stats'
```

---

## Next Steps

1. **This week:** Set up directory structure, verify API keys
2. **Week 4:** Run first batch (50–100 examples), validate
3. **Week 5:** Scale to 200 examples, hit 85% pass rate
4. **Week 6–7:** Complete generation (200–400 total)
5. **Week 8:** Remediation and final validation
6. **Week 9–10:** Consolidation and v2.1 release

---

## Support

**Questions?** Check `GENERATION-WORKFLOW.md` or review `TASK-5-GENERATION-ENTRY-POINT.md` in the docs directory.

**Issues?** Run validation to identify problems:
```bash
python scripts/validate.py --input-dir ./outputs/v2-1-examples --output-report issues.json
```

---

**Ready to generate?** Run:

```bash
python scripts/generate.py --frameworks fastapi --limit-per-framework 1
```

This generates 1 FastAPI example as a test. Review the output, then run the full generation.

---

**Last Updated:** February 3, 2026
**Status:** ✅ Ready for Week 4 deployment

