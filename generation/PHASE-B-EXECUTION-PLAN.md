# Phase B Execution Plan: Targeted Regeneration

## Analysis Summary

**Total Examples Analyzed:** 150
**Regeneration Target:** 70 highest-priority examples
**Quality Goal:** 90-95/100 average

## Current Quality Baseline

All 150 examples score 60-76/100 (converting 30-38/50 to 100-point scale):
- **Real-World Grounding:** 8-11/15 pts (has incidents, needs verification)
- **Security Hardening:** 14-20/20 pts (good security, needs defense-in-depth)
- **Educational Structure:** 7/15 pts (has headers, lacks 3-tier + progression)

## Gap Analysis

### Primary Issues (affects all 150 examples):

1. **Educational Structure (7/15 → target 14/15)**
   - ❌ No 3-tier structure (Tier 1/2/3 labels)
   - ❌ No clear progression with time estimates
   - ✅ Has headers (## ###)
   - ✅ Has examples/demonstrations
   - **Fix:** Restructure Turn 3-4 with explicit Tier 1/2/3 sections and time estimates

2. **Real-World Grounding (8-11/15 → target 14/15)**
   - ✅ Has incident descriptions
   - ✅ Has impact metrics (mostly quantified)
   - ❌ Incidents lack specific identifiers (CVE, company names)
   - ✅ Has references/sources
   - **Fix:** Verify incidents, add CVE/specific company names where available

3. **Security Hardening (14-20/20 → maintain 18-20/20)**
   - ✅ Has primary fixes
   - ✅ Has complementary controls
   - ✅ Good implementation quality
   - **Enhance:** Make defense-in-depth more explicit, add monitoring details

## Priority Framework Batches

### Batch 1: FastAPI (16 examples) - Highest Priority
**Why:** Most FastAPI-specific vulnerabilities, good incident research potential

Top candidates:
1. `fastapi-pydantic_coercion-000003.jsonl` (11.0 pts) - Type coercion
2. `fastapi-pydantic_coercion-000011.jsonl` (11.0 pts)
3. `fastapi-pydantic_coercion-000019.jsonl` (8.5 pts)
4. `fastapi-cookie_config-000013.jsonl` (10.5 pts) - Cookie security
5. `fastapi-serialization_deserialization-*` (2 examples, 10.0 pts)
6. `fastapi-async_authz_race-*` (3 examples, 5.5-8.5 pts) - Race conditions
7. `fastapi-error_handling_disclosure-*` (3 examples, 5.5-8.5 pts)
8. `fastapi-fastapi_middleware_ordering-*` (3 examples, 5.5-8.5 pts)
9. `fastapi-fastapi_depends_abuse-000001.jsonl` (5.5 pts)

**Incident Research Focus:**
- Pydantic CVEs (type confusion, validation bypass)
- FastAPI security advisories
- ASGI middleware ordering incidents

### Batch 2: GraphQL (15 examples)
**Why:** Good security importance, clear attack patterns

Top candidates:
1. `graphql-csrf-000007.jsonl` (11.0 pts)
2. `graphql-csrf-000015.jsonl` (8.0 pts)
3. `graphql-introspection_exposure-*` (2 examples, 10.5-13.0 pts)
4. `graphql-circular_reference_dos-*` (2 examples, 10.5-13.0 pts)
5. `graphql-graphql_depth_dos-*` (2 examples)
6. `graphql-n_plus_one-*` (2 examples)
7. `graphql-graphql_field_authz-*` (2 examples)
8. `graphql-mutation_authz-*` (2 examples)

**Incident Research Focus:**
- GitHub GraphQL API incidents
- GraphQL DoS attacks (documented)
- Field-level authorization bypass cases

### Batch 3: Express.js (14 of 29 examples)
**Why:** Largest framework, highest impact potential

Focus on auth/injection categories (highest severity):
1. `express_js-auth_failures-*` (3 examples) - JWT, session issues
2. `express_js-injection-*` (4 examples) - NoSQL, SQL injection
3. `express_js-broken_access_control-*` (3 examples)
4. `express_js-crypto_failures-*` (2 examples)
5. `express_js-insecure_design-*` (2 examples)

**Incident Research Focus:**
- Express CVEs (especially middleware)
- JWT library vulnerabilities
- NoSQL injection in Express apps

### Batch 4: React (12 of 18 examples)
**Why:** Client-side security, XSS focus

Top candidates:
1. `react-xss_dangerously_set_inner_html-*` (3 examples)
2. `react-xss_dom_based-*` (3 examples)
3. `react-xss_markdown_sanitize_bypass-*` (3 examples)
4. `react-token_storage_insecure-*` (3 examples)

**Incident Research Focus:**
- React XSS CVEs
- DOMPurify/sanitization bypass incidents
- LocalStorage token theft cases

### Batch 5: Spring Boot (13 of 21 examples)
**Why:** Enterprise framework, compliance focus

Top candidates:
1. `spring_boot-injection-*` (2 examples)
2. `spring_boot-auth_failures-*` (2 examples)
3. `spring_boot-broken_access_control-*` (2 examples)
4. `spring_boot-security_misconfiguration-*` (2 examples)
5. `spring_boot-deserialization-*` (2 examples)
6. `spring_boot-crypto_failures-*` (2 examples)
7. `spring_boot-ssrf-*` (1 example)

**Incident Research Focus:**
- Spring Security CVEs
- Spring Boot actuator exposure incidents
- Deserialization vulnerabilities

## Regeneration Process (Per Example)

### Time Budget: 2 hours per example

**Step 1: Incident Verification (30 min)**
- Search CVE database, security advisories, breach databases
- Record: CVE/ID, company name, date, impact metrics with sources
- Create incident verification record

**Step 2: Rewrite Conversations (60 min)**
- Turn 1 (human): Keep as-is
- Turn 2 (assistant vulnerable): Add clearer explanation, improve attack demo
- Turn 3 (human): Keep as-is
- Turn 4 (assistant secure): **RESTRUCTURE with 3-tier format:**
  - **Tier 1: Critical Fix (5 min)** - Core security fix
  - **Tier 2: Essential Defenses (15 min)** - Complementary controls
  - **Tier 3: Production Hardening (30 min)** - Monitoring, CI/CD, deployment
  - **Complete Example** - Full code combining all tiers

**Step 3: Enhance Security Content (20 min)**
- Add defense-in-depth specifics
- Add monitoring/alerting details
- Add testing recommendations
- Add CI/CD integration notes

**Step 4: Validate and Test (10 min)**
- Extract code blocks
- Run syntax validation
- Verify attack works on vulnerable code
- Verify attack fails on secure code
- Document test results

### Deliverables Per Example:
- Updated JSONL file with enhanced conversations
- Incident verification record in metadata
- Updated security assertions
- Validation test results

## Batch Execution Schedule

**Week 1: FastAPI + GraphQL (31 examples)**
- Days 1-3: FastAPI (16 examples × 2 hrs = 32 hrs = ~11 hrs/day)
- Days 4-5: GraphQL (15 examples × 2 hrs = 30 hrs = 15 hrs/day)

**Week 2: Express + React (26 examples)**
- Days 1-2: Express (14 examples × 2 hrs = 28 hrs = 14 hrs/day)
- Days 3-4: React (12 examples × 2 hrs = 24 hrs = 12 hrs/day)

**Week 3: Spring Boot + Buffer (13 examples + catch-up)**
- Days 1-2: Spring Boot (13 examples × 2 hrs = 26 hrs = 13 hrs/day)
- Days 3-5: Buffer time, quality review, final testing

**Total:** 70 examples regenerated in 3 weeks

## Success Criteria

After Phase B regeneration, target distribution:
- **Excellent (95+):** 40-50 examples (57-71%)
- **Good (90-95):** 20-25 examples (29-36%)
- **Acceptable (85-90):** 0-5 examples (0-7%)

Average quality: 92-94/100

## Output Structure

```
/outputs/v2-1-phase-b-regenerated/
├── fastapi/
│   ├── fastapi-pydantic_coercion-000003.jsonl
│   ├── ...
├── graphql/
│   ├── graphql-csrf-000007.jsonl
│   ├── ...
├── express_js/
│   ├── express_js-auth_failures-000002.jsonl
│   ├── ...
├── react/
│   ├── react-xss_dangerously_set_inner_html-*.jsonl
│   ├── ...
├── spring_boot/
│   ├── spring_boot-injection-*.jsonl
│   ├── ...
└── PHASE-B-INCIDENT-VERIFICATION-REPORT.json
```

## Next Actions

1. **Create regeneration script** - Automate incident search, rewriting, validation
2. **Build incident verification database** - Centralize CVE/incident research
3. **Create quality validation script** - Re-score after regeneration
4. **Execute Batch 1** - Start with FastAPI (16 examples)

---

**Note:** This plan focuses on the TOP 70 examples by priority score. The remaining 80 examples will be addressed in a follow-up Phase C if needed, or can be batch-processed with the established templates from Phase B.
