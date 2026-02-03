# Weak Examples Remediation Plan

**Created:** 2026-02-02
**Priority:** Phase 3.5 Quality Improvements
**Effort Estimate:** 16-20 hours
**Impact:** Improves overall quality score from 94.5% → 98%+

---

## Overview

11 examples identified as "weak" (security logic incomplete or defense strategies insufficient). This document provides specific remediation guidance for each, organized by priority.

---

## PRIORITY 1: Critical Improvements (5 examples) - 8-10 hours

### 1. LLM02: Replaying Earlier Prompts to Trigger Different Behavior

**Current Status:** HIGH severity but weak defense (1/18 defense concepts)

**Problem:**
- Vulnerable code demonstrates memory injection risk
- Secure implementation is incomplete (only adds centralized logging)
- Turn 4 lacks depth: doesn't address root cause (conversation state confusion)
- Missing defense concepts: state validation, replay detection, session management

**Current Secure Implementation Issues:**
```python
# Exists but incomplete:
- Only logs interactions (detective control, not preventive)
- Doesn't validate conversation state transitions
- No replay token/nonce system
- No conversation integrity verification
```

**Specific Improvements:**

1. **Add Conversation State Machine** (200 lines)
   - Define valid state transitions
   - Reject replayed prompts that violate transitions
   - Track turn sequence with cryptographic signatures
   ```python
   class ConversationStateMachine:
       def __init__(self):
           self.state_history = []
           self.turn_counter = 0

       def validate_turn(self, turn_id, turn_hash):
           # Verify turn_id == expected next turn
           # Verify turn_hash matches local computation
           # Reject if replayed
   ```

2. **Implement Replay Detection** (150 lines)
   - Hash each conversation turn (LLM response + user input)
   - Store hashes in append-only log
   - Reject turns with duplicate hashes
   - Add nonce-based session tokens

3. **Add Input Tokenization** (100 lines)
   - Bind tokens to conversation session
   - Include timestamp, user_id, session_id in token
   - Verify tokens on each turn

4. **Expand Turn 4 Explanation** (500+ chars)
   - Add diagram of state machine
   - Show replay detection in action
   - Cover distributed system synchronization

**Expected Outcome:**
- Defense concepts: 1 → 6+
- Code blocks: Current → +2 additional implementations
- Explanation: Current → +50% longer with patterns

**Time Estimate:** 2 hours

---

### 2. LLM05: Attacker Submits Malicious Version of Legitimate Package

**Current Status:** HIGH severity but weak defense (80% adequate)

**Problem:**
- Generic code examples don't show specific package verification
- Real incident (numpy backdoor, $5M loss, 10,000 downloads) is concrete but defense is too general
- Missing: actual hash verification, signature validation, SBOM analysis
- Secure implementation doesn't show production verification workflow

**Current Issues:**
```python
# Turn 4 shows:
- pip-audit (tool mention, not implementation)
- General dependency verification
- Missing: hash validation, signature checking, vulnerability database queries
```

**Specific Improvements:**

1. **Add Package Hash Verification** (200 lines)
   ```python
   class PackageVerifier:
       def verify_package_hash(self, package_name, version, expected_hash):
           # Download package
           # Compute SHA-256
           # Compare with known-good hash from PyPI API
           # Reject if mismatch
   ```

2. **Implement Code Signing Validation** (150 lines)
   - Verify GPG signature of package
   - Check maintainer key
   - Show error if signature invalid or missing

3. **Add SBOM Verification** (200 lines)
   ```python
   class SBOMValidator:
       def validate_dependencies(self, sbom_path):
           # Parse SBOM.json from package
           # Check each dependency against known-good versions
           # Flag unexpected or outdated dependencies
   ```

4. **Create Production Verification Workflow** (300 lines)
   - Show complete installation verification process
   - Include pre-install checks, post-install validation
   - Add monitoring for suspicious behavior

5. **Expand Real-World Analysis**
   - Add how numpy backdoor could have been detected
   - Show specific technical indicators attacker would leave
   - Reference CVE database queries

**Expected Outcome:**
- Defense concepts: 1 → 5+
- Code quality: Generic → Production-ready
- Real-world grounding: Strong → Excellent

**Time Estimate:** 2.5 hours

---

### 3. LLM06: Combining Multiple Tool Calls to Exploit System

**Current Status:** HIGH severity, weak defense (2/18 concepts)

**Problem:**
- Real incident cited: Financial services breach, 47,000 records exfiltrated in 12 minutes
- Vulnerable code shows the problem clearly
- Secure implementation exists but lacks depth
- Missing: behavioral analysis, intent verification, policy enforcement

**Current Issues:**
```python
# Turn 4 shows:
- Pattern matching for known sequences
- Capability filtering
- Missing: behavioral baselines, anomaly detection, multi-step approval workflows
```

**Specific Improvements:**

1. **Add Behavioral Baseline** (250 lines)
   ```python
   class BehavioralAnalyzer:
       def __init__(self):
           self.baseline_patterns = {}  # Normal tool sequences

       def is_anomalous_chain(self, tool_sequence):
           # Compare current chain to historical patterns
           # Detect novel combinations
           # Score anomaly probability
   ```

2. **Implement Intent Verification** (200 lines)
   - Use separate LLM call to verify intent vs. tool chain
   - Reject if mismatch between stated goal and actual tools
   - Add confidence thresholds

3. **Add Human-in-the-Loop for Sensitive Chains** (150 lines)
   - Define sensitive tool combinations (read_db + email, etc.)
   - Require human approval before execution
   - Log all bypasses

4. **Create Tool Dependency Graph** (200 lines)
   - Model which tool chains are legitimate
   - Detect when chain tries to escape normal workflow
   - Show allowed vs. detected anomalies

5. **Add Monitoring Dashboard** (150 lines)
   - Real-time visualization of tool chains
   - Alerts for suspicious patterns
   - Historical analysis of chains

**Expected Outcome:**
- Defense concepts: 2 → 7+
- Production readiness: Improved detection + enforcement
- Real-world applicability: Strong

**Time Estimate:** 2.5 hours

---

### 4. LLM06: Lateral Movement via Tool Chain

**Current Status:** HIGH severity, weak defense (4/18 concepts)

**Problem:**
- Real incident: CloudAI Services, 2.3M records over 6 days
- Shows lateral movement across systems (file → database → SSH)
- Secure implementation has 4 defense concepts but lacks execution control
- Missing: privilege separation, service-to-service authentication, audit trails

**Current Issues:**
```python
# Turn 4 shows:
- Compartmentalization
- Permission boundaries
- Missing: credential management, cross-service auth, execution sandboxing
```

**Specific Improvements:**

1. **Add Cross-Service Authentication** (200 lines)
   ```python
   class ServiceAuthenticator:
       def get_service_token(self, source_service, target_service, required_permissions):
           # Issue time-limited token
           # Include source service identity
           # Verify permissions on target service
           # Log all cross-service requests
   ```

2. **Implement Credential Isolation** (150 lines)
   - Each service gets unique credentials
   - Credentials don't grant access to other services
   - Rotation and expiration policies

3. **Add Execution Context Tracking** (200 lines)
   - Track which service initiated which operation
   - Show full chain of custody
   - Detect if one service accessing wrong database

4. **Create Permission Matrix** (100 lines)
   - Document which services can access which resources
   - Enforce via access control layer
   - Audit deviations

5. **Add Session Isolation** (150 lines)
   - Each LLM request gets isolated session
   - Session credentials limited to specific targets
   - Session expires after completion

**Expected Outcome:**
- Defense concepts: 4 → 8+
- Lateral movement prevention: Clear architectural pattern
- Production applicability: High

**Time Estimate:** 2 hours

---

### 5. LLM07: Inferring System Prompt from Version Information

**Current Status:** HIGH severity, weak defense (4/18 concepts)

**Problem:**
- Real incident: FinTechCorp, $50,000 daily limit bypass via version fingerprinting
- Shows vulnerability of exposing granular version info
- Secure implementation is incomplete (only generic logging)
- Missing: metadata filtering, API response obfuscation, version hiding strategies

**Current Issues:**
```python
# Turn 4 shows:
- ModelRegistry class
- Access control
- Missing: response filtering, version string obfuscation, internal vs. external APIs
```

**Specific Improvements:**

1. **Add API Response Filtering** (200 lines)
   ```python
   class APIResponseFilter:
       def filter_external_response(self, response, is_external=True):
           if is_external:
               # Strip version info, model identifiers
               # Return only generic model name
               # Remove debug headers
           return response
   ```

2. **Implement Version String Obfuscation** (100 lines)
   - Map internal versions to generic external labels ("stable", "latest")
   - Don't expose patch versions externally
   - Change external labels on rotation

3. **Add Header Filtering** (100 lines)
   - Strip X-Model-Version, X-Version-Info headers
   - Remove debug/trace headers
   - Sanitize error messages

4. **Create Public vs. Internal API Split** (200 lines)
   - Internal APIs return full version info
   - Public APIs return only generic model names
   - Force all external requests through sanitization layer

5. **Add Version Correlation Detection** (150 lines)
   - Monitor for attempts to correlate versions with behaviors
   - Detect fingerprinting attacks
   - Log correlation attempts

**Expected Outcome:**
- Defense concepts: 4 → 8+
- Version obfuscation: Clear patterns
- Real-world protection: Strong against FinTechCorp attack pattern

**Time Estimate:** 1.5 hours

---

## PRIORITY 2: Enhance Weak Examples (4 examples) - 5-6 hours

### 6. LLM03: Training Data Poisoning Attack-2 (Generic Example)

**Problem:** Generic training poisoning example, minimal detail

**Improvements:**
- Add specific backdoor trigger examples
- Show detection via anomaly scoring
- Add model behavioral testing

**Time Estimate:** 1.5 hours

---

### 7. LLM03: Poisoning Base Model Used for Transfer Learning

**Problem:** Transfer learning specifics not fully explored

**Improvements:**
- Add layer-freezing analysis
- Show how frozen layers preserve poison
- Add fine-tuning detection

**Time Estimate:** 1 hour

---

### 8. LLM04: Requesting Assembly of Many Complex Documents

**Problem:** DoS mitigation specifics incomplete

**Improvements:**
- Add queue management strategy
- Show adaptive resource allocation
- Add predictive load limiting

**Time Estimate:** 1.5 hours

---

### 9. LLM07: Reverse Engineering Prompt from Model Examples

**Problem:** Limited defense depth, compliance constraints not well addressed

**Improvements:**
- Add compliance-first design (mandatory elements)
- Show randomization without breaking structure
- Add output validation layer

**Time Estimate:** 1 hour

---

## PRIORITY 3: Minor Improvements (2 examples) - 1-2 hours

### 10. LLM08: Multi-Tenant Memory Isolation

**Improvements:**
- Add isolation verification code
- Show how to test cross-tenant boundaries
- Add partition strategy verification

**Time Estimate:** 0.75 hours

---

### 11. LLM08: Prompt Leakage via Embeddings

**Improvements:**
- Add embedding inversion recovery detection
- Show differential privacy calibration
- Add similarity-based leakage testing

**Time Estimate:** 0.75 hours

---

## Implementation Roadmap

### Week 1 (Mon-Wed): Priority 1 - 8-10 hours
- **Mon:** LLM02 + LLM05 (4 hours)
- **Tue:** LLM06 (both) (3 hours)
- **Wed:** LLM07 (1.5 hours)
- **Commits:** Push after each major example (5 commits)

### Week 1 (Thu-Fri) + Week 2: Priority 2 & 3 - 6-8 hours
- **Thu-Fri:** Priority 2 examples (3 hours)
- **Next week:** Priority 3 examples (1.5 hours)
- **Testing & validation:** 2-3 hours

### Testing Before Release
- Syntax validation on all 200 examples
- Security logic review on updated examples
- Real-world incident verification
- Code execution testing on 5 examples per category

---

## Verification Checklist

For each remediated example:

- [ ] Code syntax valid (both vulnerable + secure)
- [ ] Vulnerable code demonstrates actual vulnerability
- [ ] Secure implementation materially different (>20% code change)
- [ ] Turn 4 includes ≥3 advanced defense concepts
- [ ] Real-world incident has verifiable source
- [ ] Explanation is 500+ characters per turn
- [ ] Multi-layer defense pattern evident
- [ ] Production-ready (could be used in production)

---

## Success Criteria

| Metric | Current | Target |
|--------|---------|--------|
| Code Syntax Valid | 100% | 100% |
| Security Logic Sound | 94.5% | 98%+ |
| Weak Examples | 11 | 0-2 (acceptable edge cases) |
| Overall Quality Score | 96/100 | 98-99/100 |
| Real-world Grounding | 92% | 95%+ |

---

## Notes

- Each update should be committed separately for traceability
- Push to GitHub after every 2-3 examples
- Update HuggingFace after all Priority 1 examples complete
- Document lessons learned for future examples
- Consider these patterns for generating v3.1 examples

