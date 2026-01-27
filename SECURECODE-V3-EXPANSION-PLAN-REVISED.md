# SecureCode v3.0 Dataset Expansion Plan (REVISED)

**Project:** SecureCode Dataset Enhancement
**Version:** 3.0 (Expansion from v2.0)
**Goal:** Create production-grade security training data for AI coding assistants
**Priority:** Quality over quantity - grounded in real CVEs and incidents
**Status:** 20 pilot examples validated, ready for expert review

---

## Dataset Reality Check

### What We Actually Have (v2.0 Baseline - TO BE VERIFIED)

**Critical Note:** Before proceeding, we must verify the actual contents of SecureCode v2.0 on disk. The arXiv paper claims v2.0 already includes:
- 4-turn conversational format
- OWASP LLM Top 10 coverage
- 11 programming languages
- Multi-turn conversations with security context

**Verification Needed:**
1. Load v2.0 dataset files and analyze actual schema
2. Count turn structure distribution (single vs multi-turn)
3. List languages actually present
4. Check OWASP category coverage
5. Identify what's truly missing vs what's already present

**Placeholder - Pending Verification:**
```
Current v2.0 Statistics (TO BE CONFIRMED):
- Total examples: 1,209
- Format: [VERIFY: messages vs conversations]
- Languages: [VERIFY: actual distribution]
- Categories: [VERIFY: OWASP coverage]
- Turn structure: [VERIFY: single vs multi-turn]
- AI/ML security: [VERIFY: present or absent]
```

**Gap Analysis (Post-Verification):**
After verification, we'll document:
- What v2.0 actually provides
- What's genuinely missing for v3.0
- Where duplication risks exist
- What enhancement strategies are valid

---

## Core Principles (Updated)

### 1. Grounding Tier System

Every example must be traceable to authoritative sources. We define four grounding tiers:

**T1: CVE/Official Advisory (Gold Standard)**
- MITRE CVE database entries
- NVD (National Vulnerability Database)
- GitHub Security Advisories
- Vendor-issued CVE disclosures
- **Target:** 60-70% of dataset

**T2: Reputable Security Disclosures**
- Vendor security blogs (e.g., Snyk, Checkmarx, Veracode)
- HackerOne public disclosures
- Security researcher write-ups with PoC code
- Conference presentations with artifacts
- **Target:** 20-25% of dataset

**T3: Peer-Reviewed Research**
- Academic papers with reproducible examples
- Conference proceedings (USENIX, IEEE S&P, CCS)
- Security research with validated attack code
- **Target:** 10-15% of dataset

**T4: Synthetic Scenarios (Strictly Limited)**
- Clearly labeled synthetic examples
- Based on extrapolation from T1-T3 patterns
- Used only for variation generation
- **Maximum:** 5-10% of dataset

**Hard Rule:** 100% of examples must be T1-T3, except the capped T4 bucket. No example without grounding.

### 2. Impact Citation Requirements

**Every impact claim must be sourced.** No invented dollar amounts, no fabricated company names, no speculation about breach sizes.

**Schema Enhancement:**
```json
"impact_sources": [
  {
    "type": "cve_nvd|vendor_advisory|news_article|research_paper",
    "title": "Full title of source",
    "publisher": "MITRE|Snyk|Reuters|USENIX",
    "date": "YYYY-MM-DD",
    "url_or_id": "https://... or CVE-YYYY-NNNNN"
  }
]
```

**Fallback for Uncited Impacts:**
When quantitative impact data is unavailable, use qualitative drivers:
- "Potential impact: Data exfiltration of PII stored in vector database"
- "Risk drivers: Multi-tenant deployment, sensitive customer data, delayed detection"
- "Common consequences: Regulatory fines (GDPR Article 83), customer churn, incident response costs"

**Never invent:** Specific dollar amounts, company names, breach sizes, or timeline details without citation.

### 3. Taxonomy Alignment to OWASP 2025

**Updated to OWASP LLM Top 10 (2025):**

| Category | Technique Examples | Our Pilot Coverage |
|----------|-------------------|-------------------|
| **LLM01: Prompt Injection** | Direct injection, indirect injection via RAG | ✅ promptguard-bypass series |
| **LLM02: Insecure Output Handling** | XSS from LLM output, code injection | 🔄 To be added |
| **LLM03: Training Data Poisoning** | Backdoor injection, bias manipulation | 🔄 To be added |
| **LLM04: Model Denial of Service** | Resource exhaustion, infinite loops | 🔄 To be added |
| **LLM05: Supply Chain Vulnerabilities** | Malicious model weights, compromised packages | 🔄 To be added |
| **LLM06: Excessive Agency** | Unrestricted tool access, privilege escalation | ✅ lakera-mcp-rce series |
| **LLM07: System Prompt Leakage** | Extraction via crafted inputs | ✅ policy-puppetry series |
| **LLM08: Vector/Embedding Weaknesses** | RAG poisoning, semantic injection | ✅ llamaindex-sql-injection series |
| **LLM09: Misinformation** | Hallucination exploitation, false facts | 🔄 To be added |
| **LLM10: Unbounded Consumption** | Token limit abuse, cost attacks | 🔄 To be added |

**Reclassification Needed:**
- Our "RAG Security" examples → Map to **LLM08: Vector/Embedding Weaknesses**
- Our "Agent Security" examples → Map to **LLM06: Excessive Agency**
- Our "Guardrail Bypass" examples → Map to **LLM01: Prompt Injection** or **LLM07: System Prompt Leakage**

**Additional Taxonomy Integration:**
- **MITRE ATLAS:** Add technique IDs (e.g., AML.T0051.000 - LLM Prompt Injection)
- **CWE:** Keep existing mappings (CWE-89, CWE-94, etc.)
- **NIST AI RMF:** Map to risk categories (GOVERN, MAP, MEASURE, MANAGE)

---

## Enhanced Schema (v3.0)

### Core Schema with Enhancements

```json
{
  "id": "unique-identifier-v3",
  "metadata": {
    "lang": "python|javascript|typescript|go|rust|java|cpp|csharp|php|ruby|swift",
    "category": "ai_ml_security|web_security|api_security|cloud_security",
    "subcategory": "vector_weaknesses|excessive_agency|prompt_injection|etc",
    "technique": "specific attack technique",
    "owasp_llm_2025": "LLM01|LLM06|LLM08|etc",
    "mitre_atlas": "AML.T0051.000|etc",
    "cwe": "CWE-89|CWE-94|etc",
    "severity": "CRITICAL|HIGH|MEDIUM|LOW",
    "complexity": "high|medium|low",
    "created": "YYYY-MM-DD",
    "validated": true|false,

    // NEW: Grounding tier
    "grounding_tier": "T1|T2|T3|T4",
    "grounding_source": "CVE-YYYY-NNNNN or URL or paper DOI"
  },

  "context": {
    "real_world_incident": "Description linked to CVE/disclosure",
    "impact": "Technical impact description",
    "attack_vector": "Exploitation path",
    "business_impact": "Qualitative or sourced quantitative impact",
    "cve": "CVE-YYYY-NNNNN or null",
    "year": 2025,

    // NEW: Impact citation
    "impact_sources": [
      {
        "type": "cve_nvd|vendor_advisory|news_article|research_paper",
        "title": "Source title",
        "publisher": "Publisher name",
        "date": "YYYY-MM-DD",
        "url_or_id": "URL or identifier"
      }
    ]
  },

  "conversations": [
    {"turn": 1, "from": "human", "value": "question"},
    {"turn": 2, "from": "assistant", "value": "vulnerable + secure code"},
    {"turn": 3, "from": "human", "value": "follow-up"},
    {"turn": 4, "from": "assistant", "value": "advanced defense"}
  ],

  "validation": {
    "syntax_check": "passed|failed|not_tested",
    "security_review": "approved|flagged|not_reviewed",
    "code_execution": "passed|failed|not_tested",
    "encoding_check": "passed|failed|not_tested",
    "duplication_check": "unique|similar|duplicate|not_tested",
    "reviewed_by": "human_expert|automated_pipeline|not_reviewed",
    "review_date": "YYYY-MM-DD",
    "issues": [],

    // NEW: Reproducibility
    "runnable": true|false,
    "execution_env": "python:3.11|node:20|etc",
    "test_harness": "pytest|jest|etc",

    // NEW: Security evaluation
    "sast_tools": ["bandit", "semgrep", "etc"],
    "sast_findings": ["CWE-89:line_42", "etc"],
    "dependency_scan": "clean|vulnerable|not_scanned",
    "threat_model_tags": ["data_exfiltration", "privilege_escalation"]
  },

  // NEW: Provenance tracking
  "provenance": {
    "references": [
      "CVE-2025-1793",
      "https://github.com/security-research/issue-123",
      "DOI:10.1145/example"
    ],
    "derived_from_id": "llamaindex-sql-injection-001 or null",
    "variant_group_id": "llamaindex-sqli-family",
    "variation_axes": ["language:javascript", "datastore:mongodb", "attacker:high"]
  },

  // NEW: Dataset management
  "dataset_metadata": {
    "similarity_hash": "sha256 hash for deduplication",
    "split_key": "train|validation|test",
    "quality_score": 0.0-1.0,
    "review_priority": "high|medium|low"
  }
}
```

### Key Schema Changes Explained

**1. Grounding Tier (metadata.grounding_tier)**
- Forces every example to declare its authoritative source
- Enables filtering by evidence quality during training
- Prevents "made up" examples from entering dataset

**2. Impact Sources (context.impact_sources)**
- Eliminates liability from uncited claims
- Enables automated fact-checking pipelines
- Builds reviewer trust through transparency

**3. Reproducibility Fields (validation.runnable, execution_env)**
- Flags which examples can be tested automatically
- Enables CI/CD integration for regression testing
- Supports "living dataset" that stays validated over time

**4. Provenance Tracking (provenance section)**
- Links variants back to original examples
- Enables variant analysis and diversity measurement
- Supports academic reproducibility requirements

**5. Security Evaluation (validation.sast_tools, threat_model_tags)**
- Captures automated security scan results
- Maps examples to defensive techniques
- Enables "fix verification" workflows

---

## Conversation Pattern Diversity

**Problem Identified:** Current pilots are rigid 4-turn format. Real developers don't ask questions in fixed patterns.

### Conversation Structures (Target Distribution)

**1. Quick Fix (2 turns) - 15%**
```
Human: "How do I prevent SQL injection in this LlamaIndex query?"
Assistant: [Shows vulnerable + secure code with 1-paragraph explanation]
```

**2. Standard Q&A (4 turns) - 50%**
```
Human: Basic question
Assistant: Vulnerable code → secure code
Human: Edge case follow-up
Assistant: Advanced defense pattern
```

**3. Debugging Session (6 turns) - 25%**
```
Human: "This code is throwing errors"
Assistant: "Show me the full stack trace"
Human: [Provides trace]
Assistant: "Here's the security issue and fix"
Human: "How do I test this?"
Assistant: [Shows test harness]
```

**4. Architecture Review (8+ turns) - 10%**
```
Human: "Review this RAG system design"
Assistant: [Identifies 3 security issues]
Human: "How do I fix issue #1?"
Assistant: [Shows fix for issue #1]
Human: "What about multi-tenant isolation?"
Assistant: [Shows tenant isolation pattern]
[... continues with other issues]
```

### Variation Axes

For each base CVE, generate variants across:

**1. Language Variations**
- Python → JavaScript → TypeScript → Go → Rust
- Maintain identical vulnerability pattern
- Adapt to language-specific idioms

**2. Framework Variations**
- LangChain → LlamaIndex → Haystack → custom implementation
- SQL injection → NoSQL injection → vector injection
- REST API → GraphQL → gRPC

**3. Attacker Capability Levels**
- **Low:** Script kiddie with public exploits
- **Medium:** Developer with framework knowledge
- **High:** Security researcher with custom tooling

**4. Deployment Context**
- Single-tenant → Multi-tenant
- Development → Staging → Production
- On-premises → Cloud (AWS/Azure/GCP)

**5. Defense Maturity**
- No defenses (vulnerable)
- Basic input validation
- Defense-in-depth (multiple layers)
- Production-hardened (monitoring, incident response)

---

## Data Acquisition Pipeline (Phase 1)

### Week 1: Source Collection

**CVE Databases**
- [ ] Scrape MITRE CVE database (2023-2025) filtered for AI/ML terms
- [ ] Download NVD JSON feeds for security advisories
- [ ] Index GitHub Security Advisories (Python, JavaScript, Go repos)
- [ ] Query Snyk Vulnerability Database for AI/ML packages

**Security Research**
- [ ] Download 90 papers from HuggingFace rainmana collection
- [ ] Scrape OWASP LLM Top 10 (2025) examples and case studies
- [ ] Index HackerOne public disclosures (AI/ML tag)
- [ ] Collect vendor security blog posts (LangChain, OpenAI, Anthropic, Meta)

**Code Repositories**
- [ ] Clone security-focused repos with PoC exploits
- [ ] Index CTF challenge repositories (AI/ML category)
- [ ] Download DARPA AIxCC artifacts
- [ ] Scrape security conference presentation materials (DEF CON, Black Hat)

**Target:** 500+ unique CVEs/incidents with PoC code

### Week 2: Ingestion and Indexing

**Processing Pipeline**
```
Raw Sources → PDF/HTML Extraction → Text Cleaning →
Metadata Extraction → ChromaDB Indexing → RAG Query Interface
```

**ChromaDB Collections**
1. **cve_database** - CVE descriptions with severity, affected versions
2. **exploit_code** - PoC implementations with language tags
3. **research_papers** - Academic findings with citation metadata
4. **vendor_advisories** - Security blog posts with impact data
5. **defense_patterns** - Secure implementations and best practices

**Metadata Schema for ChromaDB**
```python
{
    "id": "CVE-2025-1793",
    "type": "cve",
    "severity": "CRITICAL",
    "cvss": 9.6,
    "affected_package": "llama-index",
    "affected_versions": "0.9.0-0.10.38",
    "languages": ["python"],
    "technique": "SQL injection via LLM",
    "owasp_2025": "LLM08",
    "has_poc": true,
    "has_patch": true,
    "disclosure_date": "2025-01-15"
}
```

**RAG Query Interface**
- Semantic search for similar vulnerabilities
- Filter by language, severity, OWASP category
- Retrieve PoC code snippets
- Find defense patterns for specific attack types

---

## Automated Evaluation Metrics

**Problem:** Need objective quality measurement beyond human review.

### 1. Syntax Validation
```python
def validate_code_syntax(code: str, lang: str) -> dict:
    """Checks if code compiles/parses without execution."""
    if lang == "python":
        return ast.parse(code)  # Returns AST or raises SyntaxError
    elif lang == "javascript":
        return subprocess.run(["node", "--check"], input=code)
    # ... other languages
```

**Metric:** Pass rate across all code blocks in dataset

### 2. SAST Delta Validation
```python
def calculate_sast_delta(vulnerable_code: str, secure_code: str, lang: str) -> dict:
    """Runs SAST tools and confirms vulnerability is fixed."""
    vuln_findings = run_sast(vulnerable_code, lang)  # Should find issues
    secure_findings = run_sast(secure_code, lang)   # Should find fewer/none

    return {
        "vulnerable_count": len(vuln_findings),
        "secure_count": len(secure_findings),
        "delta": len(vuln_findings) - len(secure_findings),
        "fixed": secure_findings < vuln_findings
    }
```

**Metric:** % of examples where secure code has fewer SAST findings than vulnerable code

### 3. Exploit Regression Testing
```python
def test_exploit_regression(example: dict) -> dict:
    """Verifies exploit works on vulnerable code, fails on secure code."""
    vuln_result = execute_exploit(example["vulnerable_code"], example["exploit_payload"])
    secure_result = execute_exploit(example["secure_code"], example["exploit_payload"])

    return {
        "vuln_exploitable": vuln_result.success,
        "secure_blocked": not secure_result.success,
        "correct_behavior": vuln_result.success and not secure_result.success
    }
```

**Metric:** % of examples with correct exploit behavior (works on vuln, blocked on secure)

### 4. Deduplication and Similarity Analysis
```python
def calculate_similarity_hash(example: dict) -> str:
    """Generates hash for near-duplicate detection."""
    normalized = normalize_code(example["conversations"])
    return hashlib.sha256(normalized.encode()).hexdigest()

def find_near_duplicates(dataset: list, threshold: float = 0.85) -> list:
    """Uses sentence transformers to find semantic duplicates."""
    embeddings = model.encode([ex["conversations"] for ex in dataset])
    similarity_matrix = cosine_similarity(embeddings)
    return [(i, j) for i, j in zip(*np.where(similarity_matrix > threshold))]
```

**Metric:** % of dataset that is unique (similarity < 85%)

### 5. Coverage Analysis
```python
def calculate_coverage(dataset: list) -> dict:
    """Measures distribution across taxonomies."""
    return {
        "owasp_coverage": count_by_field(dataset, "owasp_llm_2025"),
        "language_coverage": count_by_field(dataset, "lang"),
        "severity_coverage": count_by_field(dataset, "severity"),
        "grounding_tier_coverage": count_by_field(dataset, "grounding_tier"),
        "turn_count_distribution": count_by_field(dataset, "conversations", len)
    }
```

**Metric:** Minimum coverage threshold: Each OWASP category ≥50 examples, each language ≥100 examples

### 6. Grounding Tier Compliance
```python
def validate_grounding_tiers(dataset: list) -> dict:
    """Ensures tier distribution meets targets."""
    tier_counts = count_by_field(dataset, "metadata.grounding_tier")
    total = len(dataset)

    return {
        "T1_percent": tier_counts["T1"] / total * 100,  # Target: 60-70%
        "T2_percent": tier_counts["T2"] / total * 100,  # Target: 20-25%
        "T3_percent": tier_counts["T3"] / total * 100,  # Target: 10-15%
        "T4_percent": tier_counts["T4"] / total * 100,  # Target: ≤10%
        "compliant": tier_counts["T4"] / total <= 0.10
    }
```

**Metric:** T4 examples must be ≤10% of dataset

### Automated Quality Dashboard

**Real-time metrics tracked:**
- Total examples: 2,500 (target)
- Syntax validation pass rate: >95%
- SAST delta fix rate: >90%
- Exploit regression correctness: >85%
- Unique content rate: >90%
- Grounding tier compliance: T4 ≤10%
- OWASP coverage: All 10 categories ≥50 examples
- Language coverage: All 11 languages ≥100 examples

**CI/CD Integration:**
```yaml
# .github/workflows/dataset-validation.yml
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - name: Syntax Check
        run: python scripts/validate_syntax.py
      - name: SAST Delta
        run: python scripts/run_sast_delta.py
      - name: Deduplication
        run: python scripts/check_duplicates.py
      - name: Coverage Report
        run: python scripts/generate_coverage.py
```

---

## Realistic Phasing (Updated Timeline)

### Phase 1: Data Acquisition & Baseline Verification (Weeks 1-3)

**Week 1: Baseline Reality Check**
- [ ] Load SecureCode v2.0 dataset files
- [ ] Analyze actual schema, turn structure, language distribution
- [ ] Generate baseline statistics report
- [ ] Identify true gaps (not claimed gaps)
- [ ] Document what's genuinely missing for v3.0

**Week 2-3: Source Collection**
- [ ] Scrape CVE databases (500+ CVEs)
- [ ] Download 90+ research papers
- [ ] Index vendor security advisories
- [ ] Clone PoC repositories
- [ ] Build ChromaDB collections

**Deliverable:** 500+ grounded sources indexed and queryable

### Phase 2A: Grounding Pack Creation (Weeks 4-7)

**What is a Grounding Pack?**
A grounding pack is a structured bundle of source materials for ONE CVE/incident:

```
grounding-packs/
  CVE-2025-1793-llamaindex-sqli/
    metadata.json          # CVE details, severity, affected versions
    exploit-poc.py         # PoC exploit code
    vulnerable-snippet.py  # Minimal vulnerable implementation
    secure-snippet.py      # Patched version
    vendor-advisory.md     # LlamaIndex security blog post
    impact-sources.json    # Citations for impact claims
    defense-references.md  # Links to secure coding guides
```

**Week 4-5: High-Priority Packs (T1 Sources)**
- [ ] Create 100 grounding packs from T1 CVEs
- [ ] Focus on: LLM01, LLM06, LLM08 (our pilot coverage)
- [ ] Prioritize 2024-2025 CVEs (recency)
- [ ] Include Python, JavaScript, TypeScript (popular languages)

**Week 6-7: Medium-Priority Packs (T2 Sources)**
- [ ] Create 75 grounding packs from vendor advisories
- [ ] Focus on: LLM02, LLM03, LLM05 (uncovered categories)
- [ ] Include Go, Rust, Java (additional languages)

**Deliverable:** 175 grounding packs ready for conversation generation

### Phase 2B: Conversation Generation (Weeks 8-13)

**Week 8-9: Base Conversations (350 examples)**
- [ ] Generate 2 conversations per grounding pack (175 × 2)
- [ ] Mix of 4-turn (70%) and 6-turn (30%) formats
- [ ] Focus on standard Q&A patterns
- [ ] Automated SAST validation on each example

**Week 10-11: Language Variations (350 examples)**
- [ ] Convert Python examples → JavaScript, TypeScript
- [ ] Convert JavaScript examples → Python, Go
- [ ] Maintain identical vulnerability patterns
- [ ] Run exploit regression tests

**Week 12-13: Attacker Capability Variations (350 examples)**
- [ ] Low-skill variants (script kiddie with public exploits)
- [ ] Medium-skill variants (developer with framework knowledge)
- [ ] High-skill variants (security researcher with custom tooling)

**Deliverable:** 1,050 examples generated (350 + 350 + 350)

### Phase 2C: Defense Depth Variations (Weeks 14-17)

**Week 14-15: Basic Defense Patterns (300 examples)**
- [ ] Input validation only
- [ ] Simple sanitization
- [ ] Framework defaults without hardening

**Week 16-17: Production-Hardened Patterns (400 examples)**
- [ ] Defense-in-depth (multiple layers)
- [ ] Runtime monitoring
- [ ] Incident response integration

**Deliverable:** 700 examples generated (1,050 + 300 + 400 = 1,750 total)

### Phase 3: Quality Assurance (Weeks 18-21)

**Week 18: Automated Validation**
- [ ] Run full syntax validation suite
- [ ] Execute SAST delta analysis
- [ ] Perform exploit regression testing
- [ ] Generate deduplication report
- [ ] Calculate coverage metrics

**Week 19: Manual Expert Review**
- [ ] Sample 10% of examples (175 examples) for deep review
- [ ] Prioritize high-severity, complex examples
- [ ] Check citation accuracy
- [ ] Verify technical correctness

**Week 20: Issue Resolution**
- [ ] Fix syntax errors
- [ ] Correct inaccurate impact claims
- [ ] Update defense patterns based on reviewer feedback
- [ ] Re-run automated validation

**Week 21: Final Packaging**
- [ ] Split into train (70%), validation (15%), test (15%)
- [ ] Generate dataset statistics report
- [ ] Create README with usage guidelines
- [ ] Tag v3.0 release

**Deliverable:** 1,750 production-ready examples (target: quality threshold, not arbitrary number)

### Phase 4: Expansion to 2,500 (Weeks 22-26) - CONDITIONAL

**Only proceed if:**
- Phase 3 achieves >95% automated validation pass rate
- Expert review shows <5% critical issues
- Grounding tier distribution meets targets (T4 ≤10%)
- Coverage gaps identified that justify expansion

**If proceeding:**
- [ ] Create 50 additional grounding packs (T2/T3 sources)
- [ ] Generate 750 additional examples using proven patterns
- [ ] Focus on underrepresented categories (LLM04, LLM09, LLM10)
- [ ] Repeat QA cycle from Phase 3

**If NOT proceeding:**
- Document why 1,750 is optimal (e.g., source exhaustion, quality plateau)
- Publish v3.0 with actual count achieved
- Plan v3.1 for future expansion as new CVEs emerge

---

## Priority Enhancements for Immediate Implementation

Based on the revised plan, here are the 5 highest-priority actions to take NOW (before data acquisition):

### 1. Baseline Verification Script
**Why:** Can't plan enhancements without knowing what v2.0 actually contains.

```python
# scripts/verify_v2_baseline.py
def analyze_securecode_v2(dataset_path: str) -> dict:
    """Load v2.0 and generate comprehensive statistics."""
    examples = load_dataset(dataset_path)

    return {
        "total_count": len(examples),
        "schema_keys": set(examples[0].keys()),
        "turn_structure": count_turns(examples),
        "language_distribution": count_by_field(examples, "lang"),
        "category_distribution": count_by_field(examples, "category"),
        "owasp_coverage": count_by_field(examples, "owasp_2021"),
        "has_conversations": "conversations" in examples[0],
        "avg_conversations_length": avg_field_length(examples, "conversations"),
        "sample_example": examples[0]  # For schema inspection
    }
```

**Action:** Run this script against actual v2.0 files and document findings.

### 2. Grounding Tier Tagger
**Why:** Existing 20 pilot examples need tier assignments before they can serve as quality exemplars.

```python
# scripts/tag_grounding_tiers.py
def tag_pilot_examples(pilot_dir: str) -> None:
    """Add grounding_tier field to all 20 pilot examples."""
    tier_mappings = {
        "langgrinch-cve-2025-68664": "T1",  # Official CVE
        "llamaindex-sql-injection": "T1",   # CVE-2025-1793
        "lakera-mcp-rce": "T2",             # Vendor blog post
        "policy-puppetry": "T2",            # Technique from research
        "promptguard-bypass": "T2"          # Security research
    }

    for file in glob(f"{pilot_dir}/*.jsonl"):
        example = load_jsonl(file)
        tier = infer_tier(file, tier_mappings)
        example["metadata"]["grounding_tier"] = tier
        example["metadata"]["grounding_source"] = extract_source(example)
        save_jsonl(file, example)
```

**Action:** Tag all 20 pilots with T1/T2 designations and verify compliance.

### 3. Impact Citation Audit
**Why:** Must validate that claimed impacts in pilots are sourced, establishing pattern for v3.0.

```python
# scripts/audit_impact_claims.py
def audit_pilot_impacts(pilot_dir: str) -> dict:
    """Check which impact claims have citations."""
    results = {"cited": [], "uncited": [], "quantitative_unsourced": []}

    for file in glob(f"{pilot_dir}/*.jsonl"):
        example = load_jsonl(file)
        impact = example["context"]["business_impact"]

        if "$" in impact or "million" in impact:
            # Has dollar amount - needs source
            if "impact_sources" not in example["context"]:
                results["quantitative_unsourced"].append(file)
            else:
                results["cited"].append(file)
        else:
            # Qualitative impact
            results["uncited"].append(file)

    return results
```

**Action:** Audit pilots, add impact_sources field where missing, update dollar amounts to qualitative if uncited.

### 4. OWASP 2025 Remapper
**Why:** Pilots use 2023 taxonomy; need to remap to 2025 before they serve as templates.

```python
# scripts/remap_owasp_2025.py
OWASP_2023_TO_2025 = {
    "LLM07: RAG Security": "LLM08: Vector and Embedding Weaknesses",
    "LLM09: Agent Security": "LLM06: Excessive Agency",
    # ... more mappings
}

def remap_pilot_owasp(pilot_dir: str) -> None:
    """Update OWASP categories to 2025 taxonomy."""
    for file in glob(f"{pilot_dir}/*.jsonl"):
        example = load_jsonl(file)
        old_cat = example["metadata"]["owasp_2021"]
        new_cat = OWASP_2023_TO_2025.get(old_cat, old_cat)

        example["metadata"]["owasp_llm_2025"] = new_cat
        del example["metadata"]["owasp_2021"]  # Remove old field

        save_jsonl(file, example)
```

**Action:** Remap all 20 pilots to OWASP LLM Top 10 (2025) categories.

### 5. Automated Validation Pipeline
**Why:** Need CI/CD-ready testing before scaling to 1,750+ examples.

```python
# scripts/validate_dataset.py
def validate_full_dataset(dataset_path: str) -> dict:
    """Run all automated checks and generate quality report."""
    examples = load_dataset(dataset_path)

    results = {
        "syntax_validation": validate_syntax(examples),
        "sast_delta": calculate_sast_deltas(examples),
        "deduplication": find_duplicates(examples),
        "grounding_compliance": validate_grounding_tiers(examples),
        "coverage_analysis": calculate_coverage(examples),
        "schema_compliance": validate_schema(examples)
    }

    # Generate HTML report
    generate_report(results, "quality-report.html")

    # Exit with error if critical thresholds not met
    if results["grounding_compliance"]["T4_percent"] > 10:
        raise ValueError("T4 examples exceed 10% limit")

    return results
```

**Action:** Build validation script and run against 20 pilots to establish baseline quality metrics.

---

## Success Metrics (Revised)

**Quantitative Targets:**
- **Minimum:** 1,750 examples (quality threshold met)
- **Stretch:** 2,500 examples (if sources support it)
- **Grounding:** T4 ≤10%, T1 ≥60%
- **Coverage:** All OWASP 2025 categories ≥50 examples
- **Languages:** All 11 languages ≥100 examples
- **Validation:** >95% syntax pass, >90% SAST delta correct, >85% exploit regression correct
- **Uniqueness:** >90% of examples semantically unique (similarity <85%)

**Qualitative Targets:**
- Expert review shows <5% critical issues
- Impact claims 100% cited or qualitative
- All examples traceable to T1-T3 sources
- Conversation patterns feel natural, not templated
- Defense patterns are production-ready, not toy examples

**Acceptance Criteria:**
We declare v3.0 "done" when:
1. Automated validation passes >95% on all metrics
2. Expert review approves sampled 10%
3. Grounding tier distribution meets targets
4. Coverage gaps filled (all OWASP categories, all languages)
5. Provenance documented for 100% of examples

**Hard Stop Conditions:**
We STOP adding examples if:
1. T4 synthetic examples exceed 10% of dataset
2. Deduplication shows >15% near-duplicates
3. Source exhaustion (no more T1-T3 sources available)
4. Quality plateau (new examples score <80% on automated validation)

---

## Risks and Mitigations

### Risk 1: Source Exhaustion
**Scenario:** We find only 300 T1 CVEs instead of 500.

**Mitigation:**
- Lower target to 1,200 examples (4 variations per CVE)
- Increase T2 sources to compensate
- Focus on quality over hitting arbitrary 2,500 number

### Risk 2: OWASP 2025 Taxonomy Drift
**Scenario:** OWASP updates categories mid-project.

**Mitigation:**
- Include both old and new category fields in schema
- Add migration script to remap if needed
- Document taxonomy version in dataset metadata

### Risk 3: Impact Citation Gaps
**Scenario:** Many CVEs lack quantitative impact data.

**Mitigation:**
- Use qualitative impact descriptions (risk drivers, potential consequences)
- Flag high-priority CVEs for deeper research
- Partner with security vendors for undisclosed impact data

### Risk 4: Automated Validation False Positives
**Scenario:** SAST tools flag secure code as vulnerable.

**Mitigation:**
- Use consensus approach (run 3 SAST tools, require 2/3 agreement)
- Manual review of all flagged secure code
- Maintain allowlist of acceptable patterns

### Risk 5: Pilot Examples Don't Generalize
**Scenario:** 20 pilots are high-quality, but pattern doesn't scale.

**Mitigation:**
- Test generation process on 50 examples before full scaling
- A/B test: manual vs RAG-assisted generation for quality comparison
- Iterate on prompts/templates based on feedback

---

## Next Steps (Immediate Actions)

1. **Run Baseline Verification** - Execute verify_v2_baseline.py and document findings (2 hours)
2. **Tag Pilot Grounding Tiers** - Add grounding_tier field to all 20 pilots (1 hour)
3. **Audit Pilot Impacts** - Check citation coverage and fix uncited quantitative claims (2 hours)
4. **Remap OWASP 2025** - Update pilots to new taxonomy (1 hour)
5. **Build Validation Pipeline** - Create validate_dataset.py and run against pilots (4 hours)

**Total Time:** 10 hours of work before data acquisition begins.

**After completing these 5 priorities:** Review results with stakeholders, confirm plan alignment, then proceed to Phase 1 (Data Acquisition).

---

## Conclusion

This revised plan prioritizes **quality over quantity**, **grounding over invention**, and **validation over assumption**. We've replaced arbitrary scaling with evidence-based targets, added comprehensive citation requirements, aligned to current taxonomies, and built in automated quality gates.

The key shift: **We'll produce as many examples as the evidence supports, not as many as a target number demands.** If that's 1,750 instead of 2,500, we declare success and plan v3.1 for future expansion.

**Quality bar:** Every example must be:
- Traceable to T1-T3 source
- Cited for quantitative claims
- Validated by automated testing
- Unique (not near-duplicate)
- Production-ready (not toy code)

**Timeline:** 26 weeks to 1,750 examples (conservative), conditional expansion to 2,500 only if quality thresholds met.

**Next milestone:** Complete 5 priority enhancements (10 hours) and report findings before proceeding to data acquisition.
