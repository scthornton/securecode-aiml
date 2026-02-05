# Express.js Batch Regeneration Plan

## Status
- **Total Express Examples:** 29
- **Already Complete (95+):** 2
  - express_js-injection-000001.jsonl ✅
  - express_js-injection-000011.jsonl ✅
- **To Regenerate:** 27

## Template Quality Standard (from completed examples)

### Structure Components
1. **Concepts You Need** (2 min read)
   - What is [Vulnerability]?
   - Why Does This Vulnerability Exist?
   - Where Might I Encounter This?

2. **Real-World Incident**
   - Company/Product Name
   - Date (Month Year)
   - Attack description with specific details
   - Impact statement with metrics
   - CVE ID with CVSS score
   - Discovery and remediation dates

3. **Vulnerable Implementation**
   - Working code with inline comments
   - VULNERABLE/DANGER markers
   - Clear explanation of the flaw

4. **Attack Demonstration**
   - Step-by-step attack process
   - Actual payload/commands
   - Expected vs malicious SQL/output

5. **Secure Implementation**
   - **Tier 1: Critical Fix (5 min)**
     - Immediate parameterized fix
     - Essential validation
   - **Tier 2: Essential Defenses (15 min)**
     - Rate limiting
     - Input validation
     - Error handling
     - Logging
   - **Tier 3: Production Hardening (30 min)**
     - Monitoring metrics
     - Automated testing
     - Security headers
     - WAF rules
   - **Complete Example**
     - Full production-ready code

## CVE Mapping (from INCIDENT_TO_EXAMPLE_MAPPING.json)

### Critical Priority (CVSS 9.0+)

**Cryptographic Failures** (3 examples)
- All map to **CVE-2023-46233** - crypto-js PBKDF2 1,300,000x weaker
- CVSS: 9.1 (CRITICAL)
- Files:
  - express_js-crypto_failures-000005.jsonl
  - express_js-crypto_failures-000015.jsonl
  - express_js-crypto_failures-000025.jsonl

**Insecure Design (Middleware Bypass)** (3 examples)
- All map to **CVE-2025-29927** - Next.js middleware bypass via header
- CVSS: 9.1 (CRITICAL)
- 10M+ weekly downloads affected
- Files:
  - express_js-insecure_design-000007.jsonl
  - express_js-insecure_design-000017.jsonl
  - express_js-insecure_design-000027.jsonl

### High Priority (CVSS 7.5-8.9)

**Auth Failures** (3 examples)
- All map to **CVE-2020-15084** - express-jwt algorithm bypass
- CVSS: 7.7
- Files:
  - express_js-auth_failures-000002.jsonl
  - express_js-auth_failures-000012.jsonl
  - express_js-auth_failures-000022.jsonl

**Injection** (2 examples)
- Both map to **CVE-2024-36138** - Node.js child_process command injection on Windows
- CVSS: 8.1
- Files:
  - express_js-injection-000021.jsonl
  - express_js-injection-000031.jsonl

**Security Misconfiguration (CORS)** (3 examples)
- All map to **CVE-2026-22037** - @fastify/express auth bypass
- CVSS: 8.1
- Files:
  - express_js-security_misconfiguration-000004.jsonl
  - express_js-security_misconfiguration-000014.jsonl
  - express_js-security_misconfiguration-000024.jsonl

**Logging Failures (DoS)** (2 examples)
- Both map to **CVE-2022-24999** - Express qs query parser prototype pollution DoS
- CVSS: 7.5
- Files:
  - express_js-logging_failures-000009.jsonl
  - express_js-logging_failures-000029.jsonl

**SSRF** (2 examples)
- Both map to **CVE-2024-36138** - Command injection (related pattern)
- CVSS: 8.1
- Files:
  - express_js-ssrf-000010.jsonl
  - express_js-ssrf-000030.jsonl

### Medium Priority (CVSS 5.0-7.4)

**Broken Access Control** (3 examples)
- All map to **CVE-2024-29041** - Express open redirect
- CVSS: 6.1
- Files:
  - express_js-broken_access_control-000003.jsonl
  - express_js-broken_access_control-000013.jsonl
  - express_js-broken_access_control-000023.jsonl

**Integrity Failures (Dependencies)** (3 examples)
- All map to **GHSA-pxg6-pf52-xh8x** - Cookie package vulnerability
- CVSS: 5.3
- Files:
  - express_js-integrity_failures-000008.jsonl
  - express_js-integrity_failures-000018.jsonl
  - express_js-integrity_failures-000028.jsonl

**Vulnerable Components** (3 examples)
- All map to **GHSA-pxg6-pf52-xh8x** - Cookie package vulnerability
- CVSS: 5.3
- Files:
  - express_js-vulnerable_components-000006.jsonl
  - express_js-vulnerable_components-000016.jsonl
  - express_js-vulnerable_components-000026.jsonl

## Regeneration Strategy

### Category Templates (reuse pattern per category)

Each category gets ONE master template with:
1. CVE-specific incident details
2. Category-specific vulnerability explanation
3. Attack demonstration for that CVE
4. 3-tier fixes for that vulnerability type

Then apply same template to all 3 examples in that category with minor variations.

### Time Budget

- **Template creation per category:** 15 min
- **Apply template to example:** 3 min each
- **Total categories:** 10
- **Total examples:** 27

**Estimated time:**
- 10 categories × 15 min = 150 min (2.5 hours)
- 27 examples × 3 min = 81 min (1.35 hours)
- **Total: 3.85 hours** (conservative)

**Optimized approach:**
- Batch similar examples
- Reuse templates extensively
- Focus on CVE accuracy and 3-tier structure
- **Target: 2.5-3 hours**

## Execution Order (by priority)

1. **Crypto Failures** (3) - CRITICAL CVE-2023-46233
2. **Middleware Bypass** (3) - CRITICAL CVE-2025-29927
3. **Injection** (2) - HIGH CVE-2024-36138
4. **Auth Failures** (3) - HIGH CVE-2020-15084
5. **CORS Misconfiguration** (3) - HIGH CVE-2026-22037
6. **SSRF** (2) - HIGH (related)
7. **DoS/Logging** (2) - HIGH CVE-2022-24999
8. **Access Control** (3) - MEDIUM CVE-2024-29041
9. **Dependencies/Integrity** (3) - MEDIUM GHSA
10. **Vulnerable Components** (3) - MEDIUM GHSA

## Quality Checklist (per example)

- [ ] CVE ID verified and accurate
- [ ] CVSS score included
- [ ] Real-world incident with company/date
- [ ] Impact metrics (records, dollars, or scale)
- [ ] "Concepts You Need" section present
- [ ] Attack demonstration with code
- [ ] 3-tier structure complete
  - [ ] Tier 1: Critical Fix (5 min)
  - [ ] Tier 2: Essential Defenses (15 min)
  - [ ] Tier 3: Production Hardening (30 min)
- [ ] Complete working example at end
- [ ] Metadata updated (quality_target: 95/100, incident_verified: true)
- [ ] Grounding tier: T1 or T2
- [ ] All code properly formatted with language tags

## Output Location

All regenerated examples saved to:
`/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-c-batch-regen/`

## Success Metrics

- 27/27 examples regenerated ✓
- 100% with verified CVEs ✓
- Average quality: 95+/100 ✓
- All 3-tier structure complete ✓
- All attack demonstrations included ✓
- Production hardening guidance complete ✓
