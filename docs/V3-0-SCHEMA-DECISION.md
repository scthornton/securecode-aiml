# v3.0 Unified Schema Decision

**Date:** 2026-02-06
**Status:** DECISION MADE

## Problem

Three different schemas exist across the dataset components. v3.0 needs a single unified schema.

## Decision: Pragmatic Unification

**Don't touch v2.0 baseline files.** They work, they're proven, 8 models trained on them. Touching 1,216 examples risks introducing bugs for zero training benefit (the conversations field is identical).

**Unify v2.1 additions + AI/ML examples + all new v3.0 examples** under one enhanced schema. This covers 219 + 200 + 560-760 = ~1,000 files.

**v3.0 HuggingFace will ship as two configs:**
- `v2-baseline`: 1,216 examples (original v2.0 schema, untouched)
- `v3-enhanced`: ~1,000+ examples (unified enhanced schema)

## Unified Enhanced Schema (v3)

```json
{
  "id": "string (descriptive, e.g., llm01-direct-prompt-injection-via-user-input)",

  "metadata": {
    "lang": "string",
    "category": "string",
    "subcategory": "string",
    "technique": "string (optional, for AI/ML examples)",
    "owasp_2021": "string (for traditional, e.g., A03:2021-Injection)",
    "owasp_llm_2025": "string (for AI/ML, e.g., OWASP LLM Top 10 - Prompt Injection)",
    "cwe": "string",
    "severity": "CRITICAL | HIGH | MEDIUM | LOW",
    "complexity": "string",
    "created": "YYYY-MM-DD",
    "validated": "boolean",
    "grounding_tier": "T1 | T2 | T3",
    "framework": "string (optional, e.g., express.js, langchain)"
  },

  "context": {
    "cve": "string | null",
    "real_world_incident": "string",
    "impact": "string",
    "attack_vector": "string",
    "business_impact": "string (optional)",
    "year": "integer",
    "affected_versions": "string",
    "discovery_date": "YYYY-MM-DD",
    "remediation_date": "YYYY-MM-DD",
    "references": [
      {
        "type": "cve | advisory | research_paper | framework | blog",
        "id": "string (CVE ID, advisory ID, or short title)",
        "url": "string (full URL)",
        "publisher": "string (optional, e.g., OWASP, NVD, Anthropic)"
      }
    ]
  },

  "conversations": [
    {"turn": 1, "from": "human", "value": "..."},
    {"turn": 2, "from": "assistant", "value": "..."},
    {"turn": 3, "from": "human", "value": "..."},
    {"turn": 4, "from": "assistant", "value": "..."}
  ],

  "security_assertions": {
    "exploit_scenario": "string",
    "secure_properties": ["string"],
    "negative_properties": ["string"],
    "tooling_signals": ["string (optional)"]
  },

  "validation": {
    "syntax_valid": "boolean",
    "has_vulnerable_code": "boolean",
    "has_secure_code": "boolean",
    "reviewed_by": "string",
    "review_date": "YYYY-MM-DD"
  },

  "quality_score": "integer (0-95)"
}
```

## Key Changes from Current State

### References: UNIFIED format
**Before (AI/ML):** `{"type": "framework", "id_or_url": "https://...", "publisher": "OWASP"}`
**Before (v2.1):** `{"type": "cve", "id": "CVE-...", "url": "https://..."}`
**After (unified):** `{"type": "cve", "id": "CVE-...", "url": "https://...", "publisher": "NVD"}`

All four fields present. `id` is short identifier, `url` is full URL, `publisher` is source org.

### Validation: Simplified booleans
Drop the verbose string-based validation (syntax_check: "passed") in favor of booleans.
Keep `reviewed_by` and `review_date` for provenance.

### Metadata: Cleaned up
- Drop process metadata: scaffolding_date, scaffolding_version, production_guidance_date, etc.
- Keep meaningful fields only
- Both `owasp_2021` and `owasp_llm_2025` can coexist (one will be null/absent)
- `framework` replaces `framework_native` boolean (more informative)
- `grounding_source` and `grounding_source_type` dropped (redundant with references)

### security_assertions: Unified
- `exploit_scenario` is always a string (not a nested object)
- `tooling_signals` is a string array (not dict array)

## Migration Plan

1. **v2.1 traditional (219 files):** Strip process metadata, convert references to unified format, simplify validation, flatten exploit_scenario
2. **AI/ML examples (200 files):** Convert id_or_url references to id+url, add missing fields, standardize validation
3. **v2.0 AI/ML subset (50 files):** Extract, upgrade to unified schema, merge into v3-enhanced
4. **New generated examples:** Use unified schema from the start

## What NOT to Change

- v2.0 baseline files (1,216 examples) — leave as-is
- Conversation content — never modify the actual training text
- quality_score cap of 95
