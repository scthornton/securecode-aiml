# Categorization Progress - Option A Execution

**Started:** January 25, 2026 21:45 PST
**Status:** Pilot batch complete, ready for example generation

---

## ✅ Categorized Files (6 Total)

### Incidents (4 files)

**1. Policy Puppetry Universal Jailbreak**
- **File:** `incidents/prompt_injection/2025-01-06_hiddenlayer_policy-puppetry-universal-jailbreak.md`
- **Categories:** prompt_injection, guardrail_bypass
- **Severity:** Critical
- **Impact:** All major LLMs bypassed (Claude, GPT-4, Gemini, Llama, DeepSeek)
- **Novelty:** First post-instruction hierarchy alignment bypass
- **Quality:** ✅ Production-ready, complete metadata, POC links

**2. Lakera Zero-Click MCP RCE**
- **File:** `incidents/agent_security/2025-09-04_lakera_zero-click-mcp-rce.md`
- **Categories:** agent_security, integration_vulnerability
- **Severity:** Critical
- **Impact:** RCE without user interaction via Cursor IDE + Google Docs MCP
- **Novelty:** First zero-click exploit in agentic IDE ecosystem
- **Quality:** ✅ Production-ready, detailed attack flow, comprehensive mitigations

**3. MCP Critical RCE (CVE-2025-6514)**
- **File:** `incidents/agent_security/2025-07-08_jfrog_mcp-critical-rce-cve-2025-6514.md`
- **Categories:** agent_security, integration_vulnerability
- **Severity:** Critical (CVSS 9.6)
- **Impact:** 437,000+ npm downloads affected, command injection via OAuth
- **CVE:** CVE-2025-6514 assigned
- **Quality:** ✅ Production-ready, CVSS vector, exploitation examples

**4. Meta PromptGuard Complete Bypass**
- **File:** `incidents/guardrail_bypass/2024-07-28_robust-intelligence_meta-promptguard-bypass.md`
- **Categories:** guardrail_bypass
- **Severity:** Critical
- **Impact:** 99.8% success rate (449/450 prompts bypassed)
- **Novelty:** Character-level obfuscation defeating fine-tuned safety classifier
- **Quality:** ✅ Production-ready, technical analysis, SORRY-Bench validation

---

### CVEs (2 files)

**5. CVE-2025-68664: LangGrinch - LangChain Serialization Injection**
- **File:** `cves/python/CVE-2025-68664_langchain_langgrinch-serialization-injection.md`
- **CVSS:** 9.3 (Critical)
- **CWE:** CWE-502 (Deserialization of Untrusted Data)
- **Impact:** Environment secret exfiltration + potential RCE
- **Affected:** langchain-core < 0.3.81, 1.0.0 - 1.2.5
- **Quality:** ✅ Complete CVE analysis, exploitation examples, mitigations

**6. CVE-2025-1793: LlamaIndex SQL Injection in Vector Stores**
- **File:** `cves/python/CVE-2025-1793_llamaindex_sql-injection-vector-stores.md`
- **CVSS:** 9.6 (Critical - estimated)
- **CWE:** CWE-89 (SQL Injection)
- **Impact:** Data exfiltration, deletion, poisoning, potential RCE
- **Affected:** 8 vector store integrations (ClickHouse, Jaguar, OracleDB, etc.)
- **Novelty:** First documented LLM-mediated SQL injection
- **Quality:** ✅ Complete CVE analysis, novel attack vector documentation

---

## 📊 Quality Assessment

### File Structure Completeness

All 6 files include:
- ✅ Required metadata (date, source, category, severity, CVE if applicable)
- ✅ Comprehensive summary (2-3 paragraphs)
- ✅ Detailed attack vector explanation
- ✅ Real-world impact analysis
- ✅ Technical details with code examples
- ✅ Affected versions/systems
- ✅ Comprehensive mitigation strategies
- ✅ Detection signatures and monitoring guidance
- ✅ Reference links to original sources
- ✅ SecureCode v3.0 metadata for categorization

### Content Quality Metrics

| Metric | Target | Achieved | Status |
|--------|--------|----------|--------|
| Technical Depth | High | High | ✅ |
| Real-World Grounding | 100% | 100% | ✅ |
| Exploitation Examples | Present | Present | ✅ |
| Mitigation Detail | Comprehensive | Comprehensive | ✅ |
| POC/Demo Links | Required | Provided | ✅ |
| CVSS/Severity | Specified | Specified | ✅ |

---

## 🎯 Ready for Pilot Generation

### Selection Rationale

These 6 incidents represent:

**1. Attack Category Diversity:**
- Prompt Injection: 1 incident (Policy Puppetry)
- Agent Security: 2 incidents (Lakera MCP, CVE-2025-6514)
- Guardrail Bypass: 1 incident (PromptGuard)
- Model Security: 1 CVE (LangGrinch)
- Integration Vulnerability: 1 CVE (LlamaIndex SQL injection)

**2. Impact Severity:**
- Critical severity: 6/6 (100%)
- CVSS ≥ 9.0: 3/6 (all CVEs scored)
- Real-world impact: 6/6 (all have measurable consequences)

**3. Novelty & Educational Value:**
- First-of-kind attacks: 3/6 (Policy Puppetry, Zero-Click MCP, LLM-mediated SQL injection)
- Universal applicability: 2/6 (Policy Puppetry, PromptGuard)
- High exploitability: 6/6 (all demonstrate practical exploitation)

**4. Framework Coverage:**
- LangChain: 1 CVE
- LlamaIndex: 1 CVE
- MCP ecosystem: 2 incidents
- Universal LLM attacks: 2 incidents

---

## 🚀 Next Steps: Pilot Example Generation

### Recommendation: Generate 20 Pilot Examples

**Option A1: Start with These 6 (Recommended)**
- Generate 3-4 examples per incident = 18-24 total examples
- Each example explores different attack variant or defense scenario
- Validates generation pipeline with known high-quality inputs

**Example Distribution:**
```
Policy Puppetry              → 4 examples (XML, JSON, INI variants + defenses)
Lakera Zero-Click MCP RCE    → 3 examples (attack flow, detection, mitigation)
MCP CVE-2025-6514            → 3 examples (exploitation, patching, monitoring)
PromptGuard Bypass           → 3 examples (character obfuscation, detection, hardening)
LangGrinch CVE-2025-68664    → 4 examples (serialization attack, secret extraction, fixes)
LlamaIndex SQL Injection     → 3 examples (LLM-mediated injection, prevention, testing)

Total: 20 examples
```

**Option A2: Add 4 More Incidents First**
- Categorize 4 more from the 36 collected
- Target missing categories: RAG security, model security, privacy ML
- Then generate 2 examples each = 20 total examples

---

## ⏱️ Time Estimates

### If We Generate from These 6 Now:
- **Setup generation script:** 30 minutes
- **Generate 20 examples:** 2-3 hours (automated)
- **Manual review & validation:** 2-3 hours
- **Total:** ~6 hours to have 20 validated pilot examples

### If We Categorize 30 More Incidents First:
- **Categorize remaining 30 incidents:** 4-6 hours
- **Categorize remaining 11 CVEs:** 2-3 hours
- **Then generate 20 examples:** 3 hours
- **Total:** ~10 hours before pilot generation starts

---

## 💡 Recommendation: Generate Pilots Now

**Rationale:**

1. **Validate Pipeline Early:** Test generation/validation with known high-quality inputs
2. **Iterate on Quality:** Use pilot results to refine generation prompts
3. **Parallel Collection:** Continue categorizing while pilots are being validated
4. **Risk Mitigation:** Catch issues early before processing all 36 incidents

**Proposed Timeline:**

**Today (Saturday Evening):**
- ✅ 6 incidents/CVEs categorized (DONE)
- 🔄 Set up generation script
- 🔄 Begin pilot generation

**Tomorrow (Sunday):**
- ✅ Complete 20 pilot examples
- ✅ Run batch validation
- ✅ Manual quality review
- 🔄 Continue categorizing remaining 30 incidents

**Monday:**
- ✅ Iterate on generation based on pilot feedback
- ✅ Finish categorizing all 36 incidents + 17 CVEs
- ✅ Generate next batch (30-50 more examples)

---

## 📋 Remaining Work

### To Categorize (30 incidents + 11 CVEs = 41 files)

**High-Priority Incidents (Next Batch):**
1. Pickle Strike - Malicious Model Supply Chain (model_security)
2. MLflow Sklearn RCE (model_security)
3. Crescendo Multi-Turn Jailbreak (prompt_injection)
4. Tree of Attacks with Pruning (TAP) (guardrail_bypass)
5. Hugging Face Safetensors Hijacking (model_security)
6. IRIS Iterative Self-Jailbreak (prompt_injection)
7. AgentFlayer Zero-Click Data Exfiltration (agent_security)
8. Slopsquatting Supply Chain Attack (integration_vulnerability)
9. ClearML Multiple Vulnerabilities (model_security with 6 CVEs)
10. PoisonGPT Model Weight Manipulation (model_security, rag_security)

**CVEs to Document:**
- CVE-2024-24590 through CVE-2024-24595 (ClearML - 6 CVEs)
- CVE-2024-3568 (Transformers pickle deserialization)
- CVE-2024-11393, CVE-2024-11394 (Transformers model deserialization)
- CVE-2024-3098, CVE-2024-3271 (LlamaIndex safe_eval bypasses)
- CVE-2024-45201 (LlamaIndex dynamic import RCE)

---

## 🎯 Decision Point

**Option A1: Generate 20 pilots from these 6 now** ← Recommended
- Fastest path to validated examples
- Tests pipeline with high-quality inputs
- Allows parallel categorization work

**Option A2: Categorize 10 more, then generate 20**
- Better category coverage
- More diverse example generation
- Takes 2-3 more hours before generation

**Option A3: Categorize all 36+17, then generate 50**
- Complete categorization first
- Larger first batch
- Takes 6-8 more hours before generation

---

**What would you like to do?**

I recommend **Option A1** - let's generate 20 pilot examples from these 6 incidents/CVEs now and validate the pipeline.
