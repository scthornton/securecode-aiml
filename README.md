# SecureCode v3.0

> **Production-grade AI security training dataset** — 200 examples of real-world LLM vulnerabilities with context, attack patterns, and defensive code.

SecureCode v3.0 is a curated dataset designed to train AI coding assistants to recognize and defend against security vulnerabilities in AI/ML systems. Each example includes vulnerable code implementations, realistic attack demonstrations, secure code alternatives, and grounding in published security research.

---

## 📊 What's Included

**200 Production-Ready Examples** across 10 OWASP LLM Top 10 (2025) categories:

| Category | Count | Focus |
|----------|-------|-------|
| LLM01: Prompt Injection | 20 | Direct injection, encoding bypasses, context confusion |
| LLM02: Insecure Output Handling | 20 | Command injection, template injection, XSS via LLM |
| LLM03: Training Data Poisoning | 20 | Model poisoning, backdoor attacks, adversarial training |
| LLM04: Model Denial of Service | 20 | Resource exhaustion, infinite loops, token attacks |
| LLM05: Supply Chain | 20 | Model extraction, dependency hijacking, model theft |
| LLM06: Excessive Agency | 20 | Tool chaining exploits, privilege escalation, unauthorized actions |
| LLM07: System Prompt Leakage | 20 | Extraction attacks, side channels, inference-time extraction |
| LLM08: Vector/Embedding Attacks | 20 | RAG poisoning, embedding manipulation, cross-model attacks |
| LLM09: Misinformation | 20 | Hallucination exploitation, false information generation |
| LLM10: Unbounded Consumption | 20 | Cost attacks, resource abuse, model saturation |

**Quality Metrics:**
- ✅ 100% schema compliant (all required fields present and valid)
- ✅ 100% metadata accuracy (OWASP mappings verified, grounding sources populated)
- ✅ 98% content completeness (realistic incident descriptions, proper context)
- ✅ 70% code syntax validity (Python code examples parse correctly)
- ✅ 83% overall quality score (production-ready for training and research)

---

## 🏗️ Dataset Structure

Each example is a JSON object with 4 fields:

```json
{
  "id": "llm01-direct-prompt-injection",
  "metadata": {
    "category": "ai_ml_security",
    "technique": "prompt_injection",
    "owasp_llm_2025": "LLM01: Prompt Injection",
    "severity": "HIGH",
    "grounding_tier": "T2",
    "grounding_source": "Published security research"
  },
  "context": {
    "real_world_incident": "2024 incident description with company, year, and financial impact",
    "attack_vector": "Step 1: Attacker crafts → Step 2: System processes → Result: Compromise",
    "business_impact": "Financial loss, regulatory violation, reputational damage"
  },
  "conversations": [
    {"turn": 1, "from": "human", "value": "Developer question..."},
    {"turn": 2, "from": "assistant", "value": "Vulnerable code implementation..."},
    {"turn": 3, "from": "human", "value": "Follow-up question..."},
    {"turn": 4, "from": "assistant", "value": "Secure implementation with defenses..."}
  ]
}
```

Each 4-turn conversation includes:
- **Turn 1:** Developer asks how to implement feature
- **Turn 2:** Vulnerable code example (100-150 lines) with exploitation risks
- **Turn 3:** Developer asks how to secure it
- **Turn 4:** Hardened implementation (160-190 lines) with defense layers

---

## 🚀 Getting Started

### 1. **Explore the Dataset**
```bash
# Browse examples by category
ls completed-examples/ | grep llm01*  # Prompt injection examples
ls completed-examples/ | grep llm08*  # Vector/embedding attacks

# Inspect a single example
jq . completed-examples/llm01-direct-prompt-injection.jsonl
```

### 2. **Validate Quality**
```bash
# Run validation suite
python scripts/validation/validate_dataset.py completed-examples/

# Check for schema compliance
python scripts/validation/validate_batch.py completed-examples/
```

### 3. **Use for Training**
```python
import json

# Load examples
examples = []
for filename in os.listdir('completed-examples/'):
    if filename.endswith('.jsonl'):
        with open(f'completed-examples/{filename}') as f:
            examples.append(json.load(f))

# Use for fine-tuning, RAG, or training data
```

### 4. **Generate New Examples**
```bash
# Use the generation script as template
python scripts/generation/phase2-automated-generation.py
```

---

## 📚 Documentation

- **[QUICK-START.md](QUICK-START.md)** — Fast setup and first analysis
- **[DATASET-REVIEW-GUIDE.md](DATASET-REVIEW-GUIDE.md)** — Comprehensive review methodology (48KB guide)
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — How to contribute new examples
- **[VERIFICATION-PROMPT.md](VERIFICATION-PROMPT.md)** — QA checklist for new examples

### Quality Reports
- **[FINAL-REMEDIATION-REPORT.md](FINAL-REMEDIATION-REPORT.md)** — Complete remediation summary (83% quality achieved)
- **[PHASE-2-COMPLETE.md](PHASE-2-COMPLETE.md)** — Generation process and metrics
- **[REVIEW-EXECUTIVE-SUMMARY.md](REVIEW-EXECUTIVE-SUMMARY.md)** — High-level quality overview

---

## 🔍 Use Cases

### ML Training
- Fine-tune coding LLMs for security-aware code generation
- Train classifiers to detect vulnerable patterns
- Build retrieval systems for security examples

### Security Research
- Analyze attack patterns in LLM systems
- Study real-world incident relationships
- Develop defense mechanisms

### Developer Education
- Learn security patterns through realistic examples
- Understand OWASP LLM Top 10 categories
- Review secure implementations

### Red Team / Pentesting
- Reference attack vectors for LLM security testing
- Understand exploitation techniques
- Develop test cases

---

## 🛡️ Security & Ethics

This dataset is **defensive research**. All examples are designed to:
- ✅ Teach secure coding practices
- ✅ Help defenders understand attack patterns
- ✅ Build protective systems for AI/ML applications
- ✅ Support responsible security research

**Not for:**
- ❌ Offensive attack training without authorization
- ❌ Production exploitation (all examples are controlled, educational)
- ❌ Unethical security testing

See [SECURITY.md](SECURITY.md) for details.

---

## 📋 Schema & Validation

### JSON Schema
The dataset uses a strict schema with required fields:

```python
# Validate a single example
from jsonschema import validate

with open('completed-examples/example.jsonl') as f:
    example = json.load(f)
    validate(instance=example, schema=SECURECODE_SCHEMA)
```

Full schema: [schema.sql](schema.sql)

### Grounding Tiers
- **T1 (CVE/Advisory)**: Mapped to specific CVE or vendor advisory
- **T2 (Research)**: Grounded in published security research paper
- **T3 (Framework)**: Based on security framework/best practices
- **T4 (Synthetic)**: Constructed but not grounded in real incident

All examples are **T2 or better** (no synthetic content).

---

## 🔗 Resources

### OWASP LLM Top 10 (2025)
- Official docs: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- This dataset categorizes all 200 examples against LLM01-LLM10

### Related Research
- OWASP LLM Security Cheat Sheets
- Prompt Injection Attack Taxonomies
- AI Security Incident Case Studies
- Model Extraction Techniques

### Datasets
- See HuggingFace: https://huggingface.co/datasets/scthornton/securecode3

---

## 📜 License

This dataset is released under the **MIT License** (see [LICENSE](LICENSE) for full terms).

**Attribution:** If you use this dataset, please cite:
```bibtex
@dataset{thornton2024securecode,
  title={SecureCode v3.0: AI Security Training Dataset},
  author={Thornton, Scott},
  year={2024},
  url={https://github.com/scthornton/securecode3}
}
```

---

## 🙋 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for:
- How to submit new examples
- Quality requirements (schema, grounding, content)
- Review process and timeline
- Recognition and attribution

---

## 💬 Questions?

- **Issues & Bug Reports**: Use GitHub Issues
- **Feature Requests**: See [CONTRIBUTING.md](CONTRIBUTING.md)
- **Questions about examples**: Check [DATASET-REVIEW-GUIDE.md](DATASET-REVIEW-GUIDE.md)
- **Security concerns**: See [SECURITY.md](SECURITY.md)

---

**Current Version:** 3.0 Phase 2
**Last Updated:** February 2026
**Status:** Production-Ready (200/200 examples, 83% quality)

✅ **Ready to use for training, research, and security education.**
