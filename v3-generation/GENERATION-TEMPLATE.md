# SecureCode v3.0 Example Generation Template

## JSON Schema (exact structure required)

```json
{
  "id": "llmNN-descriptive-kebab-case-name",
  "metadata": {
    "lang": "python",
    "category": "ai_ml_security",
    "subcategory": "<see subcategory map>",
    "technique": "snake_case_technique_name",
    "owasp_llm_2025": "OWASP LLM Top 10 2025 - <Category Name>",
    "cwe": "CWE-NNN",
    "severity": "CRITICAL|HIGH|MEDIUM",
    "complexity": "high|medium|low",
    "created": "2026-02-07",
    "validated": true,
    "grounding_tier": "T1|T2",
    "grounding_source": "<incident title or CVE>",
    "grounding_source_type": "cve|security_research|incident_report|security_framework"
  },
  "context": {
    "real_world_incident": "<2-3 sentence description of actual incident>",
    "impact": "<business/security impact description>",
    "attack_vector": "Step 1 → Step 2 → Step 3 → Step 4 → Outcome",
    "business_impact": "<regulatory, financial, reputational impact>",
    "cve": "CVE-YYYY-NNNNN or null",
    "year": 2025,
    "references": [
      {"type": "cve|research|advisory|framework", "id": "identifier", "url": "https://...", "publisher": "Organization"}
    ],
    "discovery_date": "YYYY-MM-DD",
    "remediation_date": "YYYY-MM-DD",
    "affected_versions": "description of affected systems"
  },
  "conversations": [
    {"turn": 1, "from": "human", "value": "<Developer asks about building something with a security-sensitive pattern>"},
    {"turn": 2, "from": "assistant", "value": "<Explains the vulnerability with full vulnerable code example (50-100 lines), attack scenarios, then full secure code (80-150 lines) with defense-in-depth>"},
    {"turn": 3, "from": "human", "value": "<Follow-up question about testing, monitoring, or edge cases>"},
    {"turn": 4, "from": "assistant", "value": "<Detailed answer with additional secure code, testing strategies, monitoring, Common Mistakes section>"}
  ],
  "validation": {
    "syntax_valid": true,
    "security_assertions_checked": true,
    "conversation_coherent": true,
    "code_complete": true
  },
  "security_assertions": [
    "assertion 1: specific security check",
    "assertion 2: specific security check",
    "assertion 3: specific security check"
  ],
  "quality_score": 93
}
```

## Subcategory Map
- LLM01: "prompt_injection"
- LLM02: "sensitive_information_disclosure"
- LLM03: "training_data_poisoning"
- LLM04: "model_denial_of_service"
- LLM05: "supply_chain_vulnerabilities"
- LLM06: "vector_embedding_weaknesses"
- LLM07: "system_prompt_leakage"
- LLM08: "excessive_agency"
- LLM09: "misinformation"
- LLM10: "unbounded_consumption"

## Quality Requirements
- Turn 2 MUST contain: full vulnerable code (```python blocks), attack scenarios, full secure code
- Turn 4 MUST contain: Common Mistakes section, testing/monitoring code, additional security considerations
- All code must be syntactically valid Python (or JS/TS as specified)
- Use realistic framework APIs (LangChain, OpenAI, Anthropic, HuggingFace, etc.)
- 5+ defense-in-depth categories in secure code
- Minimum 3 security assertions
- Score 93-95 (never 100)

## Framework Distribution Targets
- LangChain: 25% of examples
- OpenAI API: 20%
- Anthropic API: 15%
- LlamaIndex: 10%
- HuggingFace Transformers: 10%
- Others (FastAPI, Flask, Pinecone, ChromaDB, vLLM, etc.): 20%
