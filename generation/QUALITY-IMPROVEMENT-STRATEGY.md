# Phase 1.4 Quality Improvement Strategy: 85.6% → 95%+

**Target:** High 90s pass rate with executable code validation
**Approach:** Fix known issues + sandbox testing + targeted regeneration

---

## Current State

**Pass Rate: 85.6% (131/153)**

Failures breakdown:
- Schema invalid: 12 files (7.8%)
- Syntax invalid: 10 files (6.5%)
- Duplicates: 89 files (58.2% - intentional)

---

## Phase 1: Fix Known Failures (22 Files → ~5-10 remain)

### 1.1 Invalid Subtype Errors (3 files)
**Files:**
- `express_js-injection-000001.jsonl`
- `express_js-injection-000021.jsonl`
- `flask-injection-000019.jsonl`

**Issue:** Generated `injection` instead of specific subtype
**Fix:** Quick post-process to map to specific subtypes:
- `injection` → `sql_injection_orm_bypass` or `command_injection_unvalidated`

**Effort:** <5 minutes
**Cost:** $0

---

### 1.2 GraphQL Pseudo-Code (9 files)
**Files:**
- `graphql-circular_reference_dos-000006`
- `graphql-introspection_exposure-000003`
- `graphql-csrf-000007/000015`
- `graphql-graphql_depth_dos-000001`
- `graphql-graphql_field_authz-000002/000010`
- `graphql-mutation_authz-000005/000013`

**Issue:** Generated GraphQL queries or comments, not JavaScript
**Options:**

**Option A: Add GraphQL-Aware Validator (15 min)**
- Skip JavaScript syntax check for GraphQL examples
- Accept GraphQL query format as valid

**Option B: Regenerate with Fixed Prompts (30 min, $0.50)**
- Update prompt: "Generate JavaScript code using apollo-client or graphql-request library"
- Regenerate 9 failures
- Revalidate

**Option C: Fix Examples Manually (20 min)**
- Wrap GraphQL in JavaScript client code
- Make them proper JavaScript syntax

**Recommendation:** Option B (best quality, low cost)

---

### 1.3 Duplicates: Strategic Filtering (89 files)

**Decision:** Keep or filter?

**Keep duplicates** (Current approach):
- Rationale: Variants show different implementation approaches
- Benefit: More comprehensive coverage
- Cost: Larger dataset

**Filter to unique** (Aggressive dedup):
- Keep 1 best variant per framework+subcategory
- Result: ~64 unique examples
- Reduces total to 64 + high-quality = ~120-130 total

**Recommendation:** **Keep duplicates but select best variants**
- Run executable validation on all duplicates
- Keep only the variant that passes code execution
- Removes ~40 failures from duplicates → more robust examples

---

## Phase 2: Executable Code Validation

### 2.1 Test Harness Architecture

```
┌─────────────────────────────────────────────────────┐
│ Code Execution Validator (Sandbox Testing)          │
├─────────────────────────────────────────────────────┤
│                                                     │
│ For each example:                                  │
│  1. Extract vulnerable code                        │
│  2. Run in isolated container                       │
│  3. Verify it executes without hard errors          │
│  4. Extract secure code                             │
│  5. Verify secure version runs                      │
│  6. Log results & failures                          │
│                                                     │
│ Containers:                                         │
│  - Python 3.12 (FastAPI, Flask, SQLAlchemy)        │
│  - Node.js 25 (React, Next.js, Express, Vue)       │
│  - Java 21 (Spring Boot)                           │
│  - GraphQL Apollo Server                            │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### 2.2 Per-Framework Testing

**Python Examples (FastAPI, Flask, SQLAlchemy):**
- Extract code blocks from conversation
- Create isolated Python environment
- Run: `python3 -c "code"` with timeout
- Check: No crashes, syntax valid, dependencies available
- Test both vulnerable and secure implementations

**JavaScript Examples (React, Next.js, Express, Vue, GraphQL):**
- Extract code blocks
- Run with Node.js in sandbox
- Check: Syntax valid, can import dependencies
- For server code (Express, Next.js API): Test HTTP routes
- For client code (React, Vue): Test component renders

**Java Examples (Spring Boot):**
- Extract code blocks
- Validate with javac
- Check Spring Boot annotations recognized
- Verify dependencies (spring-boot-starter-web, etc.)

### 2.3 Code Execution Test Plan

**For each example, test:**
1. ✅ Code parses/compiles without syntax errors
2. ✅ Required dependencies available
3. ✅ Vulnerable code doesn't crash (demonstrates concept)
4. ✅ Secure code demonstrates fix
5. ✅ No hard crashes or infinite loops (timeout: 5s)
6. ✅ Security concept is evident in code

**Pass criteria:**
- Both vulnerable and secure code execute
- Code demonstrates the security principle
- No syntax or runtime errors

---

## Phase 3: Regeneration Loop

### 3.1 Regenerate Failures

**For each failed example:**
1. Analyze failure mode
2. Create refined prompt addressing specific issue
3. Regenerate using Claude/GPT
4. Remediate + Validate + Execute Test
5. Compare quality with original
6. Keep best version

**Estimated per-example cost:** $0.10-0.15
**Estimated total (20 failures):** $2-3

### 3.2 Quality Improvement Loop

```
Round 1: Execute tests on 153 examples
  ↓
  → Identify failures (Phase 2)
  ↓
Round 2: Fix invalid subtypes (3 files, $0)
  → Regenerate GraphQL (9 files, $0.50)
  → Keep/filter duplicates (89 files)
  ↓
Round 3: Re-execute all examples
  ↓
  → If pass rate >= 95%: STOP ✅
  → If pass rate < 95%: Regenerate remaining failures ($2-3)
  ↓
Round 4: Final validation + execution test
  ↓
  → Target: 95%+ pass rate
```

---

## Phase 4: Final Validation

### 4.1 Comprehensive Validation Suite

**Schema validation:** ✅ All required fields
**Syntax validation:** ✅ Language-specific parsing
**Execution validation:** ✅ Code runs in sandbox
**Semantic validation:** ✅ Security concept demonstrated
**Deduplication:** ✅ Optional - filter or keep best variants

### 4.2 Quality Report

Generate final report showing:
- Pass rate by framework
- Pass rate by category
- Pass rate by validation type
- Examples of best implementations
- Known limitations (if any)

---

## Implementation Plan

### Step 1: Fix Easy Issues (30 min, $0)
```
1. Fix 3 invalid subtype files (5 min)
2. Decide on duplicates strategy (10 min)
3. Commit changes (5 min)
```

### Step 2: Build Execution Validator (2-3 hours)
```
1. Create Python sandbox test harness (45 min)
2. Create JavaScript sandbox test harness (45 min)
3. Create Java sandbox test harness (30 min)
4. Test harness infrastructure (30 min)
```

### Step 3: Run Execution Tests (2-4 hours)
```
1. Extract code blocks from all 153 examples (30 min)
2. Run Python tests (45 min - ~60 examples)
3. Run JavaScript tests (60 min - ~80 examples)
4. Run Java tests (30 min - ~21 examples)
5. Analyze results & identify failures (30 min)
```

### Step 4: Regenerate Failures (1-2 hours, $2-3)
```
1. Regenerate invalid subtypes (5 min, $0)
2. Regenerate GraphQL examples (30 min, $0.50)
3. Regenerate any execution failures (45 min, $1.50-2)
4. Remediate + validate (15 min)
```

### Step 5: Final Quality Report (1 hour)
```
1. Run full validation suite (30 min)
2. Generate quality report (20 min)
3. Document results & recommendations (10 min)
```

**Total effort:** 6-10 hours
**Total cost:** $2.50-3.50 (regeneration only)
**Target result:** 95%+ pass rate

---

## Success Criteria

| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Pass rate | 85.6% | 95%+ | TBD |
| Schema compliance | 92.2% | 100% | 🎯 |
| Syntax validity | 92.9% | 98%+ | 🎯 |
| Execution pass | N/A | 95%+ | 🎯 |
| Framework coverage | 9/9 | 9/9 | ✅ |

---

## Ready to Proceed?

**Recommendation: Execute full quality improvement plan**

Proposed sequence:
1. ✅ Fix invalid subtypes (5 min)
2. ✅ Build execution validators (2-3 hours)
3. ✅ Run execution tests (2-4 hours)
4. ✅ Regenerate failures (1-2 hours, $2-3)
5. ✅ Final validation & report (1 hour)

**Expected outcome:** 95%+ pass rate with executable, tested code examples

**Shall we start?**
