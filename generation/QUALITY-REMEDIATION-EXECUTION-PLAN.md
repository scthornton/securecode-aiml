# Quality Remediation Execution Plan: 70→95+ (150 Hours)

**Date:** February 5, 2026
**Status:** Ready for Execution
**Target:** 95+/100 average quality (validated by independent audit)

---

## Executive Summary

Independent audit found **69.9/100 average quality** with critical gaps in:
1. Real-World Grounding (0% pass rate)
2. Educational Structure (0% pass rate)
3. Spring Boot Code (fundamentally broken)
4. Code Completeness (45% pass rate)
5. Production Guidance (25% pass rate)

**This plan systematically fixes all gaps and validates improvement through re-audit.**

---

## Remediation Strategy: 5 Fixes + Validation

### Fix 1: Real-World Grounding (Hours: 50)
**Current State:** 0% of examples have verified CVE + sourced metrics
**Target:** 85%+ with T1 credibility (primary sources)

**What's Broken:**
- Impact metrics with no attribution ("$2.3M" unsourced)
- CVE/incident mismatches (H2 RCE example discusses crypto-js)
- No affected versions or dates
- Single/no references

**What We'll Do:**
- Research actual CVEs for 150 examples against NVD database
- Verify incident/vulnerability match
- Source all metrics to real breaches or advisories
- Document discovery and remediation dates
- Add 2-3 primary references per example
- Mark grounding_tier as T1 (verified primary source)

**Deliverable:** Each example has verified CVE or incident with sourced metrics

---

### Fix 2: Educational Structure (Hours: 35)
**Current State:** 0% have complete educational scaffolding
**Target:** 90%+ with visual diagrams and learning progression

**What's Broken:**
- No visual flows or ASCII diagrams
- No "Concepts You Need" prerequisite sections
- No "Common Mistakes" antipatterns
- No hands-on lab setup
- No learning paths (Beginner/Intermediate/Advanced)
- Content is overwhelming, not progressive

**What We'll Do:**
- Add "Concepts You Need" section (explain framework concepts)
- Create ASCII attack flow diagrams (vulnerable path vs. secure)
- Add "Common Mistakes" section (❌ don't do this / ✅ do this)
- Include Docker lab setup command
- Create learning paths: Beginner (understand vuln) → Intermediate (Tier 1 fix) → Advanced (Tier 2-3)
- Break Tier 3 into subsections (monitoring, testing, deployment, IR)

**Deliverable:** Each example has complete educational scaffolding with visual elements

---

### Fix 3: Spring Boot Code (Hours: 12)
**Current State:** Spring Boot examples contain Node.js code (15/40 correctness)
**Target:** All Spring Boot code is valid Java/Spring Boot (35+/40 correctness)

**What's Broken:**
- H2 console examples show crypto-js password hashing code
- JWT bypass examples show Node.js instead of Java
- Vocabulary mismatch (references `db.execute()` which is Node.js, not Spring)
- No Spring Security patterns
- No Spring annotations

**What We'll Do:**
- Rewrite all 21 Spring Boot examples with actual Java/Spring Boot code
- Use Spring Security annotations and patterns
- Demonstrate actual Spring Boot vulnerabilities (component scanning, actuator exposure, etc.)
- Include Spring-specific test patterns (MockMvc, @WebMvcTest)
- Verify code matches CVE/vulnerability (H2 console = H2 RCE, not hashing)

**Deliverable:** All Spring Boot examples use proper Java/Spring Boot code matching stated CVEs

---

### Fix 4: Code Completeness (Hours: 12)
**Current State:** 45% pass rate (11/20 have undefined symbols, missing imports, incomplete)
**Target:** 90%+ pass rate (all code is standalone or clearly marked dependencies)

**What's Broken:**
- Undefined symbols: `Account`, `Product`, `get_db`, `execute_transfer`, `SecurityError`
- Missing test fixtures: `client` fixture not provided
- Imports incomplete: code references functions/classes not imported
- Bare `catch {}` blocks with no error handling
- References to external files: `../app`, `app.js` assumed to exist

**What We'll Do:**
- Add all missing imports
- Define all undefined symbols (classes, functions, fixtures)
- Add error handling to bare catch blocks
- Mark external dependencies clearly: "Assumes X.py exists" with location
- Provide test fixtures or setup code
- Ensure all code is runnable with stated dependencies

**Deliverable:** All code blocks are syntactically valid and standalone (or dependencies clearly marked)

---

### Fix 5: Production Guidance (Hours: 20)
**Current State:** 25% pass rate (missing tests, monitoring, IR procedures)
**Target:** 80%+ with concrete implementation examples

**What's Broken:**
- No explicit test suites
- Monitoring mentioned but no concrete queries/metrics
- No incident response procedures
- No performance implications discussed
- Deployment guidance is generic

**What We'll Do:**
- Add complete test suite (unit + integration + security regression tests)
- Provide concrete monitoring examples (Prometheus queries, log patterns)
- Add incident response runbooks
- Document performance considerations and optimization tips
- Include CI/CD integration examples (GitHub Actions, etc.)
- Add operational procedures (key rotation, certificate renewal, etc.)

**Deliverable:** Each example has complete production implementation guidance

---

## Execution Schedule: 3-4 Weeks

### Week 1: Foundation & Spring Boot Fix
**Days 1-2: Plan & Audit Examples**
- Load all 150 examples
- Map examples to CVEs/incidents
- Identify which examples need most work

**Days 3-5: Fix Spring Boot (12 hours)**
- Rewrite 21 Spring Boot examples with proper Java/Spring code
- Verify code matches stated vulnerabilities
- Test with Spring patterns

**Days 6-7: Fix Code Completeness (10 hours)**
- Remove undefined symbols
- Add missing imports
- Fix error handling
- Validate all code is standalone

### Week 2: Grounding & Initial Educational Structure
**Days 8-10: Real-World Grounding (25 hours)**
- Research CVEs for 150 examples
- Verify incident/vulnerability match
- Source all impact metrics
- Add dates and affected versions
- Document 2-3 references per example

**Days 11-14: Educational Structure Phase 1 (20 hours)**
- Add "Concepts You Need" section to all examples
- Create attack flow ASCII diagrams
- Add "Common Mistakes" sections
- Start learning paths framework

### Week 3: Educational Structure Completion
**Days 15-19: Educational Structure Phase 2 (15 hours)**
- Complete learning paths for all examples
- Add Docker lab setup commands
- Add visual progression guidance
- Ensure 3-tier structure is clear

**Days 20-21: Complete Grounding (25 more hours)**
- Finish remaining CVE research
- Verify all metrics sourced
- Add any missing references

### Week 4: Production Guidance & Validation
**Days 22-27: Production Guidance (20 hours)**
- Add test suites to all examples
- Add monitoring/alerting examples
- Add incident response procedures
- Document performance implications
- Add CI/CD integration examples

**Days 28: Validation & Re-audit**
- Run full validation on all 150 examples
- Prepare for independent re-audit
- Fix any remaining issues

---

## Execution by Framework (Parallel Priority)

### Priority 1: High Impact + Broken
**Spring Boot (21 examples) - 12 hours**
- CRITICAL: Contains Node.js code instead of Java
- Audit score: 38/100 average
- Action: Full rewrite with proper Java/Spring patterns

### Priority 2: Large + Fixable
**Express.js (47 examples) - 35 hours**
- Size: Largest framework group
- Audit score: 82/100 (closest to target)
- Action: Grounding + educational structure
- Parallel with other frameworks

**FastAPI (23 examples) - 20 hours**
- Audit score: 71/100
- Action: Fix code completeness + grounding + educational
- Parallel with Express

### Priority 3: Medium Size
**Flask (26 examples) - 20 hours**
**React (18 examples) - 15 hours**
**GraphQL (15 examples) - 12 hours**
**SQLAlchemy (14 examples) - 12 hours**

### Priority 4: Smaller Frameworks
**Next.js (17 examples) - 12 hours**
**Vue.js (8 examples) - 6 hours**

---

## Fix Templates: Automation to Reduce Per-Example Time

### Template 1: Real-World Grounding Template
```
## Real-World Incident

**CVE:** CVE-YYYY-XXXXX
**Title:** [Vulnerability name and company/product]
**Severity:** CVSS [score] ([rating])

**What Happened:**
[2-3 sentence description of incident]

**Impact:**
- [Quantified metric]: [attribution and date]
- Example: "120,000 customer records exposed" per Company X breach notification filed with State AG on 2024-01-15

**Timeline:**
- Discovered: [Date] via [method]
- Reported: [Date]
- Patched: [Date]
- Affected Versions: [Product] < X.Y.Z

**References:**
1. CVE Entry: https://nvd.nist.gov/vuln/detail/CVE-YYYY-XXXXX
2. Company Disclosure: [link to breach notification or advisory]
3. Security Research: [link to security blog or paper]
```

### Template 2: Educational Structure Template
```
## Concepts You Need
[2-3 sentence explanation of framework concept]
- Example: "Pydantic is Python's data validation library. It coerces input types by default..."

## Attack Flow Diagram
```
User Input
    ↓
[VULNERABLE] No type checking
    ↓
Type coercion happens
    ↓
Bypass enabled
    ↓
[IMPACT] Authorization failure
```

## Secure Flow Diagram
```
User Input
    ↓
[SECURE] Strict mode enabled
    ↓
Type validation (no coercion)
    ↓
Error on mismatch
    ↓
[RESULT] Attack prevented
```

## Common Mistakes
❌ **DON'T:** Rely on default coercion for security validation
✅ **DO:** Use strict mode or explicit type checking

❌ **DON'T:** Trust user input types without validation
✅ **DO:** Validate and whitelist allowed types

## Learning Paths
**Beginner (5 min):** Read "Concepts You Need" and run vulnerable code to see the attack work
**Intermediate (15 min):** Implement Tier 1 fix and verify it prevents the attack
**Advanced (30+ min):** Implement Tiers 2-3 with monitoring, testing, and deployment
```

### Template 3: Complete Code Template
```python
# All imports at top
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Annotated
import logging

# All configuration
logger = logging.getLogger(__name__)
JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-in-production")
app = FastAPI()

# All models defined
class RequestModel(BaseModel):
    model_config = ConfigDict(strict=True)
    field_name: str

# Complete, runnable code
@app.post("/endpoint")
async def endpoint(request: RequestModel):
    try:
        # ... code ...
        return {"status": "ok"}
    except ValidationError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=422, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
```

### Template 4: Production Guidance Template
```markdown
## Monitoring & Alerting
**Metrics:**
```prometheus
validation_errors_total{endpoint="/api/users", error_type="coercion"}
```

**Alerts:**
- Alert when coercion_attempts > 10/min (possible attack)
- Alert when validation_errors > 5% of requests

## Testing
```python
def test_coercion_rejected():
    response = client.post("/api/users", json={"enabled": "true"})
    assert response.status_code == 422  # Strict mode rejects string
```

## Incident Response
1. Detect: Monitoring alerts on coercion attempts
2. Respond: Check audit logs for unauthorized state changes
3. Recover: Review and revert any unauthorized operations
4. Learn: Add test case for this attack pattern
```

---

## Execution Phases with Agents

### Phase 1: CVE Research & Grounding (Days 1-10)
**Agent:** ai-security-researcher
**Input:** List of 150 examples with stated vulnerabilities
**Output:** Verified CVEs with sources, metrics, dates, affected versions
**Parallelization:** Research 30-40 examples per batch

### Phase 2: Spring Boot Rewrite (Days 3-5)
**Agent:** sentinel-agent
**Input:** 21 Spring Boot examples with current (broken) code
**Output:** Proper Java/Spring Boot code matching stated CVEs
**Parallelization:** Rewrite by category (auth, components, crypto, etc.)

### Phase 3: Code Completeness Fix (Days 6-7)
**Agent:** code-analysis-wizard
**Input:** All 150 examples
**Output:** All undefined symbols defined, imports complete, error handling done
**Validation:** Code syntax validation in sandbox

### Phase 4: Educational Structure (Days 11-21)
**Agent:** structural-content-architect
**Input:** All 150 examples with grounding verified
**Output:** Complete educational scaffolding (concepts, diagrams, common mistakes, labs, learning paths)
**Parallelization:** 30-40 examples per batch

### Phase 5: Production Guidance (Days 22-27)
**Agent:** sentinel-agent
**Input:** All 150 examples
**Output:** Complete test suites, monitoring examples, incident response procedures
**Parallelization:** 30-40 examples per batch

### Phase 6: Validation (Day 28)
**Agent:** code-analysis-wizard (final validation)
**Input:** All 150 remediated examples
**Output:** Quality score per example, summary report
**Success Criteria:** 95+/100 average, all tiers above targets

---

## Success Criteria: Detailed

### Correctness (Tier 1): 40/40
- ✅ All imports present (100%)
- ✅ All config variables defined (100%)
- ✅ All error handling complete (100%)
- ✅ Code syntax valid (100%)
- ✅ No undefined symbols (100%)

**Target:** 90%+ of examples score 35+/40

### Security Hardening (Tier 2): 20/20
- ✅ Primary vulnerability explained
- ✅ Vulnerable code actually exploitable
- ✅ Secure code prevents attack
- ✅ 3+ defense-in-depth controls
- ✅ Monitoring and logging included

**Target:** 90%+ score 17+/20

### Real-World Grounding (Tier 3): 15/15
- ✅ Verified CVE or incident
- ✅ Impact metrics sourced with attribution
- ✅ Affected versions specified
- ✅ Discovery/remediation dates
- ✅ 2+ primary references (NVD, vendor advisory, etc.)

**Target:** 85%+ score 12+/15

### Educational Structure (Tier 4): 15/15
- ✅ Concepts explained upfront
- ✅ Visual diagrams (ASCII flows)
- ✅ Common mistakes section
- ✅ Docker lab setup
- ✅ Learning paths (Beginner/Intermediate/Advanced)
- ✅ 3-tier progression clear

**Target:** 90%+ score 13+/15

### Production Ready (Tier 5): 10/10
- ✅ Complete test suite
- ✅ Concrete monitoring examples
- ✅ Incident response procedures
- ✅ Performance implications
- ✅ CI/CD integration

**Target:** 80%+ score 7+/10

**Overall:** Average ≥ 95/100

---

## Re-Audit Plan

After all fixes complete (Day 28):
1. **Prepare dataset** for re-audit in `/outputs/v2-1-final-remediated/`
2. **Select same 20 examples** from original audit (stratified, same frameworks)
3. **Score on same 5-tier framework** with same rubric
4. **Target:** All 20 examples score 95+/100
5. **If pass:** Release with audit report showing improvement
6. **If fail:** Identify remaining gaps and quick-fix before release

---

## Resource Allocation

**Weeks 1-4: Full-time execution**

**Week 1:** Spring Boot fix (12h) + code completeness (10h) + setup/planning (8h) = 30h
**Week 2:** Grounding (50h) + edu structure start (20h, parallel) = 50h
**Week 3:** Edu structure completion (35h) + grounding finish = 35h
**Week 4:** Production guidance (20h) + validation (10h) = 30h

**Total: ~145-150 hours (35-37.5 hours/week)**

---

## Go/No-Go Criteria Before Release

✅ **Before releasing, all of these must be true:**
1. Average quality score: 95+/100 (verified by re-audit)
2. Spring Boot examples: All Java/Spring code (0% Node.js)
3. Grounding: 85%+ have verified CVE + sourced metrics
4. Educational: 90%+ have complete scaffolding
5. Production: 80%+ have tests + monitoring + IR
6. Code: 90%+ pass syntax validation

❌ **If any criterion fails:** Do not release - identify and fix remaining gaps

---

## Next Step

**EXECUTE Phase 1 (CVE Research + Spring Boot Rewrite)**

Start with:
1. Deploy ai-security-researcher to verify CVEs for all 150 examples
2. Deploy sentinel-agent to rewrite 21 Spring Boot examples with Java/Spring code
3. Deploy code-analysis-wizard to fix undefined symbols and imports
4. Track progress daily
