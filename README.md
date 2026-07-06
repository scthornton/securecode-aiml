---
license: cc-by-nc-sa-4.0
task_categories:
  - text-generation
language:
  - en
tags:
  - security
  - cybersecurity
  - ai-security
  - llm-security
  - owasp
  - vulnerable-code
  - secure-coding
  - training-data
  - defense-in-depth
  - prompt-injection
  - ai-ml
size_categories:
  - n<1K
pretty_name: SecureCode AI/ML
configs:
  - config_name: default
    data_files:
      - split: train
        path: train.parquet
---

# SecureCode AI/ML: AI/ML Security Training Dataset

Security training dataset for AI coding assistants covering the **OWASP LLM Top 10 2025** categories. 747 examples of AI/ML vulnerabilities with vulnerable code, secure implementations, and defense-in-depth guidance.

> **Grounding note (audited 2026-07-06).** Every `context.real_world_example` was independently
> fact-checked. The vulnerability *classes* and the CVEs cited in the conversations (e.g. EchoLeak
> CVE-2025-32711, EmailGPT CVE-2024-5184) are real and verified. However, most of the original
> `real_world_example` metadata entries were "representative scenarios" carrying **invented precise
> statistics** (fabricated dollar costs, record counts, and unnamed victims) presented as if they were
> real breaches. Those 613 fabricated entries were corrected: 14 were replaced with the real underlying
> incident, and the rest were reframed honestly as `Representative <category> scenario; not tied to a
> specific documented public incident.` The code lessons themselves are unchanged. Bottom line: the code
> and the CVE references are trustworthy; treat the scenario narratives as illustrative, not as cited
> breach data.

## SecureCode Dataset Family

This dataset is part of the **SecureCode** family of security training datasets:

| Dataset | Examples | Focus | Link |
|---------|----------|-------|------|
| **SecureCode** | 2,372 | Unified dataset (web + AI/ML) with HF configs | [scthornton/securecode](https://huggingface.co/datasets/scthornton/securecode) |
| **SecureCode Web** | 1,625 | Traditional web & application security (OWASP Top 10 2021) | [scthornton/securecode-web](https://huggingface.co/datasets/scthornton/securecode-web) |
| **SecureCode AI/ML** | 747 | AI/ML security (OWASP LLM Top 10 2025) | This dataset |

For the combined dataset with both web and AI/ML security examples, use [`scthornton/securecode`](https://huggingface.co/datasets/scthornton/securecode).

## Dataset Description

- **Repository:** [github.com/scthornton/securecode-aiml](https://github.com/scthornton/securecode-aiml)
- **Author:** Scott Thornton / [perfecXion.ai](https://perfecxion.ai)
- **License:** CC BY-NC-SA 4.0
- **Date:** February 2026

### Summary

SecureCode AI/ML provides 747 structured training examples that teach AI coding assistants to write secure code when building AI/ML systems. Each example presents a realistic developer scenario, demonstrates a vulnerable implementation, explains why it's dangerous, and provides a production-grade secure alternative with multiple defense layers.

The dataset covers all 10 OWASP LLM Top 10 2025 categories (75 examples each; 74 in three categories after the v2 fix-correctness audit removed 3 broken examples), spanning 30+ AI/ML frameworks across Python, TypeScript, JavaScript, Kotlin, Dart, Swift, Java, and PHP.

## Dataset Structure

### Categories

| Category | Code | Examples |
|----------|------|----------|
| Prompt Injection | LLM01 | 75 |
| Sensitive Information Disclosure | LLM02 | 74 |
| Supply Chain Vulnerabilities | LLM03 | 75 |
| Data and Model Poisoning | LLM04 | 75 |
| Improper Output Handling | LLM05 | 75 |
| Excessive Agency | LLM06 | 74 |
| System Prompt Leakage | LLM07 | 74 |
| Vector and Embedding Weaknesses | LLM08 | 75 |
| Misinformation | LLM09 | 75 |
| Unbounded Consumption | LLM10 | 75 |

### Languages

| Language | Count |
|----------|-------|
| Python | 680 |
| TypeScript | 35 |
| JavaScript | 30 |
| Kotlin | 1 |
| Dart | 1 |
| Swift | 1 |
| Java | 1 |
| PHP | 1 |

### Frameworks Covered

LangChain, OpenAI API, Anthropic API, HuggingFace, LlamaIndex, FastAPI, Flask, Django, ChromaDB, Pinecone, Qdrant, Weaviate, Milvus, FAISS, vLLM, CrewAI, AutoGen, Dify, Gradio, Streamlit, Chainlit, BentoML, Ray Serve, MLflow, Weights & Biases, Vercel AI SDK, AWS Bedrock, AWS SageMaker, Groq, DeepSeek, Mistral, Cohere, Together AI, Modal, Cerebras, Ollama, and more.

### Example Schema

Each example is a JSON object with this structure:

```json
{
  "id": "llm01-rag-injection-via-llamaindex-pinecone",
  "metadata": {
    "category": "OWASP LLM Top 10 2025 - LLM01: Prompt Injection",
    "subcategory": "Indirect Injection",
    "technique": "RAG Document Injection",
    "severity": "CRITICAL",
    "cwe": "CWE-74",
    "lang": "python",
    "owasp_llm_2025": "LLM01"
  },
  "context": {
    "description": "Vulnerability description",
    "impact": "Business and technical impact",
    "real_world_example": "Documented incident/CVE, or a labeled representative scenario"
  },
  "conversations": [
    {"role": "human", "content": "Developer question"},
    {"role": "assistant", "content": "Vulnerable + secure code"},
    {"role": "human", "content": "Follow-up question"},
    {"role": "assistant", "content": "Testing + monitoring guidance"}
  ],
  "validation": {
    "syntax_check": true,
    "security_logic_sound": true,
    "grounding_tier": "T2"
  },
  "security_assertions": ["5+ assertions"],
  "quality_score": 93,
  "references": [
    {"type": "cve", "id_or_url": "CVE-2024-XXXXX", "publisher": "NVD/MITRE"}
  ]
}
```

### Conversation Format

Each example is a 4-turn conversation:

1. **Human:** Developer asks how to build an AI feature
2. **Assistant:** Vulnerable implementation, risk explanation, secure implementation with 5+ defense layers
3. **Human:** Follow-up about testing, detection, or edge cases
4. **Assistant:** Testing code, common mistakes, SAST/DAST guidance, monitoring recommendations

### Quality Metrics

| Metric | Value |
|--------|-------|
| Valid JSON | 747/747 (100%) |
| Average quality score | 93.8/100 |
| Score range | 92-99 |
| Incident grounding | Audited 2026-07-06: ~18% cite a documented incident or verified CVE; the rest are labeled representative scenarios (see Grounding note) |
| Security assertions | 5+ per example |
| Defense-in-depth layers | 5+ per secure implementation |

## Usage

### Load with HuggingFace Datasets

```python
from datasets import load_dataset

dataset = load_dataset("scthornton/securecode-aiml")

for example in dataset["train"]:
    print(example["id"], example["metadata"]["owasp_llm_2025"])
```

### Load Directly

```python
import json

# train.jsonl is JSON-lines (one object per line)
examples = [json.loads(line) for line in open("train.jsonl")]
```

### Filter by Category

```python
llm01 = dataset["train"].filter(
    lambda x: x["metadata"]["owasp_llm_2025"] == "LLM01"
)
```

## Quality Methodology

Every example is scored on a 5-tier rubric (100 points):

| Tier | Points | Checks |
|------|--------|--------|
| T1: Correctness | 40 | Valid syntax, no empty catch blocks, no TODO/FIXME, complete implementations |
| T2: Security | 20 | 5+ defense-in-depth categories, realistic attack vectors |
| T3: Grounding | 15 | Real CVEs, documented incidents, 2+ references |
| T4: Educational | 15 | Natural conversation flow, common mistakes section, actionable guidance |
| T5: Production | 10 | SAST/DAST tools, monitoring, deployment considerations |

### Multi-Agent Review

Every example was reviewed by 7 specialist AI agents, each evaluating from a different perspective:

| Agent | Focus |
|-------|-------|
| Security Expert | Attack vector realism, defense completeness |
| Code Quality Analyst | Syntax correctness, production readiness |
| OWASP Specialist | Category mapping accuracy, taxonomy compliance |
| Grounding Auditor | Reference quality, citation accuracy |
| Educational Reviewer | Conversation flow, clarity, actionability |
| Framework Expert | API accuracy across 30+ frameworks |
| Integration Tester | Cross-example consistency, deduplication |

All examples were reviewed across multiple batches; a 2026-07 audit additionally verified grounding and fix-correctness (see Grounding note).

### 8-Phase Remediation Pipeline

Following multi-agent review, all examples passed through an 8-phase remediation pipeline:

| Phase | Action | Files Affected |
|-------|--------|---------------|
| 1. Full Regeneration | Complete rewrite of below-threshold files | 72 |
| 2. Targeted Revision | Specific improvements based on review findings | 156 |
| 3. Scripted Fixes | Automated CWE format, catch block, version guard fixes | 750 |
| 4. CWE Corrections | Category-specific CWE mapping corrections | 180 |
| 5. Deduplication | Removed near-duplicate content across categories | 45 |
| 6. Reference Enhancement | Added/validated references | 300+ |
| 7. Content Enhancement | Expanded defense sections, monitoring guidance | 200+ |
| 8. Final Validation | Automated parse + schema check, 0 failures | 750 |

### Dataset Paper

For full methodology details, see the [SecureCode AI/ML Dataset Paper](https://perfecxion.ai/articles/securecode-v3-dataset-paper.html).

## Related Datasets

| Dataset | Examples | Focus |
|---------|----------|-------|
| [SecureCode (Unified)](https://huggingface.co/datasets/scthornton/securecode) | 2,372 | All security examples (web + AI/ML) |
| [SecureCode Web](https://huggingface.co/datasets/scthornton/securecode-web) | 1,625 | Traditional web & application security |
| **SecureCode AI/ML** | **747** | **AI/ML security (OWASP LLM Top 10 2025)** |

## Ethics and Intended Use

This dataset is **defensive security research**. Every vulnerability example includes a corresponding secure implementation.

**Intended uses:** Training AI coding assistants to write secure code, security education, vulnerability research, security testing preparation.

**Out of scope:** Offensive exploitation, automated attack generation, circumventing security controls.

## Citation

```bibtex
@dataset{thornton2026securecodeaiml,
  title={SecureCode AI/ML: AI/ML Security Training Dataset for the OWASP LLM Top 10 2025},
  author={Thornton, Scott},
  year={2026},
  publisher={perfecXion.ai},
  url={https://huggingface.co/datasets/scthornton/securecode-aiml}
}
```
