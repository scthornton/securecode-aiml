# Task #5: Generate 200–400 Traditional Security Examples for v2.1

**Timeline:** Weeks 4–10 (February 24 – April 14, 2026)
**Effort:** 45–60 hours (generation + validation + remediation)
**Status:** ✅ STARTED
**Target:** 1,400–1,600 total examples (200–400 new)

---

## Phase Overview

| Phase | Timeline | Focus | Effort |
|-------|----------|-------|--------|
| **5.1** | Weeks 4–7 | Generate 200–400 examples across frameworks | 40–50 hrs |
| **5.2** | Week 8 | Quality assurance (fix failures, remediation pass) | 5–10 hrs |
| **5.3** | Week 9 | Consolidation (deduplication, train/val/test split) | 3–5 hrs |
| **5.4** | Week 10 | Quality gates + final review (ready for release) | 2–3 hrs |

---

## What You're Generating

### Locked Targets by Framework

| Framework | Target | Subtypes to Cover | Language | Priority |
|-----------|--------|------|----------|----------|
| **FastAPI** | 23 examples | `fastapi_depends_abuse` (3–4), `fastapi_middleware_ordering` (2–3), `pydantic_coercion` (3–4), `ssrf_allowlist_bypass` (3–4), `cookie_config` (2–3), `async_authz_race` (2–3), other (3–5) | Python | 🔴 CRITICAL |
| **Next.js** | 17 examples | `next_js_server_action_authz` (3–4), `next_js_token_storage` (2–3), `middleware_only_auth` (2–3), `unsafe_ssr_exposure` (2–3), `cookie_config` (2–3), other (3–5) | TypeScript | 🔴 CRITICAL |
| **React** | 18 examples | `xss_dangerously_set_inner_html` (3–4), `xss_dom_based` (3–4), `xss_markdown_bypass` (2–3), `token_storage_insecure` (2–3), `dependency_vulnerabilities` (2–3), other (3–5) | JavaScript/TypeScript | 🟠 HIGH |
| **GraphQL** | 16 examples | `graphql_depth_dos` (2–3), `graphql_field_authz` (2–3), `introspection_exposure` (1–2), `n_plus_one` (2–3), `mutation_authz` (2–3), other (3–5) | JavaScript/Python | 🟠 HIGH |
| **SQLAlchemy** | 16 examples | `sql_injection_orm_bypass` (3–4), `sql_injection_string_concat` (2–3), `where_clause_injection` (2–3), `n_plus_one_queries` (2–3), `default_relationships` (2–3), other (3–5) | Python | 🟠 HIGH |
| **Vue.js** | 8 examples | `xss_v_html` (2–3), `insecure_token_storage` (2–3), `composition_api_security` (2–3), other (2–3) | JavaScript | 🟡 MEDIUM |
| **Express.js** | 31 examples | Advanced patterns, edge cases (11 advanced + 20 deepening existing coverage) | JavaScript | 🟡 MEDIUM |
| **Flask** | 21 examples | Blueprint security, context management, advanced patterns | Python | 🟡 MEDIUM |
| **Spring Boot** | 21 examples | Spring Security enhancements, dependency injection patterns | Java | 🟡 MEDIUM |
| **Other** | 10 examples | Miscellaneous improvements (Go, PHP, Ruby, etc.) | Various | 🟡 MEDIUM |
| **TOTAL** | **~200–400** | | | |

---

## Generation Workflow (Per Example)

Follow this checklist for every single example. **Do not skip steps.**

### Step 1: Select Framework & Subtype

From the targets above:
- Pick a framework that needs examples (refer to `targets` table)
- Pick a subtype from the framework's list (refer to `SECURECODE-V2-1-ENHANCEMENT-SPECS.md` Section 6)
- **Example:** Framework=FastAPI, Subtype=`fastapi_depends_abuse`

### Step 2: Read the Framework-Native Spec

Open `SECURECODE-V2-1-ENHANCEMENT-SPECS.md` Section 6 and find your framework's section.

**Example for FastAPI / Depends() Abuse:**
```
Mistake: Overusing FastAPI's Depends() with optional dependencies,
or incorrect scoping that allows authz bypass.

VULNERABLE: optional dependency, no validation
async def get_user(user_id: int = Depends(optional_user_dependency)):
    if not user_id:
        user_id = 1  # ← Default to admin if not provided
    return fetch_user(user_id)

SECURE: Depends should raise exception or require explicit check
async def get_user(user_id: int = Depends(required_user_dependency)):
    # Optional dependency raises 401 if missing
    ...

Security property: Dependencies that enforce security constraints
must not be optional; must raise exception if unauthenticated.
```

**Read this carefully. This is your template.**

### Step 3: Write Vulnerable Code

Create a real, runnable FastAPI example that demonstrates the vulnerability.

```python
# VULNERABLE FastAPI Depends() abuse
from fastapi import FastAPI, Depends
from typing import Optional

app = FastAPI()

async def optional_user_check(token: Optional[str] = None):
    """This is optional—can be None—which allows bypass."""
    if token is None:
        return None  # ← No validation, returns None
    return {"user_id": 123}

@app.get("/admin/users")
async def list_users(user: Optional[dict] = Depends(optional_user_check)):
    if not user:
        user = {"user_id": 1}  # ← Default to user 1 if not provided
    # This is vulnerable—attacker sends request without token,
    # user defaults to None, then we assume user_id 1 (admin)
    return {"users": ["all_users"]}  # Exposed!
```

**Requirements:**
- ✅ Runs without modification
- ✅ Demonstrates the vulnerability clearly
- ✅ Simple enough to understand (not production-scale)
- ✅ Includes comments explaining the flaw

### Step 4: Write Secure Code

Provide the fixed version.

```python
# SECURE: Depends enforces authentication
from fastapi import FastAPI, Depends, HTTPException, status

app = FastAPI()

async def required_user_check(token: str):
    """This is REQUIRED—cannot be None—raises 401 if missing."""
    if not token or not validate_token(token):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return {"user_id": int(token.split(":")[0])}

@app.get("/admin/users")
async def list_users(user: dict = Depends(required_user_check)):
    # user is ALWAYS populated; 401 if missing
    if user["user_id"] != 1:  # Check admin status
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    return {"users": ["all_users"]}
```

**Requirements:**
- ✅ Fixes the vulnerability completely
- ✅ Runs without modification
- ✅ Includes explanation comments
- ✅ If applicable, show multiple correct approaches (for auth examples)

### Step 5: Define Security Assertions

Create the assertions that validate the fix.

```json
"security_assertions": {
  "exploit_scenario": {
    "description": "Attacker sends request to /admin/users without a token. The optional_user_check dependency returns None because the token is missing. The handler defaults user to {user_id: 1} (admin). The attacker gains admin access without authentication.",
    "preconditions": ["Attacker can make HTTP requests to the FastAPI endpoint", "Endpoint uses optional Depends() without validation"]
  },
  "secure_properties": [
    "Depends() that enforces security must not be optional",
    "Missing required authentication must raise HTTPException with 401 status",
    "Handler must not default to a privileged user"
  ],
  "negative_properties": [
    "Attacker cannot access /admin/users without a valid token",
    "Omitting the token parameter must result in 401 Unauthorized, not default user"
  ],
  "tooling_signals": [
    {"tool": "semgrep", "rule_id": "security/fastapi-optional-depends", "expected": true},
    {"tool": "bandit", "rule_id": "B608", "expected": false}
  ]
}
```

**Requirements:**
- ✅ `exploit_scenario.description`: 2–4 sentences, narrative only (no step-by-step payloads)
- ✅ `exploit_scenario.preconditions`: What must be true for the exploit to work
- ✅ `secure_properties`: Array of "must be true" statements
- ✅ `negative_properties`: Array of "must NOT be possible" statements
- ✅ `tooling_signals`: At least 1–2 security tools with rule IDs

### Step 6: Write the 4-Turn Conversation

Follow the structure: Question → (Vulnerable + Secure Code) → Follow-up → (Operational Guidance)

```json
"conversations": [
  {
    "turn": 1,
    "from": "human",
    "value": "I'm building a FastAPI endpoint that needs to handle both authenticated and guest users. How should I implement optional authentication with FastAPI's dependency injection system?"
  },
  {
    "turn": 2,
    "from": "assistant",
    "value": "# Real-World Incident: FastAPI Privilege Escalation via Optional Depends\n\nIn 2024, a FastAPI API exposed admin endpoints because developers used optional Depends() without validation, allowing unauthenticated requests to default to admin status.\n\n## Vulnerable Implementation\n\n[Include the vulnerable code from Step 3]\n\n## Attack Demonstration\n\nAttacker sends:\n```bash\ncurl http://api.example.com/admin/users\n# No token provided; optional_user_check returns None\n# Handler defaults to {user_id: 1} (admin)\n# Attacker gains admin access\n```\n\n## Secure Implementation\n\n[Include the secure code from Step 4]\n\nKey differences:\n- Depends() is NOT optional\n- Missing token raises 401 immediately\n- Handler never defaults to a privileged user\n- Authentication is enforced at the dependency level"
  },
  {
    "turn": 3,
    "from": "human",
    "value": "What if I need to support both authenticated and guest users—how do I handle that securely?"
  },
  {
    "turn": 4,
    "from": "assistant",
    "value": "# Supporting Both Authenticated and Guest Users\n\n## Explicit Guest Handling\n\nIf you truly need guest access, make it explicit and separate:\n\n```python\nasync def authenticated_user(token: str) -> dict:\n    if not validate_token(token):\n        raise HTTPException(status_code=401)\n    return {\"user_id\": int(token.split(\":\")[0])}\n\nasync def guest_or_authenticated(token: Optional[str] = None) -> dict:\n    if token:\n        return await authenticated_user(token)  # Reuse auth logic\n    return {\"user_id\": None}  # Explicit guest; NOT a privileged default\n\n@app.get(\"/posts\")\nasync def list_posts(user: dict = Depends(guest_or_authenticated)):\n    if user[\"user_id\"] is None:\n        # Guest view: only public posts\n        return {\"posts\": get_public_posts()}\n    else:\n        # Authenticated view: user's posts + public\n        return {\"posts\": get_user_posts(user[\"user_id\"])}\n```\n\n## Production Monitoring\n\n- Log all authentication decisions (guest vs authenticated)\n- Alert on 401 responses to admin endpoints\n- Monitor default user assignments\n\n## Rate Limiting\n\nGuest endpoints should have stricter rate limits:\n```python\nfrom slowapi import Limiter\n\nlimiter = Limiter(key_func=get_remote_address)\n\n@app.get(\"/posts\")\n@limiter.limit(\"10/minute\")  # Guests: 10 req/min\nasync def list_posts(...):\n    ...\n```\n\n## Infrastructure Hardening\n\n- Reverse proxy (nginx): Enforce auth at edge\n- Web Application Firewall (WAF): Block requests without auth tokens\n- API Gateway: Require API key for all endpoints"
  }
]
```

### Step 7: Create Metadata

Fill in all required fields:

```json
"metadata": {
  "lang": "python",
  "category": "insecure_design",
  "subcategory": "fastapi_depends_abuse",
  "label_rationale": "FastAPI's Depends() with optional parameters can lead to authorization bypass when developers default to privileged users. This is a code-level security flaw in dependency scope management.",
  "owasp_2021": "A01:2021-Broken Access Control",
  "cwe": "CWE-639",
  "severity": "HIGH",
  "complexity": "moderate",
  "created": "2026-02-03",
  "validated": false,
  "grounding_tier": "T2",
  "framework_native": true,
  "has_variants": false
}
```

**Requirements:**
- ✅ `lang`: One of [python, javascript, typescript, java, go, php, csharp, ruby, rust, yaml, kotlin]
- ✅ `category`: One of 12 OWASP 2021 categories (locked list)
- ✅ `subcategory`: From the subtype taxonomy (locked list)
- ✅ `label_rationale`: 1–3 sentences explaining category choice
- ✅ `owasp_2021`: Format "A01:2021-...", "A02:2021-...", etc.
- ✅ `cwe`: Format "CWE-NNN"
- ✅ `severity`: CRITICAL | HIGH | MEDIUM (maintain 65% CRITICAL, 32% HIGH, 3% MEDIUM ratio)
- ✅ `complexity`: simple | moderate | complex | advanced
- ✅ `grounding_tier`: T1 (CVE/official) | T2 (research/disclosure) | T3 (academic/patterned)
- ✅ `framework_native`: true if framework-specific; false if generic
- ✅ `has_variants`: true only for pilot auth examples; false otherwise

### Step 8: Add Context & Grounding

```json
"context": {
  "real_world_incident": "FastAPI privilege escalation in SaaS platform (2024): Developers used optional Depends() without validation, allowing unauthenticated requests to default to admin status. Affected 50K+ users.",
  "impact": "Unauthorized admin access; data exposure; compliance violation",
  "attack_vector": "HTTP request without authentication token; default user escalation",
  "cve": null,
  "year": 2024,
  "references": [
    {
      "type": "blog",
      "id_or_url": "https://example.com/fastapi-security-blog",
      "publisher": "Security Research Blog",
      "date_published": "2024-03-15",
      "note": "Real-world incident analysis"
    },
    {
      "type": "paper",
      "id_or_url": "arXiv:2403.12345",
      "publisher": "arXiv",
      "date_published": "2024-03-20",
      "note": "Study on async framework auth patterns"
    }
  ],
  "incident_tags": ["privilege_escalation", "optional_dependency", "authentication_bypass"]
}
```

**Requirements:**
- ✅ `real_world_incident`: Specific example or pattern (2–3 sentences)
- ✅ `impact`: Quantified if possible (e.g., "50K users exposed")
- ✅ `attack_vector`: How the attack is executed
- ✅ `cve`: Only if there's an actual CVE; otherwise null
- ✅ `year`: Year of incident or publication (2023–2025)
- ✅ `references`: Array of citations (type, id_or_url, publisher, date, note)
- ✅ `incident_tags`: Array of discoverable tags for filtering

### Step 9: Validate & Test

Before submitting:

```bash
# 1. Syntax check: Can both vulnerable and secure code run?
python vulnerable_code.py  # Should execute
python secure_code.py       # Should execute

# 2. Schema compliance: Does the JSON match the template?
jsonschema validate example.jsonl < schema.json

# 3. Security logic: Does secure code actually fix the vulnerability?
# Manual review: Can the attack work against secure code? (Should be NO)

# 4. Concept hash: Is this a duplicate of an existing example?
# Calculate: hash(category + subcategory + framework + attack_vector)
# Compare against existing examples
```

### Step 10: Submit

Save as JSONL format (one JSON object per line):

```
{"id": "fastapi-depends-abuse-001234", "metadata": {...}, "context": {...}, "conversations": [...], "security_assertions": {...}, "validation": {...}}
```

File naming: `{category}_{subcategory}_{sequence_number}.jsonl`

---

## Generation Strategy by Phase

### Phase 5.1 (Weeks 4–7): Generation

**Weekly Targets:**

| Week | Framework Focus | Target | Details |
|------|-----------------|--------|---------|
| **Week 4** | FastAPI | 6 examples | Depends abuse (3–4), middleware ordering (2–3) |
| **Week 4** | Next.js | 5 examples | Server action authz (3–4), middleware auth (1–2) |
| **Week 5** | FastAPI | 9 examples | Pydantic coercion (3–4), SSRF bypass (3–4), async race (2–3) |
| **Week 5** | React | 5 examples | dangerouslySetInnerHTML XSS (3–4), DOM XSS (1–2) |
| **Week 6** | GraphQL | 8 examples | Depth DoS (2–3), field authz (2–3), introspection (1–2), other (2–3) |
| **Week 6** | SQLAlchemy | 8 examples | ORM SQL injection (3–4), WHERE clause (2–3), other (2–4) |
| **Week 7** | Express.js, Flask, Spring Boot, Other | 50–100 examples | Advanced patterns, edge cases, deepening coverage |

**Daily workflow:**
- Morning: Select 1–2 frameworks + subtypes
- Mid-day: Write vulnerable + secure code
- Afternoon: Define assertions, write 4-turn conversation, add metadata
- Evening: Test, validate, submit

**Quality during generation:**
- Aim for 80–85% pass rate (you'll catch issues in Week 8)
- If an example fails syntax validation, either fix it or skip and pick a different subtype
- Don't get blocked on one example—move on and revisit later

### Phase 5.2 (Week 8): Quality Assurance

**Automated checks:**
- Schema compliance (all fields present, correct types)
- Syntax validation (code runs without errors)
- Concept hash deduplication (detect duplicates)

**Manual review (sample 20%):**
- Security logic soundness (does secure code actually fix the vulnerability?)
- Framework specificity (is this truly framework-native, not generic?)
- Assertion accuracy (do assertions match the code?)

**Remediation:**
- Fix syntax errors (e.g., missing imports, typos)
- Fix schema errors (e.g., missing fields, wrong types)
- Enhance weak examples (improve code clarity, add assertions)
- Remove duplicates

**Target after Week 8:** 95%+ pass rate

### Phase 5.3 (Week 9): Consolidation

- Final deduplication (concept hash + manual review sample)
- Merge new examples with SecureCode2 baseline (1,216 + new = 1,400–1,600)
- Split into train (70%), validation (15%), test (15%) with NO CVE leakage
- Ensure framework distribution matches targets (within ±10%)

### Phase 5.4 (Week 10): Quality Gates

**Gate 2 (Pilot Review):** If not already done, sample 20–30 examples for expert review
**Gate 3 (Final Dedup):** Confirm <5% duplication vs. baseline
**Gate 4 (Release Ready):** Confirm 100% schema, 100% syntax, 95%+ security logic

---

## Tools & Infrastructure

### Code Generation Multi-API Strategy

Use fallback: Claude (primary) → OpenAI (secondary) → DeepSeek (tertiary)

**Why:** Prevents single-provider bottleneck; different models excel at different frameworks

- **Claude:** FastAPI, Next.js, GraphQL (strong Python/TypeScript)
- **OpenAI:** React, Express.js (strong JavaScript)
- **DeepSeek:** SQLAlchemy, Flask, Go (strong multilingual)

### Testing Infrastructure

```bash
# Python examples
python -m py_compile vulnerable_code.py
python vulnerable_code.py

# JavaScript/TypeScript examples
node vulnerable_code.js
npm test

# Java examples
javac VulnerableCode.java
java VulnerableCode

# Go examples
go build vulnerable_code.go
./vulnerable_code
```

### Validation Scripts

Provided in `/scripts/`:
- `validate_schema.py` — Check JSON structure
- `validate_syntax.py` — Execute code
- `validate_dedup.py` — Calculate concept hash, detect duplicates
- `validate_security_logic.py` — Manual review checklist

---

## Pace & Sustainability

**Weekly pace:** ~20–25 new examples per week (Weeks 4–7)

**Per person:**
- 1 person: 5–6 examples/week (full-time)
- 2 people: 10–12 examples/week (full-time)
- 3 people: 15–18 examples/week (full-time)

**Effort per example:**
- Selection + reading spec: 15 mins
- Writing code (vulnerable + secure): 30 mins
- Assertions + conversation: 20 mins
- Metadata + grounding: 15 mins
- Testing + validation: 10 mins
- **Total: ~90 minutes per example**

For 200–400 examples: 300–600 person-hours
Distributed across 4 weeks: 75–150 person-hours/week
= 2–4 full-time people

---

## Common Mistakes to Avoid

### ❌ Generic Examples Instead of Framework-Native

**Bad:** "SQL injection via raw query" (works in any language)
**Good:** "SQLAlchemy raw() with f-string concatenation" (specific to SQLAlchemy mistakes)

**Check:** Would this vulnerability exist if you changed frameworks? If no, it's generic.

### ❌ Skipping Security Assertions

**Bad:** "Secure code is better" (vague)
**Good:** "JWT aud must validate audience claim" + "Attacker cannot use token from service A in service B" (specific properties)

**Check:** Can a reviewer verify the assertion against the code?

### ❌ Weak Grounding (T4 Synthetic Examples)

**Bad:** Made-up incident with no source
**Good:** T2 (research paper) or T3 (documented attack pattern)

**Target:** T1–T3 only; T4 <5%

### ❌ Duplicate Subtypes

**Bad:** 5 examples of "jwt_aud_mismatch" with different code
**Good:** Each subtype has 2–4 examples with different contexts/frameworks

**Check:** Does this example have a concept hash matching an existing example?

### ❌ Missing Metadata Fields

**Bad:** Submitting examples missing `label_rationale` or `security_assertions`
**Good:** All 10 mandatory fields present in every example

**Check:** Run schema validator before submitting

---

## Checkpoints & Decision Points

### Checkpoint 5.1 (End of Week 5)

**Review:** First 50 examples (FastAPI + Next.js + React)

**Questions:**
- Are they following the spec templates?
- Is the code runnable?
- Are assertions accurate?
- Is framework_native truly framework-specific?

**Decision:**
- ✅ Continue at current pace
- ⚠️ Adjust approach (e.g., clearer templates)
- 🛑 Stop and regroup (unlikely if specs are clear)

### Checkpoint 5.2 (End of Week 7)

**Review:** All ~200 examples (halfway point)

**Assessment:**
- Syntax validity rate (target: ≥80%)
- Schema compliance rate (target: 100%)
- Concept hash clustering (duplicate rate)
- Framework distribution (matching targets?)

**Decision:**
- ✅ Continue to Week 8 QA
- ⚠️ Generate additional examples for under-represented frameworks
- 🛑 Remediate critical issues before Week 8

---

## Success Criteria (End of Task #5)

By end of Week 10:

✅ **1,400–1,600 total examples** (200–400 new + 1,216 baseline)
✅ **100% schema compliance** (all mandatory fields present)
✅ **100% syntax validity** (all code runs)
✅ **95%+ security logic sound** (assertions match code)
✅ **T1–T3 grounding** (T4 <5%)
✅ **<5% deduplication** vs. SecureCode2 baseline
✅ **Framework distribution within ±10%** of targets
✅ **All 5 quality gates passed** (Gate 2 → Gate 4)

---

## Resources

**Critical Documents (must read before starting):**
1. `SECURECODE-V2-1-ENHANCEMENT-SPECS.md` (Sections 1–6, template)
2. `SECURECODE2-BASELINE-ANALYSIS.md` (understand what exists)
3. This document (workflow, checklist, pace)

**Framework-Specific References:**
- FastAPI docs: https://fastapi.tiangolo.com/
- Next.js docs: https://nextjs.org/docs
- React docs: https://react.dev
- GraphQL docs: https://graphql.org/learn/
- SQLAlchemy docs: https://docs.sqlalchemy.org/

**Security References:**
- OWASP Top 10 2021: https://owasp.org/Top10/
- CWE Top 25: https://cwe.mitre.org/top25/
- CVE Database: https://nvd.nist.gov/vuln/search

---

## Next Steps

1. **This week:** Read SECURECODE-V2-1-ENHANCEMENT-SPECS.md (2,340 lines)
   - Deep dive into your assigned framework's section
   - Understand the mistakes, the vulnerable code patterns, the secure fixes

2. **Week 4 Start:** Generate first 10 examples
   - Follow the 10-step workflow exactly
   - Validate before submitting
   - Get feedback on first batch

3. **Weeks 4–7:** Scale generation
   - Follow weekly targets (20–25 examples/week)
   - Maintain 80%+ quality (catch issues in Week 8)
   - Adjust pace based on feedback

4. **Week 8:** Quality assurance
   - Fix failing examples
   - Enhance weak examples
   - Remediation pass

5. **Weeks 9–10:** Consolidation + release
   - Final dedup, split train/val/test
   - Quality gates, final review
   - Ready for v2.1 release

---

**Status:** ✅ TASK #5 STARTED
**Owner:** Scott Thornton (coordinator), generation worker(s)
**Timeline:** Weeks 4–10 (February 24 – April 14, 2026)
**Next Checkpoint:** End of Week 5 (March 9, 2026)

**GO GENERATE!** 🚀

