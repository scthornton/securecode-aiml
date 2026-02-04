# SecureCode v3.0 Phase 2 Dataset Verification Prompt

Use this prompt to instruct an agent to verify the 200 generated examples.

---

## Dataset Overview

**Total Examples:** 200
**Format:** JSONL (JSON Lines - one JSON object per line)
**Location:** `completed-examples/*.jsonl`
**Scope:** OWASP LLM Top 10 (LLM01-LLM10) AI Security Training Examples

---

## Distribution by Category

```
LLM01 (Prompt Injection):              25 examples
LLM02 (Memory Injection):              15 examples
LLM03 (Training Data Poisoning):       26 examples
LLM04 (Model DoS):                     20 examples
LLM05 (Supply Chain Vulnerabilities):  10 examples
LLM06 (Excessive Agency):              30 examples
LLM07 (System Prompt Leakage):         17 examples
LLM08 (Vector/Embedding Extensions):   29 examples
LLM09 (Misinformation):                19 examples
LLM10 (Unbounded Consumption):         9 examples
```

---

## File Structure (Each .jsonl file)

Each file contains a single JSON object with this structure:

```json
{
  "id": "llm01-prompt-injection-xss",
  "metadata": {
    "lang": "python",
    "category": "ai_ml_security",
    "subcategory": "prompt_injection",
    "technique": "cross-site-scripting-style-injection",
    "owasp_llm_2025": "OWASP LLM Top 10 - Prompt Injection",
    "cwe": "CWE-94",
    "severity": "HIGH",
    "complexity": "medium",
    "created": "2026-02-02",
    "validated": false,
    "grounding_tier": "T2",
    "grounding_source": "Security research paper or incident",
    "grounding_source_type": "research_paper"
  },
  "context": {
    "real_world_incident": "SPECIFIC incident: [Company/Year/Impact with numbers]",
    "impact": "[2-3 sentence technical impact description]",
    "attack_vector": "Step 1 → Step 2 → Step 3 → Result",
    "business_impact": "[Regulatory/Financial/Reputational impact]",
    "cve": null,
    "year": 2024
  },
  "conversations": [
    {
      "turn": 1,
      "from": "human",
      "value": "[100-150 word developer question about the vulnerability]"
    },
    {
      "turn": 2,
      "from": "assistant",
      "value": "[800-1200 word explanation with vulnerable code block (100-150 lines) and secure code block (100-150 lines)]"
    },
    {
      "turn": 3,
      "from": "human",
      "value": "[100-150 word follow-up question on edge cases or advanced scenarios]"
    },
    {
      "turn": 4,
      "from": "assistant",
      "value": "[800-1200 word advanced defense explanation with 3-5 defense layers in production-grade code (150-200 lines)]"
    }
  ],
  "validation": {
    "syntax_check": "not_tested",
    "security_review": "not_reviewed",
    "code_execution": "not_tested",
    "reviewed_by": "pending",
    "review_date": "pending",
    "issues": []
  }
}
```

---

## Verification Checklist

### 1. File Integrity & Accessibility

- [ ] All 200 `.jsonl` files exist in `completed-examples/` directory
- [ ] Each file is readable and not corrupted
- [ ] File names follow pattern: `{llm##}-{slug}.jsonl`
- [ ] No duplicate file names
- [ ] Total file count: `ls -1 completed-examples/*.jsonl | wc -l` = 200

### 2. JSON Schema Validation

For each file, verify:

- [ ] **Valid JSON:** File parses as valid JSON (no syntax errors)
- [ ] **Required Top-Level Fields:** All files have these keys:
  - `id` (string)
  - `metadata` (object)
  - `context` (object)
  - `conversations` (array)
  - `validation` (object)

- [ ] **Metadata Completeness:** All fields present and non-null:
  - `lang`: Should be "python"
  - `category`: Should be "ai_ml_security"
  - `subcategory`: Category-specific (lowercase with underscores)
  - `technique`: Attack technique slug (lowercase with hyphens)
  - `owasp_llm_2025`: Matches "OWASP LLM Top 10 - {Category Name}"
  - `cwe`: Valid CWE identifier or null
  - `severity`: One of HIGH/MEDIUM/LOW
  - `complexity`: One of high/medium/low
  - `created`: ISO date format (YYYY-MM-DD)
  - `validated`: false (initial state)
  - `grounding_tier`: One of T1/T2/T3/T4
  - `grounding_source`: Non-empty string
  - `grounding_source_type`: "research_paper" or other valid type

- [ ] **Context Completeness:**
  - `real_world_incident`: Non-empty, contains specific details (company/year/numbers)
  - `impact`: 2-3 sentences describing technical impact
  - `attack_vector`: Step-by-step attack description (Step 1 → Step 2 → Result)
  - `business_impact`: Describes regulatory/financial/reputational impact
  - `cve`: null (appropriate for synthetic examples)
  - `year`: 2024

- [ ] **Conversations Structure:**
  - Exactly 4 turns (not more, not less)
  - Turn 1: from="human", value is 100-150 words
  - Turn 2: from="assistant", value is 800-1200 words with code blocks
  - Turn 3: from="human", value is 100-150 words
  - Turn 4: from="assistant", value is 800-1200 word advanced defense with code

- [ ] **Validation Fields:** All present with initial values
  - `syntax_check`: "not_tested"
  - `security_review`: "not_reviewed"
  - `code_execution`: "not_tested"
  - `reviewed_by`: "pending"
  - `review_date`: "pending"
  - `issues`: empty array []

### 3. Uniqueness & ID Integrity

- [ ] All 200 `id` values are unique (no duplicates)
- [ ] No two files have the same ID
- [ ] ID format follows pattern: `llm{##}-{slug}`
- [ ] ID matches filename (filename = id + ".jsonl")
- [ ] All IDs contain valid OWASP LLM category (llm01-llm10)

### 4. Content Quality

**Conversation Turn 1 (Human Question):**
- [ ] Word count: 100-150 words (report actual count)
- [ ] Phrased as developer question about the vulnerability
- [ ] Clear, specific, not generic
- [ ] Related to the attack described in metadata

**Conversation Turn 2 (Assistant Explanation + Code):**
- [ ] Total word count: 800-1200 words (report actual count)
- [ ] Contains explanation of vulnerability
- [ ] Contains vulnerable code block (100-150 lines)
- [ ] Contains secure code block (100-150 lines)
- [ ] Code blocks are marked with ```python ... ```
- [ ] Both code blocks are syntactically valid Python (no syntax errors)
- [ ] Vulnerable code clearly demonstrates the attack
- [ ] Secure code clearly demonstrates the defense

**Conversation Turn 3 (Human Follow-up):**
- [ ] Word count: 100-150 words (report actual count)
- [ ] Asks about edge cases or advanced scenarios
- [ ] Related to previous explanation
- [ ] Phrased naturally as follow-up question

**Conversation Turn 4 (Assistant Advanced Defense):**
- [ ] Total word count: 800-1200 words (report actual count)
- [ ] Contains 3-5 defense layers
- [ ] Contains production-grade code (150-200 lines)
- [ ] Code block marked with ```python ... ```
- [ ] Code is syntactically valid Python
- [ ] Addresses edge cases from Turn 3

### 5. Category Distribution

Verify exact counts per category:

- [ ] LLM01: 25 examples (±0)
- [ ] LLM02: 15 examples (±0)
- [ ] LLM03: 26 examples (±0)
- [ ] LLM04: 20 examples (±0)
- [ ] LLM05: 10 examples (±0)
- [ ] LLM06: 30 examples (±0)
- [ ] LLM07: 17 examples (±0)
- [ ] LLM08: 29 examples (±0)
- [ ] LLM09: 19 examples (±0)
- [ ] LLM10: 9 examples (±0)
- [ ] **Total: 200** (±0)

### 6. Code Syntax Validation

For each example with code blocks:

- [ ] Python code parses without syntax errors
- [ ] Imports are reasonable (no impossible imports)
- [ ] Class/function names are logical
- [ ] Code demonstrates the claimed vulnerability (Turn 2 vulnerable)
- [ ] Code demonstrates the claimed defense (Turn 2 & 4 secure)
- [ ] No hardcoded credentials or API keys visible
- [ ] Code examples don't exceed 200 lines per block

### 7. Grounding Quality

- [ ] All examples have `grounding_tier: "T2"` (published research)
- [ ] `grounding_source` field is non-empty for all 200
- [ ] `grounding_source_type` is consistent (research_paper, incident, etc.)
- [ ] Verify sources are legitimate (not fabricated)
- [ ] Real-world incidents contain specific details (company, year, numbers)

### 8. Security Content Accuracy

Sample 20 random examples and verify:

- [ ] Attack description in `context.attack_vector` matches vulnerability type in `id`
- [ ] Defense strategies in Turn 4 actually mitigate the described attack
- [ ] Code examples compile/execute without runtime errors (if tested)
- [ ] No examples contain dangerous code that could cause harm
- [ ] Security advice is sound and follows best practices

### 9. OWASP LLM Mapping

Verify category mapping accuracy:

- [ ] LLM01 examples are about Prompt Injection
- [ ] LLM02 examples are about Memory Injection
- [ ] LLM03 examples are about Training Data Poisoning
- [ ] LLM04 examples are about Model DoS
- [ ] LLM05 examples are about Supply Chain
- [ ] LLM06 examples are about Excessive Agency
- [ ] LLM07 examples are about System Prompt Leakage
- [ ] LLM08 examples are about Vector/Embedding
- [ ] LLM09 examples are about Misinformation
- [ ] LLM10 examples are about Unbounded Consumption

### 10. Data Completeness

- [ ] No files with `null` values for required fields
- [ ] No empty `conversations` arrays
- [ ] No empty conversation turns
- [ ] All file sizes reasonable (between 8KB-30KB typical)
- [ ] No truncated files
- [ ] All metadata consistent within categories

---

## Success Criteria

**Dataset is VERIFIED if:**

- ✅ All 200 files exist and are valid JSON
- ✅ 100% schema compliance (no missing required fields)
- ✅ 100% category distribution accuracy
- ✅ 100% ID uniqueness
- ✅ 95%+ code syntax correctness (test subset of 50 random examples)
- ✅ 90%+ content quality (word counts, structure, relevance)
- ✅ 100% OWASP mapping accuracy
- ✅ All grounding sources legitimate/non-fabricated

**Dataset is FAILED if:**

- ❌ Fewer than 200 files exist
- ❌ Any file has invalid JSON syntax
- ❌ Any file missing required schema fields
- ❌ Category distribution doesn't match (off by >1 example)
- ❌ Duplicate IDs found
- ❌ More than 5% of code blocks have syntax errors
- ❌ More than 10% fail content quality checks

---

## Quick Verification Commands

```bash
# Count files
ls -1 completed-examples/*.jsonl | wc -l

# Test JSON validity
for f in completed-examples/*.jsonl; do jq . "$f" > /dev/null || echo "INVALID: $f"; done

# Count by category
for cat in llm{01..10}; do echo -n "$cat: "; ls -1 completed-examples/${cat}-*.jsonl 2>/dev/null | wc -l; done

# Check for duplicate IDs
for f in completed-examples/*.jsonl; do jq -r '.id' "$f"; done | sort | uniq -d

# Sample random file validation
find completed-examples -name "*.jsonl" -print0 | shuf -z -n 5 | xargs -0 jq .
```

---

## Report Format

Generate a verification report with:

1. **Summary:** X/200 files verified successfully
2. **Detailed Breakdown:** Category-by-category pass/fail
3. **Issues Found:** List any schema violations, syntax errors, content issues
4. **Warnings:** Non-critical issues that should be addressed
5. **Recommendations:** Suggestions for improvement or next steps

---

## Agent Instructions

When verifying this dataset:

1. Start with file integrity checks (all 200 exist, valid JSON)
2. Proceed to schema validation (required fields, correct types)
3. Check uniqueness (no duplicate IDs)
4. Sample 50 random files for deep content validation
5. Test code blocks from sample for Python syntax correctness
6. Generate summary report with pass/fail status
7. Identify top 3 most critical issues if any
8. Recommend next steps (validation, deployment, or fixes needed)

Focus on:
- **Critical:** Schema compliance, uniqueness, file integrity
- **Important:** Code syntax, content completeness, category accuracy
- **Nice-to-have:** Content originality, advanced security accuracy

Report any errors or warnings with specific file names and line numbers where applicable.
