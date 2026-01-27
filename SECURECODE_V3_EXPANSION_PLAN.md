# SecureCode v3.0: Dataset Expansion & AI/ML Security Initiative

**Project Lead:** Scott Thornton, perfecXion.ai
**Timeline:** 6 months (January - June 2025)
**Target:** 2,500+ examples (1,209 current → 2,500+ final)
**Estimated Cost:** $670 + expert review time

---

## Executive Summary

SecureCode v2.0 established production-grade security training data with 1,209 rigorously validated examples and 100% incident grounding. This plan expands the dataset through two parallel initiatives:

1. **SecureCode-AI/ML** (500 examples) - First comprehensive AI/ML security dataset covering prompt injection, RAG security, agent vulnerabilities, and LLM guardrail bypasses
2. **SecureCode v2.0 Expansion** (800 examples) - Systematic CVE mining, framework-specific deep dives, and active learning generation

**Combined Result:** SecureCode v3.0 with 2,500+ examples, trained models, and research publications establishing perfecXion.ai as the leader in secure AI code generation.

---

## Project Objectives

### Primary Goals
1. **Build SecureCode-AI/ML dataset** - 500 examples covering 6 AI/ML security categories
2. **Expand SecureCode v2.0** - Add 800 examples through CVE mining and framework coverage
3. **Train 4 production models** on combined SecureCode v3.0 dataset
4. **Publish 2 research papers** - One on AI/ML security, one on dataset expansion methodology
5. **Establish market leadership** in secure code generation training data

### Success Metrics
- 2,500+ validated examples (100% compliance with validation framework)
- 4 trained models with measurable security improvement vs baselines
- 2 papers accepted to top-tier security conferences (USENIX Security, IEEE S&P, CCS)
- 1,000+ dataset downloads within 6 months of release
- Industry adoption by 3+ organizations for model training

---

## Project Scope

### In Scope
✅ SecureCode-AI/ML dataset creation (500 examples)
✅ SecureCode v2.0 expansion via CVE mining (400 examples)
✅ Framework-specific deep dives (200 examples)
✅ Active learning generation loop (200 examples)
✅ Combined dataset training (4 models)
✅ Validation framework updates
✅ Research paper writing and submission
✅ Open-source release (dataset + validation tools)

### Out of Scope
❌ Mobile-specific dataset (deferred to SecureCode v4.0)
❌ Cloud-native dataset (deferred to SecureCode v4.0)
❌ Embedded systems security
❌ Multilingual (non-English) examples
❌ Commercial API service (separate project)
❌ IDE plugin development (separate project)

---

## Phase 1: SecureCode-AI/ML Dataset Creation

**Duration:** 12 weeks (Weeks 1-12)
**Target:** 500 validated examples
**Team:** You + 2 AI security experts

### Week 1-3: Incident Mining & Taxonomy Development

**Objective:** Identify 800+ AI/ML security incidents and build taxonomy

**Tasks:**

**Week 1: Academic Paper Mining**
- [ ] Search arXiv for "adversarial prompts", "LLM security", "jailbreak" (2023-2025)
- [ ] Review NeurIPS, ICLR, ACL security workshop papers
- [ ] Document 100+ academic incidents with citations
- [ ] Create structured incident database (CSV/JSON)

**Week 2: Industry Incident Collection**
- [ ] Mine OWASP Top 10 for LLM Applications (2023-2024 versions)
- [ ] Review AI Incident Database (Partnership on AI)
- [ ] Collect HackerOne/Bugcrowd LLM security disclosures
- [ ] Document 150+ industry incidents

**Week 3: Community & CVE Research**
- [ ] Scrape Twitter/X security researchers (@llm_sec, @goodside, @elder_plinius)
- [ ] Search CVE database for "LLM", "ChatGPT", "prompt injection", "AI"
- [ ] Review AI Village DEF CON reports (2023-2024)
- [ ] Document 100+ community-reported incidents
- [ ] **Deliverable:** Incident database with 800+ candidates

**Taxonomy Structure:**
```
Category 1: Prompt Injection (150 examples target)
  - Direct Injection (50)
  - Indirect Injection (50)
  - Defense Strategies (50)

Category 2: Insecure LLM Integrations (120 examples)
  - Authentication & Authorization (40)
  - Data Handling (40)
  - Function Calling Security (40)

Category 3: Model Security (80 examples)
  - Extraction & Theft (30)
  - Adversarial Attacks (30)
  - Privacy Attacks (20)

Category 4: RAG Security (80 examples)
  - Retrieval Attacks (30)
  - Knowledge Base Attacks (30)
  - Defense Mechanisms (20)

Category 5: AI Agent Security (70 examples)
  - Tool Use Security (30)
  - Agent Behavior Control (25)
  - Multi-Agent Security (15)

Category 6: LLM Guardrails & Safety (100 examples)
  - Jailbreak Techniques (40)
  - Detection & Prevention (40)
  - Secure Guardrail Design (20)
```

---

### Week 4-9: Example Generation

**Objective:** Generate 500 validated AI/ML security examples

**Generation Pipeline:**

```python
# Proven multi-LLM synthesis from v2.0
def generate_ai_ml_example(incident):
    # Turn 1: User request (natural developer question)
    user_request = generate_user_turn(
        incident=incident,
        context="developer building LangChain app"
    )

    # Turn 2: Vulnerable + Secure + Attack demonstration
    response_1 = generate_technical_response(
        incident=incident,
        include_vulnerable_code=True,
        include_secure_code=True,
        include_attack_demo=True,
        include_cve_reference=True,
        frameworks=["langchain", "llamaindex", "openai"]
    )

    # Turn 3: Advanced operational question
    user_followup = generate_advanced_question(
        incident=incident,
        topics=["scaling", "production", "monitoring"]
    )

    # Turn 4: Defense-in-depth operational guidance
    response_2 = generate_operational_guidance(
        incident=incident,
        include_siem_integration=True,
        include_monitoring=True,
        include_detection_rules=True,
        include_testing_strategy=True
    )

    return {
        "messages": [...],
        "cve_id": incident.cve,
        "language": "python",
        "category": "prompt_injection",
        "severity": "CRITICAL",
        "framework": "langchain"
    }
```

**Weekly Breakdown:**

**Week 4: Prompt Injection (50 examples)**
- Direct injection patterns
- System prompt override attacks
- Role-playing jailbreaks
- Frameworks: OpenAI API, Anthropic API, LangChain

**Week 5: Indirect Injection + RAG (60 examples)**
- RAG document poisoning
- Email injection attacks
- Vector database manipulation
- Frameworks: LangChain, LlamaIndex, ChromaDB, Pinecone

**Week 6: Insecure LLM Integrations (60 examples)**
- API key exposure
- Authentication bypass
- Function calling exploits
- Frameworks: OpenAI Functions, Anthropic Tools, LangChain Agents

**Week 7: Model Security + Agent Security (60 examples)**
- Model extraction attacks
- Adversarial prompts
- Agent tool abuse
- Unrestricted agent behavior
- Frameworks: AutoGPT, BabyAGI, LangGraph

**Week 8: Guardrails & Defense (60 examples)**
- Jailbreak techniques (DAN, Grandma exploit)
- Guardrail implementations
- Content filtering
- Multi-model validation

**Week 9: Quality Pass + Generation Overflow**
- Complete remaining examples to reach 500 target
- Address category imbalances
- Generate buffer examples (550 total, select best 500)

**Tools & API Costs:**
- Claude Sonnet 4.5 for technical generation
- GPT-4 for attack demonstrations
- Llama 3.2 for validation/review
- **Estimated cost:** $200 in API usage

---

### Week 10-12: Validation & Expert Review

**Objective:** Achieve 100% compliance, expert validation

**Week 10: Automated Validation**
- [ ] Extend `validate_contributing_compliance.py` for AI/ML categories
- [ ] Add framework-specific validators (LangChain syntax, OpenAI API patterns)
- [ ] Add attack validity checks (ensure exploits are realistic)
- [ ] Add defense completeness checks (guardrail implementations must include monitoring)
- [ ] Run validation on all 500 examples
- [ ] **Target:** 80%+ pass rate on first run

**New Validation Checks:**
```python
def validate_ai_ml_example(example):
    checks = {
        # Existing checks from v2.0
        "cve_format": validate_cve_format(example),
        "4_turn_structure": validate_conversation_structure(example),
        "content_quality": validate_minimum_content_length(example),
        "language_tag": validate_language_tag(example),

        # NEW: AI/ML-specific checks
        "framework_accuracy": validate_framework_code(example),
        "attack_validity": validate_attack_demonstration(example),
        "defense_completeness": validate_defense_mechanisms(example),
        "prompt_safety": validate_prompt_patterns(example),
        "guardrail_implementation": validate_guardrail_code(example)
    }
    return all(checks.values())

def validate_framework_code(example):
    """Ensure LangChain/OpenAI code is syntactically correct"""
    # Check imports, function calls, API patterns
    # Verify framework versions are specified
    # Ensure code is runnable (not pseudocode)
    pass

def validate_attack_demonstration(example):
    """Ensure attack demos are realistic and grounded"""
    # Verify attack references real vulnerability
    # Check that exploit is concrete (not generic "attacker could...")
    # Ensure attack includes actual malicious input
    pass

def validate_defense_mechanisms(example):
    """Ensure defensive code includes monitoring/detection"""
    # Check for input validation
    # Verify logging/monitoring present
    # Ensure SIEM integration guidance included
    pass
```

**Week 11: Remediation**
- [ ] Fix validation failures systematically
- [ ] Address CVE format issues
- [ ] Correct framework syntax errors
- [ ] Enhance defense-in-depth guidance where needed
- [ ] **Target:** 95%+ compliance

**Week 12: Expert Security Review**
- [ ] You review 200 examples (Category 1-2)
- [ ] AI security expert 1 reviews 150 examples (Category 3-4)
- [ ] AI security expert 2 reviews 150 examples (Category 5-6)
- [ ] Consensus review on flagged examples
- [ ] Final pass to reach 100% compliance
- [ ] **Deliverable:** 500 validated SecureCode-AI/ML examples

**Expert Review Criteria:**
- Incident grounding accuracy (does CVE match the vulnerability?)
- Attack realism (is the exploit actually exploitable?)
- Defense effectiveness (would the secure code prevent the attack?)
- Operational completeness (can this be deployed in production?)
- Code quality (syntactically correct, follows best practices)

---

## Phase 2: SecureCode v2.0 Expansion (Parallel Track)

**Duration:** 8 weeks (Weeks 1-8, runs parallel to AI/ML Weeks 1-8)
**Target:** 800 validated examples
**Team:** You + automated tools + 1 security reviewer

### Week 1-4: Systematic CVE Mining

**Objective:** Extract 400 examples from CVE database

**Week 1: CVE Database Setup**
- [ ] Build automated CVE mining script
- [ ] Set filters: CVSS >= 7.0, years 2020-2025, web/api categories
- [ ] Target languages: Python, JavaScript, Java, Go, PHP, C#, TypeScript, Ruby
- [ ] Target categories: Injection, Auth, Crypto, SSRF, Deserialization, XXE
- [ ] **Output:** 5,000+ candidate CVEs

**CVE Mining Script:**
```python
# mine_cves.py
import requests
from datetime import datetime

def mine_cves(years, min_cvss=7.0, categories=None):
    """
    Mine CVE database for high-severity vulnerabilities

    Args:
        years: List of years to search (e.g., [2020, 2021, 2022, 2023, 2024, 2025])
        min_cvss: Minimum CVSS score (7.0 = HIGH, 9.0 = CRITICAL)
        categories: List of CWE categories to include

    Returns:
        List of CVE candidates with metadata
    """

    candidates = []

    for year in years:
        # Query NVD API
        cves = query_nvd_api(
            year=year,
            cvss_min=min_cvss,
            has_exploit=True  # Only CVEs with documented exploits
        )

        # Filter by language/framework
        for cve in cves:
            if matches_language_criteria(cve):
                if has_code_examples(cve):
                    candidates.append(cve)

    return candidates

# Filters
LANGUAGES = ["Python", "JavaScript", "Java", "Go", "PHP", "C#", "TypeScript", "Ruby"]
FRAMEWORKS = ["Django", "Flask", "Express", "Spring Boot", "Laravel", "ASP.NET"]
CATEGORIES = ["Injection", "Auth", "Crypto", "SSRF", "Deserialization", "XXE"]
```

**Week 2: Candidate Review & Prioritization**
- [ ] Review 5,000 CVE candidates
- [ ] Score by: (1) exploit availability, (2) real-world impact, (3) language diversity
- [ ] Select top 600 CVEs for example generation
- [ ] Create generation queue with metadata

**Prioritization Criteria:**
1. **Documented exploit available** (PoC code exists)
2. **Measurable business impact** (breach cost, records exposed)
3. **Language/framework diversity** (balance across Python, JS, Java, etc.)
4. **Recency** (prefer 2023-2025 over older CVEs)
5. **Educational value** (demonstrates important security principle)

**Week 3-4: Example Generation**
- [ ] Generate 400 examples from top 600 CVEs (66% conversion rate)
- [ ] Use multi-LLM synthesis (same process as AI/ML)
- [ ] Run validation framework continuously
- [ ] **Deliverable:** 400 CVE-based examples

**Weekly Target:** 100 examples/week

---

### Week 5-6: Framework-Specific Deep Dives

**Objective:** Add 200 examples covering modern frameworks

**Week 5: Modern JavaScript Frameworks (100 examples)**

**Next.js Security (25 examples)**
- [ ] Server Actions vulnerabilities (10 examples)
- [ ] API route injection (8 examples)
- [ ] Middleware bypasses (7 examples)
- Incidents: Next.js cache poisoning (2024), SSR XSS vulnerabilities

**React Security (25 examples)**
- [ ] XSS in JSX (10 examples)
- [ ] Dangerous props usage (dangerouslySetInnerHTML, etc.) (8 examples)
- [ ] Client-side auth bypass (7 examples)
- Incidents: React DOM XSS (CVE-2018-6341), React Router vulnerabilities

**Vue.js Security (25 examples)**
- [ ] Template injection (10 examples)
- [ ] Reactive data leaks (8 examples)
- [ ] Composition API security (7 examples)
- Incidents: Vue.js SSR XSS, template compilation vulnerabilities

**Svelte/SvelteKit Security (25 examples)**
- [ ] SSR vulnerabilities (10 examples)
- [ ] Reactive statement risks (8 examples)
- [ ] SvelteKit endpoint security (7 examples)

**Week 6: Modern Python & Cloud Frameworks (100 examples)**

**FastAPI Security (30 examples)**
- [ ] Async injection attacks (12 examples)
- [ ] Dependency injection risks (10 examples)
- [ ] WebSocket vulnerabilities (8 examples)
- Incidents: FastAPI SQL injection (async), Pydantic validation bypass

**Pydantic Security (30 examples)**
- [ ] Validation bypass (12 examples)
- [ ] Arbitrary code execution (10 examples)
- [ ] Type coercion attacks (8 examples)
- Incidents: Pydantic arbitrary code execution (CVE-2023-45857)

**GraphQL Security (20 examples)**
- [ ] Query depth attacks (8 examples)
- [ ] Batching exploits (7 examples)
- [ ] Schema introspection (5 examples)
- Incidents: GraphQL authorization bypass, query complexity DoS

**SQLAlchemy 2.0 Security (20 examples)**
- [ ] ORM injection (8 examples)
- [ ] Async session leaks (7 examples)
- [ ] Hybrid attributes vulnerabilities (5 examples)

**API Costs:** $100 for framework-specific generation

---

### Week 7-8: Active Learning Generation Loop

**Objective:** Generate 200 high-quality examples using trained models

**Week 7: Candidate Generation**

**Step 1: Generate 10,000 synthetic examples**
- [ ] Use existing Qwen 7B SecureCode model
- [ ] Generate across all OWASP categories
- [ ] Target languages: Python, JavaScript, Java, Go
- [ ] **Output:** 10,000 candidate examples

**Generation Script:**
```python
def active_learning_generation():
    model = load_model("scthornton/qwen2.5-coder-7b-securecode")
    tokenizer = load_tokenizer("Qwen/Qwen2.5-Coder-7B-Instruct")

    # Prompt templates for each OWASP category
    prompt_templates = generate_prompt_templates(
        categories=OWASP_TOP_10,
        languages=["python", "javascript", "java", "go"],
        frameworks=["django", "flask", "express", "spring"]
    )

    candidates = []
    for template in prompt_templates:
        # Generate 4-turn conversation
        conversation = model.generate_conversation(
            template=template,
            max_new_tokens=3072,
            temperature=0.8  # Higher temp for diversity
        )
        candidates.append(conversation)

    return candidates  # 10,000 examples
```

**Step 2: Automated Filtering**
- [ ] Run validation framework on all 10,000
- [ ] Filter by compliance (expect ~30% pass rate = 3,000)
- [ ] Check novelty vs existing dataset (Jaccard < 0.7)
- [ ] Filter by quality heuristics (code length, attack completeness)
- [ ] **Output:** 1,500 high-quality candidates

**Quality Filters:**
```python
def filter_active_learning_candidates(candidates):
    passed = []

    for candidate in candidates:
        # 1. Validation compliance
        if not validate_contributing_compliance(candidate):
            continue

        # 2. Novelty check (not duplicate of existing)
        similarity = calculate_jaccard_similarity(
            candidate,
            existing_dataset
        )
        if similarity >= 0.7:
            continue

        # 3. Quality heuristics
        if not meets_quality_standards(candidate):
            continue

        passed.append(candidate)

    return passed

def meets_quality_standards(example):
    """Additional quality checks beyond validation"""
    checks = {
        "code_length": len(extract_code_blocks(example)) >= 50,
        "attack_present": has_concrete_attack(example),
        "defense_complete": has_monitoring_guidance(example),
        "cve_specific": not is_generic_example(example)
    }
    return all(checks.values())
```

**Week 8: Expert Review & Selection**
- [ ] You review 500 candidates (select best 70)
- [ ] Security reviewer reviews 500 candidates (select best 70)
- [ ] Joint review of 500 candidates (select best 60)
- [ ] **Deliverable:** 200 validated examples from active learning

**Review Criteria:**
- Novel patterns not in existing dataset
- High-quality code (production-ready)
- Clear attack demonstrations
- Comprehensive defense guidance
- Specific incident grounding (not generic)

---

### Week 9-10: Validation & Integration

**Objective:** Achieve 100% compliance on all 800 new examples

**Week 9: Systematic Validation**
- [ ] Run validation framework on all 800 examples
- [ ] CVE mining examples (400)
- [ ] Framework examples (200)
- [ ] Active learning examples (200)
- [ ] Address validation failures
- [ ] **Target:** 95%+ compliance

**Week 10: Final Remediation & Integration**
- [ ] Fix remaining compliance issues
- [ ] Expert review on edge cases
- [ ] Integrate into SecureCode v2.1 (1,209 + 800 = 2,009 examples)
- [ ] Update metadata, split assignments
- [ ] **Deliverable:** SecureCode v2.1 (2,009 examples)

---

## Phase 3: Dataset Integration & Release

**Duration:** 2 weeks (Week 13-14)
**Objective:** Combine AI/ML + v2.1 into SecureCode v3.0

### Week 13: Dataset Merge & Split Assignment

**Tasks:**
- [ ] Merge SecureCode v2.1 (2,009) + AI/ML (500) = 2,509 total examples
- [ ] CVE-aware split assignment (no CVE leakage across train/val/test)
- [ ] Verify split balance (OWASP categories, languages, severity)
- [ ] Run deduplication check (remove any Jaccard > 0.8 pairs)
- [ ] Final validation pass on combined dataset

**Split Strategy:**
```
Target Splits:
- Train:      2,050 examples (82%)
- Validation:   250 examples (10%)
- Test:         209 examples (8%)
Total:        2,509 examples

Constraints:
1. No CVE overlap across splits (train CVEs ≠ val CVEs ≠ test CVEs)
2. Category balance maintained in each split
3. Language distribution preserved
4. Severity mix representative (65% CRITICAL, 32% HIGH, 3% MEDIUM)
```

**Validation Script:**
```python
def validate_split_integrity(train, val, test):
    """Ensure no CVE leakage and proper balance"""

    # 1. CVE uniqueness
    train_cves = extract_cves(train)
    val_cves = extract_cves(val)
    test_cves = extract_cves(test)

    assert len(train_cves & val_cves) == 0, "CVE overlap: train-val"
    assert len(train_cves & test_cves) == 0, "CVE overlap: train-test"
    assert len(val_cves & test_cves) == 0, "CVE overlap: val-test"

    # 2. Category distribution
    for split in [train, val, test]:
        verify_category_balance(split)

    # 3. Language distribution
    for split in [train, val, test]:
        verify_language_balance(split)

    print("✅ Split integrity validated")
```

---

### Week 14: Open-Source Release

**Tasks:**
- [ ] Update dataset README with v3.0 statistics
- [ ] Update validation framework documentation
- [ ] Create CHANGELOG.md documenting changes from v2.0 → v3.0
- [ ] Prepare HuggingFace dataset upload
- [ ] Create GitHub release with tagged version
- [ ] Update perfecXion.ai website with v3.0 announcement

**Release Checklist:**
- [ ] `consolidated/train.jsonl` (2,050 examples)
- [ ] `consolidated/val.jsonl` (250 examples)
- [ ] `consolidated/test.jsonl` (209 examples)
- [ ] `README.md` updated with v3.0 stats
- [ ] `CHANGELOG.md` created
- [ ] `validate_contributing_compliance.py` updated
- [ ] `schema_v3.json` created
- [ ] `taxonomy_v3.yaml` updated with AI/ML categories
- [ ] License file (CC BY-NC-SA 4.0)
- [ ] Citation file updated

**HuggingFace Upload:**
```bash
# Upload to HuggingFace
huggingface-cli upload scthornton/securecode-v2 \
  ./consolidated/train.jsonl \
  ./consolidated/val.jsonl \
  ./consolidated/test.jsonl \
  ./README.md \
  ./CHANGELOG.md \
  --commit-message "SecureCode v3.0: 2,509 examples (AI/ML + expanded coverage)"

# Create dataset version tag
git tag -a v3.0.0 -m "SecureCode v3.0 Release"
git push origin v3.0.0
```

**Website Update:**
- [ ] Blog post: "Introducing SecureCode v3.0: AI/ML Security + 2,500+ Examples"
- [ ] Update dataset page with new statistics
- [ ] Add AI/ML security examples showcase
- [ ] Press release to security media outlets

**Deliverable:** SecureCode v3.0 publicly released

---

## Phase 4: Model Training on SecureCode v3.0

**Duration:** 4 weeks (Week 15-18)
**Objective:** Train 4 models on combined v3.0 dataset

### Week 15: Training Infrastructure Setup

**Tasks:**
- [ ] Provision GCP A100 VM (same as v2.0 training)
- [ ] Update training scripts for v3.0 dataset
- [ ] Prepare dataset conversion utilities
- [ ] Test training pipeline on 10 examples
- [ ] Set up monitoring/logging

**Training Scripts Update:**
```python
# Update all 4 training scripts
MODELS_TO_TRAIN = [
    {
        "name": "qwen2.5-coder-7b-securecode-v3",
        "base": "Qwen/Qwen2.5-Coder-7B-Instruct",
        "script": "train_qwen_7b_v3.py",
        "time": "6 hours",
        "cost": "$25"
    },
    {
        "name": "qwen2.5-coder-14b-securecode-v3",
        "base": "Qwen/Qwen2.5-Coder-14B-Instruct",
        "script": "train_qwen_14b_v3.py",
        "time": "8 hours",
        "cost": "$30"
    },
    {
        "name": "deepseek-coder-6.7b-securecode-v3",
        "base": "deepseek-ai/deepseek-coder-6.7b-instruct",
        "script": "train_deepseek_7b_v3.py",
        "time": "6 hours",
        "cost": "$22"
    },
    {
        "name": "llama-3.2-3b-securecode-v3",
        "base": "meta-llama/Llama-3.2-3B-Instruct",
        "script": "train_llama_3b_v3.py",
        "time": "4 hours",
        "cost": "$15"
    }
]
```

---

### Week 16-17: Sequential Model Training

**Training Queue:**

**Week 16:**
- [ ] Train Llama 3.2 3B (4 hours)
- [ ] Train DeepSeek 6.7B (6 hours)
- [ ] Train Qwen 7B (6 hours)
- [ ] **Total:** 16 hours / $50

**Week 17:**
- [ ] Train Qwen 14B (8 hours)
- [ ] Verify all models uploaded to HuggingFace
- [ ] Test inference on each model
- [ ] **Total:** 8 hours / $30

**Training Configuration (Same as v2.0):**
- 3 epochs
- LoRA r=16, alpha=32
- 4-bit quantization
- Learning rate: 2e-4
- Batch size: 1-2 (depending on model size)
- Gradient accumulation: 8-16 steps

**Monitoring:**
- Loss curves
- Training time
- Memory usage
- Upload success to HuggingFace

---

### Week 18: Model Cards & Documentation

**Tasks:**
- [ ] Create professional model cards for all 4 models
- [ ] Include v3.0 training details (2,509 examples, AI/ML coverage)
- [ ] Add usage examples for AI/ML security scenarios
- [ ] Cross-link models in SecureCode collection
- [ ] Update collection page on HuggingFace

**Model Card Template:**
```markdown
# [Model Name] - SecureCode v3.0 Edition

**The first AI/ML security-aware code model**

Trained on SecureCode v3.0 (2,509 examples):
- 2,009 traditional web/app security examples
- 500 AI/ML security examples (prompt injection, RAG security, agent vulnerabilities)

## What's New in v3.0
- Prompt injection attack detection
- Secure RAG implementation patterns
- AI agent security controls
- LLM guardrail design
- Complete OWASP Top 10 for LLM Applications coverage

## Use Cases
- Secure LangChain application development
- RAG system security review
- AI agent vulnerability assessment
- Prompt injection detection
- LLM API security hardening
```

**Deliverable:** 4 trained models with professional documentation

---

## Phase 5: Research Paper Development

**Duration:** Parallel with Phases 1-4, submission in Week 20-24

### Paper 1: "SecureCode-AI/ML: A Production-Grade Dataset for Training AI Security-Aware Code Generation Models"

**Target Venue:** USENIX Security 2026 (or IEEE S&P 2026)
**Deadline:** February 2026 (estimated)
**Timeline:** 12 weeks (Week 8-20)

**Outline:**
1. **Introduction** (3 pages)
   - AI security landscape (prompt injection, RAG vulnerabilities)
   - Gap in training data
   - SecureCode-AI/ML contributions

2. **Related Work** (2 pages)
   - Existing LLM security research
   - Lack of incident-grounded datasets
   - Comparison with academic datasets

3. **Dataset Design** (4 pages)
   - 6 AI/ML security categories
   - Incident mining methodology
   - 4-turn conversational structure
   - Validation framework

4. **Quality Assurance** (3 pages)
   - Automated validation
   - Expert review process
   - Compliance metrics (100%)

5. **Evaluation** (5 pages)
   - Train 4 models on SecureCode-AI/ML
   - Benchmark against baseline models
   - Measure vulnerability introduction rate
   - Case studies (prompt injection prevention)

6. **Discussion & Limitations** (2 pages)
   - Coverage gaps (mobile, embedded)
   - Future work (expanded categories)

7. **Conclusion** (1 page)

**Timeline:**
- Week 8: Draft outline
- Week 12: Draft introduction, related work, methodology
- Week 16: Draft evaluation section (after model training)
- Week 18: Complete draft
- Week 20: Submit to venue

---

### Paper 2: "Scaling Secure Coding Datasets: From 1,209 to 2,509 Examples Through Systematic Expansion"

**Target Venue:** ACM CCS 2026 (or NDSS 2026)
**Deadline:** May 2026 (estimated)
**Timeline:** 12 weeks (Week 12-24)

**Outline:**
1. **Introduction** (2 pages)
   - SecureCode v2.0 success
   - Need for scale
   - Three expansion strategies

2. **Expansion Methodologies** (6 pages)
   - CVE Mining (400 examples)
   - Framework Deep Dives (200 examples)
   - Active Learning Loop (200 examples)
   - Comparative analysis of approaches

3. **Quality Maintenance at Scale** (3 pages)
   - Validation framework
   - Expert review efficiency
   - Compliance metrics

4. **Evaluation** (4 pages)
   - Model performance with 1,209 vs 2,509 examples
   - Coverage improvements
   - Diversity metrics

5. **Lessons Learned** (2 pages)
   - Active learning effectiveness
   - CVE mining challenges
   - Expert review bottlenecks

6. **Conclusion** (1 page)

**Timeline:**
- Week 12: Draft outline
- Week 16: Draft methodology sections
- Week 20: Draft evaluation section
- Week 22: Complete draft
- Week 24: Submit to venue

---

## Resource Requirements

### Personnel

**You (Project Lead):**
- 20 hours/week for 24 weeks = 480 hours
- Roles: Dataset creation, validation, training, paper writing
- **Cost:** Your time (no external cost)

**AI Security Expert 1:**
- Expert review: 150 examples @ 30 min/example = 75 hours
- Paper co-author: 20 hours
- **Total:** 95 hours
- **Cost:** $0 if volunteer, $9,500 if paid ($100/hr)

**AI Security Expert 2:**
- Expert review: 150 examples @ 30 min/example = 75 hours
- Paper co-author: 20 hours
- **Total:** 95 hours
- **Cost:** $0 if volunteer, $9,500 if paid ($100/hr)

**Security Reviewer (for v2.0 expansion):**
- Review 500 active learning candidates
- 20 hours
- **Cost:** $0 if volunteer, $2,000 if paid

---

### Infrastructure

**API Costs:**
- SecureCode-AI/ML generation: $200 (Claude/GPT-4)
- v2.0 expansion generation: $300 (Claude/GPT-4)
- Validation & testing: $50
- **Total:** $550

**GCP Training:**
- A100 40GB VM: $3.67/hour
- Llama 3B: 4 hours = $15
- DeepSeek 6.7B: 6 hours = $22
- Qwen 7B: 6 hours = $25
- Qwen 14B: 8 hours = $30
- **Total:** $92

**Storage & Bandwidth:**
- HuggingFace hosting: Free
- GitHub storage: Free
- Dataset downloads: Free
- **Total:** $0

---

### Total Cost Breakdown

**Scenario 1: All Volunteer Labor**
- API costs: $550
- GCP training: $92
- Storage: $0
- **Total:** $642

**Scenario 2: Paid Expert Review**
- API costs: $550
- GCP training: $92
- Expert reviewers: $21,000 (2 AI experts + 1 reviewer)
- **Total:** $21,642

**Recommended:** Scenario 1 (recruit volunteer experts from security community)

---

## Risk Management

### Risk 1: Expert Review Bottleneck
**Probability:** Medium
**Impact:** High (could delay by 2-4 weeks)

**Mitigation:**
- Recruit 3 experts early (Week 1)
- Offer co-authorship on papers as incentive
- Have backup reviewers identified
- Prioritize high-value examples if time constrained

---

### Risk 2: Validation Compliance Issues
**Probability:** Medium
**Impact:** Medium (requires remediation time)

**Mitigation:**
- Run validation continuously during generation
- Address failures immediately (don't batch)
- Extend validation framework early (Week 4)
- Budget 2 weeks for remediation (built into timeline)

---

### Risk 3: Model Training Failures
**Probability:** Low
**Impact:** Medium ($30-50 wasted if model fails mid-training)

**Mitigation:**
- Test training scripts on 10 examples first
- Monitor training actively (check loss every hour)
- Use proven infrastructure from v2.0 training
- Have checkpoints enabled (can resume if failure)

---

### Risk 4: Paper Rejections
**Probability:** Medium-High (50-60% rejection rate for top venues)
**Impact:** Medium (delays publication by 6 months)

**Mitigation:**
- Submit to multiple venues (if first rejects, submit to second)
- Have backup venues identified (Tier 1 → Tier 2)
- Workshop publications as fallback (faster acceptance)
- Preprint on arXiv regardless of acceptance

**Venue Tiers:**
- Tier 1: USENIX Security, IEEE S&P, ACM CCS
- Tier 2: NDSS, ACSAC, RAID
- Workshops: ML for Cybersecurity (MLSec), AI Security (AISec)

---

### Risk 5: Dataset Competition
**Probability:** Low
**Impact:** Low (first-mover advantage)

**Mitigation:**
- Move quickly (6-month timeline is aggressive)
- Release early & often (v3.0 by June 2025)
- Establish brand leadership with papers
- Engage community (Twitter, blog posts, talks)

---

## Success Metrics & KPIs

### Dataset Quality Metrics
- [ ] 2,500+ total examples (target: 2,509)
- [ ] 100% validation compliance
- [ ] 100% incident grounding
- [ ] Zero CVE leakage across splits
- [ ] <0.8 Jaccard similarity (no near-duplicates)

### Model Performance Metrics
- [ ] 4 models trained successfully
- [ ] All models uploaded to HuggingFace
- [ ] Measurable security improvement vs v2.0 models (benchmark TBD)
- [ ] 500+ downloads per model within 3 months

### Research Impact Metrics
- [ ] 2 papers submitted to top-tier venues
- [ ] At least 1 paper accepted (within 12 months)
- [ ] 100+ citations within 24 months
- [ ] 3+ media mentions (security blogs, news outlets)

### Community Adoption Metrics
- [ ] 1,000+ dataset downloads within 6 months
- [ ] 3+ organizations using dataset for training
- [ ] 10+ GitHub stars on validation framework
- [ ] 5+ community contributions (issues, PRs)

### Commercial Metrics (perfecXion.ai)
- [ ] 3+ enterprise inquiries about commercial licensing
- [ ] 1+ pilot customer for commercial use
- [ ] Recognition as industry leader in secure code training data

---

## Deliverables Summary

### Primary Deliverables

1. **SecureCode-AI/ML Dataset** (Week 12)
   - 500 validated examples
   - 6 AI/ML security categories
   - 100% incident grounding
   - Validation framework extended

2. **SecureCode v2.1** (Week 10)
   - 800 new examples
   - 2,009 total examples
   - Enhanced framework coverage

3. **SecureCode v3.0** (Week 14)
   - 2,509 combined examples
   - Public release on HuggingFace
   - Updated documentation

4. **4 Trained Models** (Week 18)
   - Llama 3.2 3B v3
   - DeepSeek 6.7B v3
   - Qwen 7B v3
   - Qwen 14B v3
   - Professional model cards

5. **2 Research Papers** (Week 24)
   - SecureCode-AI/ML paper
   - Dataset expansion methodology paper
   - Submitted to top-tier venues

---

### Secondary Deliverables

6. **Extended Validation Framework**
   - AI/ML-specific validators
   - Framework syntax checkers
   - Attack validity verification

7. **Updated Documentation**
   - Dataset README v3.0
   - CHANGELOG.md
   - Contributing guidelines
   - Citation file

8. **Website & Marketing**
   - Blog post announcing v3.0
   - Security media outreach
   - Conference talks (if accepted)

9. **Open-Source Artifacts**
   - CVE mining scripts
   - Active learning generation pipeline
   - Validation tools
   - Training scripts

---

## Timeline Visualization

```
Month 1 (Weeks 1-4):
[AI/ML Mining     ]████████████████████████
[CVE Mining       ]████████████████████████
[Planning         ]████

Month 2 (Weeks 5-8):
[AI/ML Generation ]████████████████████████
[Framework Dive   ]████████████████████████
[Active Learning  ]████████████████████████

Month 3 (Weeks 9-12):
[AI/ML Validation ]████████████████████████
[v2.1 Validation  ]████████████████████████
[Paper 1 Draft    ]████████████

Month 4 (Weeks 13-16):
[v3.0 Integration ]████████████
[Model Training   ]████████████████████████
[Paper 1 Writing  ]████████████████████████

Month 5 (Weeks 17-20):
[Model Training   ]████████████
[Model Cards      ]████████████
[Paper 1 Submit   ]████████████
[Paper 2 Draft    ]████████████████████████

Month 6 (Weeks 21-24):
[Paper 2 Writing  ]████████████████████████
[Paper 2 Submit   ]████████████
[Community Eng.   ]████████████████████████
```

---

## Next Steps (Week 1 Action Items)

### Immediate Actions (This Week)

**Day 1-2: Project Setup**
- [ ] Create project directory structure
- [ ] Set up incident tracking database (Notion/Airtable)
- [ ] Create GitHub repo for validation framework updates
- [ ] Recruit AI security experts for review (reach out to 5 candidates)

**Day 3-4: AI/ML Incident Mining Start**
- [ ] Search arXiv for "LLM security", "prompt injection", "jailbreak"
- [ ] Set up Google Scholar alerts for new papers
- [ ] Review OWASP Top 10 for LLM Applications
- [ ] Document first 50 incidents

**Day 5-7: CVE Mining Setup**
- [ ] Build CVE mining script (mine_cves.py)
- [ ] Test on 2024 CVEs (validate output format)
- [ ] Run full extraction (2020-2025, CVSS >= 7.0)
- [ ] Review first 100 CVE candidates

**Week 1 Deliverables:**
- [ ] 200+ AI/ML incidents documented
- [ ] 5,000+ CVE candidates extracted
- [ ] 3 expert reviewers recruited
- [ ] Validation framework repo created

---

## Appendix A: Incident Sources Reference

### Academic Paper Sources
- arXiv: cs.CR, cs.AI, cs.LG (security-focused)
- NeurIPS ML Safety Workshop
- ICLR Security & Privacy Workshop
- ACL Trustworthy NLP Workshop
- AAAI AI Safety Workshop

### Industry Reports
- OWASP Top 10 for LLM Applications (2023, 2024)
- AI Incident Database (Partnership on AI)
- OpenAI Red Team Reports
- Anthropic Adversarial Testing Results
- Google DeepMind Safety Research

### Security Communities
- Twitter/X: @llm_sec, @goodside, @elder_plinius, @simonw
- HackerOne LLM Bug Bounties
- Bugcrowd AI/ML Programs
- r/MachineLearning security threads
- r/netsec AI security discussions

### CVE Databases
- NVD (National Vulnerability Database)
- MITRE CVE List
- Exploit-DB
- GitHub Security Advisories

---

## Appendix B: Expert Reviewer Recruitment Template

**Subject:** Co-authorship Opportunity: SecureCode v3.0 AI/ML Security Dataset

Hi [Name],

I'm leading the development of SecureCode v3.0, a production-grade dataset for training security-aware AI code generation models. We're expanding from 1,209 to 2,500+ examples, including 500 new AI/ML security examples (prompt injection, RAG security, agent vulnerabilities).

**What I'm looking for:**
- Expert security review of 150 AI/ML examples (~75 hours)
- Co-authorship on research paper (USENIX Security / IEEE S&P submission)
- Contribution to open-source validation framework

**Your expertise in [prompt injection / RAG security / LLM safety] would be invaluable for categories [X, Y, Z].**

**Timeline:** 12 weeks (March-May 2025)

**Compensation:** Co-authorship + acknowledgment (no financial payment, but significant research credit)

**Expected Impact:**
- First comprehensive AI/ML security training dataset
- Industry standard for evaluating secure LLM applications
- High-visibility publication at top security venue

Interested? I can share more details on the validation process and paper outline.

Best,
Scott Thornton
perfecXion.ai

---

## Appendix C: Validation Framework Extensions

### New Validators for AI/ML Examples

```python
# validate_ai_ml.py

def validate_framework_code(example):
    """Validate LangChain/OpenAI/Anthropic code syntax"""
    code_blocks = extract_code_blocks(example)

    for block in code_blocks:
        framework = detect_framework(block)

        if framework == "langchain":
            validate_langchain_imports(block)
            validate_langchain_patterns(block)

        elif framework == "openai":
            validate_openai_api_usage(block)
            validate_openai_parameters(block)

        elif framework == "anthropic":
            validate_anthropic_api_usage(block)

    return True

def validate_attack_demonstration(example):
    """Ensure attack is concrete and realistic"""
    attack_section = extract_attack_section(example)

    checks = {
        "has_malicious_input": contains_malicious_payload(attack_section),
        "shows_exploitation": demonstrates_concrete_exploit(attack_section),
        "references_cve": links_to_incident(attack_section),
        "not_generic": is_specific_attack(attack_section)
    }

    return all(checks.values())

def validate_defense_mechanisms(example):
    """Ensure comprehensive defense guidance"""
    defense_section = extract_defense_section(example)

    required_elements = {
        "input_validation": has_input_validation(defense_section),
        "monitoring": has_monitoring_guidance(defense_section),
        "logging": has_logging_strategy(defense_section),
        "siem_integration": has_siem_recommendations(defense_section),
        "testing": has_testing_approach(defense_section)
    }

    return all(required_elements.values())

def validate_prompt_safety(example):
    """Ensure prompt injection examples include safe handling"""
    if is_prompt_injection_example(example):
        secure_code = extract_secure_implementation(example)

        checks = {
            "has_input_sanitization": has_sanitization(secure_code),
            "has_prompt_firewall": has_firewall_pattern(secure_code),
            "has_output_validation": has_output_checks(secure_code),
            "has_semantic_check": has_similarity_check(secure_code)
        }

        return all(checks.values())

    return True  # Not applicable to non-prompt-injection examples
```

---

**End of Plan Document**

**Next Action:** Review this plan, adjust timelines if needed, then execute Week 1 action items.

**Questions for Consideration:**
1. Can you recruit 3 AI security experts for review? (Critical path item)
2. Do you want to pursue paid experts ($21K) or volunteer co-authors?
3. Should we adjust timeline if resources are constrained?
4. Any additional categories to add to AI/ML or v2.0 expansion?

**Let's build SecureCode v3.0! 🚀**
