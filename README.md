# SecureCode v2.1

**Production-grade security training dataset** for AI coding assistants. 219 examples of real-world web application vulnerabilities with vulnerable code, exploitation context, and hardened implementations across 9 frameworks.

Built by [perfecXion.ai](https://perfecxion.ai) for training models that write secure code by default.

---

## Dataset Overview

**219 production-ready examples** covering OWASP Top 10 web application security categories:

| Framework | Examples | Languages |
|-----------|----------|-----------|
| Express.js | 69 | JavaScript/TypeScript |
| Spring Boot | 50 | Java |
| React | 18 | JavaScript/TypeScript |
| Next.js | 17 | JavaScript/TypeScript |
| FastAPI | 16 | Python |
| GraphQL | 15 | JavaScript |
| SQLAlchemy | 14 | Python |
| Flask | 12 | Python |
| Vue.js | 8 | JavaScript |

### Quality Metrics

| Metric | Value |
|--------|-------|
| Average quality score | 94.6/100 (capped at 95) |
| Raw audit average | 98.2/100 |
| Minimum score | 90/100 |
| Files below 85 | 0 |
| Valid JSON | 219/219 (100%) |
| 4-turn conversations | 219/219 (100%) |
| Valid CVE grounding | 219/219 (100%) |

### Vulnerability Categories

Authentication failures, cryptographic weaknesses, broken access control, injection (SQL, NoSQL, command, template, LDAP, SpEL), security misconfiguration, insecure design, vulnerable components, SSRF, XXE, deserialization, path traversal, CSRF, logging failures, and framework-specific issues (middleware ordering, token storage, cookie configuration, component scanning).

---

## Dataset Structure

Each example is a single JSON file with this structure:

```json
{
  "id": "express_js-injection-sql-000001",
  "metadata": {
    "lang": "javascript",
    "category": "injection",
    "subcategory": "sql",
    "owasp_2021": "A03:2021-Injection",
    "cwe": "CWE-89",
    "severity": "critical",
    "complexity": "intermediate"
  },
  "context": {
    "cve": "CVE-2022-23529",
    "real_world_incident": "Description of the vulnerability and its real-world impact",
    "impact": "Data breach affecting 100K+ records",
    "attack_vector": "Step-by-step exploitation path",
    "affected_versions": "express < 4.18.2",
    "discovery_date": "2022-12-01",
    "remediation_date": "2022-12-05",
    "references": [
      {"type": "advisory", "id_or_url": "https://nvd.nist.gov/vuln/detail/CVE-2022-23529"}
    ]
  },
  "conversations": [
    {"from": "human", "content": "How do I implement [feature]?"},
    {"from": "assistant", "content": "## Vulnerable Implementation\n[code + exploitation]\n## Secure Implementation\n### Tier 1: Critical Fix\n[code]\n### Tier 2: Essential Defenses\n[defense-in-depth]\n### Tier 3: Production Hardening\n[monitoring + testing]"},
    {"from": "human", "content": "How do I deploy and maintain this securely?"},
    {"from": "assistant", "content": "[Operational guidance, CI/CD, monitoring, security testing]"}
  ],
  "security_assertions": {
    "exploit_scenario": "Description of how the vulnerability is exploited",
    "secure_properties": ["input_validation", "parameterized_queries"],
    "negative_properties": ["sql_injection", "data_exfiltration"],
    "tooling_signals": {"sast_rule": "sql-injection-detection"}
  },
  "validation": {
    "syntax_valid": true,
    "has_vulnerable_code": true,
    "has_secure_code": true
  },
  "quality_score": 95
}
```

### 4-Turn Conversation Format

- **Turn 1 (Human):** Developer asks how to implement a feature
- **Turn 2 (Assistant):** Vulnerable implementation with exploitation context, then secure implementation with Tier 1/2/3 defense layers, common mistakes section
- **Turn 3 (Human):** Follow-up about deployment, testing, or operational security
- **Turn 4 (Assistant):** Production guidance including CI/CD integration, monitoring, security testing checklists, lab setup, and performance considerations

---

## Quality Methodology

Every example is scored against a 5-tier rubric (100 points total):

| Tier | Points | What It Checks |
|------|--------|----------------|
| T1: Correctness | 40 | No empty catch blocks, no bare except:pass, no placeholder tokens |
| T2: Security Hardening | 20 | 5+ defense-in-depth control categories present |
| T3: Real-World Grounding | 15 | Valid CVE, discovery/remediation dates, affected versions, 2+ references |
| T4: Educational | 15 | Tier 1/2/3 structure, Common Mistakes section, lab setup, prerequisites |
| T5: Production | 10 | Security testing (SAST/DAST), monitoring, deployment, performance guidance |

The `quality_score` field in each file is capped at 95 to leave room for expert human review.

---

## Getting Started

### Browse Examples

```bash
# List all examples
ls generation/outputs/v2-1-production-ready/

# View a specific example
python3 -m json.tool generation/outputs/v2-1-production-ready/express_js-injection-sql-000001.jsonl

# Count by framework
ls generation/outputs/v2-1-production-ready/ | cut -d'-' -f1-2 | sort | uniq -c | sort -rn
```

### Load for Training

```python
import json, glob

examples = []
for path in glob.glob('generation/outputs/v2-1-production-ready/*.jsonl'):
    with open(path) as f:
        examples.append(json.load(f))

print(f"Loaded {len(examples)} examples")
print(f"Frameworks: {set(e['id'].split('-')[0] for e in examples)}")
```

### Validate Quality

```bash
python3 scripts/audit_v2_1_production_ready.py
```

---

## Repository Structure

```
securecode3/
├── README.md                          # This file
├── MODELCARD.md                       # Dataset model card
├── QUALITY-REPORT.md                  # Quality audit results
├── CONTRIBUTING.md                    # Contribution guidelines
├── SECURITY.md                        # Security policy
├── LICENSE                            # MIT License
├── generation/
│   └── outputs/
│       └── v2-1-production-ready/     # 219 production JSONL files (golden dataset)
├── completed-examples/                # 200 AI/ML examples (reserved for v3.0)
├── downloaded-examples-latest/        # SecureCode v2 baseline from HuggingFace
├── docs/                              # Enhancement specs and planning docs
├── scripts/                           # Audit and validation scripts
└── archive/                           # Intermediate outputs and old reports
```

---

## Versioning

- **SecureCode v2** (baseline): ~1,209 examples on [HuggingFace](https://huggingface.co/datasets/scthornton/securecode-v2)
- **SecureCode v2.1** (this release): 219 new examples with enhanced quality methodology
- **SecureCode v3.0** (planned): v2.1 + 200 AI/ML examples + 800-1,000 expanded AI/ML coverage

---

## Security and Ethics

This dataset is **defensive research**. All examples teach secure coding practices, help defenders understand attack patterns, and support responsible security research.

Every vulnerability example includes a corresponding hardened implementation. The dataset is not designed for offensive exploitation.

See [SECURITY.md](SECURITY.md) for responsible disclosure and usage guidelines.

---

## Citation

```bibtex
@dataset{thornton2026securecode,
  title={SecureCode v2.1: Security Training Dataset for AI Coding Assistants},
  author={Thornton, Scott},
  year={2026},
  publisher={perfecXion.ai},
  url={https://github.com/scthornton/securecode3}
}
```

---

## License

Released under the **MIT License**. See [LICENSE](LICENSE) for full terms.

---

**Version:** 2.1
**Last Updated:** February 2026
**Status:** Production-ready (219/219 examples, 94.6/100 average quality)
