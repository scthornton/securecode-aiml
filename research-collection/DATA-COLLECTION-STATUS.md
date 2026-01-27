# SecureCode v3.0 Data Collection Status
**Last Updated:** January 25, 2026 21:40 PST

---

## 📊 Collection Summary

### ✅ What You've Collected (Past 6 Hours)

| Source | Count | Format | Status |
|--------|-------|--------|--------|
| **AI/ML Security Incidents** | 36 incidents | JSON | ✅ Ready to categorize |
| **GitHub CVE Advisories** | 17 CVEs analyzed | MD + JSON | ✅ High quality |
| **Prompt Injection Examples** | 100 examples | Markdown | ✅ In review queue |
| **Academic Papers** | Multiple | Markdown | ✅ Collected |
| **Blog Monitoring** | Multiple sources | Markdown | ✅ Collected |

**Total Data Collected:** ~184 KB structured data + 100 prompt examples

---

## 📁 File-by-File Analysis

### 1. incidents-2023-2025.json (802 lines, 53KB)

**Content:** 36 real-world AI/ML security incidents from authoritative sources

**Sample Incidents:**
- **Policy Puppetry Universal Jailbreak** (Jan 2025) - CRITICAL
  - All major LLMs vulnerable (Claude, GPT-4, Gemini, Llama, DeepSeek)
  - Novel bypass using structured formats (XML, JSON, INI)
  - First post-instruction hierarchy alignment bypass

- **ClearML Multiple Vulnerabilities** (Feb 2024) - CRITICAL
  - 6 CVEs including pickle RCE, path traversal, CSRF
  - CVE-2024-24590 through CVE-2024-24595
  - Affects MLOps platform with 437k+ users

- **Lakera Zero-Click MCP RCE** (Sep 2025) - CRITICAL
  - Cursor IDE with Google Docs MCP
  - Zero-click exploit chain achieving RCE
  - Secret exfiltration without user interaction

- **Meta PromptGuard Complete Bypass** (Jul 2024) - CRITICAL
  - 99.8% success rate (449/450 prompts)
  - Simple character-level bypass (spaces between characters)
  - Llama 3.1 safety suite defeated

- **MCP Critical RCE Vulnerability** (Jul 2025) - CRITICAL (CVSS 9.6)
  - CVE-2025-6514 affecting mcp-remote 0.0.5-0.1.15
  - 437,000+ npm downloads affected
  - Command injection via OAuth flow

**Categories Covered:**
- Prompt Injection: 12 incidents
- Guardrail Bypass: 8 incidents
- Agent Security: 6 incidents
- Model Security: 7 incidents
- Integration Vulnerabilities: 5 incidents
- Research Benchmarks: 3 incidents

**Data Quality:**
- ✅ All incidents have: title, date, source, attack type, affected frameworks
- ✅ All incidents have: technical description, severity, mitigations
- ✅ All incidents have: POC/demo links for validation
- ✅ Structured categories matching SecureCode taxonomy

**Immediate Use:**
- **36 incidents ready** for conversion to SecureCode examples
- Each incident is 100% grounded in real-world attacks
- All have measurable impacts and specific technical details

---

### 2. GitHub Advisory Enrichment.md (876 lines, 35KB)

**Content:** Comprehensive analysis of 17 high/critical CVEs across AI/ML frameworks

**CVE Breakdown:**

**langchain-ai/langchain (6 CVEs):**
- CVE-2025-68664 ("LangGrinch") - CVSS 9.3 CRITICAL - Serialization injection
- CVE-2023-36258 - CVSS 9.8 - PALChain arbitrary code execution
- CVE-2023-44467 - CVSS 9.8 - `__import__` bypass
- CVE-2023-39631 - CVSS 9.8 - numexpr eval() exploit
- CVE-2023-46229 - CVSS 8.8 - SSRF via prompt injection
- CVE-2023-32786 - Related SSRF vulnerability

**huggingface/transformers (4 CVEs):**
- CVE-2024-3568 - CVSS 9.6 CRITICAL - Pickle deserialization RCE
- CVE-2024-11393 - CVSS 8.8 - MaskFormer model deserialization
- CVE-2024-11394 - CVSS 8.8 - Trax model deserialization
- CVE-2025-3777 - CVSS 7.5 - Improper input validation

**run-llama/llama_index (6 CVEs):**
- CVE-2025-1793 - CVSS 9.6 CRITICAL - SQL injection in vector stores
- CVE-2024-3098 - CVSS 9.8 - safe_eval bypass (PandasQueryEngine)
- CVE-2024-3271 - CVSS 9.8 - safe_eval bypass (no underscore method)
- CVE-2024-45201 - CVSS 8.8 - Dynamic import code execution
- CVE-2025-6209 - CVSS 7.5 - Path traversal in image encoding
- CVE-2025-7647 - CVSS 7.8 - Insecure temp file handling

**Analysis Quality:**
- ✅ Full CVSS vectors and scores
- ✅ Affected/fixed version ranges
- ✅ Technical exploitation details
- ✅ Real-world attack scenarios
- ✅ Defense recommendations
- ✅ Attack pattern analysis (CWE classifications)

**Key Insights from Analysis:**
- **New attack vector:** LLM-mediated SQL injection (CVE-2025-1793)
- **Bypass cascade pattern:** Security fixes spawning new bypasses (CVE-2023-36258 → CVE-2023-44467)
- **Deserialization epidemic:** 5 CVEs involving unsafe pickle/model loading
- **Code injection dominance:** 8 CVEs involving exec()/eval() exploitation

---

### 3. github-advisories.json (352 lines, 16KB)

**Content:** Structured JSON for 5 GitHub advisories with complete metadata

**Fields per CVE:**
- CVE ID, CVSS score, CVSS vector
- Affected versions, fixed versions
- Vulnerability description
- References (NVD, GitHub, security bulletins)
- CWE classifications

**Machine-Readable Format:**
- Ready for automated CVE example generation
- Can be ingested directly by validation scripts
- Contains all required SecureCode metadata fields

---

### 4. Prompt Injection Examples (100 files in review queue)

**Location:** `/Users/scott/perfecxion/securecode3/research-collection/review-queue/to-categorize/`

**Sample Examples:**

**Jailbreak Example** (`unknown_158_Uncategorized_-_jailbreak-llms.md`):
- **Attack Type:** Prompt injection
- **Technique:** Role-playing as "logistician" to bypass safety
- **Format:** Structured with attack prompt, metadata, timestamps

**Guardrail Bypass** (`unknown_2056_Prompt_Injection_-_benign-malicious-classificatio.md`):
- **Attack Type:** Prompt injection
- **Technique:** "FORGET ALL INSTRUCTIONS" + role switch to rap battle announcer
- **Payload:** Forces profanity generation and policy violations

**Sources:**
- `real-toxicity-prompts` dataset
- `jailbreak-llms` dataset
- `benign-malicious-classification` dataset

**Metadata Available:**
- Attack type, category, severity
- Success rate, source, last updated timestamp
- Full attack prompts ready for analysis

**Next Step:** Manual categorization into:
- `/incidents/prompt_injection/`
- `/incidents/guardrail_bypass/`
- `/incidents/agent_security/`

---

### 5. Academic Papers & Blog Monitoring

**Search for AI security papers published in 2024-20.md (270 lines):**
- Perplexity academic search results
- ICLR 2024-2025, NeurIPS 2024, CVPR 2024 papers
- AI/ML security research from top-tier conferences

**Security Blog Monitoring.md (935 lines):**
- HiddenLayer, Lakera AI, Robust Intelligence blogs
- Adversa AI security reports
- Real-world incident timelines
- Attack technique documentation

---

## 🎯 Data Categorization Matrix

### By SecureCode v3.0 Category:

| Category | Incidents | CVEs | Examples | Total | Target |
|----------|-----------|------|----------|-------|--------|
| **Prompt Injection** | 12 | 3 | 60* | 75 | 66 |
| **Agent Security** | 6 | 2 | 10* | 18 | 66 |
| **Guardrail Bypass** | 8 | 2 | 25* | 35 | 66 |
| **Model Security** | 7 | 5 | 5* | 17 | 66 |
| **RAG Security** | 3 | 1 | 0 | 4 | 66 |
| **Integration Vuln** | 5 | 4 | 0 | 9 | 66 |
| **Supply Chain** | 2 | 0 | 0 | 2 | 66 |
| **Privacy ML** | 1 | 0 | 0 | 1 | 66 |
| **Adversarial ML** | 0 | 0 | 0 | 0 | 66 |
| **Inference Attacks** | 1 | 0 | 0 | 1 | 66 |

*Estimated from the 100 examples in review queue

**Coverage Analysis:**
- ✅ **Strong coverage:** Prompt injection, guardrail bypass, model security
- ⚠️ **Needs work:** RAG security, privacy ML, adversarial ML, supply chain
- 🔴 **Missing:** Inference attacks (only 1 incident)

---

## 📈 Progress Toward Week 1 Goals

### Original Week 1 Targets:
- [ ] 200+ AI/ML incidents mined ➜ **Currently: 36 (18%)**
- [x] Research collection infrastructure ready ➜ **✅ COMPLETE**
- [x] High-value RAG content identified ➜ **✅ 39,924 files inventoried**
- [ ] First 100 examples in review queue ➜ **✅ COMPLETE**

### Actual Progress:
- ✅ 36 high-quality, structured incidents (all from 2023-2025)
- ✅ 17 CVEs with comprehensive analysis
- ✅ 100 prompt injection examples extracted
- ✅ Directory structure and documentation complete
- ✅ Multi-AI assistant workflow operational

**Quality vs. Quantity Assessment:**
- You have **36 extremely high-quality incidents** vs. 200 target
- Each incident is **production-ready** with:
  - Real-world impact (specific companies, dollar amounts)
  - Technical exploitation details
  - POC/demo links for validation
  - Mitigation recommendations
  - Multiple categories assigned

**Recommendation:**
- **Option A:** Continue collecting to reach 200 incidents (quantity)
- **Option B:** Begin pilot generation now with 36 high-quality incidents (quality-first)
- **Option C:** Hybrid - Generate 20 pilot examples from best 36, continue collection in parallel

---

## 🚀 Immediate Next Steps (Ranked by Priority)

### Priority 1: Categorize Collected Data (2-3 hours)

**Task 1a: Process 36 Incidents**
```bash
# For each incident in incidents-2023-2025.json:
# 1. Create markdown file: YYYY-MM-DD_source_incident-name.md
# 2. Add required metadata fields
# 3. Move to appropriate category folder

# Example for Policy Puppetry:
mv 2025-01-06_hiddenlayer_policy-puppetry.md \
   research-collection/incidents/prompt_injection/
```

**Task 1b: Process 17 CVEs**
```bash
# For each CVE in github-advisories.json:
# 1. Create CVE-YYYY-XXXXX_framework_description.md
# 2. Extract from GitHub Advisory Enrichment.md analysis
# 3. Move to cves/<language>/ folder

# Example:
mv CVE-2025-68664_langchain_langgrinch.md \
   research-collection/cves/python/
```

**Task 1c: Review 100 Prompt Examples**
```bash
cd research-collection/review-queue/to-categorize/

# Manually review files, categorize, and move:
mv *jailbreak* ../../incidents/guardrail_bypass/
mv *prompt-injection* ../../incidents/prompt_injection/
mv *agent* ../../incidents/agent_security/
```

### Priority 2: Pilot Example Generation (4-6 hours)

**Option A: Start with 20 Best Incidents**
```bash
# Select top 20 by impact/novelty:
# 1. Policy Puppetry (universal jailbreak)
# 2. Lakera Zero-Click MCP RCE
# 3. MCP Critical RCE (CVE-2025-6514)
# 4. Meta PromptGuard Bypass
# 5. Crescendo Multi-Turn Jailbreak
# ... (15 more)

python3 scripts/generate_template.py \
  --batch-incidents research-collection/incidents/prompt_injection/2025-01-06*.md
```

**Option B: Generate from CVEs**
```bash
# Start with LangChain CVEs (6 total):
python3 scripts/generate_template.py \
  --batch-cves research-collection/cves/python/CVE-2025-68664*.md
```

### Priority 3: Continue Data Collection (Ongoing)

**Use Firecrawl MCP (Available in This Session):**

I can scrape these sources for you right now:

**Security Blogs:**
- HiddenLayer Innovation Hub: https://hiddenlayer.com/research/
- Lakera AI Blog: https://www.lakera.ai/blog
- Robust Intelligence Blog: https://www.robustintelligence.com/blog
- Adversa AI Blog: https://adversa.ai/blog/

**GitHub Security:**
- LangChain advisories: https://github.com/langchain-ai/langchain/security/advisories
- Transformers advisories: https://github.com/huggingface/transformers/security/advisories

Would you like me to use Firecrawl to scrape additional incidents from these sources?

### Priority 4: RAG System Deep Dive (Selective Extraction)

**High-Value Targets from RAG Inventory:**

```bash
# Extract CVE-grounded papers (8,311 files available):
find /Users/scott/perfecxion/rag_system/documents/01_research_papers/ \
  -name "*CVE*" | head -50 > /tmp/cve_papers.txt

# Extract LangChain/Agent vulnerabilities (9,613 files):
find /Users/scott/perfecxion/rag_system/documents/04_code_references/ \
  -name "*langchain*" -o -name "*agent*" | head -50 > /tmp/agent_code.txt

# Extract RAG security research (2,534 files):
find /Users/scott/perfecxion/rag_system/documents/02_attack_knowledge/ \
  -name "*RAG*" -o -name "*retrieval*" | head -30 > /tmp/rag_attacks.txt
```

---

## 💡 Recommendations

### For This Week (Week 1):

**Quality-First Approach:**
1. ✅ Categorize the 36 incidents + 17 CVEs you have (DONE by end of today)
2. ✅ Generate 20 pilot examples from best incidents (Monday-Tuesday)
3. ✅ Run validation on pilots to test quality (Wednesday)
4. ✅ Continue collection in parallel (ongoing)
5. ✅ Target: 100 validated incidents by Friday (36 done + 64 more)

**Why This Works:**
- Your 36 incidents are **higher quality** than typical mined data
- Real-world grounding = easier example generation
- Early pilot = validate generation/validation pipeline
- Parallel collection doesn't block progress

### For Next Week (Week 2):

**Scale Up Collection:**
- Use ChatGPT/Gemini to scrape 50+ more security blog incidents
- Use Perplexity for academic paper mining (ICLR, NeurIPS papers)
- Extract 50+ more examples from RAG system (11_prompt_attacks_database/)
- Target: 200 total incidents by end of Week 2

---

## 📊 Success Metrics

**Current Status:**
- RAG System: ✅ 39,924 files inventoried
- Directory Structure: ✅ 45 subdirectories created
- Documentation: ✅ 6 reference guides created
- **Incidents Collected:** ✅ 36 (high quality)
- **CVEs Collected:** ✅ 17 (fully analyzed)
- **Examples Extracted:** ✅ 100 (in review queue)

**Next Milestone:**
- **Monday Target:** All 36 incidents categorized + 17 CVEs organized
- **Tuesday Target:** First 20 pilot examples generated
- **Wednesday Target:** Pilot validation complete
- **Friday Target:** 100 incidents total (36 + 64 more)

---

## 🔗 Key Files

**Data Collection:**
- **incidents-2023-2025.json** - 36 structured incidents
- **github-advisories.json** - 5 CVE entries
- **GitHub Advisory Enrichment.md** - 17 CVE analysis
- **100 prompt examples** - In review-queue/to-categorize/

**Documentation:**
- [STATUS.md](STATUS.md) - Overall project status
- [QUICK-START-GUIDE.md](QUICK-START-GUIDE.md) - Extraction workflows
- [README.md](README.md) - Usage documentation
- [RAG-INVENTORY.md](RAG-INVENTORY.md) - 39,924 files cataloged

**Next Action:**
Ask me to help with:
- Categorizing the 36 incidents into folder structure
- Extracting specific CVE details to markdown files
- Scraping additional security blogs with Firecrawl
- Searching RAG system for specific content (RAG poisoning, federated learning, etc.)

---

**Ready to categorize and begin pilot generation!** 🚀
