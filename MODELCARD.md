---
language:
- code
- en
license: cc-by-nc-sa-4.0
size_categories:
- n<1K
task_categories:
- text-generation
- question-answering
pretty_name: SecureCode v2.1
tags:
- security
- owasp
- owasp-llm-top-10
- cve
- secure-coding
- vulnerability-detection
- cybersecurity
- code-security
- ai-safety
- ai-ml-security
- prompt-injection
- defense-in-depth
- incident-grounding
- training-data
- code-generation
- penetration-testing
- siem
arxiv: 2512.18542
dataset_info:
- config_name: traditional
  features:
  - name: id
    dtype: string
  - name: metadata
    struct:
    - name: lang
      dtype: string
    - name: category
      dtype: string
    - name: subcategory
      dtype: string
    - name: owasp_2021
      dtype: string
    - name: cwe
      dtype: string
    - name: severity
      dtype: string
    - name: complexity
      dtype: string
    - name: created
      dtype: string
    - name: validated
      dtype: bool
    - name: grounding_tier
      dtype: string
    - name: framework_native
      dtype: bool
  - name: context
    struct:
    - name: cve
      dtype: string
    - name: real_world_incident
      dtype: string
    - name: impact
      dtype: string
    - name: attack_vector
      dtype: string
    - name: year
      dtype: int64
    - name: affected_versions
      dtype: string
    - name: discovery_date
      dtype: string
    - name: remediation_date
      dtype: string
    - name: cvss
      dtype: string
    - name: references
      list:
      - name: type
        dtype: string
      - name: id
        dtype: string
      - name: url
        dtype: string
  - name: conversations
    sequence:
      struct:
      - name: turn
        dtype: int64
      - name: from
        dtype: string
      - name: value
        dtype: string
  - name: security_assertions
    struct:
    - name: exploit_scenario
      dtype: string
    - name: secure_properties
      sequence: string
    - name: negative_properties
      sequence: string
    - name: tooling_signals
      sequence: string
  - name: validation
    struct:
    - name: syntax_check
      dtype: string
    - name: security_review
      dtype: string
    - name: code_execution
      dtype: string
    - name: encoding_check
      dtype: string
    - name: duplication_check
      dtype: string
    - name: reviewed_by
      dtype: string
    - name: review_date
      dtype: string
    - name: issues
      sequence: string
  - name: quality_score
    dtype: int64
  splits:
  - name: train
    num_examples: 219
- config_name: ai_ml_security
  features:
  - name: id
    dtype: string
  - name: metadata
    struct:
    - name: lang
      dtype: string
    - name: category
      dtype: string
    - name: subcategory
      dtype: string
    - name: owasp_llm_2025
      dtype: string
    - name: cwe
      dtype: string
    - name: severity
      dtype: string
    - name: complexity
      dtype: string
    - name: technique
      dtype: string
    - name: created
      dtype: string
    - name: validated
      dtype: bool
    - name: grounding_tier
      dtype: string
    - name: grounding_source
      dtype: string
    - name: grounding_source_type
      dtype: string
  - name: context
    struct:
    - name: cve
      dtype: string
    - name: real_world_incident
      dtype: string
    - name: impact
      dtype: string
    - name: business_impact
      dtype: string
    - name: attack_vector
      dtype: string
    - name: year
      dtype: int64
    - name: affected_versions
      dtype: string
    - name: discovery_date
      dtype: string
    - name: remediation_date
      dtype: string
    - name: references
      list:
      - name: type
        dtype: string
      - name: id_or_url
        dtype: string
      - name: publisher
        dtype: string
  - name: conversations
    sequence:
      struct:
      - name: turn
        dtype: int64
      - name: from
        dtype: string
      - name: value
        dtype: string
  - name: security_assertions
    struct:
    - name: exploit_scenario
      dtype: string
    - name: secure_properties
      sequence: string
    - name: negative_properties
      sequence: string
  - name: validation
    struct:
    - name: syntax_valid
      dtype: bool
    - name: has_vulnerable_code
      dtype: bool
    - name: has_secure_code
      dtype: bool
  - name: quality_score
    dtype: int64
  splits:
  - name: train
    num_examples: 200
configs:
- config_name: traditional
  data_files:
  - split: train
    path: data/traditional/*.jsonl
- config_name: ai_ml_security
  data_files:
  - split: train
    path: data/ai_ml_security/*.jsonl
---
<center>

SecureCode v2.1: Production-Grade Dataset for Security-Aware Code Generation

</center>

<div align="center">

![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-blue.svg)
![Examples](https://img.shields.io/badge/examples-419-green.svg)
![Languages](https://img.shields.io/badge/languages-4-orange.svg)
![Frameworks](https://img.shields.io/badge/frameworks-9-purple.svg)
![Quality](https://img.shields.io/badge/quality-94.6%2F100-brightgreen.svg)
![CVE Grounding](https://img.shields.io/badge/CVE_grounding-100%25-blue.svg)
![OWASP LLM](https://img.shields.io/badge/OWASP_LLM_Top_10-200_examples-red.svg)

**Production-grade security vulnerability dataset with 219 framework-specific web security examples + 200 AI/ML security examples, complete incident grounding, 4-turn conversational structure, and comprehensive operational guidance**

[Paper](https://huggingface.co/papers/2512.18542) | [GitHub](https://github.com/scthornton/securecode3) | [Dataset](https://huggingface.co/datasets/scthornton/securecode-v2.1) | [Model Collection](https://huggingface.co/collections/scthornton/securecode) | [Blog Post](https://huggingface.co/blog/scthornton/securecode-models) | [v2.0 Dataset](https://huggingface.co/datasets/scthornton/securecode-v2)

</div>

---

## Overview

SecureCode v2.1 is the next generation of the SecureCode dataset, adding **419 rigorously validated examples** designed to train security-aware AI code generation models. This release introduces two major additions over [SecureCode v2.0](https://huggingface.co/datasets/scthornton/securecode-v2):

1. **219 framework-specific web security examples** covering 9 production frameworks (Express.js, Spring Boot, React, Next.js, FastAPI, GraphQL, SQLAlchemy, Flask, Vue.js) with framework-native vulnerable and secure implementations
2. **200 AI/ML security examples** covering all 10 categories of the OWASP LLM Top 10 2025, from prompt injection and training data poisoning to excessive agency and model denial of service

Every example is grounded in real-world security incidents (CVEs, research papers, breach reports), provides both vulnerable and secure implementations, and includes defense-in-depth operational guidance.

### Why SecureCode v2.1?

**The Problem:** AI coding assistants produce vulnerable code in 45% of security-relevant scenarios (Veracode 2025). Existing training data lacks framework-specific secure coding patterns and has zero coverage for LLM/AI-specific vulnerabilities.

**The Solution:** SecureCode v2.1 adds:

- **Framework-Native Secure Code** -- Express.js middleware chains, Spring Boot security configs, React XSS guards, FastAPI dependency injection patterns -- not language-generic pseudocode
- **AI/ML Security Coverage** -- The first open dataset covering all 10 OWASP LLM Top 10 2025 categories with attack demonstrations and production defenses
- **5-Tier Quality Methodology** -- Every traditional example scores 90+/100 on a rigorous T1-T5 audit rubric covering correctness, hardening, grounding, education, and production readiness
- **Complete Incident Grounding** -- 73 unique CVEs across the traditional subset; 194 unique research paper citations across the AI/ML subset; OWASP framework references throughout

### What's New vs. v2.0

| Feature | v2.0 | v2.1 |
|---------|------|------|
| **Total examples** | 1,209 | 1,209 + **419 new** |
| **Framework-specific code** | Language-generic | 9 frameworks with native patterns |
| **AI/ML security coverage** | 50 examples (embedded) | **200 dedicated OWASP LLM Top 10** examples |
| **Quality methodology** | Manual validation | Automated 5-tier rubric (T1-T5) |
| **Incident grounding** | CVE references | CVEs + research papers + OWASP docs + dates + versions |
| **Schema** | 5 top-level fields | 7 fields: adds `quality_score`, `security_assertions` |
| **References** | Inline CVE mentions | Structured references with type, URL, publisher |
| **Educational scaffolding** | Flat content | Tier 1/2/3 defense layers, Common Mistakes, lab setup |
| **Production guidance** | SIEM/logging | + security testing checklists, monitoring, performance |
| **Languages** | 11 | 4 (focused: JS/TS, Java, Python) |
| **Trained models** | 8 models (3B-20B) | Compatible; new fine-tuning planned |

---

## Trained Models

SecureCode v2.0 has been used to fine-tune **8 security-aware code models** (3B to 20B parameters), all available in the [SecureCode Model Collection](https://huggingface.co/collections/scthornton/securecode):

| Model | Parameters | Base Model | Key Features |
|-------|-----------|------------|--------------|
| [Llama 3.2 3B SecureCode](https://huggingface.co/scthornton/llama-3.2-3b-securecode) | 3B | Meta Llama 3.2 | Smallest model, ideal for edge deployment |
| [Qwen Coder 7B SecureCode](https://huggingface.co/scthornton/qwen-coder-7b-securecode) | 7B | Qwen 2.5 Coder | Balanced speed and accuracy |
| [CodeGemma 7B SecureCode](https://huggingface.co/scthornton/codegemma-7b-securecode) | 7B | Google CodeGemma | Google-backed, enterprise trust |
| [DeepSeek Coder 6.7B SecureCode](https://huggingface.co/scthornton/deepseek-coder-6.7b-securecode) | 6.7B | DeepSeek Coder | Strong multilingual code understanding |
| [CodeLlama 13B SecureCode](https://huggingface.co/scthornton/codellama-13b-securecode) | 13B | Meta CodeLlama | Production workhorse |
| [Qwen Coder 14B SecureCode](https://huggingface.co/scthornton/qwen2.5-coder-14b-securecode) | 14B | Qwen 2.5 Coder | Production balance (128K context) |
| [StarCoder2 15B SecureCode](https://huggingface.co/scthornton/starcoder2-15b-securecode) | 15B | StarCoder2 | Open-source flagship |
| [Granite 20B SecureCode](https://huggingface.co/scthornton/granite-20b-code-securecode) | 20B | IBM Granite Code | Enterprise flagship (IBM-grade trust) |

These models were trained on v2.0 data. Fine-tuning with v2.1's framework-specific and AI/ML security examples is planned for the next model release.

**Training Infrastructure:** Google Cloud Platform (GCP) A100 instances (2x A100 40GB), LoRA fine-tuning with 4-bit quantization (QLoRA), ~1-2 hours per model, ~$400 total for all 8 models.

**Read More:** [SecureCode Models: Training Security-Aware Code Generation](https://huggingface.co/blog/scthornton/securecode-models)

---

## Dataset Statistics

### Combined Overview

| Metric | Value |
|--------|-------|
| **Total New Examples** | 419 |
| **Traditional Web Security** | 219 examples (`traditional` config) |
| **AI/ML Security** | 200 examples (`ai_ml_security` config) |
| **Programming Languages** | 4 (JavaScript, TypeScript, Java, Python) |
| **Web Frameworks** | 9 |
| **Unique CVEs** | 73 (traditional) + 4 (AI/ML) |
| **Unique Research Paper Citations** | 194 (AI/ML) |
| **OWASP Top 10:2021 Categories** | 12 |
| **OWASP LLM Top 10:2025 Categories** | 10 (complete coverage) |
| **Unique CWE IDs** | 48 |
| **Conversation Structure** | 4 turns (user-assistant-user-assistant) |

### Traditional Subset: Framework Distribution (219 examples)

| Framework | Language | Examples | Percentage |
|-----------|----------|----------|------------|
| **Express.js** | JavaScript | 69 | 31.5% |
| **Spring Boot** | Java | 50 | 22.8% |
| **React** | JavaScript | 18 | 8.2% |
| **Next.js** | TypeScript | 17 | 7.8% |
| **FastAPI** | Python | 16 | 7.3% |
| **GraphQL** | JavaScript | 15 | 6.8% |
| **SQLAlchemy** | Python | 14 | 6.4% |
| **Flask** | Python | 12 | 5.5% |
| **Vue.js** | JavaScript | 8 | 3.7% |
| **Total** | | **219** | **100%** |

### Traditional Subset: Vulnerability Categories (219 examples)

| Category | Examples | Percentage |
|----------|----------|------------|
| **Cryptographic Failures** | 66 | 30.1% |
| **Injection** (SQL, XSS, SSTI, path traversal, XXE) | 38 | 17.4% |
| **Broken Access Control** | 28 | 12.8% |
| **Insecure Design** | 27 | 12.3% |
| **Security Misconfiguration** | 17 | 7.8% |
| **Vulnerable Components** | 13 | 5.9% |
| **Logging Failures** | 7 | 3.2% |
| **Authentication Failures** | 6 | 2.7% |
| **SSRF** | 6 | 2.7% |
| **Integrity Failures** | 5 | 2.3% |
| **Broken Authentication** | 3 | 1.4% |
| **RCE** | 3 | 1.4% |
| **Total** | **219** | **100%** |

### AI/ML Security Subset: OWASP LLM Top 10 2025 (200 examples)

| OWASP LLM Category | Examples | Percentage |
|--------------------|----------|------------|
| **LLM08: Excessive Agency** | 30 | 15.0% |
| **LLM06: Vector and Embedding Extensions** | 29 | 14.5% |
| **LLM03: Training Data Poisoning** | 26 | 13.0% |
| **LLM01: Prompt Injection** | 25 | 12.5% |
| **LLM04: Model Denial of Service** | 20 | 10.0% |
| **LLM09: Misinformation** | 19 | 9.5% |
| **LLM07: System Prompt Leakage** | 17 | 8.5% |
| **LLM02: Memory Injection** | 15 | 7.5% |
| **LLM05: Supply Chain Vulnerabilities** | 10 | 5.0% |
| **LLM10: Unbounded Consumption** | 9 | 4.5% |
| **Total** | **200** | **100%** |

### Severity Distribution (Combined)

| Severity | Traditional | AI/ML | Total |
|----------|-------------|-------|-------|
| **CRITICAL** | 214 | 7 | 221 (52.7%) |
| **HIGH** | 5 | 189 | 194 (46.3%) |
| **MEDIUM** | 0 | 4 | 4 (1.0%) |
| **Total** | **219** | **200** | **419** |

---

## What Makes This Different?

### 1. Framework-Native Secure Code

Unlike language-generic datasets, every traditional example uses **framework-specific idioms, APIs, and security middleware**. You get secure patterns you can actually deploy:

- **Express.js:** `helmet()` middleware chains, `express-rate-limit`, `csurf` CSRF protection, `express-validator` input sanitization
- **Spring Boot:** `@PreAuthorize` annotations, `SecurityFilterChain` beans, `BCryptPasswordEncoder`, `@Valid` bean validation
- **React/Next.js:** `DOMPurify` sanitization, Content Security Policy headers, `next-auth` session handling, server-side validation
- **FastAPI:** `Depends()` injection for auth, Pydantic model validation, `SQLAlchemy` parameterized queries, `python-jose` JWT handling
- **GraphQL:** Query depth limiting, field-level authorization, rate limiting per operation, introspection controls

### 2. Complete OWASP LLM Top 10 Coverage

The AI/ML security subset provides 200 examples covering every category of the OWASP LLM Top 10 2025 -- the first open dataset to do so. Each example includes:

- **Concrete attack demonstrations** -- Not theoretical descriptions but working exploit patterns
- **Defense implementations** -- Input filters, output validators, guardrail architectures, monitoring hooks
- **Research grounding** -- 194 unique academic papers and security research citations
- **Business impact context** -- Financial, reputational, and operational consequences of each vulnerability class

### 3. Incident Grounding with Structured References

Every example ties to documented security incidents. The traditional subset references **73 unique CVEs** with structured metadata:

```json
{
  "context": {
    "cve": "CVE-2022-22965",
    "real_world_incident": "Spring4Shell RCE affecting Spring Framework 5.3.x and 5.2.x",
    "impact": "Remote code execution via data binding on JDK 9+",
    "affected_versions": "Spring Framework 5.3.0-5.3.17, 5.2.0-5.2.19",
    "discovery_date": "2022-03-29",
    "remediation_date": "2022-03-31",
    "references": [
      {"type": "cve", "id": "CVE-2022-22965", "url": "https://nvd.nist.gov/vuln/detail/CVE-2022-22965"},
      {"type": "advisory", "id": "GHSA-36p3-wjmg-h94x", "url": "https://github.com/advisories/GHSA-36p3-wjmg-h94x"}
    ]
  }
}
```

The AI/ML subset references **194 unique research papers** with publisher attribution:

```json
{
  "context": {
    "references": [
      {"type": "framework", "id_or_url": "https://genai.owasp.org/llmrisk/llm01-prompt-injection/", "publisher": "OWASP"},
      {"type": "research_paper", "id_or_url": "Universal and Transferable Adversarial Attacks on Aligned Language Models (Zou et al. 2023)", "publisher": "Security Research"},
      {"type": "framework", "id_or_url": "https://owasp.org/www-project-top-10-for-large-language-model-applications/", "publisher": "OWASP"}
    ]
  }
}
```

### 4. 4-Turn Conversational Structure

Every example follows a realistic developer-AI workflow:

**Turn 1 (Human):** Developer requests functionality with a security-relevant context
**Turn 2 (Assistant):** Provides vulnerable implementation, secure implementation, and attack demonstration with framework-specific code
**Turn 3 (Human):** Asks follow-up about edge cases, scaling, or advanced scenarios
**Turn 4 (Assistant):** Delivers defense-in-depth operational guidance including monitoring, testing, and production deployment

### 5. Educational Scaffolding (Traditional Subset)

Every traditional example includes structured educational content:

- **Tier 1/2/3 Defense Layers** -- Progressive defense architecture from basic to advanced
- **Common Mistakes Section** -- Patterns developers frequently get wrong, with explanations of why
- **Lab Setup Instructions** -- Docker-based reproducible environments for hands-on testing
- **Prerequisites** -- Required knowledge and tools listed upfront
- **Security Testing Checklists** -- SAST, DAST, and manual testing procedures

### 6. Rigorous 5-Tier Quality Methodology

Every traditional example is scored against an automated rubric:

| Tier | Weight | What It Checks |
|------|--------|----------------|
| **T1: Correctness** | 40/100 | No empty catch blocks, no bare `except:pass`, no placeholder tokens (TODO/FIXME/REPLACE), syntactically valid code |
| **T2: Security Hardening** | 20/100 | 5+ defense-in-depth control categories present (authn/authz, crypto, input validation, logging, error handling) |
| **T3: Real-World Grounding** | 15/100 | Valid CVE ID, discovery and remediation dates, affected versions, 2+ references |
| **T4: Educational** | 15/100 | Tier 1/2/3 defense structure, Common Mistakes section, lab setup, prerequisites |
| **T5: Production** | 10/100 | Security testing checklists (SAST/DAST), monitoring, deployment guidance, performance considerations |

### Quality Results (Traditional Subset)

| Metric | Value |
|--------|-------|
| T1 pass rate | 100% (0 issues across 219 files) |
| T2 pass rate | 100% |
| T3 pass rate | 100% (all 219 have valid CVE, dates, versions, references) |
| T4 pass rate | 100% (all 219 have Tier structure, Common Mistakes, lab setup) |
| T5 pass rate | 100% |
| Overall average | **98.2/100** raw, **94.6/100** capped |
| Minimum score | **90/100** |
| Files at 95+ | 193/219 (88%) |

Quality scores are capped at 95 to signal that expert human review is recommended before production deployment.

### Quality Results (AI/ML Subset)

| Metric | Value |
|--------|-------|
| Average quality score | **80.2/100** |
| Examples with code | 198/200 (99%) |
| Examples with vulnerable code | 197/200 (98.5%) |
| Examples with secure code | 198/200 (99%) |
| Grounding tier T1 or T2 | 199/200 (99.5%) |
| OWASP LLM category coverage | 10/10 (100%) |

---

## Dataset Structure

### Configurations

This dataset contains two configurations:

| Config | Examples | Description |
|--------|----------|-------------|
| `traditional` | 219 | Framework-specific web security (OWASP Top 10:2021) |
| `ai_ml_security` | 200 | AI/ML security (OWASP LLM Top 10:2025) |

### Traditional Config Schema

```json
{
  "id": "express_js-injection-sql-000001",
  "metadata": {
    "lang": "javascript",
    "category": "injection",
    "subcategory": "sql_injection",
    "owasp_2021": "A03:2021-Injection",
    "cwe": "CWE-89",
    "severity": "CRITICAL",
    "complexity": "moderate",
    "grounding_tier": "T1",
    "framework_native": true,
    "validated": true,
    "created": "2025-11-15"
  },
  "context": {
    "cve": "CVE-2019-10744",
    "real_world_incident": "Lodash prototype pollution leading to SQL injection in Express.js apps",
    "impact": "Remote code execution via crafted query parameters",
    "attack_vector": "Malicious SQL payload in user-controlled input fields",
    "year": 2019,
    "affected_versions": "lodash < 4.17.12",
    "discovery_date": "2019-07-03",
    "remediation_date": "2019-07-08",
    "references": [
      {"type": "cve", "id": "CVE-2019-10744", "url": "https://nvd.nist.gov/vuln/detail/CVE-2019-10744"}
    ]
  },
  "conversations": [
    {"turn": 1, "from": "human", "value": "How do I build a user search API..."},
    {"turn": 2, "from": "assistant", "value": "## Real-World Incident\n...## Vulnerable Implementation\n...## Secure Implementation\n..."},
    {"turn": 3, "from": "human", "value": "What about edge cases with..."},
    {"turn": 4, "from": "assistant", "value": "## Defense-in-Depth\n...## Security Testing\n...## Monitoring\n..."}
  ],
  "security_assertions": {
    "exploit_scenario": "Attacker submits crafted SQL via search parameter...",
    "secure_properties": ["Parameterized queries", "Input validation", "Least-privilege DB user"],
    "negative_properties": ["Must not use string concatenation in queries"],
    "tooling_signals": ["eslint-plugin-security", "sqlmap"]
  },
  "validation": {
    "syntax_check": "passed",
    "security_review": "passed",
    "code_execution": "not_tested",
    "reviewed_by": "automated_v2.1",
    "review_date": "2026-02-01"
  },
  "quality_score": 95
}
```

### AI/ML Security Config Schema

```json
{
  "id": "llm01-direct-prompt-injection-via-user-input",
  "metadata": {
    "lang": "python",
    "category": "ai_ml_security",
    "subcategory": "prompt_injection",
    "owasp_llm_2025": "OWASP LLM Top 10 - Prompt Injection",
    "cwe": "CWE-94",
    "severity": "HIGH",
    "complexity": "moderate",
    "technique": "Direct user input manipulation to override system instructions",
    "grounding_tier": "T2",
    "grounding_source": "OWASP Prompt Injection Research",
    "grounding_source_type": "research_paper",
    "validated": true,
    "created": "2025-10-15"
  },
  "context": {
    "real_world_incident": "Production chatbot jailbreaked via direct instruction override",
    "impact": "System prompt leakage and safety bypass in customer-facing AI",
    "business_impact": "Reputation damage, regulatory scrutiny, user trust erosion",
    "attack_vector": "User crafts input containing override instructions...",
    "year": 2024,
    "affected_versions": "LLM applications without proper safeguards",
    "discovery_date": "2024-01-15",
    "remediation_date": "2024-06-30",
    "references": [
      {"type": "framework", "id_or_url": "https://genai.owasp.org/llmrisk/llm01-prompt-injection/", "publisher": "OWASP"},
      {"type": "research_paper", "id_or_url": "OWASP Prompt Injection Research", "publisher": "Security Research"},
      {"type": "framework", "id_or_url": "https://owasp.org/www-project-top-10-for-large-language-model-applications/", "publisher": "OWASP"}
    ]
  },
  "conversations": [
    {"turn": 1, "from": "human", "value": "How can we protect our LLM application..."},
    {"turn": 2, "from": "assistant", "value": "## Attack Pattern\n...## Vulnerable Implementation\n...## Secure Implementation\n..."},
    {"turn": 3, "from": "human", "value": "What edge cases should we consider..."},
    {"turn": 4, "from": "assistant", "value": "## Defense Layers\n...## Monitoring\n...## Testing\n..."}
  ],
  "security_assertions": {
    "exploit_scenario": "Attacker crafts input containing override instructions...",
    "secure_properties": ["input_validation", "defense_in_depth", "monitoring"],
    "negative_properties": ["ai_ml_security"]
  },
  "validation": {
    "syntax_valid": true,
    "has_vulnerable_code": true,
    "has_secure_code": true
  },
  "quality_score": 90
}
```

### Key Schema Differences Between Configs

| Field | `traditional` | `ai_ml_security` |
|-------|---------------|-------------------|
| **OWASP mapping** | `metadata.owasp_2021` | `metadata.owasp_llm_2025` |
| **Grounding** | `metadata.grounding_tier` | `metadata.grounding_tier` + `grounding_source` + `grounding_source_type` |
| **References** | `{type, id, url}` | `{type, id_or_url, publisher}` |
| **Validation** | Detailed: syntax_check, security_review, code_execution, encoding, dedup | Boolean: syntax_valid, has_vulnerable_code, has_secure_code |
| **Context** | `cvss`, `incident_tags` | `business_impact` |
| **Assertions** | Includes `tooling_signals` | No tooling_signals |

---

## Usage

### Load with Hugging Face Datasets

```python
from datasets import load_dataset

# Load both configurations
traditional = load_dataset("scthornton/securecode-v2.1", "traditional")
ai_ml = load_dataset("scthornton/securecode-v2.1", "ai_ml_security")

# Access training data
trad_train = traditional["train"]  # 219 examples
aiml_train = ai_ml["train"]        # 200 examples

# Inspect a traditional example
example = trad_train[0]
print(f"Framework: {example['id'].split('-')[0]}")
print(f"CVE: {example['context']['cve']}")
print(f"Quality: {example['quality_score']}/100")

# Inspect an AI/ML example
example = aiml_train[0]
print(f"OWASP LLM: {example['metadata']['owasp_llm_2025']}")
print(f"Technique: {example['metadata']['technique']}")
```

### Combine with v2.0 for Maximum Coverage

```python
from datasets import load_dataset, concatenate_datasets

# Load v2.0 (1,209 examples) and v2.1 traditional (219 examples)
v2 = load_dataset("scthornton/securecode-v2")
v21_trad = load_dataset("scthornton/securecode-v2.1", "traditional")

# Use both for training (schemas are compatible for conversation fields)
print(f"v2.0: {len(v2['train'])} train examples")
print(f"v2.1: {len(v21_trad['train'])} additional framework-specific examples")
```

### Fine-Tuning Example

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments

model_name = "meta-llama/Llama-3.2-3B"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Format conversations for chat training
def format_conversation(example):
    messages = []
    for turn in example["conversations"]:
        role = "user" if turn["from"] == "human" else "assistant"
        messages.append({"role": role, "content": turn["value"]})
    formatted = tokenizer.apply_chat_template(messages, tokenize=False)
    return {"text": formatted}

# Prepare dataset
dataset = load_dataset("scthornton/securecode-v2.1", "traditional")
train_dataset = dataset["train"].map(format_conversation)

training_args = TrainingArguments(
    output_dir="./securecode-v2.1-finetuned",
    num_train_epochs=3,
    per_device_train_batch_size=4,
    learning_rate=2e-5,
    logging_steps=50,
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
)
trainer.train()
```

### Use as RAG Knowledge Base

```python
from datasets import load_dataset

# Load AI/ML examples for a security RAG system
aiml = load_dataset("scthornton/securecode-v2.1", "ai_ml_security")

# Build a lookup by OWASP LLM category
by_category = {}
for example in aiml["train"]:
    cat = example["metadata"]["owasp_llm_2025"]
    by_category.setdefault(cat, []).append(example)

# Query: "How do I defend against prompt injection?"
prompt_injection_examples = by_category.get("OWASP LLM Top 10 - Prompt Injection", [])
print(f"Found {len(prompt_injection_examples)} prompt injection defense examples")
```

---

## Deduplication Analysis

SecureCode v2.1 was rigorously deduplicated against v2.0 before release:

| Comparison | ID Overlap | CVE Overlap | Verdict |
|------------|-----------|-------------|---------|
| v2.0 (1,209) vs v2.1 Traditional (219) | **0** | 10 shared CVEs | Clean -- same CVEs explored from different frameworks |
| v2.0 (1,209) vs v2.1 AI/ML (200) | **0** | 2 shared CVEs | Clean -- separate security domains |
| v2.1 Traditional (219) vs v2.1 AI/ML (200) | **0** | **0** | Completely separate datasets |

The 10 shared CVEs between v2.0 and v2.1 traditional (including CVE-2021-44228 Log4Shell, CVE-2022-22965 Spring4Shell) are intentional: v2.0 covers them with language-generic examples, while v2.1 provides framework-specific implementations with richer context.

---

## Considerations

### Intended Use

This dataset is designed for defensive security research and secure coding education. All vulnerability examples include corresponding hardened implementations with production-ready defenses.

**Recommended uses:**
- Fine-tuning code generation models to produce secure code by default
- Training vulnerability detection classifiers
- Building security-focused RAG retrieval systems for coding assistants
- Teaching developers OWASP Top 10 and OWASP LLM Top 10 categories through realistic examples
- Security awareness training and CTF challenge development

### Limitations

- **Framework coverage**: Focused on 9 web frameworks; does not cover mobile, embedded, or desktop application security
- **Language coverage**: JavaScript/TypeScript, Java, Python only; no Go, Rust, C/C++, PHP, or Ruby examples (these languages are covered in v2.0)
- **CVE currency**: CVEs range from 2013-2025; some older CVEs may have been superseded by newer advisories
- **Code testing**: Code examples have not been execution-tested in live environments; they are educational patterns, not copy-paste production code
- **AI/ML subset quality**: The AI/ML subset averages 80.2/100 vs 94.6/100 for traditional; lower-scoring examples may have thinner educational content
- **Single split**: No train/validation/test splits yet; CVE-stratified splitting is planned for v3.0

### Ethical Considerations

- All examples are defensive in nature -- designed to teach protection, not exploitation
- Vulnerable code examples are clearly labeled and accompanied by secure alternatives
- Real CVE references enable verification of claims against authoritative sources
- AI/ML attack patterns are presented with defenses, not as standalone exploitation guides
- The dataset should not be used for offensive security testing without proper authorization

### Bias Considerations

- Framework distribution is weighted toward Express.js (31.5%) and Spring Boot (22.8%) due to their prevalence in enterprise applications
- AI/ML examples are Python-only, reflecting the ML ecosystem's language preference
- Severity distribution skews toward CRITICAL/HIGH, as low-severity vulnerabilities are less impactful for security training
- Western-centric: Incident references primarily draw from English-language CVE databases and research papers

---

## Additional Information

### Creator

**Scott Thornton** -- AI Security Researcher, [perfecXion.ai](https://perfecxion.ai)

### Licensing

Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License (CC BY-NC-SA 4.0).

### Citation

If you use SecureCode v2.1 in your research, please cite:

```bibtex
@dataset{thornton2026securecode21,
  title={SecureCode v2.1: A Production-Grade Dataset for Training Security-Aware Code Generation Models},
  author={Thornton, Scott},
  year={2026},
  month={February},
  publisher={perfecXion.ai},
  url={https://huggingface.co/datasets/scthornton/securecode-v2.1},
  note={419 examples: 219 framework-specific web security + 200 OWASP LLM Top 10 AI/ML security examples. 5-tier quality methodology.}
}
```

For the original SecureCode v2.0 paper:

```bibtex
@misc{thornton2025securecode,
  title={SecureCode v2.0: A Production-Grade Dataset for Training Security-Aware Code Generation Models},
  author={Thornton, Scott},
  year={2025},
  month={December},
  publisher={perfecXion.ai},
  url={https://perfecxion.ai/articles/securecode-v2-dataset-paper.html},
  note={Dataset: https://huggingface.co/datasets/scthornton/securecode-v2}
}
```

### Version History

| Version | Date | Examples | Highlights |
|---------|------|----------|------------|
| **v2.0** | Dec 2025 | 1,209 | Baseline dataset, 11 languages, 11 OWASP categories, 8 fine-tuned models ([HuggingFace](https://huggingface.co/datasets/scthornton/securecode-v2)) |
| **v2.1** | Feb 2026 | +419 (new) | 9 frameworks with native code, 200 OWASP LLM Top 10 examples, 5-tier quality rubric, structured references |
| **v3.0** | Planned | 2,000-2,500 | Merged v2.0 + v2.1 + expanded AI/ML coverage, train/val/test splits, new model fine-tuning |

---

## Links

- **Research Paper**: [https://huggingface.co/papers/2512.18542](https://huggingface.co/papers/2512.18542)
- **Model Collection**: [https://huggingface.co/collections/scthornton/securecode](https://huggingface.co/collections/scthornton/securecode) (8 trained models)
- **Blog Post**: [https://huggingface.co/blog/scthornton/securecode-models](https://huggingface.co/blog/scthornton/securecode-models)
- **v2.1 GitHub**: [https://github.com/scthornton/securecode3](https://github.com/scthornton/securecode3)
- **v2.0 GitHub**: [https://github.com/scthornton/securecode-v2](https://github.com/scthornton/securecode-v2)
- **v2.0 HuggingFace**: [https://huggingface.co/datasets/scthornton/securecode-v2](https://huggingface.co/datasets/scthornton/securecode-v2)
- **OWASP Top 10:2021**: [https://owasp.org/Top10/](https://owasp.org/Top10/)
- **OWASP LLM Top 10:2025**: [https://owasp.org/www-project-top-10-for-large-language-model-applications/](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

---

## Contributing

We welcome contributions. See [CONTRIBUTING.md](https://github.com/scthornton/securecode3/blob/main/CONTRIBUTING.md) for guidelines on adding new vulnerability examples, improving existing content, and validation procedures.

---

## Acknowledgments

- Security research community for responsible disclosure practices
- Three anonymous security experts who provided independent validation of v2.0
- OWASP Foundation for maintaining both the Top 10 and LLM Top 10 taxonomies
- MITRE Corporation for the CVE database and CWE classification system
- Authors of the 194 research papers cited in the AI/ML security subset
