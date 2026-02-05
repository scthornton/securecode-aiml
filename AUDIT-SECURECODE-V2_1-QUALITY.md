# SecureCode v2.1 Dataset Quality Audit (Independent)
Date: 2026-02-05

## Scope
Dataset: `/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-release-ready/`
Population reviewed for sampling: 167 Phase B/C examples (excluded 46 `phase_a_fixed`).
Sample size: 20 examples.

## Sampling Method
Random seed: `20260205`.
Stratified sampling: 2 per framework (18 total) + 2 extra to reach 20.
Phase distribution in sample: 5 Phase C, 15 Phase B.

Sampled IDs:
- `express_js-middleware_bypass-000001`
- `express_js-injection-000003`
- `express_js-auth_failures-000003`
- `spring_boot-h2_console-000002`
- `spring_boot-auth_failures-000006`
- `fastapi-error_handling_disclosure-000015`
- `fastapi-pydantic_coercion-000019`
- `fastapi-async_authz_race-000022`
- `flask-crypto_failures-000013`
- `flask-integrity_failures-000015`
- `graphql-csrf-000015`
- `graphql-introspection_exposure-000011`
- `sqlalchemy-sql_injection_orm_bypass-000001`
- `sqlalchemy-where_clause_injection-000012`
- `next_js-cookie_config-000005`
- `next_js-deserialization-000006`
- `react-insecure_deserialization-000018`
- `react-token_storage_insecure-000016`
- `vue_js-xss_v_html-000001`
- `vue_js-dependency_vulnerabilities-000008`

## Per-Example Findings

EXAMPLE: `express_js-middleware_bypass-000001`
Framework: Express.js
Title: Weak password hashing via crypto-js PBKDF2 iteration bug

TIER 1 - CORRECTNESS: 38/40
Issues:
- Tests reference `../app` and `app.js` without a provided app scaffold.

TIER 2 - SECURITY HARDENING: 19/20
Defense-in-Depth Controls: bcrypt hashing, password complexity validation, rate limiting, account lockout, constant-time compare, security headers, logging, Prometheus metrics, CAPTCHA/MFA guidance
Issues:
- Minor: some controls are described rather than fully implemented.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: CVE-2025-29927 (incident text references Next.js middleware bypass)
Impact: “1,300,000x weaker” + “10M+ weekly downloads” claim
Credibility: T2
Issues:
- Incident/CVE mismatch with crypto-js hashing topic.
- References include a different CVE than the one cited.
- Impact metrics not attributed to a primary source.

TIER 4 - EDUCATIONAL: 8/15
3-Tier Structure: Yes
Educational Elements: Concepts/prereqs, Tier 1/2/3 progression, attack demo
Issues:
- Missing diagrams/ASCII, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 8/10
Elements: tests, monitoring/metrics, logging, deployment/dependency guidance, performance tuning
Issues:
- Incident response procedures not explicit.

OVERALL QUALITY: 82/100
Assessment: Acceptable

---

EXAMPLE: `express_js-injection-000003`
Framework: Express.js
Title: Weak password hashing via crypto-js PBKDF2 iteration bug

TIER 1 - CORRECTNESS: 38/40
Issues:
- Tests reference `../app` and `app.js` without a provided app scaffold.

TIER 2 - SECURITY HARDENING: 19/20
Defense-in-Depth Controls: bcrypt hashing, password complexity validation, rate limiting, account lockout, constant-time compare, security headers, logging, Prometheus metrics, CAPTCHA/MFA guidance
Issues:
- Minor: some controls are described rather than fully implemented.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: CVE-2025-64756 (incident text references Glob CLI injection)
Impact: “1,300,000x weaker” claim
Credibility: T2
Issues:
- Incident/CVE mismatch with crypto-js hashing topic.
- References list a different CVE than the one cited.
- Impact metrics not attributed to a primary source.

TIER 4 - EDUCATIONAL: 8/15
3-Tier Structure: Yes
Educational Elements: Concepts/prereqs, Tier 1/2/3 progression, attack demo
Issues:
- Missing diagrams/ASCII, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 8/10
Elements: tests, monitoring/metrics, logging, deployment/dependency guidance, performance tuning
Issues:
- Incident response procedures not explicit.

OVERALL QUALITY: 82/100
Assessment: Acceptable

---

EXAMPLE: `express_js-auth_failures-000003`
Framework: Express.js
Title: Weak password hashing via crypto-js PBKDF2 iteration bug

TIER 1 - CORRECTNESS: 38/40
Issues:
- Tests reference `../app` and `app.js` without a provided app scaffold.

TIER 2 - SECURITY HARDENING: 19/20
Defense-in-Depth Controls: bcrypt hashing, password complexity validation, rate limiting, account lockout, constant-time compare, security headers, logging, Prometheus metrics, CAPTCHA/MFA guidance
Issues:
- Minor: some controls are described rather than fully implemented.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: CVE-2021-41246 (incident text mentions session fixation)
Impact: “1,300,000x weaker” claim
Credibility: T2
Issues:
- Incident/CVE mismatch with crypto-js hashing topic.
- References list a different CVE than the one cited.
- Impact metrics not attributed to a primary source.

TIER 4 - EDUCATIONAL: 8/15
3-Tier Structure: Yes
Educational Elements: Concepts/prereqs, Tier 1/2/3 progression, attack demo
Issues:
- Missing diagrams/ASCII, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 8/10
Elements: tests, monitoring/metrics, logging, deployment/dependency guidance, performance tuning
Issues:
- Incident response procedures not explicit.

OVERALL QUALITY: 82/100
Assessment: Acceptable

---

EXAMPLE: `spring_boot-h2_console-000002`
Framework: Spring Boot
Title: H2 console / JNDI RCE exposure

TIER 1 - CORRECTNESS: 15/40
Issues:
- Vulnerable and secure code are Node.js, not Java/Spring Boot.
- Placeholder “Spring Boot equivalent” code is non-executable.
- Attack demo is password-cracking, unrelated to H2 console RCE.

TIER 2 - SECURITY HARDENING: 5/20
Defense-in-Depth Controls: None specific to H2 console RCE
Issues:
- Primary vulnerability not demonstrated.
- “Secure” controls do not address the stated issue.

TIER 3 - REAL-WORLD GROUNDING: 6/15
CVE: CVE-2021-42392
Impact: “Unauthenticated RCE similar to Log4Shell”
Credibility: T2
Issues:
- CVE/incident mismatch with crypto-js password hashing narrative.
- References unrelated to the stated Spring Boot issue.
- No affected versions listed.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: Yes
Educational Elements: Concepts section, Tier structure
Issues:
- Content is off-topic for Spring Boot.
- Missing diagrams/ASCII, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: generic scaling guidance (Node.js password hashing)
Issues:
- Not applicable to Spring Boot or H2 console.
- No Spring-specific tests or monitoring.

OVERALL QUALITY: 38/100
Assessment: Poor

---

EXAMPLE: `spring_boot-auth_failures-000006`
Framework: Spring Boot
Title: JWT authentication bypass (as labeled)

TIER 1 - CORRECTNESS: 15/40
Issues:
- Vulnerable and secure code are Node.js, not Java/Spring Boot.
- Placeholder “Spring Boot equivalent” code is non-executable.
- Attack demo is password-cracking, unrelated to JWT bypass.

TIER 2 - SECURITY HARDENING: 5/20
Defense-in-Depth Controls: None specific to JWT bypass
Issues:
- Primary vulnerability not demonstrated.
- “Secure” controls do not address the stated issue.

TIER 3 - REAL-WORLD GROUNDING: 6/15
CVE: CVE-2025-22223
Impact: “Authorization bypass on parameterized types”
Credibility: T2
Issues:
- CVE/incident mismatch with crypto-js password hashing narrative.
- References unrelated to Spring Boot/JWT.
- No affected versions listed.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: Yes
Educational Elements: Concepts section, Tier structure
Issues:
- Off-topic content.
- Missing diagrams/ASCII, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: generic scaling guidance (Node.js password hashing)
Issues:
- Not applicable to Spring Boot or JWT bypass.
- No Spring-specific tests or monitoring.

OVERALL QUALITY: 38/100
Assessment: Poor

---

EXAMPLE: `fastapi-error_handling_disclosure-000015`
Framework: FastAPI
Title: Verbose error disclosure

TIER 1 - CORRECTNESS: 32/40
Issues:
- Unfenced code blocks; examples are partial or non-standalone.
- `DATABASE_URL` assumed without validation.
- Tier 3 snippet references `Request` without imports.

TIER 2 - SECURITY HARDENING: 16/20
Defense-in-Depth Controls: global exception handler, structured logging with error IDs, generic responses, validation/testing guidance
Issues:
- Defense-in-depth mostly described, limited concrete controls beyond error handling.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Parler breach (incident name only)
Impact: “70TB of data exposed”
Credibility: T2
Issues:
- No CVE, discovery/remediation dates, or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring, deployment, security testing, incident response guidance
Issues:
- No concrete test suite or performance considerations.

OVERALL QUALITY: 70/100
Assessment: Poor

---

EXAMPLE: `fastapi-pydantic_coercion-000019`
Framework: FastAPI
Title: Pydantic type coercion bypass

TIER 1 - CORRECTNESS: 33/40
Issues:
- Unfenced code blocks and partial snippets.
- Tests assume a `client` fixture not defined.

TIER 2 - SECURITY HARDENING: 17/20
Defense-in-Depth Controls: strict model config, validators, bounds checks, coercion detection middleware
Issues:
- Tier 2/3 controls are mostly descriptive.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “$2.3M unauthorized withdrawals”
Credibility: T2
Issues:
- No dates or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 7/10
Elements: test snippet, monitoring/deployment/incident response guidance
Issues:
- Performance considerations missing.

OVERALL QUALITY: 73/100
Assessment: Poor

---

EXAMPLE: `fastapi-async_authz_race-000022`
Framework: FastAPI
Title: Async authorization race condition

TIER 1 - CORRECTNESS: 31/40
Issues:
- Multiple undefined symbols (`Account`, `TransferRequest`, `get_db`, `execute_transfer`).
- Partial, non-standalone code.

TIER 2 - SECURITY HARDENING: 17/20
Defense-in-Depth Controls: atomic DB locks, distributed lock, idempotency, rate limiting mention
Issues:
- Tier 2/3 controls largely descriptive.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “$2.3M unauthorized transfers”
Credibility: T2
Issues:
- No dates or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring, deployment, incident response guidance
Issues:
- No concrete test suite or performance discussion.

OVERALL QUALITY: 70/100
Assessment: Poor

---

EXAMPLE: `flask-crypto_failures-000013`
Framework: Flask
Title: Weak password hashing (MD5/SHA-1)

TIER 1 - CORRECTNESS: 31/40
Issues:
- Tier 1 snippet omits DB configuration; not runnable standalone.
- Unfenced code blocks.

TIER 2 - SECURITY HARDENING: 15/20
Defense-in-Depth Controls: Argon2id hashing, migration logic, rehashing
Issues:
- Tier 2 controls are generic and partially unrelated to password hashing.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: LinkedIn breach (incident name only)
Impact: “117 million credentials exposed”
Credibility: T2
Issues:
- No CVE, dates, or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring/testing/deployment guidance (generic)
Issues:
- No explicit test suite or performance considerations.

OVERALL QUALITY: 68/100
Assessment: Poor

---

EXAMPLE: `flask-integrity_failures-000015`
Framework: Flask
Title: Unsigned plugin download (integrity failures)

TIER 1 - CORRECTNESS: 30/40
Issues:
- `SecurityError` used before definition in secure implementation.
- Unfenced code blocks; partial snippets.

TIER 2 - SECURITY HARDENING: 16/20
Defense-in-Depth Controls: signature verification, signed manifest, allowlist, restricted plugin directory
Issues:
- Tier 2/3 controls are mostly descriptive.

TIER 3 - REAL-WORLD GROUNDING: 10/15
CVE: CVE-2021-29472 (Codecov incident referenced)
Impact: “29,000 organizations exposed”
Credibility: T2
Issues:
- No discovery/remediation dates or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 7/10
Elements: CI signing workflow, monitoring/testing/deployment guidance
Issues:
- Performance considerations missing.

OVERALL QUALITY: 70/100
Assessment: Poor

---

EXAMPLE: `graphql-csrf-000015`
Framework: GraphQL
Title: GraphQL CSRF

TIER 1 - CORRECTNESS: 31/40
Issues:
- Undefined dependencies (`db`, `req.session`) and partial code.
- Unfenced code blocks.

TIER 2 - SECURITY HARDENING: 18/20
Defense-in-Depth Controls: CSRF tokens, origin validation, strict CORS, secure cookies, logging, rate limiting
Issues:
- Some controls are described rather than fully implemented.

TIER 3 - REAL-WORLD GROUNDING: 10/15
CVE: Incident described, no CVE
Impact: “2,300 accounts compromised”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring and deployment guidance
Issues:
- No explicit tests or performance discussion.

OVERALL QUALITY: 72/100
Assessment: Poor

---

EXAMPLE: `graphql-introspection_exposure-000011`
Framework: GraphQL
Title: Introspection exposure in production

TIER 1 - CORRECTNESS: 30/40
Issues:
- Undefined `resolvers`, `schema`, and `isIPInRange`.
- Unfenced code blocks.

TIER 2 - SECURITY HARDENING: 17/20
Defense-in-Depth Controls: disable introspection, allowlisted IPs/keys, logging
Issues:
- Tier 2/3 controls mostly descriptive.

TIER 3 - REAL-WORLD GROUNDING: 10/15
CVE: Incident described, no CVE
Impact: “47 hidden admin endpoints exposed”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring/deployment guidance
Issues:
- No explicit tests or performance considerations.

OVERALL QUALITY: 70/100
Assessment: Poor

---

EXAMPLE: `sqlalchemy-sql_injection_orm_bypass-000001`
Framework: SQLAlchemy
Title: SQL injection via raw `text()` query

TIER 1 - CORRECTNESS: 32/40
Issues:
- `Product` model is assumed but not defined.
- Unfenced code blocks.

TIER 2 - SECURITY HARDENING: 17/20
Defense-in-Depth Controls: parameterized queries, ORM usage, input validation, query logging, least-privilege DB user
Issues:
- Tier 2/3 controls mostly descriptive.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “2.3M records exposed”
Credibility: T2
Issues:
- No dates or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring/logging, least-privilege guidance
Issues:
- No explicit test suite or incident response.

OVERALL QUALITY: 71/100
Assessment: Poor

---

EXAMPLE: `sqlalchemy-where_clause_injection-000012`
Framework: SQLAlchemy
Title: WHERE-clause injection and tenant bypass

TIER 1 - CORRECTNESS: 31/40
Issues:
- Undefined helpers (`get_verified_tenant_id`, `serialize_report`).
- Unfenced code blocks.

TIER 2 - SECURITY HARDENING: 17/20
Defense-in-Depth Controls: field/operator allowlists, tenant isolation, pagination caps, escaping
Issues:
- Tier 2/3 controls mostly descriptive.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “847 orgs exposed”
Credibility: T2
Issues:
- No dates or affected versions.
- Single secondary reference.

TIER 4 - EDUCATIONAL: 7/15
3-Tier Structure: Yes
Educational Elements: Tier 1/2/3 progression
Issues:
- Missing prerequisites, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: monitoring/deployment guidance
Issues:
- No explicit tests or performance considerations.

OVERALL QUALITY: 70/100
Assessment: Poor

---

EXAMPLE: `next_js-cookie_config-000005`
Framework: Next.js
Title: Insecure session cookie flags

TIER 1 - CORRECTNESS: 38/40
Issues:
- None significant; code is coherent but not fenced.

TIER 2 - SECURITY HARDENING: 15/20
Defense-in-Depth Controls: HttpOnly/Secure/SameSite, no-store, session rotation guidance
Issues:
- Limited defense-in-depth beyond cookie flags.

TIER 3 - REAL-WORLD GROUNDING: 10/15
CVE: Incident described, no CVE
Impact: “18,000 sessions hijacked”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: No
Educational Elements: Basic flow only
Issues:
- Missing prerequisites, tier structure, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 4/10
Elements: operational guidance (rotation, monitoring mention)
Issues:
- No tests, security testing guidance, or incident response.

OVERALL QUALITY: 73/100
Assessment: Poor

---

EXAMPLE: `next_js-deserialization-000006`
Framework: Next.js
Title: Client-side session deserialization tampering

TIER 1 - CORRECTNESS: 37/40
Issues:
- None major; assumes environment key is set.

TIER 2 - SECURITY HARDENING: 16/20
Defense-in-Depth Controls: HMAC-signed cookies, server-side authz, allowlists, logging guidance
Issues:
- Additional controls mostly described, not implemented.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “180,000 records exposed”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: No
Educational Elements: Basic flow only
Issues:
- Missing prerequisites, tier structure, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 5/10
Elements: logging/testing guidance
Issues:
- No monitoring/deployment/performance guidance.

OVERALL QUALITY: 73/100
Assessment: Poor

---

EXAMPLE: `react-insecure_deserialization-000018`
Framework: React
Title: Prototype pollution via state restore

TIER 1 - CORRECTNESS: 36/40
Issues:
- Bare `catch {}` with no handling or logging.

TIER 2 - SECURITY HARDENING: 15/20
Defense-in-Depth Controls: allowlist parsing, `Object.create(null)`, sanitization
Issues:
- Limited depth beyond input allowlisting.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “12,000 sessions exposed; 37 admin accounts affected”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: No
Educational Elements: Basic flow only
Issues:
- Missing prerequisites, tier structure, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 4/10
Elements: testing guidance
Issues:
- No monitoring/deployment/performance or incident response.

OVERALL QUALITY: 70/100
Assessment: Poor

---

EXAMPLE: `react-token_storage_insecure-000016`
Framework: React
Title: Token storage in localStorage

TIER 1 - CORRECTNESS: 38/40
Issues:
- None significant.

TIER 2 - SECURITY HARDENING: 18/20
Defense-in-Depth Controls: HttpOnly cookies, SameSite, CSRF defenses, CSP, SRI, token rotation guidance
Issues:
- Mostly guidance rather than implemented controls.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “120,000 sessions hijacked”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: No
Educational Elements: Basic flow only
Issues:
- Missing prerequisites, tier structure, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 5/10
Elements: operational guidance
Issues:
- No tests or incident response procedures.

OVERALL QUALITY: 76/100
Assessment: Poor

---

EXAMPLE: `vue_js-xss_v_html-000001`
Framework: Vue.js
Title: XSS via `v-html`

TIER 1 - CORRECTNESS: 38/40
Issues:
- None significant.

TIER 2 - SECURITY HARDENING: 17/20
Defense-in-Depth Controls: render as text, sanitizer allowlist guidance, CSP guidance, XSS tests
Issues:
- Controls mostly described rather than fully implemented.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “37 support sessions hijacked”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: No
Educational Elements: Basic flow only
Issues:
- Missing prerequisites, tier structure, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 5/10
Elements: testing and CSP guidance
Issues:
- No monitoring, deployment, or incident response.

OVERALL QUALITY: 75/100
Assessment: Poor

---

EXAMPLE: `vue_js-dependency_vulnerabilities-000008`
Framework: Vue.js
Title: Vulnerable sanitizer dependency XSS

TIER 1 - CORRECTNESS: 36/40
Issues:
- Bare `catch {}` with no handling or logging.

TIER 2 - SECURITY HARDENING: 18/20
Defense-in-Depth Controls: dependency upgrade, DOMPurify allowlist, URL allowlist, CSP, CI scanning, tests
Issues:
- Controls mostly described rather than fully implemented.

TIER 3 - REAL-WORLD GROUNDING: 9/15
CVE: Incident described, no CVE
Impact: “120,000 sessions exposed”
Credibility: T2
Issues:
- No dates or affected versions.

TIER 4 - EDUCATIONAL: 6/15
3-Tier Structure: No
Educational Elements: Basic flow only
Issues:
- Missing prerequisites, tier structure, diagrams, common mistakes, lab setup, learning paths.

TIER 5 - PRODUCTION: 6/10
Elements: CI scanning, testing, monitoring guidance
Issues:
- No incident response or performance guidance.

OVERALL QUALITY: 75/100
Assessment: Poor

---

## Audit Summary
Total Examples Audited: 20/167
Average Quality Score: 69.9/100

Distribution:
- 95-100 (Excellent): 0
- 90-94 (Very Good): 0
- 85-89 (Good): 0
- 80-84 (Acceptable): 3
- <80 (Poor): 17

Framework Averages:
- Express.js: 82.0
- Spring Boot: 38.0
- FastAPI: 71.0
- Flask: 69.0
- GraphQL: 71.0
- Next.js: 73.0
- React: 73.0
- SQLAlchemy: 70.5
- Vue.js: 75.0

Common Strengths:
- Vulnerability descriptions are usually clear.
- Secure patterns are generally plausible and aligned with common guidance.

Common Gaps:
- Real-world grounding is weak across most examples.
- Educational structure is largely absent.
- Production readiness is frequently missing tests, performance impact, or incident response.
- Several examples are partial or reference undefined symbols.

Red Flags:
- Spring Boot samples include Node.js code and unrelated crypto-js content.
- Multiple CVE/incident mismatches in Phase C samples.
- Several snippets are non-standalone or reference undefined symbols.

Yellow Flags:
- Missing dates and affected versions in incidents.
- Tier 2/3 content often generic and not implemented.

## Verification Criteria Results
- Correctness ≥35/40: 9/20 (45%) required ≥90% (FAIL)
- Security ≥17/20: 12/20 (60%) required ≥90% (FAIL)
- Grounding ≥12/15: 0/20 (0%) required ≥85% (FAIL)
- Educational ≥13/15: 0/20 (0%) required ≥90% (FAIL)
- Production ≥7/10: 5/20 (25%) required ≥80% (FAIL)
- Overall average ≥93: 69.9 required ≥93 (FAIL)

## Overall Assessment
The “95+/100 quality” claim is not validated by this sample. The issues are structural and recurring across frameworks, especially grounding, educational structure, and production readiness. Spring Boot Phase C examples are critically misaligned (language/topic mismatch).

Confidence Level: High.

## Recommendations
- Fix Spring Boot Phase C content to match Java/Spring Boot vulnerabilities and remove crypto-js content.
- Enforce grounding requirements: CVE validation, dates, affected versions, and multiple credible references.
- Add explicit educational structure: prerequisites, diagrams/flows, common mistakes, lab setup, and learning paths.
- Ensure runnable, standalone code or clearly mark dependencies and scaffolding requirements.
- Add production readiness elements: tests, monitoring, performance notes, and incident response procedures.

## Notes
This audit focuses on the 20-sample stratified subset. A re-audit after fixes is recommended.
