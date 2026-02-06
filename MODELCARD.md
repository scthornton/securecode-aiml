---
language:
- code
- en
license: mit
size_categories:
- n<1K
task_categories:
- text-generation
- question-answering
pretty_name: SecureCode v2.1
tags:
- web-security
- owasp-top-10
- secure-coding
- training-data
- code-generation
- vulnerability-detection
- defense-in-depth
- security-training
- cve-grounded
dataset_info:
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
    list:
    - name: from
      dtype: string
    - name: content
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
    dtype: int32
  splits:
  - name: train
    num_examples: 219
  download_size: 10000000
  dataset_size: 10000000
---

# SecureCode v2.1

## Dataset Description

SecureCode v2.1 is a curated dataset of 219 security training examples designed to teach AI coding assistants how to recognize and remediate web application vulnerabilities. Each example is grounded in a real CVE and includes vulnerable code, exploitation context, and a hardened implementation with defense-in-depth controls.

### Dataset Summary

- **Size:** 219 examples (10 MB)
- **Format:** JSONL (one JSON object per file)
- **Languages:** JavaScript/TypeScript, Java, Python
- **Frameworks:** Express.js (69), Spring Boot (50), React (18), Next.js (17), FastAPI (16), GraphQL (15), SQLAlchemy (14), Flask (12), Vue.js (8)
- **Quality:** 94.6/100 average (capped), 98.2/100 raw audit average, 0 files below 90

### Supported Tasks

- **Secure code generation**: Train models to produce security-hardened code by default
- **Vulnerability detection**: Train classifiers to identify insecure coding patterns
- **Security education**: Teach developers OWASP Top 10 categories through realistic examples
- **RAG retrieval**: Build security-focused retrieval systems for coding assistants

### Languages

Code examples are in JavaScript/TypeScript (Express.js, React, Next.js, GraphQL, Vue.js), Java (Spring Boot), and Python (FastAPI, Flask, SQLAlchemy).

## Dataset Structure

### Data Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique identifier (format: `framework-category-NNNNNN`) |
| `metadata` | object | Category, CWE, OWASP mapping, severity, complexity, language |
| `context` | object | CVE, incident description, impact, attack vector, affected versions, dates, references |
| `conversations` | array | 4-turn conversation: question, vulnerable+secure code, follow-up, operational guidance |
| `security_assertions` | object | Exploit scenario, secure/negative properties, tooling signals |
| `validation` | object | Syntax validity, presence of vulnerable/secure code |
| `quality_score` | integer | Quality score (0-95, capped) based on 5-tier audit rubric |

### Data Splits

Currently a single training split with 219 examples. Train/validation/test splits will be created for the v3.0 release with CVE-stratified sampling to prevent data leakage.

## Quality Methodology

Every example is scored against a 5-tier rubric:

| Tier | Weight | Criteria |
|------|--------|----------|
| T1: Correctness | 40/100 | No empty catch blocks, no bare except:pass, no placeholder tokens (TODO/FIXME/REPLACE) |
| T2: Security Hardening | 20/100 | 5+ defense-in-depth control categories (authn/authz, crypto, input validation, logging, error handling) |
| T3: Real-World Grounding | 15/100 | Valid CVE ID, discovery and remediation dates, affected versions, 2+ references |
| T4: Educational | 15/100 | Tier 1/2/3 defense structure, Common Mistakes section, lab setup, prerequisites |
| T5: Production | 10/100 | Security testing checklists (SAST/DAST), monitoring, deployment guidance, performance considerations |

### Current Results

| Metric | Value |
|--------|-------|
| T1 pass rate | 100% (0 issues across 219 files) |
| T2 pass rate | 100% |
| T3 pass rate | 100% (all 219 have valid CVE, dates, versions, references) |
| T4 pass rate | 100% (all 219 have Tier structure, Common Mistakes, lab setup) |
| T5 pass rate | 100% |
| Overall average | 98.2/100 raw, 94.6/100 capped |
| Minimum score | 90/100 |
| Files at 95+ | 193/219 (88%) |

## Considerations

### Intended Use

This dataset is designed for defensive security research and secure coding education. All vulnerability examples include corresponding hardened implementations with production-ready defenses.

### Limitations

- **Framework coverage**: Focused on 9 web frameworks; does not cover mobile, embedded, or desktop application security
- **Language coverage**: JavaScript/TypeScript, Java, Python only; no Go, Rust, C/C++ examples
- **CVE currency**: CVEs range from 2013-2025; some older CVEs may have been superseded by newer advisories
- **Code testing**: Code examples have not been execution-tested in live environments; they are educational patterns, not copy-paste production code

### Ethical Considerations

- All examples are defensive in nature — designed to teach protection, not exploitation
- Vulnerable code examples are clearly labeled and accompanied by secure alternatives
- Real CVE references enable verification of claims against authoritative sources
- The dataset should not be used for offensive security testing without proper authorization

## Additional Information

### Creator

**Scott Thornton** — AI Security Researcher, [perfecXion.ai](https://perfecxion.ai)

### Licensing

MIT License

### Citation

```bibtex
@dataset{thornton2026securecode,
  title={SecureCode v2.1: Security Training Dataset for AI Coding Assistants},
  author={Thornton, Scott},
  year={2026},
  publisher={perfecXion.ai},
  url={https://github.com/scthornton/securecode3}
}
```

### Version History

| Version | Date | Examples | Notes |
|---------|------|----------|-------|
| v2.0 | 2025 | 1,209 | Baseline on HuggingFace |
| v2.1 | Feb 2026 | 219 (new) | Enhanced quality methodology, 9 frameworks, CVE-grounded |
| v3.0 | Planned | 2,000-2,500 | v2.1 + AI/ML security examples |
