# SecureCode v3.0 — Context Window Handoff Document

**Last Updated:** 2026-02-06
**Status:** Phase 1 in progress
**Working Branch:** main

---

## What Is This Project?

SecureCode is a security vulnerability dataset for training code generation models. We're building v3.0 which adds comprehensive AI/ML security coverage (OWASP LLM Top 10) to the existing traditional web security dataset.

## What's Already Done (v2.1)

- **HuggingFace repo** `scthornton/securecode-v2.1` is live with two configs:
  - `v2.0-baseline`: 1,216 examples (130 multi-line JSONL files) — 12 languages, traditional web security
  - `v2.1-additions`: 219 examples (219 single-JSON JSONL files) — 9 frameworks, framework-specific security
- **Total v2.1:** 1,435 examples, 475 unique CVEs, 68 CWEs
- **8 fine-tuned models** on HuggingFace (3B-20B) — staying on v2.0 data until v3.0
- **Draft posts** in `drafts/` (LinkedIn, HF community post, HF blog article) — not yet published

## v3.0 Goal

Add 800-1,000 AI/ML security examples → total dataset 2,000-2,500 examples → retrain all 8 models.

## Current Assets for v3.0

### 200 AI/ML Examples (completed-examples/)
- 200 JSONL files covering all 10 OWASP LLM Top 10 2025 categories
- **Quality issues that need fixing:**
  - Average score: 80.2/100 (target: 90+)
  - 25 examples score below 70 (need regeneration)
  - 29 have generic batch IDs like `llm03-llm03-attack-0` (need descriptive names)
  - 26 missing ``` code blocks (code is inline in prose)
  - Schema uses `{type, id_or_url, publisher}` references (differs from v2.1 traditional)
- **Quality distribution:**
  - 90+ (high): 34 (17%)
  - 80-89 (good): 82 (41%)
  - 70-79 (medium): 59 (30%)
  - <70 (low): 25 (12%)
- **OWASP LLM category distribution:**
  - LLM08 Excessive Agency: 30
  - LLM06 Vector/Embedding: 29
  - LLM03 Training Data Poisoning: 26
  - LLM01 Prompt Injection: 25
  - LLM04 Model DoS: 20
  - LLM09 Misinformation: 19
  - LLM07 System Prompt Leakage: 17
  - LLM02 Memory Injection: 15
  - LLM05 Supply Chain: 10
  - LLM10 Unbounded Consumption: 9

### 50 AI/ML Examples in v2.0 Baseline (securecode2-source/data/)
- In files: `ai_security_batch_103.jsonl` through `ai_security_batch_107.jsonl`
- Subcategory: ai_security (all 50)
- Techniques: model_inversion (13), model_extraction (8+), prompt_injection (12), supply_chain (4), misc
- Schema: v2.0 format (NO quality_score, NO security_assertions)
- Need assessment for reuse potential and schema upgrade

## Task List

| Task | ID | Status | Description |
|------|----|--------|-------------|
| Remediate 200 AI/ML examples | #54 | **DONE** | Schema aligned (200), IDs fixed (28), code blocks (5), structural improvements (35). 49 files need regeneration → folded into #58 |
| Assess v2.0 AI/ML examples | #55 | **DONE** | 50 examples extracted, upgraded to v3 schema, saved in v2-0-ai-ml-upgraded/ |
| Define expansion specs | #56 | **DONE** | docs/v3-0-ai-ml-expansion-specs.json — 750 new needed, 136 techniques, 10 categories |
| Schema unification | #60 | **DONE** | docs/V3-0-SCHEMA-DECISION.md — pragmatic unification, v2.0 untouched |
| Incident mining | #57 | **DONE** | 77 incidents across all 10 OWASP LLM categories, 14 CVEs, 145 unique techniques — docs/v3-0-incident-database.json |
| Generate ~750+49 new examples | #58 | pending (blocked by #57) | Includes 49 replacement examples for low-quality files |
| QA pass on all AI/ML | #59 | pending (blocked by #58) | Validate all ~1,000 examples against unified schema |
| Build v3.0 dataset | #61 | pending (blocked by #59) | Merge, split, validate |
| Retrain 8 models | #62 | pending (blocked by #61) | |
| Release v3.0 | #63 | pending (blocked by #62) | |

## Key Technical Details

### File Locations
```
securecode3/
├── completed-examples/          # 200 AI/ML examples (schema-aligned, 151 at 80+, 49 need regen)
├── v2-0-ai-ml-upgraded/         # 50 v2.0 AI/ML examples upgraded to v3 schema
├── generation/outputs/v2-1-production-ready/  # 219 v2.1 traditional
├── drafts/                      # LinkedIn, HF posts (unpublished)
├── docs/                        # Specs, analysis docs
│   ├── V3-0-HANDOFF.md          # This file
│   ├── V3-0-SCHEMA-DECISION.md  # Unified schema decision
│   ├── v3-0-ai-ml-expansion-specs.json  # Generation targets
│   └── v3-0-incident-database.json      # 77 incidents for grounding (all 10 categories)
├── archive/                     # Old reports, intermediate files
└── MODELCARD.md                 # HuggingFace README (v2.1 version)

securecode2-source/
├── data/                        # 130 multi-line JSONL (1,216 examples)
│   ├── ai_security_batch_103-107.jsonl  # 50 AI/ML examples
│   └── *.jsonl                  # Traditional examples
├── README.md                    # v2.0 model card
├── schema.json                  # v2.0 schema definition
└── taxonomy.yaml                # OWASP taxonomy mapping
```

### Schema (RESOLVED — see docs/V3-0-SCHEMA-DECISION.md)
- v2.0 baseline: untouched (original 5-field schema)
- v2.1 traditional + AI/ML + new: unified v3 schema with `{type, id, url, publisher}` references
- All 200 AI/ML examples already aligned to unified schema
- 50 v2.0 AI/ML upgrades already in unified schema (v2-0-ai-ml-upgraded/)

### Quality Rubric (5-Tier, 100pts, cap at 95)
- T1 Correctness (40): No empty catch, no TODO/FIXME, valid syntax, no placeholders
- T2 Security (20): 5+ defense-in-depth categories present
- T3 Grounding (15): Valid CVE/citation, dates, versions, 2+ references
- T4 Educational (15): Tier 1/2/3 defense layers, Common Mistakes, lab setup
- T5 Production (10): SAST/DAST testing, monitoring, deployment guidance

### HuggingFace Authentication
- Token (scthornton): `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`
- Must use `HF_TOKEN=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` env var prefix (default env var is perfecXion account)
- Repo: `scthornton/securecode-v2.1`

### Git Identity
- Account: scthornton / scthornton@gmail.com
- SSH alias: github-scthornton
- Remote: `git@github-scthornton:scthornton/securecode3.git`

## Critical Lessons (Don't Repeat These)

1. **NEVER use Edit tool for JSONL structural changes** — use Python json.load → modify → json.dump
2. **Audit scripts may use wrong field names** — verify `cve_id` vs `cve`, `content` vs `value`
3. **v2.0 files are TRUE multi-line JSONL** — read with line-by-line `json.loads(line)`, NOT `json.load(file)`
4. **Quality scores cap at 95** — signals expert review recommended
5. **Don't mention v3 publicly yet** — posts say "continuing to expand" without version commitment

## How to Continue

1. Run `git log --oneline -5` to see recent commits
2. Run `TaskList` to see current task state
3. Read this file for context
4. Pick up where the previous session left off (check task statuses)
