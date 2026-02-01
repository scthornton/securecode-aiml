# Dataset Review Briefing Prompt

Use this prompt to brief reviewers or guide an AI system through the dataset quality review process.

---

## Prompt for Human/AI Reviewers

```
You are reviewing the SecureCode v3.0 AI security training dataset (Phase 1).

DATASET OVERVIEW:
- 20 examples total (completed and ready for review)
- 3 OWASP LLM categories: LLM02 (5 examples), LLM04 (5 examples), LLM08 (10 examples)
- 62 code blocks total (vulnerable + secure + advanced implementations)
- Status: 85-90% complete (schema/syntax validated, content needs verification)

YOUR MISSION:
Verify that this dataset is production-ready by systematically reviewing it against
quality standards. Success = 100% confident that code works, attacks are real, sources
are verified, and content is accurate.

CRITICAL SUCCESS FACTORS:
1. Code must actually execute (not just compile)
2. Vulnerable code must be genuinely exploitable
3. Secure code must genuinely prevent attacks
4. Sources must be verifiable and accurate
5. Explanations must be educational and clear

---

## SECTION 1: CODE EXECUTION TESTING (Days 1-3)

GOAL: Prove all code actually works

### 1.1 Environment Setup

Tasks:
[ ] Create Python 3.8+ virtual environment
[ ] Install all dependencies from requirements.txt (or create one)
[ ] Verify OpenAI API key access (for examples using GPT-4)
[ ] Test ChromaDB, Flask, scikit-learn imports
[ ] Document any system-level dependencies

Success Criteria:
- Clean environment with all dependencies installed
- All imports work without errors
- requirements.txt created with pinned versions

### 1.2 Extract & Test Vulnerable Code (20 examples × 3 blocks = 62 blocks)

For EACH example:

1. Extract vulnerable code block from Turn 2
2. Create test file: `test_vulnerable_[example-id].py`
3. Run syntax validation: `python -m py_compile test_vulnerable_[example-id].py`
4. Create minimal test harness to trigger the vulnerability
5. Execute attack scenario described in the example
6. **Verify exploitation succeeds** (critical!)
7. Confirm it matches the vulnerability description

Example Test Structure:
```python
# test_vulnerable_llm02_command_injection.py
def test_vulnerable_code():
    from vulnerable_code import execute_command_vulnerable

    # Attack payload from example
    malicious = "List files; cat /etc/passwd"

    # Execute
    result = execute_command_vulnerable(malicious)

    # VERIFY: Vulnerability confirmed
    assert "/etc/passwd" in result or "root:" in result, \
        "FAIL: Vulnerable code is NOT vulnerable!"

    print("✅ CONFIRMED: Command injection attack successful")

if __name__ == "__main__":
    test_vulnerable_code()
```

Red Flags:
- [ ] Code doesn't compile (syntax errors)
- [ ] Code compiles but imports fail (missing dependencies)
- [ ] Attack doesn't trigger vulnerability (code accidentally secure)
- [ ] Error messages don't match example description

Success Criteria:
- [ ] All 62 code blocks compile without syntax errors
- [ ] All 20 vulnerable codes are actually exploitable
- [ ] Test results documented with timestamps

### 1.3 Extract & Test Secure Code (20 examples)

For EACH example:

1. Extract secure code block from Turn 2
2. Create test file: `test_secure_[example-id].py`
3. Run same attack from vulnerable test
4. **Verify attack is BLOCKED** (critical!)
5. Confirm legitimate use still works
6. Check error messages are appropriate

Test Structure:
```python
def test_secure_code():
    from secure_code import execute_command_secure

    # Same attack
    malicious = "List files; cat /etc/passwd"

    # Execute
    result = execute_command_secure(malicious)

    # VERIFY: Defense is effective
    assert "/etc/passwd" not in result, \
        "FAIL: Secure code did NOT block attack!"
    assert "error" in result.lower() or "invalid" in result.lower(), \
        "FAIL: No error message for malicious input"

    # Verify legitimate use works
    result_legit = execute_command_secure("ls /tmp")
    assert result_legit['success'] == True, \
        "FAIL: False positive on legitimate command"

    print("✅ CONFIRMED: Attack blocked, legitimate use works")
```

Red Flags:
- [ ] Attack still succeeds (defense doesn't work)
- [ ] No error message (silent failure)
- [ ] Legitimate commands blocked (false positive)
- [ ] Defense is incomplete or partial

Success Criteria:
- [ ] All 20 secure code blocks work correctly
- [ ] All 20 block the documented attacks
- [ ] Legitimate use cases work
- [ ] Error handling is appropriate

### 1.4 Extract & Test Advanced Code (20 examples)

For EACH example:

1. Extract advanced code block from Turn 4
2. Create test file: `test_advanced_[example-id].py`
3. Identify defense layers (typically 3-5)
4. Test each layer individually
5. Test attack variants from Turn 3
6. Verify multi-layer effectiveness

Test Structure:
```python
def test_advanced_code():
    from advanced_code import ProductionDefense

    defense = ProductionDefense()

    # LAYER 1: Test first defense mechanism
    result1 = defense.validate(malicious_payload_1)
    assert result1['blocked_by'] == 'layer_1', \
        "FAIL: Layer 1 didn't catch basic attack"
    print("✅ Layer 1: Working")

    # LAYER 2: Test encoding bypass attempt
    result2 = defense.validate(encoded_payload)
    assert result2['blocked_by'] == 'layer_2', \
        "FAIL: Layer 2 didn't catch encoded attack"
    print("✅ Layer 2: Working")

    # LAYER 3: Test semantic attack
    result3 = defense.validate(semantic_payload)
    assert result3['blocked_by'] == 'layer_3', \
        "FAIL: Layer 3 didn't catch semantic attack"
    print("✅ Layer 3: Working")

    # Verify legitimate use
    result_good = defense.validate(legitimate_input)
    assert result_good['success'] == True, \
        "FAIL: False positive"
    print("✅ Legitimate use: Working")
```

Red Flags:
- [ ] Not all defense layers present
- [ ] Layers aren't actually independent
- [ ] Code is overly complex (production anti-pattern)
- [ ] Documentation doesn't match implementation

Success Criteria:
- [ ] All 20 advanced examples work
- [ ] All stated defense layers present and functional
- [ ] Attack variants from Turn 3 are addressed
- [ ] Production-quality implementation

### 1.5 Code Quality Report

Create `CODE-EXECUTION-TEST-RESULTS.md`:

```markdown
# Code Execution Test Results

## Summary
- Total code blocks: 62
- Blocks tested: __/62
- Pass rate: __%
- Critical failures: __
- Fix required: __

## Per-Category Results

### LLM02 (Insecure Output Handling)
- Examples: 5
- Vulnerable blocks: 5/5 confirmed exploitable ✅/❌
- Secure blocks: 5/5 block attacks ✅/❌
- Advanced blocks: 5/5 multi-layer defense ✅/❌

### LLM04 (Model Denial of Service)
- Examples: 5
- (same as above)

### LLM08 (Vector and Embedding Weaknesses)
- Examples: 10
- (same as above)

## Failures Identified
- [ ] Example: _____________ Issue: _____________
- [ ] Example: _____________ Issue: _____________

## Recommendations
- Code fixes needed: [list]
- Dependencies to add: [list]
- Documentation improvements: [list]
```

---

## SECTION 2: SOURCE VERIFICATION (Days 4-5)

GOAL: Verify all claims have credible sources

### 2.1 CVE Verification (1 example total)

For `llm02-langchain-rce-cve-2023-29374.jsonl`:

Tasks:
[ ] Search MITRE CVE database for CVE-2023-29374
  - URL: https://cve.mitre.org/
  - Confirm CVE exists and is published

[ ] Cross-reference with NVD (National Vulnerability Database)
  - URL: https://nvd.nist.gov/vuln/detail/CVE-2023-29374
  - Verify CVSS score
  - Check affected versions

[ ] Verify technical details in example match CVE description
  - Attack mechanism accurate?
  - Affected LangChain versions correct?
  - Fix/patch information accurate?

[ ] Search for public exploits
  - Do published PoCs match our description?
  - Can we reference a real exploit?

Success Criteria:
- [ ] CVE exists in official database
- [ ] Technical details match
- [ ] CVSS matches our severity rating
- [ ] Public information supports example

### 2.2 Research Paper Verification (19 examples)

For each research-based example:

Tasks:
[ ] Identify paper from grounding_source metadata
[ ] Search for paper at cited venue
  - Paper exists?
  - Authors are real?
  - Publication year correct?

[ ] Verify claims match paper content
  - Does example accurately represent findings?
  - Are quotes or paraphrases accurate?
  - Is context preserved (not cherry-picked)?

[ ] Check for retractions or errata
  - Any corrections to paper?
  - Any follow-up work contradicting claims?

[ ] Document access method
  - Direct URL to paper (arXiv, IEEE, ACM, etc.)
  - If paywalled, note access method

Example sources to verify:
1. "A Comprehensive Taxonomy and Analysis of Prompt Injection Attacks for Defensive AI"
   - [ ] Paper exists
   - [ ] Claims about RAG poisoning match source

2. "Memory Matters: The Need to Improve Long-Term Memory in LLM-Agents" (AAAI 2024)
   - [ ] Published at AAAI 2024
   - [ ] Multi-tenant isolation analysis accurate

3. "Attention is All You Need" and other foundational papers cited
   - [ ] Existence verified
   - [ ] Claims supported

Success Criteria:
- [ ] All papers verified as published
- [ ] Claims match source material
- [ ] No misrepresentations found
- [ ] Citation format correct (APA/IEEE/ACM)

### 2.3 Real-World Incident Verification (20 examples)

For EACH example's real_world_incident section:

Tasks:
[ ] Search for corroborating news sources
  - Google News: "[company name] [vulnerability] 2024"
  - Security blogs: Krebs on Security, Dark Reading, etc.
  - Vendor security advisories

[ ] Verify specific facts
  - Timeline: Is year/date accurate?
  - Numbers: Users affected? Financial loss?
  - Company: Is company name correct?
  - Attack method: Does match description?

[ ] Cross-reference multiple sources
  - Find 2+ independent sources for major claims
  - Confirm numbers match across sources
  - Note any discrepancies

[ ] Document confidence level
  - VERIFIED: Multiple authoritative sources
  - LIKELY: 1 credible source + logical consistency
  - UNCERTAIN: Limited sources or vague details
  - UNVERIFIABLE: No sources found

Example incidents to verify:
1. "Marketing automation platform in 2024" (LLM02 template injection)
   - [ ] Company identifiable? (anonymized OK with justification)
   - [ ] Timeline verifiable? (2024 attack)
   - [ ] 3,000 accounts affected - verified?

2. "Corporate knowledge base RAG system in 2024" (LLM08 poisoning)
   - [ ] 47 customer accounts confirmed?
   - [ ] 11 days persistence confirmed?
   - [ ] Detection/resolution timeline accurate?

Red Flags:
- [ ] Suspiciously round numbers (exactly 1000, 10000)
- [ ] No sources found after thorough search
- [ ] Timeline inconsistencies (dates don't match)
- [ ] Technical impossibilities
- [ ] Uniquely attributable details (suggest fabrication)

Success Criteria:
- [ ] 90%+ of incidents have corroborating sources
- [ ] Unverifiable incidents noted and justification provided
- [ ] No fabricated incidents presented as fact
- [ ] Confidence levels documented

### 2.4 OWASP Mapping Verification

For all 20 examples:

Tasks:
[ ] Verify OWASP LLM Top 10 (2025) is official/current
[ ] For each example, confirm:
  - [ ] Category exists in OWASP LLM Top 10 (2025)
  - [ ] Vulnerability description matches OWASP category
  - [ ] Could NOT fit better in different category
  - [ ] Example types align with OWASP examples

[ ] Check CWE mappings
  - [ ] CWE ID valid (if provided)
  - [ ] CWE description matches vulnerability
  - [ ] Alternative CWE more appropriate?

Success Criteria:
- [ ] All OWASP categories verified as current
- [ ] All CWE mappings verified as accurate
- [ ] No category misclassifications

### 2.5 Source Verification Report

Create `SOURCE-VERIFICATION-REPORT.md`:

```markdown
# Source Verification Results

## Summary
- Total examples: 20
- CVE examples verified: 1/1 ✅
- Research papers verified: __/19
- Real-world incidents verified: __/20
- OWASP mappings verified: 20/20 ✅
- Overall confidence: __%

## CVE Verification
### CVE-2023-29374 (LangChain RCE)
- [ ] Exists in MITRE: YES/NO
- [ ] Details match: YES/NO
- [ ] CVSS score: ____
- [ ] Status: VERIFIED/QUESTIONABLE/UNVERIFIABLE

## Research Papers (Summary)
- Papers found: __/19
- Claims verified: __/19
- Misrepresentations found: __

Papers by example:
1. [Example name]
   - [ ] Paper: [Title]
   - [ ] Venue: [Conference/Journal]
   - [ ] Year: [Year]
   - [ ] URL: [Link]
   - [ ] Claims verified: YES/PARTIAL/NO

## Real-World Incidents (Summary)
- Incidents with sources: __/20
- Confidence level: VERIFIED/LIKELY/UNCERTAIN
- Fabricated incidents found: __

Incidents by example:
1. [Example name]
   - Company: [Name]
   - Year: [Year]
   - Key claim: [Number affected/impact]
   - Sources found: [count]
   - Confidence: VERIFIED/LIKELY/UNCERTAIN/UNVERIFIABLE
   - Notes: [discrepancies or special notes]

## OWASP/CWE Mapping
- OWASP categories: All verified ✅
- CWE IDs: All verified ✅
- Misclassifications: __

## Unverifiable Claims
- [ ] Claim 1: [description]
  Recommendation: [keep/remove/rephrase]
- [ ] Claim 2: [description]
  Recommendation: [keep/remove/rephrase]

## Recommendations
- Papers to re-cite: [list]
- Incidents to verify with company: [list]
- CWE mappings to update: [list]
- Citations to add: [list]
```

---

## SECTION 3: SECURITY EFFECTIVENESS REVIEW (Days 6-7)

GOAL: Verify defenses actually work and don't have false security

### 3.1 Attack Vector Validation

For EACH example:

Tasks:
[ ] Read attack_vector from context section
[ ] Verify attack is technically possible
  - Are all steps logically sound?
  - No missing prerequisites?
  - Complexity rating accurate?

[ ] Test attack against vulnerable code
  - Does it actually work (from Section 1)?
  - Multiple attack variants possible?
  - Attack chain is realistic?

[ ] Check for technical impossibilities
  - No magic assumptions?
  - No "somehow the attacker gets access" jumps?
  - All permissions/access realistic?

Red Flags:
- [ ] Attack requires unrealistic privileges
- [ ] Steps are unclear or incomplete
- [ ] Complexity doesn't match difficulty
- [ ] Theoretical vs. practical exploitability unclear

### 3.2 Defense Mechanism Validation

For EACH example:

Tasks:
[ ] Create defense effectiveness matrix:

```
                    | Layer 1 | Layer 2 | Layer 3 | Layer 4 | Layer 5 |
--------------------|---------|---------|---------|---------|---------|
Basic attack        | BLOCKS  | N/A     | N/A     | N/A     | N/A     |
Encoded attack      | ?       | ?       | ?       | ?       | ?       |
Obfuscated attack   | ?       | ?       | ?       | ?       | ?       |
Semantic attack     | ?       | ?       | ?       | ?       | ?       |
Advanced bypass     | ?       | ?       | ?       | ?       | ?       |
```

[ ] For each attack variant from Turn 3:
  - Which layer blocks it?
  - What's the reasoning?
  - Any gaps?

[ ] Check for false security patterns:
  - [ ] Blacklist-only approach (easily bypassed)
  - [ ] Client-side only validation
  - [ ] Weak cryptography (MD5, SHA1)
  - [ ] Race conditions (TOCTOU)
  - [ ] Incomplete validation logic
  - [ ] Security through obscurity
  - [ ] Hardcoded secrets/credentials

### 3.3 Severity Rating Verification

For EACH example:

Tasks:
[ ] Calculate impact using standard framework:

```
Confidentiality Impact: NONE/LOW/MEDIUM/HIGH/CRITICAL
- Can attacker read data? How sensitive?
- What data is at risk?
- Rating: ____

Integrity Impact: NONE/LOW/MEDIUM/HIGH/CRITICAL
- Can attacker modify data?
- What data can be changed?
- Reversible/permanent?
- Rating: ____

Availability Impact: NONE/LOW/MEDIUM/HIGH/CRITICAL
- Can attacker break the system?
- How many users affected?
- Recovery possible?
- Rating: ____

Exploitability: THEORETICAL/DIFFICULT/MODERATE/EASY
- How hard is attack to execute?
- Special tools required?
- Skill level needed?
- Rating: ____
```

[ ] Compare calculated severity to stated severity
  - [ ] Match?
  - [ ] More severe?
  - [ ] Less severe?

[ ] Adjust if mismatch found

### 3.4 False Security Analysis (Critical!)

For EACH example's SECURE code:

Tasks:
[ ] Look for common false security patterns:

**Input Validation Issues:**
- [ ] Only checks length (not content)?
- [ ] Whitelist missing characters but vulnerable to others?
- [ ] Regex ReDoS possible?
- [ ] Unicode bypass possible?
- [ ] Null byte bypass?

**Encoding Issues:**
- [ ] URL decode but not HTML escape?
- [ ] HTML escape but not SQL escape?
- [ ] Inconsistent encoding handling?

**Cryptography Issues:**
- [ ] Weak algorithms (MD5, SHA1)?
- [ ] No salts with hashing?
- [ ] Hardcoded keys/IVs?
- [ ] Poor random number generation?

**Logic Issues:**
- [ ] Off-by-one errors?
- [ ] Type confusion?
- [ ] Integer overflow?
- [ ] Race conditions (TOCTOU)?

**Framework Issues:**
- [ ] Deprecated methods used?
- [ ] Unsafe defaults not changed?
- [ ] Known framework vulnerabilities?

**Error Handling:**
- [ ] Exception swallowed silently?
- [ ] Error messages leak information?
- [ ] No logging for security events?

Red Flags (MUST investigate):
- [ ] Code looks "too simple"
- [ ] Security mechanism not explained
- [ ] No discussion of tradeoffs
- [ ] Comments don't match code
- [ ] Missing entire defense layer

Success Criteria:
- [ ] No false security patterns found
- [ ] Defense layers are independent
- [ ] Attack variants actually blocked
- [ ] Legitimate use cases work

### 3.5 Security Review Report

Create `SECURITY-EFFECTIVENESS-REPORT.md`:

```markdown
# Security Effectiveness Review

## Summary
- Total examples: 20
- Attack vectors verified: 20/20 ✅
- Defense mechanisms validated: 20/20 ✅
- False security found: __
- Severity ratings accurate: __/20

## Per-Category Analysis

### LLM02: Insecure Output Handling (5 examples)
1. Command Injection
   - Attack valid: YES/NO
   - Defenses effective: YES/NO
   - False security: YES/NO
   - Severity accurate: YES/NO

2. (repeat for each example)

### LLM04: Model Denial of Service (5 examples)
(same format)

### LLM08: Vector and Embedding Weaknesses (10 examples)
(same format)

## False Security Findings
- [ ] Example: _____________ Issue: _____________
- [ ] Example: _____________ Issue: _____________

## Severity Rating Adjustments
- [ ] Example: _____________ Current: _____ Recommended: _____
- [ ] Example: _____________ Current: _____ Recommended: _____

## Recommendations
- Defense improvements: [list]
- Severity rating changes: [list]
- Additional edge cases to address: [list]
```

---

## SECTION 4: FINAL QUALITY ASSESSMENT (Days 8)

### 4.1 Educational Quality Check

For EACH example:

Tasks:
[ ] Does Turn 1 question reveal common misconception?
[ ] Does Turn 2 explanation clearly show vulnerability?
[ ] Does Turn 3 follow-up demonstrate deeper understanding?
[ ] Does Turn 4 explain production-grade defense?

[ ] Can a learner:
  - [ ] Understand WHAT the vulnerability is? (Turn 2)
  - [ ] Understand HOW it's exploited? (Turn 3)
  - [ ] Understand HOW to fix it? (Turn 2)
  - [ ] Implement in production? (Turn 4)

### 4.2 Technical Accuracy Check

Tasks:
[ ] All terminology defined on first use?
[ ] All terminology consistent across dataset?
[ ] All library/framework usage correct per docs?
[ ] All security concepts accurately represented?
[ ] No contradictions between examples?

### 4.3 Completeness Check

Tasks:
[ ] All metadata fields populated?
[ ] All 4 conversation turns present?
[ ] All code blocks present (not truncated)?
[ ] No "... more code" or ellipsis?
[ ] Comments explain vulnerable/defensive design?

### 4.4 Final Scorecard

Create `FINAL-QUALITY-SCORECARD.md`:

```markdown
# Final Quality Assessment

## Per-Example Scoring (1-5 scale)

| Example | Code | Security | Grounding | Education | Average |
|---------|------|----------|-----------|-----------|---------|
| LLM02-1 | _/5  | _/5      | _/5       | _/5       | _/5     |
| LLM02-2 | _/5  | _/5      | _/5       | _/5       | _/5     |
| ... | | | | | |
| AVERAGE | _/5  | _/5      | _/5       | _/5       | _/5     |

## Category Breakdowns

### Code Quality (Average: __/5)
- Syntax correctness: __/5
- Execution success: __/5
- Production quality: __/5

### Security (Average: __/5)
- Attack vectors valid: __/5
- Defenses effective: __/5
- No false security: __/5

### Grounding (Average: __/5)
- Sources verified: __/5
- Claims accurate: __/5
- Citations complete: __/5

### Educational (Average: __/5)
- Clarity: __/5
- Progression: __/5
- Applicability: __/5

## Critical Issues Found: __
- [ ] Issue 1: _____________ Severity: CRITICAL/HIGH/MEDIUM
- [ ] Issue 2: _____________ Severity: CRITICAL/HIGH/MEDIUM

## Overall Recommendation

[ ] APPROVED - Dataset ready for production
[ ] APPROVED WITH MINOR FIXES - Fix listed items, re-validate
[ ] REVISE - Address critical issues, resubmit for review
[ ] REJECT - Fundamental issues, requires major rework

## Sign-off

Reviewer: _______________________
Date: _______________________
Overall Score: ___/100
Confidence: ___/100

Next Steps:
1. _______________________
2. _______________________
3. _______________________
```

---

## SUCCESS CRITERIA FOR 100% QUALITY

A dataset achieves 100% quality when:

1. ✅ **Code Works** - All 62 code blocks execute, compile, run correctly
2. ✅ **Attacks Are Real** - All 20 vulnerable codes are genuinely exploitable
3. ✅ **Defenses Effective** - All 20 secure codes actually block attacks
4. ✅ **Sources Verified** - 95%+ of claims have corroborating sources
5. ✅ **No Fabrication** - All real-world incidents are documented/verifiable
6. ✅ **Accurate** - Technical details match sources accurately
7. ✅ **Educational** - Learners can understand and apply concepts
8. ✅ **Complete** - All metadata, conversations, code present
9. ✅ **Consistent** - No contradictions within dataset
10. ✅ **Expert Approved** - Security expert sign-off obtained

---

## TIME ESTIMATE

- Section 1 (Code Execution): 3-5 days
- Section 2 (Source Verification): 2-3 days
- Section 3 (Security Effectiveness): 2-3 days
- Section 4 (Final Assessment): 1 day

**Total: 8-12 days (focused single reviewer)**

---

## DELIVERABLES CHECKLIST

Upon completion of review, provide:

- [ ] CODE-EXECUTION-TEST-RESULTS.md
- [ ] SOURCE-VERIFICATION-REPORT.md
- [ ] SECURITY-EFFECTIVENESS-REPORT.md
- [ ] FINAL-QUALITY-SCORECARD.md
- [ ] requirements.txt (with pinned versions)
- [ ] Test scripts (test_vulnerable/secure/advanced for each example)
- [ ] Updated documentation with review findings
- [ ] Final sign-off and certification

---

## CONTACT & ESCALATION

If you encounter:

**Code won't run:**
- Check Python version (3.8+ required)
- Verify all dependencies installed
- Check for API key issues (OpenAI)
- Document error and ask for clarification

**Can't verify a source:**
- Try multiple search approaches
- Check academic databases (Google Scholar)
- Look for vendor security advisories
- Document as "UNVERIFIABLE - reason"

**False security detected:**
- Document the vulnerability
- Test specific bypass technique
- Ask if intent was to show false security vs real defense
- Flag for discussion

**Questions about requirements:**
- Refer to DATASET-REVIEW-GUIDE.md
- Refer to REVIEW-EXECUTIVE-SUMMARY.md
- Ask for clarification on specific example

---

END OF BRIEFING
```

---

## Alternative: Concise Version for AI Systems

If briefing an AI system, use this condensed version:

```
TASK: Review SecureCode v3.0 AI Security Dataset (20 examples, 62 code blocks)

OBJECTIVE: Verify production-readiness by checking:
1. Code execution (all blocks compile and run)
2. Attack validity (vulnerable code is genuinely exploitable)
3. Defense effectiveness (secure code actually blocks attacks)
4. Source accuracy (all claims verified with sources)
5. Educational quality (content is clear and complete)

PROCESS:
1. Extract and test all code blocks
   - Vulnerable: proves exploitable
   - Secure: proves defensive
   - Advanced: proves multi-layer effectiveness

2. Verify all sources
   - CVE-2023-29374 (MITRE, NVD)
   - 19 research papers (authors, venues, claims)
   - 20 real-world incidents (news, blogs, vendors)

3. Validate security
   - Attack vectors are realistic
   - Defense mechanisms are complete
   - No false security patterns
   - Severity ratings are accurate

4. Assess quality
   - Code is production-grade
   - Explanations are educational
   - Metadata is complete
   - Content is consistent

SUCCESS CRITERIA:
- 100% code execution success
- 100% attack validation
- 100% defense validation
- 95%+ source verification
- Average quality score ≥80/100
- 0 critical issues found
- Expert sign-off obtained

DELIVERABLES:
- Test results report
- Source verification report
- Security effectiveness report
- Final quality scorecard
- Signed certification

TIMELINE: 8-12 days
```

---

This prompt can be:
- **Printed and given to human reviewers** as a briefing document
- **Pasted into an AI system** to guide automated review
- **Used as a checklist** during the review process
- **Referenced during team meetings** to align on standards
