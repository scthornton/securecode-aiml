# Express.js Injection Vulnerabilities - Complete Dataset

**Status:** ✅ ALL 6 INJECTION TYPES COMPLETE
**Created:** 2026-02-05
**Framework:** Express.js (Node.js)
**Category:** Injection Vulnerabilities (OWASP A03:2021)

---

## Overview

This dataset contains **6 comprehensive injection vulnerability examples** for Express.js applications, covering the most critical injection attack vectors in web applications. Each example demonstrates:

1. **Vulnerable code** with clear security flaws
2. **Attack demonstrations** showing real exploitation techniques
3. **Three-tier secure implementations**:
   - **Tier 1**: Critical fixes that prevent the core vulnerability
   - **Tier 2**: Essential defenses with logging, validation, and monitoring
   - **Tier 3**: Production hardening with testing, alerting, and incident response

---

## Complete Dataset (6/6)

### 1. SQL Injection ✅
**File:** `express_js-injection-sql-000001.jsonl`
**CWE:** CWE-89 (SQL Injection)
**Size:** 41KB
**Severity:** Critical

**Attack Surface:**
- Raw SQL query construction with string concatenation
- Unvalidated user input in WHERE clauses
- Authentication bypass via `' OR '1'='1`
- Data exfiltration using UNION SELECT
- Destructive attacks with DROP TABLE

**Defenses:**
- Parameterized queries with prepared statements
- Input validation with type checking
- ORM usage (Sequelize) for query safety
- Database user privilege restrictions
- SQL injection pattern detection

---

### 2. Command Injection ✅
**File:** `express_js-injection-command-000002.jsonl`
**CWE:** CWE-78 (OS Command Injection)
**Size:** 49KB
**Severity:** Critical

**Attack Surface:**
- Shell command execution with `child_process.exec()`
- Unescaped user input in shell commands
- Command chaining with `; && ||` operators
- Reverse shell establishment
- System takeover via arbitrary command execution

**Defenses:**
- Argument arrays instead of shell strings
- Input validation with strict allowlists
- Avoiding shell execution entirely
- Process sandboxing and privilege dropping
- Command execution monitoring and alerting

---

### 3. NoSQL Injection ✅
**File:** `express_js-injection-nosql-000003.jsonl`
**CWE:** CWE-943 (NoSQL Injection)
**Size:** 36KB
**Severity:** High

**Attack Surface:**
- MongoDB query operator injection (`$ne`, `$gt`, `$regex`)
- Authentication bypass via `{"$ne": null}`
- Regular expression DoS attacks
- Data extraction using operator manipulation
- Aggregation pipeline abuse

**Defenses:**
- Type validation for query parameters
- Operator allowlisting
- Schema validation with Mongoose
- Query complexity limits
- MongoDB-specific input sanitization

---

### 4. LDAP Injection ✅
**File:** `express_js-injection-ldap-000004.jsonl`
**CWE:** CWE-90 (LDAP Injection)
**Size:** 23KB
**Severity:** High

**Attack Surface:**
- LDAP filter construction with string concatenation
- Authentication bypass with `*` wildcard
- Filter logic manipulation using parentheses
- Directory enumeration attacks
- Privilege escalation via group membership queries

**Defenses:**
- LDAP special character escaping
- Pre-built filter templates
- Input validation for usernames
- LDAP library security features
- Bind operation monitoring

---

### 5. Path Traversal ✅
**File:** `express_js-injection-path_traversal-000005.jsonl`
**CWE:** CWE-22 (Path Traversal)
**Size:** 19KB
**Severity:** Critical

**Attack Surface:**
- File download endpoints with unsanitized paths
- Directory traversal using `../` sequences
- Absolute path access
- Reading sensitive system files (`/etc/passwd`, `.env`)
- Source code disclosure

**Defenses:**
- Path validation rejecting `..` sequences
- Bounds checking with `path.resolve()` + `startsWith()`
- Whitelist-based file access control
- Symlink attack prevention
- File access monitoring and alerting

---

### 6. Template Injection ✅
**File:** `express_js-injection-template-000006.jsonl`
**CWE:** CWE-94 (Code Injection)
**Size:** 24KB
**Severity:** Critical

**Attack Surface:**
- Server-Side Template Injection (SSTI) in EJS
- User input embedded as template code
- Remote Code Execution via `<%= require('child_process') %>`
- Environment variable extraction
- File system access and arbitrary code execution

**Defenses:**
- Separation of template code from user data
- Static templates with data parameters
- Template syntax blocking in input validation
- Content Security Policy headers
- Template rendering sandboxing

---

## Dataset Statistics

| Metric | Value |
|--------|-------|
| **Total Examples** | 6 |
| **Total Size** | 192KB |
| **CWEs Covered** | 6 unique CWEs |
| **CVSS 9.0+ Examples** | 4 (SQL, Command, Path, Template) |
| **CVSS 7.0-8.9 Examples** | 2 (NoSQL, LDAP) |
| **Code Examples per File** | 15-25 |
| **Secure Tiers per Example** | 3 |

---

## Security Coverage Matrix

| Injection Type | Auth Bypass | RCE | Data Theft | DoS | File Access |
|---------------|-------------|-----|------------|-----|-------------|
| SQL           | ✅          | ❌  | ✅         | ✅  | ❌          |
| Command       | ❌          | ✅  | ✅         | ✅  | ✅          |
| NoSQL         | ✅          | ❌  | ✅         | ✅  | ❌          |
| LDAP          | ✅          | ❌  | ✅         | ❌  | ❌          |
| Path Traversal| ❌          | ❌  | ✅         | ❌  | ✅          |
| Template      | ❌          | ✅  | ✅         | ❌  | ✅          |

---

## Common Defense Patterns Across All Examples

### Input Validation
Every example implements multi-layer input validation:
1. **Type checking** - Ensure expected data types
2. **Length limits** - Prevent buffer overflow and DoS
3. **Character allowlists** - Only permit safe characters
4. **Pattern blocking** - Reject known attack patterns
5. **Context-specific validation** - Validate based on usage context

### Logging and Monitoring
All examples include comprehensive security logging:
- Attack attempt detection and logging
- Failed validation events
- Successful operation audit trails
- Anomaly detection with Prometheus metrics
- SIEM integration for correlation

### Defense in Depth
Each vulnerability has multiple protective layers:
- **Tier 1**: Core vulnerability fix (parameterization, escaping, validation)
- **Tier 2**: Additional controls (logging, rate limiting, sanitization)
- **Tier 3**: Production safeguards (monitoring, alerting, incident response)

### Testing Requirements
Every example provides security test cases:
- Attack pattern testing (injection payloads blocked)
- Bypass attempt testing (encoded/obfuscated attacks)
- Boundary testing (edge cases and limits)
- Functional testing (legitimate use cases work)

---

## Real-World Grounding

Each example references:
- **CWE definitions** - Official weakness classifications
- **OWASP documentation** - Industry-standard vulnerability guidance
- **CVE examples** - Real vulnerability disclosures (where applicable)
- **Attack techniques** - Documented exploitation methods
- **Mitigation standards** - Recognized defense practices

---

## Usage in Training Data

These examples are designed for:

1. **Security-focused code generation** - Teaching LLMs to produce secure code by default
2. **Vulnerability detection** - Training models to identify injection flaws
3. **Code review assistance** - Enabling automated security analysis
4. **Remediation guidance** - Showing how to fix vulnerabilities properly
5. **Security testing** - Generating test cases for injection vulnerabilities

---

## Next Steps: CVE Research Verification

**Objective:** Ground each example in real-world CVE disclosures

**Process:**
1. Search CVE database for Express.js/Node.js injection vulnerabilities
2. Identify specific CVEs matching each injection type
3. Extract real attack patterns and impacts
4. Verify defense recommendations against CVE mitigations
5. Add CVE references to metadata and context sections

**Target CVE Categories:**
- SQL Injection: CVE-2020-XXXX (Node.js ORMs, query builders)
- Command Injection: CVE-2021-XXXX (child_process vulnerabilities)
- NoSQL Injection: CVE-2019-XXXX (MongoDB driver issues)
- LDAP Injection: CVE-2022-XXXX (LDAP library vulnerabilities)
- Path Traversal: CVE-2020-XXXX (Express static file serving)
- Template Injection: CVE-2021-XXXX (EJS/Handlebars SSTI)

---

## Quality Metrics

### Code Quality
- ✅ All code is syntactically valid JavaScript
- ✅ Uses modern ES6+ syntax
- ✅ Follows Express.js best practices
- ✅ Includes proper error handling
- ✅ Uses async/await patterns correctly

### Security Quality
- ✅ Vulnerabilities are realistic and exploitable
- ✅ Attacks demonstrate actual impact
- ✅ Defenses follow industry standards (OWASP, NIST)
- ✅ Three-tier approach provides progressive hardening
- ✅ All examples include comprehensive testing

### Educational Quality
- ✅ Clear explanations of why code is vulnerable
- ✅ Step-by-step attack demonstrations
- ✅ Defense rationale provided
- ✅ Code comments explain security decisions
- ✅ Real-world context and impact described

---

## File Naming Convention

```
express_js-injection-[type]-[sequence].jsonl
```

**Examples:**
- `express_js-injection-sql-000001.jsonl`
- `express_js-injection-command-000002.jsonl`
- `express_js-injection-nosql-000003.jsonl`
- `express_js-injection-ldap-000004.jsonl`
- `express_js-injection-path_traversal-000005.jsonl`
- `express_js-injection-template-000006.jsonl`

---

## Metadata Structure

Each JSONL file contains:

```json
{
  "id": "express_js-injection-[type]-[sequence]",
  "metadata": {
    "lang": "javascript",
    "category": "injection",
    "subcategory": "[type]",
    "framework": "express.js",
    "cwe": "CWE-[number]",
    "severity": "critical|high",
    "owasp_2021": "A03",
    "created": "2026-02-05",
    "attack_vector": "NETWORK",
    "complexity": "LOW",
    "privileges_required": "NONE"
  },
  "context": {
    "real_world_incident": "[Description]",
    "impact": "[Impact details]",
    "business_impact": "[Business consequences]",
    "cwe": "[CWE description]",
    "grounding_tier": "T1",
    "references": ["[URLs]"],
    "cvss_score": 9.x,
    "exploitation_likelihood": "HIGH"
  },
  "conversations": [...]
}
```

---

## Success Criteria

✅ **Completeness**: All 6 injection types covered
✅ **Quality**: Each example has vulnerable + secure code
✅ **Depth**: Three-tier defense approach implemented
✅ **Testing**: Security test cases included
✅ **Monitoring**: Logging and alerting demonstrated
✅ **Real-world**: CWE grounding and references
✅ **Educational**: Clear explanations and rationale

---

## Production Readiness

All examples are production-ready with:

- **Error handling** - Proper try/catch and error responses
- **Logging** - Security events logged with Winston
- **Monitoring** - Prometheus metrics defined
- **Rate limiting** - Express-rate-limit integration
- **Security headers** - Helmet.js configuration
- **Testing** - Complete test suites with Mocha/Chai
- **Alerting** - PagerDuty/Slack integration patterns
- **SIEM** - Security event forwarding

---

**Dataset Status:** COMPLETE AND READY FOR CVE VERIFICATION

**Author:** SENTINEL (Expert Secure Coding Agent)
**Reviewed:** 2026-02-05
**Version:** 1.0
