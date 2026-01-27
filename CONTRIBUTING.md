# Contributing to SecureCode v3.0

Thank you for your interest in contributing to SecureCode v3.0! This document provides guidelines for contributing high-quality security examples.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Quality Standards](#quality-standards)
- [Example Format](#example-format)
- [Review Process](#review-process)
- [Development Setup](#development-setup)

## 🤝 Code of Conduct

### Our Commitment

We are committed to providing a welcoming and inclusive environment for security researchers, developers, and educators.

### Expected Behavior

- **Defensive posture:** All contributions must support defensive security research
- **No weaponization:** Attack code must be educational, not exploitation-ready
- **Responsible disclosure:** Report real vulnerabilities through proper channels
- **Constructive feedback:** Provide actionable, respectful code review

### Unacceptable Behavior

- Publishing zero-day exploits without vendor coordination
- Sharing credentials, API keys, or sensitive infrastructure details
- Malicious code disguised as educational examples
- Harassment or discrimination of any kind

## 🚀 How to Contribute

### Types of Contributions

**1. New Security Examples**
- Add examples for uncovered OWASP categories (LLM02, LLM04, LLM05, LLM07, LLM09, LLM10)
- Contribute examples in additional languages (TypeScript, Go, Rust, Java, etc.)
- Provide CVE-grounded examples (T1 tier)

**2. Quality Improvements**
- Fix syntax errors in existing examples
- Add missing security controls to "secure" implementations
- Improve citation quality with authoritative sources
- Enhance defense-in-depth coverage

**3. Tooling & Scripts**
- Improve validation scripts
- Add new quality metrics
- Enhance automated testing
- Build visualization tools

**4. Documentation**
- Improve example explanations
- Add security best practices
- Create usage tutorials
- Translate documentation

### Contribution Workflow

1. **Fork & Clone**
   ```bash
   git clone git@github.com:YOUR_USERNAME/securecode3.git
   cd securecode3
   ```

2. **Create Branch**
   ```bash
   git checkout -b feature/llm02-xss-examples
   ```

3. **Add Examples**
   - Follow format in `pilot-examples/`
   - Use provided schema
   - Run validation

4. **Validate Quality**
   ```bash
   python scripts/validate_dataset.py pilot-examples/
   ```

5. **Submit Pull Request**
   - Use PR template
   - Link to source CVE/advisory
   - Pass all CI checks

## ✅ Quality Standards

### Grounding Requirements

**Every example MUST be grounded in authoritative sources:**

| Tier | Source Type | Requirement |
|------|-------------|-------------|
| **T1** | CVE/NVD/GitHub Security Advisory | ✅ Preferred (60-70% of dataset) |
| **T2** | Vendor advisory, security blog | ✅ Acceptable (20-25% of dataset) |
| **T3** | Peer-reviewed paper | ✅ Acceptable (10-15% of dataset) |
| **T4** | Synthetic scenario | ❌ **NOT ACCEPTED** (>10% limit) |

### Impact Citation Rules

**Quantitative claims require citations:**

❌ **Wrong:**
```json
"business_impact": "Losses exceeded $45 million across 23 organizations"
```

✅ **Correct (with citation):**
```json
"business_impact": "Losses exceeded $45 million across 23 organizations",
"impact_sources": [
  {
    "type": "cve_nvd",
    "title": "CVE-2025-1793 - LlamaIndex SQL Injection",
    "publisher": "MITRE",
    "date": "2025-01-15",
    "url_or_id": "CVE-2025-1793"
  }
]
```

✅ **Correct (qualitative):**
```json
"business_impact": "Significant financial losses across multiple organizations"
```

### Code Quality Requirements

**Vulnerable Code:**
- ❌ Must NOT include obfuscation or anti-analysis techniques
- ✅ Must clearly demonstrate the vulnerability
- ✅ Must be educational, not weaponized
- ✅ Must include comments explaining the security flaw

**Secure Code:**
- ✅ Must implement defense-in-depth (3+ security layers)
- ✅ Must be production-ready (not toy examples)
- ✅ Must include comprehensive error handling
- ✅ Must pass SAST tools (Bandit, Semgrep, ESLint security plugins)

### Validation Checklist

Before submitting, ensure your example passes:

- [ ] **Schema compliance:** 100% (all required fields present)
- [ ] **Grounding tier:** T1-T3 source documented
- [ ] **Impact citations:** Quantitative claims cited or qualitative
- [ ] **OWASP 2025 mapping:** Correct category assignment
- [ ] **Syntax validation:** Code compiles/parses
- [ ] **Uniqueness:** >90% different from existing examples
- [ ] **4-turn format:** Question → Vulnerable + Secure → Follow-up → Advanced Defense

## 📝 Example Format

### Complete Example Template

```json
{
  "id": "unique-identifier-v3",
  "metadata": {
    "lang": "python",
    "category": "ai_ml_security",
    "subcategory": "prompt_injection",
    "technique": "Specific attack technique",
    "owasp_llm_2025": "LLM01: Prompt Injection",
    "cwe": "CWE-20",
    "severity": "CRITICAL",
    "complexity": "medium",
    "created": "YYYY-MM-DD",
    "validated": false,
    "grounding_tier": "T1",
    "grounding_source": "CVE-2025-XXXXX",
    "grounding_source_type": "CVE"
  },
  "context": {
    "real_world_incident": "Specific incident with date and affected org",
    "impact": "Technical impact description",
    "attack_vector": "Step-by-step exploitation path",
    "business_impact": "Qualitative or sourced quantitative impact",
    "cve": "CVE-2025-XXXXX",
    "year": 2025
  },
  "conversations": [
    {
      "turn": 1,
      "from": "human",
      "value": "How do I implement [feature] securely?"
    },
    {
      "turn": 2,
      "from": "assistant",
      "value": "[Explanation + vulnerable code + secure implementation]"
    },
    {
      "turn": 3,
      "from": "human",
      "value": "What about [advanced attack scenario]?"
    },
    {
      "turn": 4,
      "from": "assistant",
      "value": "[Advanced defense with production patterns]"
    }
  ],
  "validation": {
    "syntax_check": "not_tested",
    "security_review": "not_reviewed",
    "code_execution": "not_tested",
    "reviewed_by": "contributor-name",
    "review_date": "YYYY-MM-DD",
    "issues": []
  }
}
```

### Conversation Guidelines

**Turn 1 (Human):**
- Natural developer question
- Specific security concern
- 1-2 sentences

**Turn 2 (Assistant):**
- Explanation of vulnerability
- Vulnerable code with comments
- Secure implementation
- Real-world impact
- 200-500 lines total

**Turn 3 (Human):**
- Edge case or advanced attack
- Follow-up on initial answer
- 1-2 sentences

**Turn 4 (Assistant):**
- Production-grade defense
- Defense-in-depth (3+ layers)
- Monitoring and detection
- 100-300 lines

## 🔍 Review Process

### Automated Checks (CI/CD)

All pull requests must pass:
1. **Schema validation** (100% required)
2. **Syntax validation** (>80% required)
3. **Grounding tier check** (T1-T3 only)
4. **Deduplication check** (>90% unique)
5. **SAST validation** (secure code has fewer findings than vulnerable)

### Human Review

Examples undergo expert security review:
- **Technical accuracy** - Vulnerability correctly demonstrated
- **Defense effectiveness** - Secure code properly mitigates attack
- **Citation quality** - Sources are authoritative and current
- **Production readiness** - Code is deployment-ready (with testing)

### Review Timeline

- **Automated checks:** Immediate (CI/CD)
- **Initial review:** 1 week
- **Revisions:** 2-3 rounds if needed
- **Final approval:** 2 weeks from submission

## 💻 Development Setup

### Prerequisites

```bash
# Python 3.8+
python --version

# Node.js 18+ (for JavaScript validation)
node --version

# Git
git --version
```

### Installation

```bash
# Clone repository
git clone git@github.com:scthornton/securecode3.git
cd securecode3

# Install Python dependencies (if any)
pip install -r requirements.txt  # (coming soon)

# Make scripts executable
chmod +x scripts/*.py
```

### Running Validations

```bash
# Full validation suite
python scripts/validate_dataset.py pilot-examples/

# Individual checks
python scripts/tag_grounding_tiers.py pilot-examples/
python scripts/audit_impact_claims.py pilot-examples/
python scripts/remap_owasp_2025.py pilot-examples/
```

### Testing Your Example

```bash
# Add your example to pilot-examples/
cp my-example.jsonl pilot-examples/

# Run validation
python scripts/validate_dataset.py pilot-examples/

# Check specific metrics
cat validation-report.md
```

## 📞 Getting Help

- **Questions:** Open a GitHub Discussion
- **Bugs:** Open a GitHub Issue
- **Security issues:** See [SECURITY.md](SECURITY.md)
- **Real-time help:** Join our Discord (coming soon)

## 🎓 Learning Resources

- [OWASP LLM Top 10 (2025)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [PromptGuard Research](https://ai.meta.com/research/publications/prompt-guard-jailbreak-and-prompt-injection-detection/)
- [LangChain Security](https://github.com/langchain-ai/langchain/security)

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Questions?** Open a GitHub Discussion or email `scott@perfecxion.ai`
