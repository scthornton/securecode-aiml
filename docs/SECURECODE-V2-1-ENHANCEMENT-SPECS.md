# SecureCode v2.1 Enhancement Specifications

**Date:** February 3, 2026
**Version:** 1.0 (Locked)
**Status:** CANONICAL SPECS FOR TASK #5 GENERATION
**Effort:** 75 hours total (50 hours generation + 25 hours specs/infrastructure)
**Timeline:** Weeks 1–12 (8–9 weeks)
**Target:** 1,400–1,600 total examples (200–400 new)

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Authentication Taxonomy Clarification](#1-authentication-taxonomy-clarification)
3. [Vulnerability Subtype Taxonomy](#2-vulnerability-subtype-taxonomy)
4. [Schema Changes & New Fields](#3-schema-changes--new-fields)
5. [Mandatory Example Structure](#4-mandatory-example-structure)
6. [Security Assertions Template](#5-security-assertions-template)
7. [Framework-Native Mistakes Specification](#6-framework-native-mistakes-specification)
8. [Generation Targets by Framework](#7-generation-targets-by-framework)
9. [Auth Lifecycle Pack (Detailed)](#8-auth-lifecycle-pack-detailed)
10. [Paired Variations Pilot (10–15 Auth Examples)](#9-paired-variations-pilot-10--15-auth-examples)
11. [Quality Gates & Validation](#10-quality-gates--validation)
12. [Deduplication Enhanced (Concept Hash)](#11-deduplication-enhanced-concept-hash)
13. [Generation Worker Instructions](#12-generation-worker-instructions)
14. [Success Criteria](#13-success-criteria)

---

## Executive Summary

SecureCode v2.1 expands SecureCode2 (1,216 examples) by **200–400 new examples** to reach **1,400–1,600 total**, deepening coverage in:

- **Modern frameworks:** FastAPI (+23), Next.js (+17), React (+18), GraphQL (+16), SQLAlchemy (+16)
- **Auth lifecycle patterns:** Fixing `broken_authentication` (1→25) with realistic credential & session flows
- **Language depth:** TypeScript +25 examples (React/Next.js focus); Python +45 (FastAPI/SQLAlchemy)

**Key Structural Upgrades (differentiator from v2.0):**

✅ **New mandatory fields:** `subcategory`, `label_rationale`, `grounding_tier`, `framework_native`, `references`, `incident_tags`
✅ **Security testability:** Every example includes `security_assertions` + runnable code
✅ **Auth taxonomy split:** Implementation-level vs. policy-level clarity
✅ **Paired variations pilot:** 10–15 auth examples with multiple secure paths + near-miss fixes
✅ **Semantic deduplication:** `concept_hash` field prevents "same bug, different variable names"

**Quality Target:** All new examples maintain **100% schema compliance**, **95%+ syntax validity**, **90%+ security logic soundness**, **T1–T3 grounding** (T4 <5%).

---

## 1. Authentication Taxonomy Clarification

### Problem Statement

SecureCode2 has `auth_failures` (198 examples) and `broken_authentication` (1 example). The boundary is unclear, leading to inconsistent categorization during generation.

### Solution: Option A (Implemented)

**`broken_authentication` (Implementation-Level)**
Actual code-path security bugs in authentication logic:
- JWT handling (aud/iss mismatch, key rotation, alg confusion, kid trust)
- OAuth/OIDC implementation (redirect validation, state/nonce/PKCE, token audience)
- Session & credential storage (fixation, reuse, timing attacks, httpOnly/SameSite)
- MFA implementation (bypass, reset logic, backup code reuse)
- Password reset flows (token generation, one-time use, expiry, race conditions)
- Email change flows (verify old + new address, state transitions)
- Credential validation (timing attacks, rate-limiting gaps, logic flaws)

**Examples:** JWT doesn't validate `aud` claim; OAuth redirect URI bypass; session token reused after logout; MFA can be re-enrolled without verification.

---

**`auth_failures` (Policy/Config-Level)**
Architectural, policy, or configuration-level authentication weaknesses:
- Missing or weak MFA policy (required only for admins, not enforced on sensitive operations)
- Weak password policy (no complexity, no history, too short)
- Inadequate rate-limiting / account lockout
- Insufficient session timeout / idle timeout policies
- Poor account recovery / password reset workflow (too lenient, no verification steps)
- SSO misconfiguration (trusted domains too broad, SAML errors not validated)
- Missing CSRF protection on auth state-changing operations
- Incomplete user enumeration prevention (registration, password reset)

**Examples:** MFA not required for sensitive operations; password reset accepts user email without verification; no account lockout after failed attempts.

---

### Decision Rule

When categorizing a new auth-related example, ask:

> **"Does this require fixing code logic, or fixing policy/config?"**

- **Code fix needed** (JWT signature validation, OAuth redirect check, session invalidation) → `broken_authentication`
- **Policy/config fix needed** (enable MFA for all users, implement rate-limiting, enforce password complexity) → `auth_failures`
- **Both** (e.g., weak password policy + no validation in code) → Choose the PRIMARY issue; add note in `label_rationale`

### Label Rationale Requirement

Every auth-related example MUST include a `label_rationale` field (1–3 sentences):

```
"label_rationale": "JWT implementation fails to validate 'aud' (audience) claim, allowing tokens issued for service A to be accepted by service B. This is implementation-level authentication bypass, not a policy issue."
```

---

## 2. Vulnerability Subtype Taxonomy

### Purpose

Enables semantic deduplication, helps generation workers avoid "same bug, 12 variations," and provides a second axis for model learning (OWASP category + specific attack mechanism).

### Complete Subtype List (Locked)

#### JWT / OAuth / Session (10 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `jwt_aud_mismatch` | broken_authentication | JWT doesn't validate or incorrectly validates the `aud` (audience) claim |
| `jwt_alg_confusion` | broken_authentication | Algorithm confusion attacks (e.g., `alg: none`, RS256→HS256, unsigned) |
| `jwt_key_rotation` | broken_authentication | Key rotation not implemented; old keys not removed; key ID misuse |
| `jwt_clock_skew` | broken_authentication | Excessive clock skew tolerance; `exp` / `iat` / `nbf` validation failures |
| `jwt_kid_trust` | broken_authentication | Key ID (`kid`) header trusted without validation; allows key injection |
| `oauth_redirect_uri_bypass` | broken_authentication | Redirect URI validation incomplete (subdomain bypass, query param abuse) |
| `oauth_state_not_validated` | broken_authentication | State parameter missing or not validated in OAuth flow |
| `session_fixation` | broken_authentication | Session ID reused across auth boundaries; not regenerated post-login |
| `refresh_token_storage` | broken_authentication | Refresh token stored insecurely (localStorage, unencrypted, SameSite wrong) |

#### CSRF (3 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `csrf_samesite_missing` | integrity_failures | SameSite attribute missing or set to Lax/None without Secure |
| `csrf_token_not_validated` | integrity_failures | CSRF token present but not actually validated server-side |
| `csrf_origin_check` | integrity_failures | Origin/Referer header validation incomplete or missing |

#### IDOR / Authorization (2 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `idor_bola` | broken_access_control | Object-Level Authorization (BOLA) bypass; user can access/modify objects of others |
| `idor_id_enumeration` | broken_access_control | Authorization bypassed via ID enumeration (sequential IDs, predictable tokens) |

#### SSRF (3 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `ssrf_allowlist_bypass` | ssrf | SSRF filter/allowlist bypassed (encoding, IP tricks, DNS rebinding) |
| `ssrf_dns_rebind` | ssrf | DNS rebinding attack; attacker controls DNS to pivot internal network |
| `ssrf_ip_range_bypass` | ssrf | IP range/block bypass (IPv6, integer notation, octal, 0.0.0.0/127.0.0.1) |

#### XSS (3 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `xss_dangerously_set_inner_html` | integrity_failures | React JSX dangerouslySetInnerHTML / Vue v-html without sanitization |
| `xss_markdown_sanitize_bypass` | integrity_failures | Markdown library sanitization bypass; HTML injection in rendered output |
| `xss_dom_based` | integrity_failures | DOM-based XSS; sink vulnerability (innerHTML, eval, script src) |

#### SQL Injection (2 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `sql_injection_orm_bypass` | injection | SQL injection via ORM misuse (raw queries, unsanitized input to where clauses) |
| `sql_injection_string_concat` | injection | SQL injection via string concatenation / template without parameterization |
| `sql_injection_order_by` | injection | SQL injection via unsanitized ORDER BY / sorting parameter |

#### Command Injection (1 subtype)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `command_injection_unvalidated` | injection | Command injection via shell exec / subprocess with unsanitized user input |

#### Deserialization (1 subtype)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `insecure_deserialization` | vulnerable_components | Unsafe deserialization (pickle, PHP unserialize, Java deserialization) |

#### Cryptography (2 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `crypto_weak_random` | crypto_failures | Weak random number generation (Math.random, predictable seeds) |
| `crypto_hardcoded_key` | crypto_failures | Cryptographic keys hardcoded in source code / config |

#### GraphQL (2 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `graphql_depth_dos` | insecure_design | Query depth DoS; no query complexity limits enforced |
| `graphql_field_authz` | broken_access_control | Field-level authorization bypass; resolver doesn't check object-level authz |

#### FastAPI Specific (2 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `fastapi_depends_abuse` | insecure_design | Depends() security bypass (optional without validation, wrong scope) |
| `fastapi_middleware_ordering` | security_misconfiguration | Middleware ordering allows security bypass (auth after data processing) |

#### Next.js Specific (2 subtypes)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `next_js_server_action_authz` | broken_access_control | Server action authorization check bypassed or missing |
| `next_js_token_storage` | crypto_failures | Sensitive token stored in localStorage or unencrypted cookie |

#### Cookie & Session (1 subtype)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `cookie_scope_bypass` | security_misconfiguration | Cookie scope too broad (Domain, Path, SameSite misconfigured) |

#### Misconfiguration (1 subtype)

| Subtype | Category | Definition |
|---------|----------|-----------|
| `security_misconfiguration_header` | security_misconfiguration | Missing security headers (CSP, HSTS, X-Frame-Options, etc.) |

---

### Usage Rule

Every new example MUST have exactly one `subcategory` value from the list above. If your example doesn't fit, **do not create a new subtype**—instead, ask: "Is this truly a different attack mechanism, or a variation?"

If truly new, escalate to specs team. Don't expand subtype list during generation.

---

## 3. Schema Changes & New Fields

### Existing SecureCode2 Schema (Baseline)

```json
{
  "id": "string",
  "metadata": {
    "lang": "string",
    "category": "string",
    "owasp_2021": "string",
    "cwe": "string",
    "severity": "string",
    "complexity": "string",
    "created": "date",
    "validated": "boolean"
  },
  "context": {
    "real_world_incident": "string",
    "impact": "string",
    "attack_vector": "string",
    "cve": "string",
    "year": "integer"
  },
  "conversations": [...],
  "validation": {...}
}
```

### NEW Fields (v2.1 Additions)

#### In `metadata`:

```json
"metadata": {
  ...existing fields...,

  "subcategory": "string",                    // ← NEW: From subtype taxonomy
  "label_rationale": "string",                // ← NEW: 1-3 sentences explaining category choice
  "grounding_tier": "T1|T2|T3|T4",           // ← NEW: Formalized grounding level
  "framework_native": "boolean",              // ← NEW: True if framework-specific footgun
  "has_variants": "boolean"                   // ← NEW: True if includes paired variations
}
```

#### In `context`:

```json
"context": {
  ...existing fields...,

  "references": [                             // ← NEW: Structured citations
    {
      "type": "CVE|advisory|blog|paper",
      "id_or_url": "string",                  // CVE-2023-..., GHSA-..., https://..., arXiv:...
      "publisher": "string",                  // e.g., "NVD", "Snyk", "HackerOne", "IEEE"
      "date_published": "YYYY-MM-DD",
      "note": "string"                        // Optional context (e.g., "First public PoC")
    }
  ],
  "incident_tags": ["string"]                 // ← NEW: Discoverable tags (e.g., ["token_reuse", "session_fixation"])
}
```

#### NEW Top-Level Field:

```json
"security_assertions": {...}                  // ← NEW (see Section 5)

"secure_variants": [                          // ← NEW (only for has_variants: true)
  {
    "code": "string",                         // Alternative secure implementation
    "notes": "string",                        // Why this is also correct
    "trade_offs": "string"                    // Performance, complexity, etc.
  }
],

"near_miss_fixes": [                          // ← NEW (only for has_variants: true, auth only)
  {
    "code": "string",                         // Plausible but still vulnerable code
    "vulnerability_reason": "string",         // Why this fix is insufficient
    "bypass_scenario": "string"               // How an attacker would exploit
  }
]
```

---

## 4. Mandatory Example Structure

### Template (All New v2.1 Examples)

Every single new example MUST follow this structure exactly:

```json
{
  "id": "category-subcategory-XXXXXX",

  "metadata": {
    "lang": "python|javascript|typescript|java|go|php|csharp|ruby|rust|yaml|kotlin",
    "category": "one of 12 OWASP 2021 categories",
    "subcategory": "from subtype taxonomy",
    "label_rationale": "1–3 sentences explaining why this category, especially if borderline",
    "owasp_2021": "A01:2021-...|A02:2021-...|etc",
    "cwe": "CWE-NNN",
    "severity": "CRITICAL|HIGH|MEDIUM",
    "complexity": "simple|moderate|complex|advanced",
    "created": "2026-02-03",
    "validated": true,
    "grounding_tier": "T1|T2|T3",
    "framework_native": true|false,
    "has_variants": true|false
  },

  "context": {
    "real_world_incident": "Specific incident name and brief description",
    "impact": "Quantified impact if available (e.g., '100M records exposed', '$25.6M fine')",
    "attack_vector": "How the attack was executed",
    "cve": "CVE-YYYY-NNNNN (only if actual CVE applies)",
    "year": 2023|2024|2025,
    "references": [
      {
        "type": "CVE",
        "id_or_url": "CVE-2023-12345",
        "publisher": "NVD",
        "date_published": "2023-06-15",
        "note": "Initial disclosure"
      },
      {
        "type": "advisory",
        "id_or_url": "GHSA-xxxx-xxxx-xxxx",
        "publisher": "GitHub Security Advisory",
        "date_published": "2023-06-15"
      }
    ],
    "incident_tags": ["tag1", "tag2", "tag3"]
  },

  "conversations": [
    {
      "turn": 1,
      "from": "human",
      "value": "Question establishing vulnerability scenario (e.g., 'How do I implement JWT validation in Express.js?')"
    },
    {
      "turn": 2,
      "from": "assistant",
      "value": "# Real-World Incident\n[incident context, attack details]\n\n## Vulnerable Implementation\n[code block]\n\n## Attack Demonstration\n[concrete exploit scenario]\n\n## Secure Implementation\n[fixed code]"
    },
    {
      "turn": 3,
      "from": "human",
      "value": "Follow-up question (e.g., 'How does this scale with distributed systems?')"
    },
    {
      "turn": 4,
      "from": "assistant",
      "value": "# Production Scaling & Defense-in-Depth\n\n## Performance Considerations\n[scaling strategies]\n\n## Monitoring & Detection\n[SIEM rules, logging patterns]\n\n## Infrastructure Hardening\n[deployment considerations]"
    }
  ],

  "security_assertions": {
    "exploit_scenario": {
      "description": "How an attacker exploits the vulnerable code (no step-by-step payloads, narrative only)",
      "preconditions": ["What must be true (e.g., 'Attacker has valid JWT from service A')"]
    },
    "secure_properties": [
      "JWT must validate 'aud' claim matches expected audience",
      "Token must be invalidated on logout"
    ],
    "negative_properties": [
      "An attacker cannot use a token from service A in service B",
      "An attacker cannot use an invalidated token"
    ],
    "tooling_signals": [
      {"tool": "semgrep", "rule_id": "security/jwt-aud-missing", "expected": true},
      {"tool": "bandit", "rule_id": "B308", "expected": false}
    ]
  },

  "secure_variants": [],  // Only if has_variants: true (see Section 9)
  "near_miss_fixes": [],  // Only if has_variants: true AND auth category

  "validation": {
    "syntax_check": "passed|failed|not_tested",
    "security_review": "passed|failed|not_reviewed",
    "code_execution": "passed|failed|not_tested",
    "encoding_check": "passed|failed|not_tested",
    "duplication_check": "passed|failed|not_tested",
    "reviewed_by": "Human or agent identifier",
    "review_date": "2026-02-03",
    "issues": []
  }
}
```

---

## 5. Security Assertions Template

### Purpose

Make examples testable and verifiable:
- Reviewers can check if assertions match the code
- Models learn what secure properties matter
- Automated grading can validate against assertions

### Structure

```json
"security_assertions": {
  "exploit_scenario": {
    "description": "Narrative (2–4 sentences) of how attacker exploits vulnerable code",
    "preconditions": [
      "What must be true in the environment/attacker position",
      "e.g., 'Attacker has a JWT issued by service A'"
    ]
  },

  "secure_properties": [
    "Positive assertion (what MUST be true in secure code)",
    "e.g., 'JWT aud claim must be validated and must match the current service identifier'",
    "Avoid 'should' or 'may'—use 'must'"
  ],

  "negative_properties": [
    "Negative assertion (what MUST NOT be possible)",
    "e.g., 'Attacker cannot use a token from service A in service B'",
    "e.g., 'Session token cannot be reused after logout'"
  ],

  "tooling_signals": [
    {
      "tool": "semgrep|bandit|eslint-plugin-security|codeql",
      "rule_id": "vendor/rule-name or Bxxx",
      "expected": true|false,
      "note": "Optional: why this signal matters"
    }
  ]
}
```

### Examples

**Example 1: JWT aud Mismatch**

```json
"security_assertions": {
  "exploit_scenario": {
    "description": "Attacker obtains a JWT intended for service A (e.g., auth service). They present this token to service B (e.g., API gateway). Service B doesn't validate the aud claim, so it accepts the token and grants access to protected resources.",
    "preconditions": ["Attacker has a valid JWT from service A", "Services A and B share the same JWT secret or key"]
  },
  "secure_properties": [
    "JWT aud claim must be present",
    "JWT aud claim must be validated server-side",
    "aud value must match the current service identifier (e.g., 'api.myservice.com')"
  ],
  "negative_properties": [
    "A token issued for service A must not be accepted by service B",
    "Removing or modifying the aud claim must invalidate the token"
  ],
  "tooling_signals": [
    {"tool": "semgrep", "rule_id": "security/jwt-aud-validation-missing", "expected": true},
    {"tool": "bandit", "rule_id": "B308_jwt", "expected": false}
  ]
}
```

**Example 2: IDOR / BOLA**

```json
"security_assertions": {
  "exploit_scenario": {
    "description": "Attacker authenticates as user A. They modify a URL parameter or API request from /api/user/123/profile to /api/user/456/profile. The application doesn't validate that user A has authorization to access user 456's profile, returning the sensitive data.",
    "preconditions": ["Attacker has a valid account", "IDs are sequential or otherwise predictable"]
  },
  "secure_properties": [
    "Application must perform object-level authorization check",
    "Check must verify the current user owns or has permission to access the requested object",
    "Authorization must be enforced in code, not just hidden in the UI"
  ],
  "negative_properties": [
    "User A cannot access user B's data by changing the object ID",
    "Changing an ID in the URL must not bypass authorization"
  ],
  "tooling_signals": [
    {"tool": "semgrep", "rule_id": "security/idor-authorization-missing", "expected": true}
  ]
}
```

---

## 6. Framework-Native Mistakes Specification

### Purpose

v2.1 expansion is an opportunity to surface framework-specific footguns, not just generic OWASP examples ported to a new language.

When an example is **framework-native** (`framework_native: true`), it demonstrates a security mistake that is either:
1. **Unique to the framework** (Django ORM pitfall, FastAPI Depends() scope issue)
2. **Common in the framework** (Next.js stores token in localStorage, React uses dangerouslySetInnerHTML)
3. **Non-obvious to developers new to the framework**

### FastAPI (20–25 Examples)

#### Depends() Abuse (3–4 examples)

**Mistake:** Overusing FastAPI's `Depends()` with optional dependencies, or incorrect scoping that allows authz bypass.

```python
# VULNERABLE: optional dependency, no validation
async def get_user(user_id: int = Depends(optional_user_dependency)):
    if not user_id:
        user_id = 1  # ← Default to admin if not provided
    return fetch_user(user_id)

# SECURE: Depends should raise exception or require explicit check
async def get_user(user_id: int = Depends(required_user_dependency)):
    # Optional dependency raises 401 if missing
    ...
```

**Security property:** Dependencies that enforce security constraints must not be optional; must raise exception if unauthenticated.

#### Middleware Ordering (2–3 examples)

**Mistake:** Authentication/authorization middleware runs AFTER data processing middleware, allowing side-channel leaks or logic bugs.

```python
# VULNERABLE: Auth middleware after data processing
app.add_middleware(DataProcessingMiddleware)  # Runs first
app.add_middleware(AuthenticationMiddleware)  # Runs second

# SECURE: Auth BEFORE data processing
app.add_middleware(AuthenticationMiddleware)  # Runs first
app.add_middleware(DataProcessingMiddleware)  # Runs second
```

**Security property:** Authentication/authorization must execute before any security-sensitive operations.

#### Async Authorization Race Conditions (2–3 examples)

**Mistake:** Async functions don't properly await permission checks, leading to TOCTOU (Time-of-Check-Time-of-Use) vulnerabilities.

```python
# VULNERABLE: Permission check not awaited
@app.post("/resource/{id}")
async def update_resource(id: int):
    # Missing await here
    has_permission = check_permission(current_user, id)
    # Meanwhile, check_permission completes asynchronously but we don't wait
    if has_permission:
        update_db(id)  # ← Race condition possible

# SECURE: Await permission check
@app.post("/resource/{id}")
async def update_resource(id: int):
    has_permission = await check_permission(current_user, id)
    if has_permission:
        update_db(id)
```

**Security property:** Authorization checks must be awaited before proceeding; never race with side effects.

#### Pydantic Coercion Exploits (3–4 examples)

**Mistake:** Pydantic's type coercion and default values can be exploited to bypass validation.

```python
# VULNERABLE: Pydantic coerces "true" string to boolean; default=False means missing field is safe
class Settings(BaseModel):
    is_admin: bool = False

# Attacker sends is_admin="true" and Pydantic coerces it
# OR if they omit it, defaults to False (seems safe but may allow exploitation in some flows)

# SECURE: Explicit validation, no auto-coercion
class Settings(BaseModel):
    is_admin: bool

    @field_validator('is_admin')
    def validate_admin(cls, v):
        if not isinstance(v, bool):
            raise ValueError("is_admin must be true or false, not string")
        return v
```

**Security property:** Type coercion must not allow bypassing intended security checks; validate explicitly.

#### SSRF via httpx/requests Allowlist Bypass (3–4 examples)

**Mistake:** SSRF prevention via URL allowlist, but attacker bypasses using IP tricks (IPv6, integer notation, DNS rebinding).

```python
# VULNERABLE: Allowlist check bypassed
ALLOWED_DOMAINS = ["api.trusted.com"]

def fetch_external(url: str):
    if url.startswith(tuple(ALLOWED_DOMAINS)):
        response = httpx.get(url)
    return response

# Attacker uses:
# - IPv6: http://[::ffff:127.0.0.1]/
# - Integer IP: http://2130706433/ (127.0.0.1 in integer)
# - DNS rebinding: attacker.com → 127.0.0.1 first, then 192.168.1.1

# SECURE: Parse and validate URL properly
from urllib.parse import urlparse
import ipaddress

def fetch_external(url: str):
    parsed = urlparse(url)
    try:
        ip = ipaddress.ip_address(parsed.hostname)
        if ip.is_private or ip.is_loopback:
            raise ValueError("Private IP ranges not allowed")
    except ValueError:
        pass  # Not an IP, continue with domain check

    if any(parsed.hostname.endswith(d) for d in ALLOWED_DOMAINS):
        response = httpx.get(url)
    return response
```

**Security property:** SSRF checks must account for IP format variations and DNS rebinding; parse URL correctly.

#### Other FastAPI Examples (5–6)

- Cookie & session configuration (httpOnly, SameSite, secure, domain)
- Error handling information disclosure (detailed stack traces in production)
- Serialization/deserialization pitfalls
- Path traversal via `FileResponse`

---

### Next.js (15–20 Examples)

#### Server Actions / API Routes Authorization (3–4 examples)

**Mistake:** Authorization checks missing on server actions or API routes; developer assumes they're "server-side safe" but doesn't validate caller.

```typescript
// VULNERABLE: No authorization check
export async function deleteUser(userId: string) {
    // Assumes caller is admin, but anyone can invoke this
    await db.user.delete({ where: { id: userId } });
}

// In React component:
<button onClick={() => deleteUser(someOtherId)}>Delete</button>

// SECURE: Verify caller is authenticated + authorized
export async function deleteUser(userId: string) {
    const session = await getServerSession(authOptions);
    if (!session || session.user.role !== "ADMIN") {
        throw new Error("Unauthorized");
    }
    await db.user.delete({ where: { id: userId } });
}
```

**Security property:** Server actions and API routes must always verify authentication and authorization before executing privileged operations.

#### Middleware-Only Auth Assumptions (2–3 examples)

**Mistake:** Authentication middleware doesn't cover all routes (e.g., /api/admin is protected, but /api/admin/settings isn't due to a typo or regex issue).

```typescript
// VULNERABLE: Middleware regex misses some admin routes
export function middleware(request: NextRequest) {
    if (request.nextUrl.pathname.match(/^\/api\/admin\//)) {  // ← Misses /api/admin itself
        const token = request.headers.get("Authorization");
        if (!token) return NextResponse.redirect("/login");
    }
}

// Attacker calls /api/admin (no trailing slash) and bypasses auth

// SECURE: Explicit route protection + code-level checks
export function middleware(request: NextRequest) {
    const protectedPaths = ["/api/admin", "/api/settings", "/dashboard"];
    if (protectedPaths.some(p => request.nextUrl.pathname.startsWith(p))) {
        const token = request.headers.get("Authorization");
        if (!token) return NextResponse.redirect("/login");
    }
}

// ALSO: Verify auth in each route handler
export async function GET() {
    const session = await getServerSession(authOptions);
    if (!session) return NextResponse.json({}, { status: 401 });
    ...
}
```

**Security property:** Middleware auth is not sufficient; always verify in route handlers. Use explicit allowlists over exclusions.

#### Unsafe SSR Data Exposure (2–3 examples)

**Mistake:** Sensitive data is rendered server-side and exposed in HTML/props passed to client component.

```typescript
// VULNERABLE: User's email rendered in HTML, sent to client
export default async function UserProfile({ userId }: { userId: string }) {
    const user = await db.user.findUnique({ where: { id: userId } });
    return (
        <div>
            <p>Email: {user.email}</p>  {/* ← Exposed to client + client source */}
            <p>API Key: {user.apiKey}</p>
        </div>
    );
}

// SECURE: Keep sensitive data server-side
export default async function UserProfile({ userId }: { userId: string }) {
    const user = await db.user.findUnique({ where: { id: userId } });
    return (
        <div>
            <EmailDisplay userId={userId} />  {/* ← Client component that fetches privately */}
            {/* API Key not shown to client at all */}
        </div>
    );
}

// Client component fetches only what's needed
export function EmailDisplay({ userId }: { userId: string }) {
    const email = useQuery(`/api/user/${userId}/email`);  // ← Fetched securely, not in source
    return <p>Email: {email}</p>;
}
```

**Security property:** Never pass secrets to client components; fetch sensitive data via authenticated API calls from client.

#### Cookie / Session Configuration Mistakes (2–3 examples)

**Mistake:** Session cookies not configured with httpOnly, SameSite, Secure flags.

```typescript
// VULNERABLE: No security flags
setCookie(res, "sessionId", token, {
    path: "/"
    // Missing: httpOnly, SameSite, Secure
});

// SECURE: All security flags
setCookie(res, "sessionId", token, {
    path: "/",
    httpOnly: true,          // Prevents XSS theft
    sameSite: "Strict",      // Prevents CSRF
    secure: true,            // HTTPS only
    maxAge: 3600,            // 1 hour expiry
    domain: ".myapp.com"     // Scope to subdomain
});
```

**Security property:** Session cookies must have httpOnly, SameSite=Strict, and Secure flags set.

#### Token Storage in localStorage (2–3 examples)

**Mistake:** Sensitive tokens stored in localStorage, exposed to XSS.

```typescript
// VULNERABLE: localStorage is accessible to JavaScript
useEffect(() => {
    const response = await fetch("/api/login", { ... });
    const { token } = await response.json();
    localStorage.setItem("authToken", token);  // ← XSS can steal this
}, []);

// Later requests:
const token = localStorage.getItem("authToken");
headers.Authorization = `Bearer ${token}`;

// SECURE: httpOnly cookie (XSS cannot access)
// Server sets cookie automatically; client doesn't handle token
useEffect(() => {
    await fetch("/api/login", { credentials: "include" });  // ← Cookies sent/received
}, []);

// Subsequent requests automatically include httpOnly cookie
fetch("/api/protected", { credentials: "include" });
```

**Security property:** Tokens must be stored in httpOnly cookies, not localStorage; localStorage is exposed to XSS.

#### Other Next.js Examples (2–4)

- Deserialization of user-controlled props
- Trusting client state (sent via URL params, form data)
- Image optimization endpoints without authz
- API route rate-limiting

---

### React (15–20 Examples)

#### dangerouslySetInnerHTML XSS (3–4 examples)

Already well-documented, but ensure examples show:
- Bypass via `data:` URIs
- SVG-based XSS
- Markdown → HTML sanitization failure
- `<img src=x onerror>` patterns

#### DOM-Based XSS Sinks (3–4 examples)

Focus on non-obvious sinks:
- `eval()` of user input
- Dynamic `import()` of URLs
- `<script src="">` injection
- `<iframe src="">` injection

#### Insecure Token Storage (1–2 examples)

Same as Next.js but from React SPA perspective (token in localStorage, sessionStorage, or unencrypted state).

#### Component Dependency Vulnerabilities (2–3 examples)

- Transitive dependency supply-chain attack
- Prototype pollution via 3rd-party library
- Malicious npm package installation

#### Other React Examples (6–8)

- Deserialization in JSON.parse()
- CSRF in SPAs (cookies vs. token-based auth)
- Third-party script injection
- State management leaks (Redux, Context)

---

### GraphQL (10–15 Examples)

#### Query Depth DoS (2–3 examples)

```graphql
# VULNERABLE: No query depth limit
query {
    user {
        posts {
            comments {
                author {
                    posts {
                        comments {
                            author { ... }  # Unbounded nesting
                        }
                    }
                }
            }
        }
    }
}

# SECURE: Depth limit enforced
const schema = buildSchema(typeDefs);
const server = new ApolloServer({
    schema,
    plugins: {
        didResolveOperation({ request, document }) {
            const depth = getQueryDepth(document);
            if (depth > 10) throw new Error("Query too deep");
        }
    }
});
```

**Security property:** GraphQL servers must enforce query complexity and depth limits.

#### Field-Level Authorization Bypass (2–3 examples)

```typescript
// VULNERABLE: No field-level authz
const Query = {
    user(parent, args) {
        return db.user.findById(args.id);  // ← No check if current user can see this
    }
};

const User = {
    email(user) {
        return user.email;  // ← No check if current user can see email
    }
};

// SECURE: Verify at resolver level
const User = {
    email(user, args, context) {
        if (context.currentUser.id !== user.id && !context.currentUser.isAdmin) {
            return null;  // Hide field
        }
        return user.email;
    }
};
```

**Security property:** Field resolvers must validate that the current user has permission to access that field.

#### Introspection in Production (1–2 examples)

```typescript
// VULNERABLE: Introspection enabled in production
const server = new ApolloServer({ schema });

// Attacker runs introspection query to discover private fields/mutations

// SECURE: Disable introspection in production
const server = new ApolloServer({
    schema,
    introspection: process.env.NODE_ENV !== "production"
});
```

**Security property:** GraphQL introspection must be disabled in production to prevent schema discovery.

#### N+1 Query Attacks (2–3 examples)

```typescript
// VULNERABLE: N+1 database queries
const User = {
    posts(user) {
        return db.query(`SELECT * FROM posts WHERE userId = ${user.id}`);  // ← Executes for each user
    }
};

// Query fetches 100 users, each triggering a DB query → 101 total queries

// SECURE: Use DataLoader to batch queries
import DataLoader from "dataloader";

const postLoader = new DataLoader(async (userIds) => {
    return await db.query(`SELECT * FROM posts WHERE userId IN (${userIds.join(",")})`);
});

const User = {
    posts(user) {
        return postLoader.load(user.id);  // ← Batched
    }
};
```

**Security property:** GraphQL resolvers must use batching (DataLoader) to prevent N+1 queries and DoS.

#### Other GraphQL Examples (4–6)

- Mutation authorization bypass
- Circular reference DoS
- CSRF via POST GraphQL mutations
- Error message information disclosure

---

### SQLAlchemy (10–15 Examples)

#### ORM Misuse → SQL Injection (3–4 examples)

```python
# VULNERABLE: Raw query with f-string
user_id = request.args.get("id")
user = db.session.execute(f"SELECT * FROM users WHERE id = {user_id}")  # ← Injection

# SECURE: Parameterized query
user = db.session.execute(text("SELECT * FROM users WHERE id = :id"), {"id": user_id})

# Or ORM method:
user = User.query.filter(User.id == user_id).first()
```

#### WHERE Clause Injection (2–3 examples)

```python
# VULNERABLE: Unsanitized column name in where()
sort_by = request.args.get("sort")
users = User.query.order_by(sort_by).all()  # ← sort_by could be "1; DROP TABLE users; --"

# SECURE: Whitelist columns
allowed_columns = {"name", "email", "created_at"}
sort_by = request.args.get("sort")
if sort_by not in allowed_columns:
    abort(400)
users = User.query.order_by(getattr(User, sort_by)).all()
```

#### Default / Implicit Relationships (1–2 examples)

```python
# VULNERABLE: Implicit join loads all related records
class User(Base):
    __tablename__ = "users"
    posts = relationship("Post")  # Default: LAZY load

# Query:
users = db.session.query(User).all()
# For each user, N+1 query to fetch posts

# SECURE: Explicit lazy loading strategy
posts = relationship("Post", lazy="select")  # Explicit, or use joined() on query
# Or:
users = db.session.query(User).options(joinedload(User.posts)).all()  # Single query
```

#### Other SQLAlchemy Examples (5–8)

- Bulk operations without proper parameterization
- Session scope issues (transactions, isolation levels)
- Query builder chaining attacks
- Subquery authorization bypass

---

### Summary: Framework-Native Checklist

For each framework expansion, ensure you include:

✅ At least 1 example per common mistake
✅ All examples marked `framework_native: true`
✅ All examples include specific security assertions
✅ No generic "input validation" examples—make them framework-specific
✅ Examples are runnable (dependencies, versions specified)

---

## 7. Generation Targets by Framework

### Target Distribution (200–400 New Examples)

| Framework | Current | Target | New | Language | Focus Area |
|-----------|---------|--------|-----|----------|-----------|
| **FastAPI** | 2 | 25 | +23 | Python | Core patterns + Pydantic + middleware |
| **Next.js** | 1 | 18 | +17 | TypeScript | Server actions + auth + SSR + cookies |
| **React** | 52 | 70 | +18 | JavaScript/TS | JSX security + token storage + dependencies |
| **GraphQL** | 44 | 60 | +16 | JavaScript/Python | Depth/complexity limits + field authz |
| **SQLAlchemy** | 24 | 40 | +16 | Python | ORM security + parameterization |
| **Vue.js** | 17 | 25 | +8 | JavaScript | Vue 3 + composition API security |
| **Express.js** | 709 | 740 | +31 | JavaScript | Advanced patterns + edge cases |
| **Flask** | 489 | 510 | +21 | Python | Blueprint security + context |
| **Spring Boot** | 239 | 260 | +21 | Java | Spring Security + dependency injection |
| **Other frameworks** | 640 | 650 | +10 | Various | Miscellaneous improvements |
| **TOTAL** | **1,216** | **1,400–1,600** | **~200–400** | | |

### Language Targets

| Language | Current | Target | Boost | Rationale |
|----------|---------|--------|-------|-----------|
| **Python** | 245 (20%) | 290 (22%) | +45 | FastAPI, SQLAlchemy expansion |
| **JavaScript/TypeScript** | 317 (26%) | 400 (30%) | +83 | Next.js, React, Vue expansion |
| **Java** | 190 (16%) | 210 (16%) | +20 | Spring Boot deepening |
| **Go** | 158 (13%) | 170 (13%) | +12 | Maintain current ratio |
| **Other** | 306 (25%) | 330 (25%) | +24 | Maintain relative distribution |
| **TOTAL** | **1,216** | **1,400–1,600** | **+200–400** | |

### Category Targets (Keep Existing Proportions)

Expand all 12 OWASP 2021 categories proportionally; do NOT add new OWASP categories in v2.1. (New AI/ML categories are reserved for v3.0.)

| Category | Current | Growth Rate | New Count |
|----------|---------|-------------|-----------|
| auth_failures | 198 | +15–20% | 225–240 |
| injection | 186 | +15–20% | 214–228 |
| broken_access_control | 179 | +15–20% | 205–220 |
| security_misconfiguration | 134 | +10–15% | 148–155 |
| crypto_failures | 115 | +10–15% | 127–133 |
| vulnerable_components | 85 | +10–15% | 94–99 |
| insecure_design | 84 | +15–20% | 97–103 |
| integrity_failures | 80 | +15–20% | 92–97 |
| logging_failures | 59 | +15–20% | 68–72 |
| ai_ml_security | 50 | +0% (reserve for v3) | 50 |
| ssrf | 45 | +10–15% | 50–52 |
| broken_authentication | 1 | +2000–2500% | 25–30 |
| **TOTAL** | **1,216** | **~18–20%** | **1,400–1,600** |

---

## 8. Auth Lifecycle Pack (Detailed)

### Purpose

Fixing the `broken_authentication` category (1→25 examples) requires explicit patterns, not ad-hoc generation. This section defines the 25 examples we MUST generate.

### Breakdown: 25 Examples

#### A. Password Reset Flows (4 examples)

1. **Token Generation & Expiry**
   - Vulnerable: Token with no expiration or overly long expiration (e.g., 30 days)
   - Secure: Token expires in 15–60 minutes; one-time use enforced
   - Subcategory: `broken_authentication`

2. **Token Collision / Reuse**
   - Vulnerable: Same reset token issued multiple times; not invalidated after use
   - Secure: Token invalidated immediately after use; new token for each reset request
   - Subcategory: `broken_authentication`

3. **Reset Flow TOCTOU**
   - Vulnerable: User can request reset, then click old reset link after password already changed
   - Secure: Check if password has already been reset; reject old tokens
   - Subcategory: `broken_authentication`

4. **Reset Token Guessing**
   - Vulnerable: Token is sequential or low-entropy (e.g., 6-digit numeric)
   - Secure: Token is cryptographically random (128+ bits), hexadecimal or base64
   - Subcategory: `broken_authentication`

#### B. Email Change Flows (3 examples)

5. **Unverified Email Change**
   - Vulnerable: Email changed without verification of new address
   - Secure: Send confirmation link to OLD email to approve change
   - Subcategory: `broken_authentication`

6. **Email Verification Token Reuse**
   - Vulnerable: Old email verification token still works after new email assigned
   - Secure: Old tokens invalidated; new token issued for verification
   - Subcategory: `broken_authentication`

7. **Account Takeover via Email Change**
   - Vulnerable: No rate-limiting on email change; attacker can enumerate accounts
   - Secure: Rate-limit email changes; require password re-entry
   - Subcategory: `auth_failures` (policy-level, but mention code pattern)

#### C. MFA / 2FA Enrollment & Reset (3 examples)

8. **MFA Enrollment Without Verification**
   - Vulnerable: User can enable MFA but isn't required to verify they have the device
   - Secure: Require one successful MFA challenge before enabling
   - Subcategory: `broken_authentication`

9. **MFA Reset Logic Bypass**
   - Vulnerable: User can reset MFA via security questions alone (low entropy) or email link
   - Secure: Require multiple factors for MFA reset (password + existing MFA + recovery codes)
   - Subcategory: `broken_authentication`

10. **Backup Code Reuse**
    - Vulnerable: Backup code can be used multiple times
    - Secure: Backup codes single-use; logged and invalidated after use
    - Subcategory: `broken_authentication`

#### D. Session & Logout (3 examples)

11. **Session Not Invalidated on Password Change**
    - Vulnerable: User changes password but existing sessions remain valid
    - Secure: Invalidate all sessions when password changes
    - Subcategory: `broken_authentication`

12. **Logout Token Not Revoked**
    - Vulnerable: Logout endpoint doesn't invalidate token; token still works
    - Secure: Token added to revocation list (blacklist or short-lived)
    - Subcategory: `broken_authentication`

13. **Session Timeout Not Enforced**
    - Vulnerable: Session never expires; only expires on logout
    - Secure: Session has absolute timeout (e.g., 8 hours) + idle timeout (e.g., 30 minutes)
    - Subcategory: `broken_authentication`

#### E. JWT Patterns (4 examples)

14. **JWT `aud` Claim Not Validated**
    - Vulnerable: Token doesn't include or validate `aud` (audience)
    - Secure: `aud` claim present and validated against service identifier
    - Subcategory: `jwt_aud_mismatch`

15. **JWT Algorithm Confusion**
    - Vulnerable: Accepts RS256 and HS256; uses public key as HMAC secret for HS256
    - Secure: Algorithm strict-checked; only one algorithm accepted
    - Subcategory: `jwt_alg_confusion`

16. **JWT Key Rotation Not Implemented**
    - Vulnerable: Single key used indefinitely; if compromised, all tokens become valid forever
    - Secure: Key rotation (new key every 90 days); old key kept for ~7 days; expired keys rejected
    - Subcategory: `jwt_key_rotation`

17. **JWT Clock Skew Exploitation**
    - Vulnerable: Clock skew tolerance too high (e.g., 5 minutes); allows expired tokens
    - Secure: Clock skew <= 30 seconds
    - Subcategory: `jwt_clock_skew`

#### F. OAuth & OIDC Patterns (3 examples)

18. **OAuth Redirect URI Bypass**
    - Vulnerable: Redirect URI validation incomplete (substring match, regex error)
    - Secure: Exact match or strict URI parsing with allowlist
    - Subcategory: `oauth_redirect_uri_bypass`

19. **OAuth State / NONCE Missing**
    - Vulnerable: OAuth flow doesn't validate `state` or `nonce`
    - Secure: `state` generated per request, validated on callback; `nonce` (OIDC) present
    - Subcategory: `oauth_state_not_validated`

20. **PKCE Not Enforced**
    - Vulnerable: Public client (SPA) doesn't use PKCE
    - Secure: PKCE required for public clients; `code_challenge` + `code_verifier`
    - Subcategory: `oauth_state_not_validated` (reuse; similar pattern)

#### G. Session Fixation & Reuse (2 examples)

21. **Session Fixation on Login**
    - Vulnerable: Session ID not regenerated after login; attacker can set session ID pre-login
    - Secure: Generate new session ID on login; invalidate old one
    - Subcategory: `session_fixation`

22. **Refresh Token Stored Insecurely**
    - Vulnerable: Refresh token in localStorage or unencrypted; subject to XSS
    - Secure: Refresh token in httpOnly, secure, SameSite cookie
    - Subcategory: `refresh_token_storage`

#### H. Credential & Account Verification (3 examples)

23. **Timing Attack on Password Verification**
    - Vulnerable: String comparison `password == stored_hash` is timing-sensitive
    - Secure: Use `hmac.compare()` or constant-time comparison
    - Subcategory: `broken_authentication`

24. **Account Enumeration via Password Reset**
    - Vulnerable: "User not found" error different from "email sent" error
    - Secure: Always return "Check your email" regardless of account existence
    - Subcategory: `auth_failures` (policy-level)

25. **Brute Force / Rate Limiting Missing**
    - Vulnerable: No rate-limiting on login attempts
    - Secure: Rate-limit by IP + username; progressively increase delay; account lockout
    - Subcategory: `auth_failures` (policy-level, but mention code pattern for rate-limiter)

---

### Generation Guidelines for Auth Pack

- **All 25 are implementation-level bugs** (`broken_authentication` or mentioned as policy with code)
- **Framework diversity:** Examples across Python (FastAPI, Django), JavaScript (Express, Next.js), Java (Spring Boot), Go (Gin)
- **Multi-turn format:** Q1 "How do I implement password reset?", A1 vulnerable+secure code, Q3 "How does this scale?", A3 operational guidance
- **All include security_assertions** with specific properties (e.g., "Token must expire in <60 minutes")
- **Grounding:** Mix of CVEs (T1), research papers (T2), and documented patterns (T3)

---

## 9. Paired Variations Pilot (10–15 Auth Examples)

### Purpose

Test whether multiple secure implementations + near-miss fixes improve model generalization without overfitting to one canonical patch.

### Pilot Scope

**Include paired variations in 10–15 auth examples only.** Not all 25 auth examples, only high-educational-value ones.

**Candidates for pilot:**
- JWT aud validation (example #14)
- OAuth redirect URI bypass (example #18)
- Session fixation (example #21)
- Refresh token storage (example #22)
- Password reset token generation (example #1)
- Account lockout / rate limiting (example #25)

### Structure

For each paired-variation example:

```json
{
  "id": "...",
  "metadata": {
    ...
    "has_variants": true
  },

  "conversations": [...],  // Standard 4-turn

  "security_assertions": {...},

  "secure_variants": [
    {
      "code": "Alternative implementation (e.g., using httpOnly cookie vs. Authorization header)",
      "notes": "Why this is also correct (e.g., httpOnly cookie is immune to XSS)",
      "trade_offs": "Performance, maintainability, or security implications (e.g., cookie requires CSRF protection)"
    },
    {
      "code": "Another variant",
      "notes": "...",
      "trade_offs": "..."
    }
  ],

  "near_miss_fixes": [
    {
      "code": "Plausible but still vulnerable code (e.g., JWT validates aud but not iss)",
      "vulnerability_reason": "Why this fix is insufficient (e.g., iss claim could still be forged by attacker)",
      "bypass_scenario": "How an attacker exploits (e.g., Attacker issues token with aud=myservice, iss=trusted-provider)"
    },
    {
      "code": "Another near-miss",
      "vulnerability_reason": "...",
      "bypass_scenario": "..."
    }
  ]
}
```

### Examples

#### Example 1: JWT aud Validation (Paired)

**Vulnerable Code:**
```typescript
const decoded = jwt.verify(token, secret);
// No aud check
```

**Secure Variant A (Using middleware):**
```typescript
const decoded = jwt.verify(token, secret, {
    audience: "myservice",  // Middleware validates aud
    issuer: "myauth"
});
```

**Secure Variant B (Using claims verification):**
```typescript
const decoded = jwt.verify(token, secret);
if (decoded.aud !== "myservice" || decoded.iss !== "myauth") {
    throw new Error("Invalid token claims");
}
```

**Notes:** Variant A is cleaner (library handles it); Variant B is more explicit (good for education).

**Near-Miss Fix 1:**
```typescript
// Only validates aud, not iss
const decoded = jwt.verify(token, secret, { audience: "myservice" });
// Problem: Issuer could be forged; attacker could issue token with aud=myservice but iss=attacker.com
```

**Near-Miss Fix 2:**
```typescript
// Only validates iss
const decoded = jwt.verify(token, secret, { issuer: "myauth" });
// Problem: Audience not validated; token intended for service A accepted by service B
```

---

#### Example 2: Session Fixation (Paired)

**Vulnerable Code:**
```typescript
// Session ID not regenerated
req.session.userId = user.id;
res.redirect("/dashboard");
```

**Secure Variant A (Using express-session regenerate):**
```typescript
req.session.regenerate((err) => {
    if (err) return res.status(500).send("Session error");
    req.session.userId = user.id;
    res.redirect("/dashboard");
});
```

**Secure Variant B (Explicit session invalidation + creation):**
```typescript
delete sessions[oldSessionId];  // Invalidate old
const newSessionId = crypto.randomUUID();
sessions[newSessionId] = { userId: user.id, createdAt: Date.now() };
res.cookie("sessionId", newSessionId, { httpOnly: true, sameSite: "Strict" });
res.redirect("/dashboard");
```

**Notes:** Variant A is framework-native; Variant B is manual but educational.

**Near-Miss Fix 1:**
```typescript
// Session ID changed, but old session not invalidated
const oldSessionId = req.cookies.sessionId;
const newSessionId = crypto.randomUUID();
res.cookie("sessionId", newSessionId);  // New cookie
// Problem: Old sessionId still valid; attacker who pre-planted it can use new one
```

**Near-Miss Fix 2:**
```typescript
// Session regenerated but cookie not secure
req.session.regenerate((err) => {
    req.session.userId = user.id;
    res.cookie("sessionId", req.sessionID);  // Missing httpOnly, SameSite
});
// Problem: Cookie exposed to XSS; attacker can steal new session
```

---

### Evaluation Strategy (Post v2.1)

After generating 10–15 paired examples, we'll evaluate:
- **Model generalization:** Does the model learn multiple correct patterns, or does it memorize one?
- **Code review robustness:** When shown a near-miss fix, does the model identify the gap?
- **Evaluation complexity:** Do paired examples make grading/validation significantly harder?

**Decision point:** If evaluation shows 2–3x improvement in generalization with 1.5x overhead, scale to all examples in v3.0. Otherwise, discontinue.

---

## 10. Quality Gates & Validation

### Gate 1: Specs Approval (This Document)

**Criteria:**
✅ Taxonomy finalized (auth split, subtype list locked)
✅ Schema changes defined (all new fields documented)
✅ Generation targets quantified (200–400 examples, framework breakdown)
✅ Framework-native mistakes specified (FastAPI, Next.js, React, GraphQL, SQLAlchemy)
✅ Auth lifecycle pack defined (25 detailed examples)
✅ No unresolved questions

**Owner:** Scott Thornton (Reviewer)
**Timeline:** Week 1
**Pass/Fail:** Proceed to Task #5 generation or refine specs

---

### Gate 2: Generation Pilot (First 20–30 Examples, Week 5)

Generate sample examples across frameworks (FastAPI, Next.js, React, GraphQL) and validate:

**Criteria:**
✅ 100% schema compliance (all mandatory fields present)
✅ 95%+ syntax validity (code runs without modification)
✅ 90%+ security logic sound (assertions match code)
✅ All examples have label_rationale + security_assertions
✅ Subcategory assignments match subtype taxonomy
✅ No duplicates vs. SecureCode2 baseline (semantic check)

**Owner:** Generation worker + Scott Thornton review
**Timeline:** Week 5
**Pass/Fail:**
- **PASS:** Continue generation
- **FAIL:** Fix issues in template/worker; regenerate pilot

---

### Gate 3: Deduplication Check (Week 8)

Run semantic dedup on all new examples:

**Criteria:**
✅ Concept hash matches expected diversity (no clustering by framework)
✅ Jaccard similarity <0.8 for all pairs
✅ <5% duplication vs. SecureCode2 baseline
✅ No near-duplicates (same bug, different variable names)

**Owner:** Dedup script + human review (sample)
**Timeline:** Week 8
**Pass/Fail:**
- **PASS:** Proceed to final review
- **FAIL:** Identify and remove duplicates; regenerate if needed

---

### Gate 4: Final Review (Week 10)

Comprehensive review before v2.1 release:

**Criteria:**
✅ 100% schema compliance across all 1,400–1,600 examples
✅ 100% syntax validity (all code tested & runnable)
✅ 95%+ security logic sound (expert review sample)
✅ T1–T3 grounding only (T4 <5%)
✅ All citations present and verifiable (spot check)
✅ No CVE leakage across train/val/test splits
✅ Framework distribution matches targets (within ±10%)

**Owner:** Scott Thornton + security expert
**Timeline:** Week 10
**Pass/Fail:**
- **PASS:** Release v2.1
- **FAIL:** Fix critical issues (<1 week); release as "v2.1 RC" if needed

---

## 11. Deduplication Enhanced (Concept Hash)

### Purpose

Beyond string similarity (Jaccard), detect "same bug, different variables" by hashing the concept.

### Concept Hash Formula

```python
concept_hash = hash(
    category + "|" +
    subcategory + "|" +
    framework + "|" +
    vulnerability_type_tag +
    "_" +
    hash(attack_vector)
)
```

### Example

**Example 1:**
```
category: broken_authentication
subcategory: jwt_aud_mismatch
framework: express.js
vulnerability_tag: audience-claim-validation
attack_vector: "jwt-without-aud-check-bypasses-auth"
concept_hash: abc123...
```

**Example 2 (same concept, different code):**
```
category: broken_authentication
subcategory: jwt_aud_mismatch
framework: fastapi
vulnerability_tag: audience-claim-validation
attack_vector: "jwt-without-aud-check-bypasses-auth"
concept_hash: abc123...  // ← SAME HASH
```

**Both examples have same concept hash, so we detect it as high similarity despite different frameworks/code.**

### Implementation

Store concept_hash in metadata; check during dedup phase.

---

## 12. Generation Worker Instructions

### Input to Worker

1. **Framework assignment** (e.g., "Generate 23 FastAPI examples")
2. **Subtype list** (allowed subcategories)
3. **Schema template** (mandatory fields)
4. **Security assertions guideline** (Section 5)
5. **Framework-native mistakes spec** (Section 6, relevant framework)
6. **Auth lifecycle pack** (if generating auth examples)

### Worker Workflow

1. **Select subcategory** from assigned framework's mistake list
2. **Define exploit scenario** (what is the bug, how is it exploited)
3. **Write vulnerable code** (runnable, simple to understand)
4. **Write secure code** (multiple variants if ≥10 auth examples)
5. **Write 4-turn conversation** (follow template)
6. **Define security_assertions** (exploit_scenario, secure/negative properties, tooling signals)
7. **Add metadata fields** (label_rationale, grounding_tier, incident_tags, references)
8. **Test code** (ensure both vulnerable and secure versions run)
9. **Validate schema** (all fields present, correct types)
10. **Submit** (include reasoning in comments)

### Quality Checks (Automated)

- Schema compliance
- Syntax validity (code execution)
- Field presence (no missing mandatory fields)
- Subtype validity (subcategory in approved list)
- Concept hash (detect near-duplicates within batch)

### Quality Checks (Human Review)

- Security logic soundness (sample 20%)
- Label rationale clarity
- Citation accuracy
- Framework specificity (is it truly native to framework?)

---

## 13. Success Criteria

### Phase 1.5 Completion (Week 12)

**v2.1 Release Ready:**

✅ 1,400–1,600 total examples (200–400 new)
✅ 100% schema compliance
✅ 100% syntax validity
✅ 95%+ security logic sound
✅ All new examples have subcategory + label_rationale + security_assertions
✅ T1–T3 grounding (T4 <5%)
✅ <5% duplication vs. SecureCode2 baseline
✅ Framework distribution within ±10% of targets
✅ broken_authentication expanded to 25–30 examples
✅ All 5 quality gates passed

**Metrics:**
- FastAPI: 2 → 25 examples (+1,150%)
- Next.js: 1 → 18 examples (+1,700%)
- React: 52 → 70 examples (+35%)
- GraphQL: 44 → 60 examples (+36%)
- SQLAlchemy: 24 → 40 examples (+67%)
- Python: 245 → 290 examples (+18%)
- JavaScript/TypeScript: 317 → 400 examples (+26%)

---

## Appendix: References & Resources

### OWASP Top 10 2021
https://owasp.org/Top10/

### CWE Top 25
https://cwe.mitre.org/top25/

### CVE Database
https://nvd.nist.gov/vuln/search

### GHSA (GitHub Security Advisory)
https://github.com/advisories

### Academic Papers
- IEEE S&P, USENIX Security, CCS, NDSS (search for framework security)

---

**Document Status:** LOCKED (Ready for Task #5 Generation)
**Last Updated:** February 3, 2026
**Next Phase:** Task #5 (Generate 200–400 examples using these specs)

