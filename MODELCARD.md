---
language:
- code
- en
license: cc-by-nc-sa-4.0
size_categories:
- 1K<n<10K
task_categories:
- text-generation
- question-answering
pretty_name: SecureCode v2.1
tags:
- security
- owasp
- cve
- secure-coding
- vulnerability-detection
- cybersecurity
- code-security
- ai-safety
- defense-in-depth
- incident-grounding
- training-data
- code-generation
- penetration-testing
- siem
arxiv: 2512.18542
dataset_info:
- config_name: v2.0-baseline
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
    - name: technique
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
  - name: context
    struct:
    - name: real_world_incident
      dtype: string
    - name: impact
      dtype: string
    - name: attack_vector
      dtype: string
    - name: business_impact
      dtype: string
    - name: cve
      dtype: string
    - name: year
      dtype: int64
  - name: conversations
    sequence:
      struct:
      - name: turn
        dtype: int64
      - name: from
        dtype: string
      - name: value
        dtype: string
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
  splits:
  - name: train
    num_examples: 1216
- config_name: v2.1-additions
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
configs:
- config_name: v2.0-baseline
  data_files:
  - split: train
    path: data/v2.0-baseline/*.jsonl
- config_name: v2.1-additions
  data_files:
  - split: train
    path: data/v2.1-additions/*.jsonl
---
<center>

SecureCode v2.1: Production-Grade Dataset for Security-Aware Code Generation

</center>

<div align="center">

![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-blue.svg)
![Examples](https://img.shields.io/badge/examples-1%2C435-green.svg)
![Languages](https://img.shields.io/badge/languages-12-orange.svg)
![Frameworks](https://img.shields.io/badge/frameworks-9%20new-purple.svg)
![Quality](https://img.shields.io/badge/v2.1_quality-94.6%2F100-brightgreen.svg)
![CVEs](https://img.shields.io/badge/unique_CVEs-475-blue.svg)

**1,435 security vulnerability examples combining the complete SecureCode v2.0 baseline (1,216 examples across 12 languages) with 219 new framework-specific web security examples featuring 9 production frameworks, incident grounding, and comprehensive operational guidance**

[Paper](https://huggingface.co/papers/2512.18542) | [GitHub](https://github.com/scthornton/securecode3) | [Dataset](https://huggingface.co/datasets/scthornton/securecode-v2.1) | [Model Collection](https://huggingface.co/collections/scthornton/securecode) | [Blog Post](https://huggingface.co/blog/scthornton/securecode-models) | [v2.0 Dataset](https://huggingface.co/datasets/scthornton/securecode-v2)

</div>

---

## Overview

SecureCode v2.1 is a superset of [SecureCode v2.0](https://huggingface.co/datasets/scthornton/securecode-v2), combining the **complete v2.0 baseline** (1,216 examples) with **219 new framework-specific web security examples**. The result is **1,435 total examples** — the most comprehensive open dataset for training security-aware code generation models.

The 219 new examples target a key gap in v2.0: framework-specific secure coding patterns. Where v2.0 provides language-generic examples, v2.1 adds implementations using the actual middleware, annotations, and security APIs developers use in production — Express.js helmet chains, Spring Boot SecurityFilterChain beans, FastAPI dependency injection, React DOMPurify patterns, and more.

### Why SecureCode v2.1?

**The Problem:** AI coding assistants produce vulnerable code in 45% of security-relevant scenarios (Veracode 2025). Language-generic secure coding examples don't transfer well to real-world frameworks — a developer using Express.js needs `helmet()` middleware patterns, not abstract "set security headers" advice.

**The Solution:** SecureCode v2.1 adds:

- **Framework-Native Secure Code** -- Express.js middleware chains, Spring Boot security configs, React XSS guards, FastAPI dependency injection patterns — not language-generic pseudocode
- **5-Tier Quality Methodology** -- Every new example scores 90+/100 on a rigorous T1-T5 audit rubric covering correctness, hardening, grounding, education, and production readiness
- **Enhanced Incident Grounding** -- 73 new unique CVEs with structured references including advisory URLs, discovery/remediation dates, and affected versions
- **Educational Scaffolding** -- Tier 1/2/3 defense layers, Common Mistakes sections, lab setup instructions, and security testing checklists

### What's New vs. v2.0

| Feature | v2.0 | v2.1 |
|---------|------|------|
| **Total examples** | 1,216 | **1,435** (+219 new) |
| **Framework-specific code** | Language-generic | 9 frameworks with native patterns |
| **Quality methodology** | Manual validation | Automated 5-tier rubric (T1-T5) for new examples |
| **Incident grounding** | CVE references | CVEs + structured references with dates + versions |
| **Schema** | 5 top-level fields | New examples add `quality_score`, `security_assertions` |
| **References** | Inline CVE mentions | Structured references with type, URL, advisory ID |
| **Educational scaffolding** | Flat content | Tier 1/2/3 defense layers, Common Mistakes, lab setup |
| **Production guidance** | SIEM/logging | + security testing checklists, monitoring, performance |
| **Languages** | 12 | 12 (same) + focused framework coverage in JS/TS, Java, Python |
| **Unique CVEs** | 412 | **475** (+73 new, 10 shared for framework-specific treatment) |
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

These models were trained on v2.0 data. Fine-tuning with v2.1's framework-specific examples is planned for the next model release.

**Training Infrastructure:** Google Cloud Platform (GCP) A100 instances (2x A100 40GB), LoRA fine-tuning with 4-bit quantization (QLoRA), ~1-2 hours per model, ~$400 total for all 8 models.

**Read More:** [SecureCode Models: Training Security-Aware Code Generation](https://huggingface.co/blog/scthornton/securecode-models)

---

## Dataset Statistics

### Combined Overview

| Metric | Value |
|--------|-------|
| **Total Examples** | 1,435 |
| **v2.0 Baseline** | 1,216 examples (`v2.0-baseline` config) |
| **v2.1 Additions** | 219 examples (`v2.1-additions` config) |
| **Programming Languages** | 12 (Python, JavaScript, Java, Go, PHP, C#, TypeScript, Ruby, Rust, YAML, Kotlin, C#) |
| **Web Frameworks (new)** | 9 (Express.js, Spring Boot, React, Next.js, FastAPI, GraphQL, SQLAlchemy, Flask, Vue.js) |
| **Combined Unique CVEs** | 475 |
| **Combined Unique CWEs** | 68 |
| **OWASP Top 10:2021 Categories** | 12 |
| **Conversation Structure** | 4 turns (user-assistant-user-assistant) |

### v2.0 Baseline: Category Distribution (1,216 examples)

| Category | Examples | Percentage |
|----------|----------|------------|
| **Authentication Failures** | 198 | 16.3% |
| **Injection** | 186 | 15.3% |
| **Broken Access Control** | 179 | 14.7% |
| **Security Misconfiguration** | 134 | 11.0% |
| **Cryptographic Failures** | 115 | 9.5% |
| **Vulnerable Components** | 85 | 7.0% |
| **Insecure Design** | 84 | 6.9% |
| **Integrity Failures** | 80 | 6.6% |
| **Logging Failures** | 59 | 4.9% |
| **AI/ML Security** | 50 | 4.1% |
| **SSRF** | 45 | 3.7% |
| **Broken Authentication** | 1 | 0.1% |
| **Total** | **1,216** | **100%** |

### v2.0 Baseline: Language Distribution (1,216 examples)

| Language | Examples | Percentage |
|----------|----------|------------|
| **Python** | 245 | 20.1% |
| **JavaScript** | 245 | 20.1% |
| **Java** | 190 | 15.6% |
| **Go** | 158 | 13.0% |
| **PHP** | 100 | 8.2% |
| **C#** | 86 | 7.1% |
| **TypeScript** | 72 | 5.9% |
| **Ruby** | 49 | 4.0% |
| **Rust** | 29 | 2.4% |
| **YAML** | 24 | 2.0% |
| **Kotlin** | 18 | 1.5% |
| **Total** | **1,216** | **100%** |

### v2.1 Additions: Framework Distribution (219 examples)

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

### v2.1 Additions: Vulnerability Categories (219 examples)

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

### Severity Distribution

| Severity | v2.0 Baseline | v2.1 Additions | Combined |
|----------|--------------|----------------|----------|
| **CRITICAL** | 971 | 214 | 1,185 (82.6%) |
| **HIGH** | 195 | 5 | 200 (13.9%) |
| **MEDIUM** | 50 | 0 | 50 (3.5%) |
| **Total** | **1,216** | **219** | **1,435** |

---

## What's New in v2.1

### 1. Framework-Native Secure Code

Unlike language-generic datasets, every v2.1 addition uses **framework-specific idioms, APIs, and security middleware**. You get secure patterns you can actually deploy:

- **Express.js:** `helmet()` middleware chains, `express-rate-limit`, `csurf` CSRF protection, `express-validator` input sanitization
- **Spring Boot:** `@PreAuthorize` annotations, `SecurityFilterChain` beans, `BCryptPasswordEncoder`, `@Valid` bean validation
- **React/Next.js:** `DOMPurify` sanitization, Content Security Policy headers, `next-auth` session handling, server-side validation
- **FastAPI:** `Depends()` injection for auth, Pydantic model validation, `SQLAlchemy` parameterized queries, `python-jose` JWT handling
- **GraphQL:** Query depth limiting, field-level authorization, rate limiting per operation, introspection controls

### 2. Enhanced Incident Grounding with Structured References

Every v2.1 addition ties to documented security incidents with structured metadata:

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

### 3. 4-Turn Conversational Structure

Both configs share the same conversational format — a realistic developer-AI workflow:

**Turn 1 (Human):** Developer requests functionality with a security-relevant context
**Turn 2 (Assistant):** Provides vulnerable implementation, secure implementation, and attack demonstration
**Turn 3 (Human):** Asks follow-up about edge cases, scaling, or advanced scenarios
**Turn 4 (Assistant):** Delivers defense-in-depth operational guidance including monitoring, testing, and production deployment

### 4. Educational Scaffolding (v2.1 Additions)

Every v2.1 addition includes structured educational content:

- **Tier 1/2/3 Defense Layers** -- Progressive defense architecture from basic to advanced
- **Common Mistakes Section** -- Patterns developers frequently get wrong, with explanations of why
- **Lab Setup Instructions** -- Docker-based reproducible environments for hands-on testing
- **Prerequisites** -- Required knowledge and tools listed upfront
- **Security Testing Checklists** -- SAST, DAST, and manual testing procedures

### 5. Rigorous 5-Tier Quality Methodology (v2.1 Additions)

Every v2.1 addition is scored against an automated rubric:

| Tier | Weight | What It Checks |
|------|--------|----------------|
| **T1: Correctness** | 40/100 | No empty catch blocks, no bare `except:pass`, no placeholder tokens (TODO/FIXME/REPLACE), syntactically valid code |
| **T2: Security Hardening** | 20/100 | 5+ defense-in-depth control categories present (authn/authz, crypto, input validation, logging, error handling) |
| **T3: Real-World Grounding** | 15/100 | Valid CVE ID, discovery and remediation dates, affected versions, 2+ references |
| **T4: Educational** | 15/100 | Tier 1/2/3 defense structure, Common Mistakes section, lab setup, prerequisites |
| **T5: Production** | 10/100 | Security testing checklists (SAST/DAST), monitoring, deployment guidance, performance considerations |

### Quality Results (v2.1 Additions)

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

---

## Dataset Structure

### Configurations

This dataset contains two configurations:

| Config | Examples | Description |
|--------|----------|-------------|
| `v2.0-baseline` | 1,216 | Complete SecureCode v2.0 dataset — 12 languages, 12 OWASP categories |
| `v2.1-additions` | 219 | New framework-specific web security examples with enhanced schema |

### v2.0 Baseline Schema

```json
{
  "id": "auth_failures-000042",
  "metadata": {
    "lang": "python",
    "category": "broken_authentication",
    "subcategory": "authentication_failures",
    "owasp_2021": "A07:2021-Identification and Authentication Failures",
    "cwe": "CWE-287",
    "severity": "CRITICAL",
    "complexity": "moderate",
    "created": "2025-11-30",
    "validated": false
  },
  "context": {
    "real_world_incident": "2024 JWT algorithm confusion attacks in multiple SaaS platforms",
    "impact": "Authentication bypass, unauthorized access to user accounts",
    "attack_vector": "Algorithm confusion (HS256 vs RS256) and missing signature validation",
    "cve": "CVE-2023-29374",
    "year": 2024
  },
  "conversations": [
    {"turn": 1, "from": "human", "value": "How do I safely accept user input..."},
    {"turn": 2, "from": "assistant", "value": "## Vulnerable Code\n...## Secure Code\n..."},
    {"turn": 3, "from": "human", "value": "What about edge cases..."},
    {"turn": 4, "from": "assistant", "value": "## Defense-in-Depth\n..."}
  ],
  "validation": {
    "syntax_check": "passed",
    "security_review": "passed",
    "code_execution": "not_tested",
    "encoding_check": "passed",
    "duplication_check": "passed",
    "reviewed_by": "automated_v2.0",
    "review_date": "2025-12-01",
    "issues": []
  }
}
```

### v2.1 Additions Schema

The v2.1 additions extend the v2.0 schema with additional fields:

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

### Key Schema Differences Between Configs

| Field | `v2.0-baseline` | `v2.1-additions` |
|-------|-----------------|-------------------|
| **New metadata fields** | -- | `grounding_tier`, `framework_native` |
| **Context: references** | Not present | Structured `{type, id, url}` array |
| **Context: dates** | Not present | `discovery_date`, `remediation_date` |
| **Context: versions** | Not present | `affected_versions` |
| **security_assertions** | Not present | `exploit_scenario`, `secure_properties`, `negative_properties`, `tooling_signals` |
| **quality_score** | Not present | Integer 0-95 |
| **Conversations** | Same 4-turn format | Same 4-turn format |

---

## Usage

### Load with Hugging Face Datasets

```python
from datasets import load_dataset

# Load both configurations
baseline = load_dataset("scthornton/securecode-v2.1", "v2.0-baseline")
additions = load_dataset("scthornton/securecode-v2.1", "v2.1-additions")

# Access training data
base_train = baseline["train"]    # 1,216 examples
new_train = additions["train"]    # 219 examples

print(f"v2.0 baseline: {len(base_train)} examples")
print(f"v2.1 additions: {len(new_train)} examples")
print(f"Total: {len(base_train) + len(new_train)} examples")

# Inspect a v2.0 example
example = base_train[0]
print(f"Category: {example['metadata']['category']}")
print(f"CVE: {example['context']['cve']}")

# Inspect a v2.1 addition
example = new_train[0]
print(f"Framework: {example['id'].split('-')[0]}")
print(f"CVE: {example['context']['cve']}")
print(f"Quality: {example['quality_score']}/100")
```

### Combine Both Configs for Training

```python
from datasets import load_dataset, concatenate_datasets

# Load and combine (conversations field is compatible)
baseline = load_dataset("scthornton/securecode-v2.1", "v2.0-baseline")
additions = load_dataset("scthornton/securecode-v2.1", "v2.1-additions")

# For training, you typically only need the conversations
# Both configs share the same 4-turn conversation structure
print(f"Combined: {len(baseline['train']) + len(additions['train'])} examples")
```

### Fine-Tuning Example

```python
from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments
from datasets import load_dataset, concatenate_datasets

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

# Load both configs
baseline = load_dataset("scthornton/securecode-v2.1", "v2.0-baseline")
additions = load_dataset("scthornton/securecode-v2.1", "v2.1-additions")

# Map conversations (both share same format)
base_formatted = baseline["train"].map(format_conversation)
adds_formatted = additions["train"].map(format_conversation)

# Combine
train_dataset = concatenate_datasets([base_formatted, adds_formatted])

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

# Load v2.1 additions for framework-specific lookup
additions = load_dataset("scthornton/securecode-v2.1", "v2.1-additions")

# Build a lookup by framework
by_framework = {}
for example in additions["train"]:
    framework = example["id"].split("-")[0]  # e.g., "express_js", "spring_boot"
    by_framework.setdefault(framework, []).append(example)

# Query: "How do I prevent SQL injection in Express.js?"
express_examples = by_framework.get("express_js", [])
injection_examples = [e for e in express_examples if e["metadata"]["category"] == "injection"]
print(f"Found {len(injection_examples)} Express.js injection defense examples")
```

---

## Deduplication Analysis

SecureCode v2.1 was rigorously deduplicated before release:

| Comparison | ID Overlap | CVE Overlap | Verdict |
|------------|-----------|-------------|---------|
| v2.0 Baseline (1,216) vs v2.1 Additions (219) | **0** | 10 shared CVEs | Clean -- same CVEs explored from different frameworks |

The 10 shared CVEs (including CVE-2021-44228 Log4Shell, CVE-2022-22965 Spring4Shell) are intentional: v2.0 covers them with language-generic examples, while v2.1 provides framework-specific implementations with richer context, structured references, and operational guidance.

---

## Considerations

### Intended Use

This dataset is designed for defensive security research and secure coding education. All vulnerability examples include corresponding hardened implementations with production-ready defenses.

**Recommended uses:**
- Fine-tuning code generation models to produce secure code by default
- Training vulnerability detection classifiers
- Building security-focused RAG retrieval systems for coding assistants
- Teaching developers OWASP Top 10 categories through realistic framework-specific examples
- Security awareness training and CTF challenge development

### Limitations

- **Framework coverage**: v2.1 additions focus on 9 web frameworks; v2.0 baseline provides broader but language-generic coverage
- **v2.1 language focus**: New additions cover JavaScript/TypeScript, Java, and Python only; other languages are available in the v2.0 baseline (Go, PHP, C#, Ruby, Rust, Kotlin, YAML)
- **CVE currency**: CVEs range from 2013-2025; some older CVEs may have been superseded by newer advisories
- **Code testing**: Code examples have not been execution-tested in live environments; they are educational patterns, not copy-paste production code
- **Single split**: No train/validation/test splits; CVE-stratified splitting is planned for v3.0
- **Schema difference**: The two configs have slightly different schemas; see the schema comparison table above

### Ethical Considerations

- All examples are defensive in nature -- designed to teach protection, not exploitation
- Vulnerable code examples are clearly labeled and accompanied by secure alternatives
- Real CVE references enable verification of claims against authoritative sources
- The dataset should not be used for offensive security testing without proper authorization

### Bias Considerations

- v2.1 framework distribution is weighted toward Express.js (31.5%) and Spring Boot (22.8%) due to their prevalence in enterprise applications
- v2.0 baseline language distribution is balanced between Python (20.1%) and JavaScript (20.1%), with Java (15.6%) and Go (13.0%) following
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
  note={1,435 examples: 1,216 v2.0 baseline + 219 framework-specific web security additions. 9 frameworks, 12 languages, 475 unique CVEs, 5-tier quality methodology.}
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
| **v2.0** | Dec 2025 | 1,216 | Baseline dataset, 12 languages, 12 OWASP categories, 8 fine-tuned models ([HuggingFace](https://huggingface.co/datasets/scthornton/securecode-v2)) |
| **v2.1** | Feb 2026 | 1,435 | v2.0 baseline + 219 framework-specific additions, 9 frameworks, 5-tier quality rubric, structured references |
| **v3.0** | Planned | 2,000-2,500 | v2.1 + expanded AI/ML security coverage (OWASP LLM Top 10), train/val/test splits, new model fine-tuning |

---

## Links

- **Research Paper**: [https://huggingface.co/papers/2512.18542](https://huggingface.co/papers/2512.18542)
- **Model Collection**: [https://huggingface.co/collections/scthornton/securecode](https://huggingface.co/collections/scthornton/securecode) (8 trained models)
- **Blog Post**: [https://huggingface.co/blog/scthornton/securecode-models](https://huggingface.co/blog/scthornton/securecode-models)
- **v2.1 GitHub**: [https://github.com/scthornton/securecode3](https://github.com/scthornton/securecode3)
- **v2.0 GitHub**: [https://github.com/scthornton/securecode-v2](https://github.com/scthornton/securecode-v2)
- **v2.0 HuggingFace**: [https://huggingface.co/datasets/scthornton/securecode-v2](https://huggingface.co/datasets/scthornton/securecode-v2)
- **OWASP Top 10:2021**: [https://owasp.org/Top10/](https://owasp.org/Top10/)

---

## Contributing

We welcome contributions. See [CONTRIBUTING.md](https://github.com/scthornton/securecode3/blob/main/CONTRIBUTING.md) for guidelines on adding new vulnerability examples, improving existing content, and validation procedures.

---

## Acknowledgments

- Security research community for responsible disclosure practices
- Three anonymous security experts who provided independent validation of v2.0
- OWASP Foundation for maintaining the Top 10 taxonomy
- MITRE Corporation for the CVE database and CWE classification system
