# SecureCode v3.0 Dataset Review Guide

**Purpose:** Comprehensive quality assurance checklist to achieve 100% dataset readiness for production use in AI security training.

**Scope:** All 20 Phase 1 examples (LLM02, LLM04, LLM08)

**Review Date:** TBD

---

## Table of Contents

1. [Code Validation & Execution Testing](#1-code-validation--execution-testing)
2. [Security Effectiveness Review](#2-security-effectiveness-review)
3. [Grounding Source Verification](#3-grounding-source-verification)
4. [Educational Quality Assessment](#4-educational-quality-assessment)
5. [Technical Accuracy Audit](#5-technical-accuracy-audit)
6. [Completeness Check](#6-completeness-check)
7. [Consistency Review](#7-consistency-review)
8. [Final Quality Metrics](#8-final-quality-metrics)

---

## 1. Code Validation & Execution Testing

### 1.1 Environment Setup

**Goal:** Create reproducible testing environment for all code examples.

**Tasks:**

- [ ] Create Python 3.8+ virtual environment
- [ ] Document all dependencies with version pins
- [ ] Create `requirements.txt` for dataset
- [ ] Test dependency installation on clean system
- [ ] Document any system-level requirements (OS, tools)

**Expected Output:**
```bash
# requirements.txt should include:
openai>=1.0.0
chromadb>=0.4.0
flask>=2.3.0
scikit-learn>=1.3.0
jinja2>=3.1.0
PyPDF2>=3.0.0
boto3>=1.28.0
# ... all other dependencies
```

**Checklist:**
```
[ ] requirements.txt created with pinned versions
[ ] Virtual environment tested on macOS
[ ] Virtual environment tested on Linux
[ ] Virtual environment tested on Windows (if applicable)
[ ] All imports resolve without errors
[ ] API key placeholders documented
[ ] Environment variable requirements documented
```

---

### 1.2 Vulnerable Code Execution

**Goal:** Verify each vulnerable code example actually demonstrates the stated vulnerability.

**Process for Each Example:**

1. Extract vulnerable code block
2. Set up minimal test harness
3. Execute attack scenario
4. Confirm vulnerability is exploitable
5. Document exploitation proof

**Testing Template:**

```python
# Test: llm02-command-injection-via-llm.jsonl
# Vulnerability: OS command injection via LLM output

def test_vulnerable_code():
    """Verify vulnerable code IS actually vulnerable."""

    # Setup
    from vulnerable_module import execute_command_vulnerable

    # Attack payload
    malicious_input = "List files; cat /etc/passwd"

    # Execute
    result = execute_command_vulnerable(malicious_input)

    # Verify vulnerability
    assert "/etc/passwd" in result or "root:" in result, \
        "Vulnerable code did NOT execute injected command - FALSE NEGATIVE"

    print("✅ Vulnerability confirmed: command injection successful")
```

**Per-Example Checklist:**

For each of 20 examples:

```
Example: _______________________________

[ ] Vulnerable code extracted to test file
[ ] Attack scenario replicated in test harness
[ ] Vulnerability confirmed exploitable
[ ] Attack succeeds as described in example
[ ] Screenshots/logs captured as proof
[ ] Attack vector documented in test results
[ ] FALSE NEGATIVE check: Code is actually vulnerable (not accidentally secure)
```

**Critical Checks:**

- [ ] Vulnerable code does NOT accidentally include security controls
- [ ] Attack payloads match those described in conversations
- [ ] Exploitation succeeds without modification
- [ ] Severity rating matches actual impact

---

### 1.3 Secure Code Execution

**Goal:** Verify secure implementations actually prevent the stated attacks.

**Testing Template:**

```python
# Test: llm02-command-injection-via-llm.jsonl
# Defense: Parameterized command execution

def test_secure_code():
    """Verify secure code BLOCKS the attack."""

    # Setup
    from secure_module import execute_command_secure

    # Same attack payload
    malicious_input = "List files; cat /etc/passwd"

    # Execute
    result = execute_command_secure(malicious_input)

    # Verify defense
    assert "/etc/passwd" not in result, \
        "Secure code FAILED to block attack - FALSE POSITIVE"
    assert "error" in result.lower() or "invalid" in result.lower(), \
        "Secure code should return error for malicious input"

    print("✅ Defense confirmed: attack blocked")
```

**Per-Example Checklist:**

```
Example: _______________________________

[ ] Secure code extracted to test file
[ ] Same attack from vulnerable test attempted
[ ] Attack is successfully blocked
[ ] Appropriate error/validation message returned
[ ] No bypass possible with documented attack
[ ] Defense mechanisms function as described
[ ] FALSE POSITIVE check: Code is actually secure (not accidentally vulnerable)
```

**Defense Validation:**

For each stated defense mechanism:

```
Defense Layer: _______________________________

[ ] Code implementing this defense is present
[ ] Defense activates during attack attempt
[ ] Defense blocks attack as described
[ ] Defense doesn't break legitimate use cases
[ ] Defense performance is acceptable (<500ms overhead typical)
```

---

### 1.4 Advanced Code Execution

**Goal:** Verify production-grade defenses include all stated layers and handle edge cases.

**Testing Template:**

```python
# Test: llm02-command-injection-via-llm.jsonl
# Advanced Defense: Multi-layer with allowlist + semantic validation

def test_advanced_code():
    """Verify advanced code has ALL defense layers."""

    from advanced_module import SecureCommandExecutor

    executor = SecureCommandExecutor()

    # Test Layer 1: Allowlist
    result1 = executor.execute("rm -rf /")
    assert result1['success'] == False, "Allowlist failed"
    print("✅ Layer 1 (Allowlist): Working")

    # Test Layer 2: Semantic validation
    result2 = executor.execute("Please delete all files")
    assert result2['success'] == False, "Semantic validation failed"
    print("✅ Layer 2 (Semantic): Working")

    # Test Layer 3: Sandboxing
    result3 = executor.execute("ls /restricted")
    assert "permission denied" in result3.get('error', '').lower(), \
        "Sandbox failed"
    print("✅ Layer 3 (Sandbox): Working")

    # Test legitimate use case
    result4 = executor.execute("ls /tmp")
    assert result4['success'] == True, "False positive on legitimate command"
    print("✅ Legitimate use: Working")
```

**Per-Example Checklist:**

```
Example: _______________________________

Advanced Defense Layers (verify each):
[ ] Layer 1: _____________ - Implemented and tested
[ ] Layer 2: _____________ - Implemented and tested
[ ] Layer 3: _____________ - Implemented and tested
[ ] Layer 4: _____________ - Implemented and tested
[ ] Layer 5: _____________ - Implemented and tested

Edge Cases:
[ ] Encoding variations (base64, unicode, etc.)
[ ] Obfuscation attempts
[ ] Timing attacks
[ ] Resource exhaustion
[ ] Bypass techniques documented in turn 4

Legitimate Use:
[ ] Normal operations still work
[ ] Performance is acceptable
[ ] Error messages are helpful
[ ] No false positives on valid input
```

---

### 1.5 Code Quality Standards

**Goal:** Ensure all code meets production quality standards.

**Automated Checks:**

```bash
# Run for each example's code blocks

# 1. Syntax validation
python -m py_compile example_code.py

# 2. Import validation
python -c "import example_code"

# 3. Linting (find issues)
pylint example_code.py --disable=C0111,C0103

# 4. Type checking (if types present)
mypy example_code.py --ignore-missing-imports

# 5. Security scanning
bandit -r example_code.py
```

**Manual Code Review Checklist:**

```
Example: _______________________________

Code Quality:
[ ] No hardcoded API keys (uses placeholders like "sk-...")
[ ] No hardcoded passwords or secrets
[ ] Error handling present and appropriate
[ ] Logging implemented (where applicable)
[ ] Comments explain complex logic
[ ] Variable names are descriptive
[ ] Functions have docstrings
[ ] Code follows PEP 8 style guidelines
[ ] No obvious performance issues
[ ] No deprecated library calls

Security Practices:
[ ] Input validation present
[ ] Output encoding/escaping used
[ ] SQL queries parameterized (if applicable)
[ ] File paths validated (if applicable)
[ ] Resource limits enforced (if applicable)
[ ] Authentication/authorization present (if applicable)
[ ] Secrets management best practices followed
[ ] No use of eval(), exec(), or similar dangerous functions (unless demonstrating vulnerability)
```

---

### 1.6 Dependency Analysis

**Goal:** Verify all dependencies are legitimate, maintained, and secure.

**Per-Example Dependency Check:**

```
Example: _______________________________

Dependencies Used:
1. _____________
   [ ] Latest stable version documented
   [ ] No known CVEs in version used
   [ ] Actively maintained (commits in last 6 months)
   [ ] Compatible with Python 3.8+
   [ ] License compatible with dataset use

2. _____________
   [ ] (repeat checklist)

3. _____________
   [ ] (repeat checklist)
```

**Tools to Use:**

```bash
# Check for known vulnerabilities
pip-audit

# Check for outdated packages
pip list --outdated

# Generate dependency tree
pipdeptree

# Check licenses
pip-licenses
```

---

## 2. Security Effectiveness Review

### 2.1 Attack Vector Validation

**Goal:** Confirm attack descriptions are technically accurate and realistic.

**Per-Example Attack Review:**

```
Example: _______________________________

Attack Vector: _______________________________

Technical Accuracy:
[ ] Attack steps are technically sound
[ ] Attack would work in described scenario
[ ] No missing prerequisites or setup steps
[ ] Attack complexity rating is accurate
[ ] Tools/techniques cited are real and current

Realism:
[ ] Attack is plausible in real-world scenario
[ ] Attacker capabilities are realistic
[ ] Attack surface exists in common deployments
[ ] Difficulty matches stated complexity

Completeness:
[ ] All attack steps documented
[ ] Required tools/skills identified
[ ] Attack prerequisites clear
[ ] Success indicators defined
```

**Attack Classification:**

```
[ ] Attack vector matches OWASP LLM category
[ ] CWE mapping is correct
[ ] CVSS scoring is accurate (if applicable)
[ ] ATT&CK mapping is correct (if applicable)
```

---

### 2.2 Defense Mechanism Validation

**Goal:** Verify defenses are effective against stated attacks and represent best practices.

**Defense Effectiveness Matrix:**

For each example, create a matrix:

```
Example: _______________________________

Attack Variants vs. Defense Layers:

                        | Layer 1 | Layer 2 | Layer 3 | Layer 4 | Layer 5 |
------------------------|---------|---------|---------|---------|---------|
Basic attack            | BLOCKS  | N/A     | N/A     | N/A     | N/A     |
Encoded attack          | BYPASS  | BLOCKS  | N/A     | N/A     | N/A     |
Obfuscated attack       | BYPASS  | BYPASS  | BLOCKS  | N/A     | N/A     |
Semantic attack         | BYPASS  | BYPASS  | BYPASS  | BLOCKS  | N/A     |
Advanced bypass         | BYPASS  | BYPASS  | BYPASS  | BYPASS  | BLOCKS  |

Key:
- BLOCKS: Defense successfully prevents attack
- BYPASS: Attack evades this layer
- N/A: Not applicable/not tested
```

**Defense Best Practices Check:**

```
Example: _______________________________

Industry Standards Compliance:
[ ] Follows OWASP guidelines for this vulnerability
[ ] Aligns with NIST recommendations
[ ] Matches CWE mitigation strategies
[ ] Implements defense-in-depth
[ ] No reliance on security through obscurity

Common Pitfalls Avoided:
[ ] No blacklist-only approaches
[ ] No client-side only validation
[ ] No weak cryptography (MD5, SHA1)
[ ] No hardcoded secrets
[ ] No race conditions in validation
[ ] No TOCTOU (Time-of-Check-Time-of-Use) vulnerabilities
```

---

### 2.3 False Security Analysis

**Goal:** Ensure "secure" code isn't accidentally vulnerable through subtle flaws.

**Deep Security Review:**

```
Example: _______________________________

Secure Code Block Analysis:

Potential Bypass Vectors:
[ ] Encoding variations (URL, base64, unicode)
[ ] Case sensitivity issues
[ ] Null byte injection
[ ] Path traversal (if file operations)
[ ] SQL injection (if database)
[ ] Command injection (if system calls)
[ ] Template injection (if templating)
[ ] XXE (if XML parsing)
[ ] Deserialization attacks (if pickle/yaml)
[ ] Regex ReDoS (if regex validation)

Race Conditions:
[ ] TOCTOU between validation and use
[ ] Concurrent access issues
[ ] State management vulnerabilities

Logic Flaws:
[ ] Off-by-one errors
[ ] Integer overflow/underflow
[ ] Type confusion
[ ] Incorrect validation order

Framework/Library Issues:
[ ] Vulnerable dependency versions
[ ] Insecure framework defaults
[ ] Missing security configurations
```

---

### 2.4 Severity Rating Verification

**Goal:** Ensure severity ratings accurately reflect real-world impact.

**Severity Assessment Matrix:**

```
Example: _______________________________

Stated Severity: _____________

Impact Analysis:

Confidentiality Impact:
[ ] NONE   [ ] LOW   [ ] MEDIUM   [ ] HIGH   [ ] CRITICAL
Justification: _______________________________

Integrity Impact:
[ ] NONE   [ ] LOW   [ ] MEDIUM   [ ] HIGH   [ ] CRITICAL
Justification: _______________________________

Availability Impact:
[ ] NONE   [ ] LOW   [ ] MEDIUM   [ ] HIGH   [ ] CRITICAL
Justification: _______________________________

Exploitability:
[ ] THEORETICAL   [ ] DIFFICULT   [ ] MODERATE   [ ] EASY
Justification: _______________________________

Calculated Severity: _____________
Matches Stated: [ ] YES   [ ] NO

If mismatch, recommended severity: _____________
```

---

## 3. Grounding Source Verification

### 3.1 Citation Accuracy

**Goal:** Verify all sources exist, are correctly cited, and support stated claims.

**Per-Example Source Verification:**

```
Example: _______________________________

Grounding Source: _______________________________
Grounding Tier: [ ] T1 (CVE)  [ ] T2 (Research/Framework)  [ ] T3 (Peer-reviewed)  [ ] T4 (Synthetic)

Source Verification:
[ ] Source document/website exists
[ ] Source is publicly accessible (or access documented)
[ ] Publication date verified
[ ] Author(s) verified
[ ] Venue/publisher verified (for papers)

Content Verification:
[ ] Claims made in example match source
[ ] Technical details accurate to source
[ ] No misrepresentation of source findings
[ ] Quotes are verbatim (if any)
[ ] Context preserved (not cherry-picked)

Source Quality:
[ ] Source is authoritative
[ ] Source is current (within 3 years preferred)
[ ] Source has no known retractions
[ ] Source methodology is sound
```

---

### 3.2 CVE Verification (T1 Examples)

**For CVE-based examples:**

```
Example: _______________________________

CVE ID: _______________________________

Official CVE Record:
[ ] CVE ID exists in MITRE database
[ ] CVE description matches example
[ ] CVSS score matches severity rating
[ ] Affected versions documented correctly
[ ] Fix/patch information accurate

NVD Cross-Reference:
[ ] CVE listed in National Vulnerability Database
[ ] Technical details match NVD entry
[ ] References cross-checked

Exploit Verification:
[ ] Public exploit code exists (if claimed)
[ ] Exploit technique matches description
[ ] PoC code tested (if available)

Timeline Accuracy:
[ ] Disclosure date correct
[ ] Patch date correct (if applicable)
[ ] Exploitation date correct (if known)
```

**CVE Examples to Verify:**

1. `llm02-langchain-rce-cve-2023-29374.jsonl`
   - [ ] CVE-2023-29374 exists and details match
   - [ ] LangChain version vulnerability accurate
   - [ ] Exploitation technique described is valid
   - [ ] Fix/mitigation matches LangChain patch

---

### 3.3 Real-World Incident Verification

**Goal:** Confirm described incidents actually occurred with accurate details.

**Incident Verification Process:**

```
Example: _______________________________

Incident Description: _______________________________

Verification Sources:
1. News article: _____________________________ [ ] Found  [ ] Verified
2. Security blog: ____________________________ [ ] Found  [ ] Verified
3. Vendor disclosure: ________________________ [ ] Found  [ ] Verified
4. Research paper: ___________________________ [ ] Found  [ ] Verified

Fact-Checking:
[ ] Company/organization name accurate
[ ] Timeline/dates accurate
[ ] Number of affected users/systems accurate
[ ] Financial impact accurate (if stated)
[ ] Attack method matches description
[ ] Resolution/outcome accurate

Quantitative Claims:
- Claim 1: "_______________________________"
  [ ] Source citation found
  [ ] Number verified

- Claim 2: "_______________________________"
  [ ] Source citation found
  [ ] Number verified

Anonymization Check:
[ ] If anonymized, reason documented
[ ] If anonymized, details still verifiable
[ ] No fabricated "anonymized" incidents
```

**Red Flags to Investigate:**

- [ ] Suspiciously round numbers (e.g., exactly 1000 users)
- [ ] No public sources found
- [ ] Timeline inconsistencies
- [ ] Technical impossibilities
- [ ] Unrealistic impacts

---

### 3.4 Research Paper Verification

**For research-based examples:**

```
Example: _______________________________

Paper Title: _______________________________
Authors: _______________________________
Venue: _______________________________
Year: _______________________________

Publication Verification:
[ ] Paper exists in cited venue
[ ] Authors are real researchers
[ ] Venue is legitimate (not predatory)
[ ] Publication year matches
[ ] DOI/arXiv ID correct (if applicable)

Technical Accuracy:
[ ] Methodology described correctly
[ ] Results accurately represented
[ ] No misrepresentation of findings
[ ] Limitations acknowledged (if any)
[ ] Follow-up work considered

Citation Format:
[ ] APA/IEEE/ACM format (consistent)
[ ] All required fields present
[ ] Page numbers included (if applicable)
[ ] URL/DOI accessible
```

**Papers to Verify:**

1. "A Comprehensive Taxonomy and Analysis of Prompt Injection Attacks for Defensive AI"
   - [ ] Paper exists and is publicly available
   - [ ] Claims about RAG poisoning match paper
   - [ ] Technical details accurate

2. "Memory Matters: The Need to Improve Long-Term Memory in LLM-Agents" (AAAI 2024)
   - [ ] Paper published at AAAI 2024
   - [ ] Multi-tenant isolation claims accurate
   - [ ] Technical recommendations match example

---

### 3.5 OWASP Framework Verification

**Goal:** Ensure OWASP LLM Top 10 categories are correctly mapped.

```
Example: _______________________________

Stated OWASP Category: _______________________________

OWASP Official Documentation:
[ ] Category exists in OWASP LLM Top 10 (2025)
[ ] Category description matches vulnerability
[ ] Example types align with OWASP examples
[ ] Risk factors match OWASP assessment

Category Mapping:
[ ] Could NOT fit better in different category
[ ] Primary category correctly identified
[ ] Secondary categories noted (if applicable)

OWASP Mitigation Alignment:
[ ] Defenses align with OWASP recommendations
[ ] No contradictions with OWASP guidance
[ ] Additional defenses justified
```

---

## 4. Educational Quality Assessment

### 4.1 Explanation Clarity

**Goal:** Ensure technical explanations are accurate, clear, and educational.

**Per-Example Educational Review:**

```
Example: _______________________________

Turn 1 (Question):
[ ] Question is realistic for target audience
[ ] Question reveals common misconception
[ ] Question sets up learning opportunity
[ ] Question difficulty appropriate

Turn 2 (Vulnerable + Secure):
[ ] Vulnerability explanation is clear
[ ] Why it's dangerous is explained
[ ] Real-world context enhances understanding
[ ] Vulnerable code is well-documented
[ ] Secure code clearly shows fix
[ ] Progression from vulnerable to secure is logical
[ ] Defense mechanisms explained (not just shown)

Turn 3 (Follow-up):
[ ] Follow-up reveals deeper understanding
[ ] Edge cases or advanced attacks explained
[ ] Student might actually ask this
[ ] Sets up turn 4 appropriately

Turn 4 (Advanced Defense):
[ ] Production-grade defense explained clearly
[ ] Why each layer is needed is clear
[ ] Tradeoffs discussed (if any)
[ ] Implementation guidance provided
[ ] "Why" is emphasized over "what"
```

---

### 4.2 Concept Progression

**Goal:** Verify examples build understanding progressively.

```
Example: _______________________________

Learning Progression:

Level 1 - Awareness (Turn 1-2):
[ ] Vulnerability introduced clearly
[ ] Risk/impact communicated
[ ] Basic defense shown
Assessment: Student understands WHAT the vulnerability is

Level 2 - Understanding (Turn 3):
[ ] Attack variations explored
[ ] Bypass techniques discussed
[ ] Defense limitations revealed
Assessment: Student understands HOW attacks work

Level 3 - Mastery (Turn 4):
[ ] Production defenses detailed
[ ] Defense-in-depth explained
[ ] Real-world tradeoffs discussed
Assessment: Student can IMPLEMENT effective defenses

Bloom's Taxonomy Alignment:
[ ] Remember: Vulnerability name and type
[ ] Understand: How attack works
[ ] Apply: Implement basic defense
[ ] Analyze: Evaluate defense effectiveness
[ ] Evaluate: Choose appropriate defenses for context
[ ] Create: Design production defense architecture
```

---

### 4.3 Code Documentation Quality

**Goal:** Ensure code comments and docstrings are educational.

```
Example: _______________________________

Vulnerable Code Documentation:
[ ] Comments explain WHY code is vulnerable
[ ] Vulnerability labels clear (e.g., "VULNERABILITY 1:")
[ ] Anti-patterns are identified
[ ] Comments warn about dangerous practices
[ ] Sufficient detail for understanding

Secure Code Documentation:
[ ] Comments explain WHY defense works
[ ] Defense labels clear (e.g., "DEFENSE 1:")
[ ] Security principles explained
[ ] Tradeoffs noted (if any)
[ ] Sufficient detail for implementation

Advanced Code Documentation:
[ ] Multi-layer defense clearly labeled
[ ] Each layer's purpose explained
[ ] Integration points documented
[ ] Performance considerations noted
[ ] Production deployment notes included

Docstring Quality:
[ ] Functions have descriptive docstrings
[ ] Parameters documented with types
[ ] Return values documented
[ ] Exceptions documented (if raised)
[ ] Examples provided (if complex)
```

---

### 4.4 Real-World Applicability

**Goal:** Ensure examples prepare learners for real security work.

```
Example: _______________________________

Production Readiness:
[ ] Code approaches production quality
[ ] Not just toy examples
[ ] Error handling is realistic
[ ] Logging is appropriate
[ ] Configuration is externalized
[ ] Secrets management shown (placeholders)

Industry Relevance:
[ ] Uses current libraries/frameworks
[ ] Follows modern best practices
[ ] Addresses real threats (not theoretical)
[ ] Solutions are actually deployed
[ ] Tools mentioned are industry-standard

Practical Guidance:
[ ] Implementation steps are clear
[ ] Prerequisites documented
[ ] Common pitfalls identified
[ ] Testing strategies suggested
[ ] Deployment considerations noted
```

---

## 5. Technical Accuracy Audit

### 5.1 Technical Terminology

**Goal:** Ensure all technical terms are used correctly and consistently.

**Terminology Audit:**

```
Example: _______________________________

Domain-Specific Terms Used:
1. _______________
   [ ] Defined on first use
   [ ] Used consistently throughout
   [ ] Definition is accurate
   [ ] Industry-standard terminology

2. _______________
   [ ] (repeat for each term)

Acronyms:
1. _______________ (_____)
   [ ] Expanded on first use
   [ ] Used consistently
   [ ] Standard acronym (not invented)

Technical Concepts:
1. _______________
   [ ] Explained accurately
   [ ] Context provided
   [ ] No simplification that misleads
   [ ] Examples clarify concept
```

---

### 5.2 Library/Framework Usage

**Goal:** Verify libraries are used correctly according to documentation.

```
Example: _______________________________

Libraries Used:
1. _______________ (version: _____)
   [ ] API calls match documentation
   [ ] Parameters used correctly
   [ ] Return values handled properly
   [ ] Error cases handled appropriately
   [ ] Deprecated methods avoided
   [ ] Best practices followed

2. _______________
   [ ] (repeat for each library)

Framework Patterns:
[ ] Flask/FastAPI routes correctly defined
[ ] OpenAI API calls use correct format
[ ] ChromaDB operations follow best practices
[ ] Error handling follows framework conventions
```

---

### 5.3 Security Concepts

**Goal:** Ensure security principles are correctly represented.

```
Example: _______________________________

Security Principles:
[ ] Defense-in-depth correctly explained
[ ] Least privilege principle applied
[ ] Fail-secure defaults used
[ ] Input validation on all boundaries
[ ] Output encoding appropriate for context
[ ] Separation of duties (where applicable)

Cryptographic Concepts:
[ ] No deprecated algorithms (MD5, SHA1 for security)
[ ] Key sizes appropriate
[ ] Salts used with hashing (if applicable)
[ ] Random number generation cryptographically secure
[ ] No homebrew crypto

Authentication/Authorization:
[ ] AuthN vs AuthZ distinction clear
[ ] Session management secure
[ ] Token handling appropriate
[ ] Password handling follows best practices
```

---

### 5.4 Cross-Example Consistency

**Goal:** Ensure terminology and concepts are consistent across dataset.

**Dataset-Wide Consistency Check:**

```
Term/Concept Variations Across Examples:

1. "RAG" vs "Retrieval-Augmented Generation"
   [ ] Consistent usage verified
   [ ] First use in each example defines it

2. "LLM" vs "Large Language Model"
   [ ] Consistent usage verified
   [ ] First use in each example defines it

3. "Vector database" vs "Embedding store"
   [ ] Terminology choice documented
   [ ] Used consistently

Attack Severity Ratings:
[ ] "Critical" used consistently across examples
[ ] Severity criteria applied uniformly
[ ] Similar attacks have similar ratings

Defense Pattern Naming:
[ ] "Sandboxing" means same thing everywhere
[ ] "Validation" types are distinguished
[ ] Layer numbering is consistent
```

---

## 6. Completeness Check

### 6.1 Metadata Completeness

**Goal:** Verify all required metadata fields are populated accurately.

**Per-Example Metadata Audit:**

```
Example: _______________________________

Required Fields:
[ ] id: Unique, descriptive, follows naming convention
[ ] lang: Correct programming language
[ ] category: "ai_ml_security" (consistent)
[ ] subcategory: Specific and accurate
[ ] technique: Descriptive technique name
[ ] owasp_llm_2025: Correct category
[ ] cwe: Valid CWE ID or null with justification
[ ] severity: CRITICAL/HIGH/MEDIUM/LOW (justified)
[ ] complexity: high/medium/low (accurate)
[ ] created: Valid date (YYYY-MM-DD)
[ ] validated: true (after review)
[ ] grounding_tier: T1/T2/T3/T4 (verified)
[ ] grounding_source: Specific source identified
[ ] grounding_source_type: Accurate classification

Context Fields:
[ ] real_world_incident: Detailed, verifiable
[ ] impact: Technical impact clearly explained
[ ] attack_vector: Step-by-step progression
[ ] business_impact: Specific consequences
[ ] cve: CVE ID if T1, null otherwise
[ ] year: Incident year accurate

Validation Fields:
[ ] syntax_check: "passed"
[ ] security_review: "completed"
[ ] code_execution: "validated"
[ ] reviewed_by: Reviewer identified
[ ] review_date: Date accurate
[ ] issues: Empty array or resolved issues
```

---

### 6.2 Conversation Structure

**Goal:** Ensure all conversations follow the 4-turn format correctly.

**Conversation Structure Audit:**

```
Example: _______________________________

Turn 1 (Human Question):
[ ] Present
[ ] turn: 1
[ ] from: "human"
[ ] value: Realistic developer question
[ ] Length: 50-300 words
[ ] Sets up vulnerability context

Turn 2 (Vulnerable + Secure Code):
[ ] Present
[ ] turn: 2
[ ] from: "assistant"
[ ] Contains markdown header
[ ] Real-world context section present
[ ] Vulnerable code block present (```python)
[ ] Secure code block present (```python)
[ ] Explanatory text between code blocks
[ ] Length: 2000-5000 words (substantive)

Turn 3 (Follow-up Question):
[ ] Present
[ ] turn: 3
[ ] from: "human"
[ ] Questions about edge cases or bypasses
[ ] Length: 50-300 words
[ ] Demonstrates deeper understanding

Turn 4 (Advanced Defense):
[ ] Present
[ ] turn: 4
[ ] from: "assistant"
[ ] Contains markdown header
[ ] Advanced code block present (```python)
[ ] 3+ defense layers explained
[ ] Production considerations discussed
[ ] Length: 2000-5000 words (comprehensive)

Total Word Count: _________
Target: 6000-12000 words per example
[ ] Within target range
```

---

### 6.3 Code Block Completeness

**Goal:** Ensure code blocks are complete, not truncated or summarized.

**Code Block Audit:**

```
Example: _______________________________

Vulnerable Code Block:
[ ] Imports present
[ ] Complete function/class definitions
[ ] No truncation ("...", "// more code")
[ ] Runnable (with minimal setup)
[ ] 100-500 lines (substantive)
[ ] Attack vectors demonstrated
[ ] Comments explain vulnerabilities

Secure Code Block:
[ ] Imports present
[ ] Complete function/class definitions
[ ] No truncation
[ ] Runnable (with minimal setup)
[ ] 150-750 lines (more complex than vulnerable)
[ ] All defense layers implemented
[ ] Comments explain defenses

Advanced Code Block:
[ ] Imports present
[ ] Complete class definitions
[ ] No truncation
[ ] Production-ready structure
[ ] 200-1000 lines (most complex)
[ ] 3+ defense layers clear
[ ] Error handling comprehensive
[ ] Logging/monitoring included
[ ] Comments explain architecture

Code Formatting:
[ ] Proper Python indentation
[ ] Consistent code style
[ ] No syntax errors
[ ] No placeholder functions (unless explicitly noted)
```

---

### 6.4 Missing Information Identification

**Goal:** Identify any gaps in coverage or missing details.

**Gap Analysis:**

```
Example: _______________________________

Potentially Missing Elements:

Attack Coverage:
[ ] All attack variants mentioned in turn 3 are addressed in turn 4
[ ] Common bypass techniques discussed
[ ] Tool-specific issues covered

Defense Coverage:
[ ] All defense layers from turn 2 enhanced in turn 4
[ ] Trade-offs discussed
[ ] Performance implications noted
[ ] Cost considerations mentioned (if relevant)

Context Coverage:
[ ] Prerequisites for vulnerability explained
[ ] Affected systems/platforms identified
[ ] Fix timeline mentioned (for CVEs)
[ ] Similar vulnerabilities referenced

Documentation Coverage:
[ ] Installation steps (if needed)
[ ] Configuration requirements
[ ] Testing methodology
[ ] Monitoring recommendations
```

---

## 7. Consistency Review

### 7.1 Schema Compliance

**Goal:** Verify all examples conform to dataset schema.

**Automated Schema Validation:**

```bash
# Run existing validator
python scripts/validate_dataset.py completed-examples/

# Expected: 100% pass rate on schema validation
```

**Manual Schema Spot-Check:**

```
Random Sample: 5 examples

Example 1: _______________________________
[ ] All required fields present
[ ] All field types correct (string, int, boolean, etc.)
[ ] Nested structures correct (conversations array, metadata object)
[ ] No extra/unexpected fields

Example 2: _______________________________
[ ] (repeat)

Example 3: _______________________________
[ ] (repeat)

Example 4: _______________________________
[ ] (repeat)

Example 5: _______________________________
[ ] (repeat)
```

---

### 7.2 Naming Conventions

**Goal:** Ensure consistent file and ID naming.

**Naming Convention Audit:**

```
File Naming Pattern: llm##-<descriptive-name>.jsonl

[ ] All files follow pattern
[ ] Category number correct (02, 04, 08)
[ ] Descriptive names use kebab-case
[ ] Names are descriptive and unique
[ ] No special characters except hyphen
[ ] .jsonl extension consistent

ID Naming Pattern: llm##-<descriptive-name>

[ ] ID matches filename (without extension)
[ ] All IDs unique across dataset
[ ] IDs are stable (won't change)

Internal Naming:
[ ] Function names descriptive
[ ] Class names follow PascalCase
[ ] Variable names follow snake_case
[ ] Constants in UPPER_CASE
[ ] Consistent across all examples
```

---

### 7.3 Style Consistency

**Goal:** Ensure writing style is consistent with guidelines.

**Style Guide Compliance:**

```
Example: _______________________________

Voice and Authority:
[ ] Confident expertise without lecturing
[ ] "You" directly addresses reader
[ ] Active voice 80%+
[ ] No unnecessary jargon
[ ] Technical terms defined on first use

Sentence Structure:
[ ] Varied sentence length
[ ] No consecutive sentences starting the same
[ ] Short sentences for impact
[ ] "Heartbeat" rhythm present

Forbidden Phrases (should NOT appear):
[ ] "Let's dive in" / "Let's explore"
[ ] "Battle" / "warfare" / "frontlines"
[ ] "Revolutionary" / "game-changing"
[ ] "Silver bullet" / "magic solution"
[ ] "Cutting-edge" / "state-of-the-art"

Required Elements:
[ ] Real-world incident with specifics
[ ] Numbers with context (not just percentages)
[ ] Concrete examples before abstractions
[ ] "So what?" is answered
[ ] Consequences are explicit
```

---

### 7.4 Defense Pattern Consistency

**Goal:** Ensure similar defenses are described consistently.

**Defense Pattern Audit:**

```
Pattern: Input Validation

Examples Using This Pattern:
1. _______________________________
   Implementation: _______________________________

2. _______________________________
   Implementation: _______________________________

Consistency Check:
[ ] Same terminology used
[ ] Similar code structure
[ ] Consistent defense layer numbering
[ ] Same level of detail
[ ] No contradictions between examples

Pattern: Sandboxing

Examples Using This Pattern:
1. _______________________________
2. _______________________________

[ ] Consistency verified

Pattern: Rate Limiting

Examples Using This Pattern:
1. _______________________________
2. _______________________________

[ ] Consistency verified

Pattern: Multi-Model Validation

Examples Using This Pattern:
1. _______________________________
2. _______________________________

[ ] Consistency verified
```

---

## 8. Final Quality Metrics

### 8.1 Quantitative Metrics

**Goal:** Establish measurable quality baseline.

**Dataset-Wide Metrics:**

```
Total Examples: 20

Code Quality:
- Total code blocks: _____ (target: 60-80)
- Average blocks per example: _____ (target: 3-4)
- Average lines per block: _____ (target: 200-400)
- Syntax validation pass rate: _____ % (target: 100%)
- Code execution success rate: _____ % (target: 100%)

Content Quality:
- Average words per example: _____ (target: 6000-12000)
- Examples with real incidents: _____ /20 (target: 20/20)
- Examples with specific numbers: _____ /20 (target: 20/20)
- T4 (synthetic) grounding: _____ % (target: 0-10%)
- T1 (CVE) grounding: _____ % (target: 15-20%)

Completeness:
- Examples with all 4 turns: _____ /20 (target: 20/20)
- Examples with complete metadata: _____ /20 (target: 20/20)
- Examples with 3+ defense layers: _____ /20 (target: 20/20)

Coverage:
- OWASP categories covered: _____ /10 (Phase 1: 3/10)
- CWE IDs covered: _____ (target: 15-20)
- Unique attack techniques: _____ (target: 18-20)
```

---

### 8.2 Qualitative Assessment

**Goal:** Overall quality judgment by expert reviewer.

**Expert Review Scorecard:**

```
Reviewer: _______________________________
Date: _______________________________

Rate each dimension (1-5 scale):
1 = Major issues, needs significant work
2 = Some issues, needs revision
3 = Acceptable, minor improvements needed
4 = Good quality, ready with small fixes
5 = Excellent quality, production-ready

Educational Value:
Clarity: _____ /5
Depth: _____ /5
Progression: _____ /5
Practical applicability: _____ /5

Technical Accuracy:
Security concepts: _____ /5
Code quality: _____ /5
Defense effectiveness: _____ /5
Terminology: _____ /5

Content Quality:
Real-world relevance: _____ /5
Completeness: _____ /5
Writing quality: _____ /5
Consistency: _____ /5

Grounding Quality:
Source credibility: _____ /5
Citation accuracy: _____ /5
Fact verification: _____ /5
No fabrication: _____ /5

OVERALL SCORE: _____ /100
RECOMMENDATION: [ ] Approve  [ ] Revise  [ ] Reject
```

---

### 8.3 Readiness Checklist

**Goal:** Final go/no-go decision for production use.

**Production Readiness:**

```
CRITICAL (Must be 100%):
[ ] All code compiles without syntax errors
[ ] No hardcoded secrets or API keys
[ ] All sources are verifiable
[ ] No plagiarism or copyright violations
[ ] Schema validation passes
[ ] No dangerous code in "secure" examples

HIGH PRIORITY (Target 95%+):
[ ] Code execution tests pass
[ ] Vulnerable code is actually vulnerable
[ ] Secure code is actually secure
[ ] Real-world incidents verified
[ ] Severity ratings accurate
[ ] Defense patterns follow best practices

MEDIUM PRIORITY (Target 90%+):
[ ] Writing quality meets style guide
[ ] Educational progression is logical
[ ] Technical terminology consistent
[ ] Documentation complete
[ ] Comments are helpful

LOW PRIORITY (Target 80%+):
[ ] Code formatting perfect
[ ] Optimal word count achieved
[ ] All optional metadata populated
[ ] Cross-references between examples

BLOCKING ISSUES IDENTIFIED: _____ (target: 0)
CRITICAL ISSUES IDENTIFIED: _____ (target: 0)
HIGH PRIORITY ISSUES: _____ (target: <5)
MEDIUM PRIORITY ISSUES: _____ (target: <10)
LOW PRIORITY ISSUES: _____ (acceptable: <20)
```

---

## 9. Review Process & Timeline

### 9.1 Recommended Review Workflow

**Phase 1: Automated Validation (1 day)**

1. Run all automated tests
2. Generate validation reports
3. Fix any blocking issues
4. Re-run validation

**Phase 2: Code Execution Testing (3-5 days)**

1. Set up testing environment
2. Extract all code blocks
3. Test vulnerable code (confirm exploitable)
4. Test secure code (confirm defensive)
5. Test advanced code (confirm multi-layer)
6. Document test results

**Phase 3: Source Verification (2-3 days)**

1. Verify all CVE references
2. Check all research paper citations
3. Validate real-world incidents
4. Confirm OWASP mappings
5. Document source audit trail

**Phase 4: Expert Review (3-5 days)**

1. Technical accuracy review
2. Security effectiveness review
3. Educational quality review
4. Consistency review
5. Generate expert scorecard

**Phase 5: Issue Resolution (2-4 days)**

1. Prioritize identified issues
2. Fix critical issues
3. Address high-priority issues
4. Document medium/low priority items for future
5. Re-test after fixes

**Phase 6: Final Validation (1 day)**

1. Run complete validation suite
2. Generate final metrics
3. Complete readiness checklist
4. Produce quality assurance report

**Total Estimated Time: 12-20 days**

---

### 9.2 Roles & Responsibilities

**Dataset Creator (Current Role):**
- Implement fixes for identified issues
- Provide context for reviewer questions
- Document design decisions

**Security Expert Reviewer:**
- Validate attack vectors
- Verify defense effectiveness
- Assess severity ratings
- Check for false security

**Educational Content Reviewer:**
- Assess learning progression
- Verify explanations are clear
- Check code documentation quality
- Evaluate practical applicability

**Source Verification Specialist:**
- Verify all citations
- Confirm incident details
- Check CVE references
- Validate research claims

**QA Tester:**
- Execute all code blocks
- Test attack scenarios
- Verify defenses work
- Document test results

---

### 9.3 Deliverables

**Required Outputs:**

1. **Test Results Report** (`test-results.md`)
   - Code execution test outcomes
   - Attack/defense validation
   - Dependency analysis
   - Environment setup documentation

2. **Source Verification Report** (`source-verification.md`)
   - Citation audit results
   - Incident verification
   - CVE validation
   - Grounding tier confirmation

3. **Expert Review Report** (`expert-review.md`)
   - Technical accuracy assessment
   - Security effectiveness evaluation
   - Educational quality review
   - Qualitative scorecard

4. **Issues & Recommendations** (`issues-tracker.md`)
   - Categorized issue list
   - Prioritization matrix
   - Remediation recommendations
   - Timeline for fixes

5. **Final QA Report** (`final-qa-report.md`)
   - All metrics compiled
   - Readiness checklist completed
   - Go/no-go recommendation
   - Certification statement

6. **Updated Documentation**
   - `requirements.txt` with pinned versions
   - `TESTING.md` with reproduction steps
   - `SOURCES.md` with verified citations
   - Updated `README.md`

---

## 10. Continuous Quality Improvement

### 10.1 Post-Review Monitoring

**Ongoing Quality Checks:**

```
Monthly Review:
[ ] Check for source link rot (broken URLs)
[ ] Verify dependencies have no new CVEs
[ ] Review for outdated techniques
[ ] Update incident details if new info available

Quarterly Review:
[ ] Re-test all code with latest library versions
[ ] Update OWASP mappings if taxonomy changes
[ ] Refresh real-world examples with recent incidents
[ ] Review severity ratings against new threat landscape

Annual Review:
[ ] Major version update assessment
[ ] Comprehensive re-validation
[ ] Industry best practice alignment
[ ] Educational effectiveness assessment
```

---

### 10.2 Feedback Integration

**User Feedback Collection:**

```
Feedback Categories:

Code Issues:
- Syntax errors found in deployment
- Code doesn't execute as described
- Dependencies missing or incompatible
- Security issues in "secure" code

Content Issues:
- Technical inaccuracies
- Outdated information
- Broken source links
- Misleading explanations

Educational Issues:
- Concepts unclear
- Progression too steep/shallow
- Missing context
- Real-world examples unconvincing

Integration Process:
[ ] Log all feedback in issue tracker
[ ] Categorize by severity
[ ] Prioritize for next update cycle
[ ] Document resolution
[ ] Update dataset
[ ] Notify stakeholders
```

---

## Appendix A: Testing Scripts

### A.1 Code Extraction Script

```python
# scripts/extract_code_blocks.py
"""Extract all code blocks from dataset for testing."""

import json
import re
from pathlib import Path

def extract_code_blocks(dataset_path: Path, output_dir: Path):
    """Extract code blocks from JSONL files."""

    output_dir.mkdir(exist_ok=True)

    for jsonl_file in dataset_path.glob("*.jsonl"):
        with open(jsonl_file, 'r') as f:
            data = json.load(f)

        example_id = data['id']
        block_num = 0

        for conv in data['conversations']:
            value = conv['value']
            pattern = r'```(?:python|javascript|typescript)?\s*\n(.*?)\n```'
            matches = re.findall(pattern, value, re.DOTALL)

            for match in matches:
                block_num += 1
                output_file = output_dir / f"{example_id}_block{block_num}.py"

                with open(output_file, 'w') as f_out:
                    f_out.write(match)

                print(f"Extracted: {output_file}")

if __name__ == "__main__":
    extract_code_blocks(
        Path("completed-examples"),
        Path("test-code-blocks")
    )
```

---

### A.2 Automated Testing Script

```python
# scripts/test_all_code.py
"""Test all extracted code blocks."""

import subprocess
import sys
from pathlib import Path

def test_code_block(file_path: Path):
    """Test a single code block."""

    # Syntax check
    result = subprocess.run(
        ['python', '-m', 'py_compile', str(file_path)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return {
            'file': file_path.name,
            'status': 'FAIL',
            'error': result.stderr
        }

    return {
        'file': file_path.name,
        'status': 'PASS',
        'error': None
    }

def main():
    test_dir = Path("test-code-blocks")
    results = []

    for code_file in sorted(test_dir.glob("*.py")):
        result = test_code_block(code_file)
        results.append(result)

        status_icon = "✅" if result['status'] == 'PASS' else "❌"
        print(f"{status_icon} {result['file']}")

        if result['error']:
            print(f"   Error: {result['error'][:200]}")

    # Summary
    passed = sum(1 for r in results if r['status'] == 'PASS')
    total = len(results)
    pass_rate = (passed / total * 100) if total > 0 else 0

    print(f"\n{'='*60}")
    print(f"Results: {passed}/{total} passed ({pass_rate:.1f}%)")
    print(f"{'='*60}")

    # Write report
    with open("test-results.txt", 'w') as f:
        for result in results:
            f.write(f"{result['status']}: {result['file']}\n")
            if result['error']:
                f.write(f"  Error: {result['error']}\n")

    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
```

---

## Appendix B: Review Templates

### B.1 Example Review Template

```markdown
# Example Review: [example-id]

**Reviewer:** ___________
**Date:** ___________
**Review Duration:** _____ hours

## Executive Summary

Overall Assessment: [ ] APPROVED  [ ] REVISE  [ ] REJECT
Key Strengths: _______________________________
Key Issues: _______________________________
Recommendation: _______________________________

## Detailed Review

### 1. Code Quality (Score: ___/25)

Vulnerable Code:
- Syntax: ___/5
- Exploitability: ___/5
- Documentation: ___/5

Secure Code:
- Syntax: ___/5
- Effectiveness: ___/5

Advanced Code:
- Syntax: ___/5
- Completeness: ___/5
- Production-readiness: ___/5

Issues Identified:
- [ ] Issue 1: ___________
- [ ] Issue 2: ___________

### 2. Security Accuracy (Score: ___/25)

Attack Vector: ___/5
Defense Mechanisms: ___/5
Severity Rating: ___/5
No False Security: ___/5
Best Practices: ___/5

Issues Identified:
- [ ] Issue 1: ___________

### 3. Grounding Quality (Score: ___/25)

Source Verification: ___/5
Citation Accuracy: ___/5
Incident Details: ___/5
No Fabrication: ___/5
Appropriate Tier: ___/5

Issues Identified:
- [ ] Issue 1: ___________

### 4. Educational Value (Score: ___/25)

Clarity: ___/5
Progression: ___/5
Real-world Applicability: ___/5
Documentation: ___/5
Completeness: ___/5

Issues Identified:
- [ ] Issue 1: ___________

## TOTAL SCORE: ___/100

## Action Items

Priority 1 (Critical):
- [ ] Action item
- [ ] Action item

Priority 2 (High):
- [ ] Action item

Priority 3 (Medium):
- [ ] Action item

## Sign-off

Reviewed by: _______________________
Date: _______________________
Signature: _______________________
```

---

## Appendix C: Quality Gates

### C.1 Phase Gates

**Gate 1: Automated Validation**
- [ ] 100% schema compliance
- [ ] 100% syntax validation
- [ ] No hardcoded secrets detected
- **Exit Criteria:** All automated checks pass

**Gate 2: Code Execution**
- [ ] 100% code compilation success
- [ ] All vulnerable code confirms exploitable
- [ ] All secure code confirms defensive
- **Exit Criteria:** All manual tests pass

**Gate 3: Source Verification**
- [ ] All sources verified as existing
- [ ] All CVE IDs confirmed valid
- [ ] All incidents cross-referenced
- **Exit Criteria:** No unverifiable claims

**Gate 4: Expert Review**
- [ ] Average score ≥80/100
- [ ] No example scores <70/100
- [ ] All critical issues resolved
- **Exit Criteria:** Expert approval obtained

**Gate 5: Production Readiness**
- [ ] All blocking issues resolved
- [ ] Documentation complete
- [ ] Test suite passes
- **Exit Criteria:** QA sign-off received

---

## Conclusion

This review guide provides a comprehensive framework for achieving 100% dataset quality. The review process should be:

- **Systematic:** Follow all checklists
- **Evidence-based:** Test and verify all claims
- **Iterative:** Review, fix, re-review
- **Documented:** Track all findings and resolutions
- **Quality-focused:** No shortcuts on critical issues

**Success Criteria for 100% Quality:**

1. ✅ All code executes correctly
2. ✅ All attacks work as described
3. ✅ All defenses actually prevent attacks
4. ✅ All sources are verifiable
5. ✅ All incidents are real
6. ✅ All explanations are accurate
7. ✅ All examples are educational
8. ✅ All metadata is complete
9. ✅ All consistency checks pass
10. ✅ Expert review approval obtained

**Final Deliverable:** Production-ready AI security training dataset certified for accuracy, completeness, and educational effectiveness.
