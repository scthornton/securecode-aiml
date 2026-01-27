# SecureCode v3.0 Research Collection
**Created:** January 25, 2025
**Purpose:** Centralized location for all research findings, incident reports, CVEs, and source material

---

## Directory Structure

### `/incidents/` - AI/ML Security Incidents
Drop all incident reports, breach analyses, and attack documentation here.

**Subdirectories:**
- `prompt_injection/` - Prompt injection attacks and bypasses
- `rag_security/` - RAG poisoning, document injection, retrieval attacks
- `model_security/` - Model extraction, backdoors, poisoning
- `agent_security/` - Agentic AI vulnerabilities, tool use exploits
- `guardrail_bypass/` - Jailbreaks, safety bypass techniques
- `integration/` - LLM integration vulnerabilities
- `inference_attacks/` - Membership inference, model inversion, data extraction
- `privacy_ml/` - Federated learning, differential privacy attacks
- `adversarial_ml/` - Adversarial examples, evasion attacks
- `supply_chain/` - Model weights, pickle exploits, HuggingFace risks

**File Naming Convention:**
- `YYYY-MM-DD_source_incident-name.md`
- Example: `2024-03-15_lakera_rag-document-poisoning.md`

**Required Fields in Each File:**
```markdown
# Incident Title
**Date:** YYYY-MM-DD
**Source:** URL or paper citation
**Category:** (one of the subdirectories above)
**Severity:** CRITICAL | HIGH | MEDIUM | LOW
**CVE:** CVE-YYYY-XXXXX (if applicable)

## Summary
[2-3 sentence summary]

## Attack Vector
[How the attack works]

## Impact
[Financial/operational impact with dollar amounts if available]

## Affected Systems
[Frameworks, models, platforms affected]

## Technical Details
[Code snippets, payloads, technical analysis]

## References
- [Link 1]
- [Link 2]
```

---

### `/cves/` - CVE Documentation
Drop all CVE details, NVD exports, and vulnerability documentation here.

**Subdirectories:**
- `python/` - Python framework CVEs (Django, Flask, FastAPI)
- `javascript/` - JS/TS CVEs (Express, React, Next.js)
- `java/` - Java CVEs (Spring Boot, Jakarta)
- `go/` - Go CVEs (Gin, Echo)
- `rust/` - Rust CVEs
- `ml_frameworks/` - PyTorch, TensorFlow, scikit-learn CVEs
- `multi_stage/` - CVEs suitable for attack chains

**File Naming Convention:**
- `CVE-YYYY-XXXXX_framework_vulnerability-name.md`
- Example: `CVE-2024-1234_django_sql-injection.md`

**Required Fields:**
```markdown
# CVE-YYYY-XXXXX: Vulnerability Title
**CVSS Score:** 9.8 (CRITICAL)
**Published:** YYYY-MM-DD
**Language:** Python
**Framework:** Django 4.x
**Affected Versions:** Django 4.0 - 4.1.7
**Patched Version:** Django 4.1.8+

## Description
[Official CVE description]

## Exploit Availability
- POC Available: Yes/No
- Metasploit Module: Yes/No
- Exploit Complexity: Low/Medium/High
- Requires Authentication: Yes/No

## Exploit Links
- [Exploit-DB URL]
- [GitHub POC URL]

## References
- [NVD Link]
- [Vendor Advisory]
- [Security Blog Analysis]
```

---

### `/papers/` - Academic Papers & Research
Drop all academic papers, conference proceedings, and technical reports here.

**Subdirectories:**
- `adversarial_ml/` - Adversarial attacks and defenses
- `privacy_ml/` - Federated learning, differential privacy
- `llm_security/` - Prompt injection, jailbreaks, alignment
- `model_security/` - Extraction, poisoning, backdoors
- `rag_security/` - Retrieval augmented generation attacks

**File Naming Convention:**
- `YYYY_conference_first-author_paper-title.pdf` or `.md`
- Example: `2024_iclr_goodside_prompt-injection-taxonomy.md`

**Metadata File (papers/index.json):**
```json
{
  "papers": [
    {
      "title": "Paper Title",
      "authors": ["Author 1", "Author 2"],
      "venue": "ICLR 2024",
      "year": 2024,
      "url": "https://...",
      "arxiv": "2024.12345",
      "category": "llm_security",
      "keywords": ["prompt injection", "jailbreak"],
      "key_findings": "Brief summary of key findings"
    }
  ]
}
```

---

### `/exploits/` - Exploit Code & POCs
Drop all proof-of-concept code, exploit scripts, and attack demonstrations here.

**Subdirectories:**
- `web/` - Web application exploits (SQL injection, XSS, SSRF)
- `ai_ml/` - AI/ML specific exploits (prompt injection scripts, RAG attacks)
- `framework/` - Framework-specific exploits
- `chains/` - Multi-stage attack chains

**File Naming Convention:**
- `CVE-YYYY-XXXXX_exploit.py` or `attack-type_exploit.py`
- Example: `prompt-injection_indirect-email.py`

**Required Header Comment:**
```python
"""
Exploit: [Name]
CVE: CVE-YYYY-XXXXX (if applicable)
Target: [Framework/System]
Severity: CRITICAL/HIGH/MEDIUM/LOW
Author: [Original researcher]
Source: [URL]

Description:
[What this exploit does]

Usage:
python exploit.py --target https://example.com

DISCLAIMER: For educational and authorized security testing only.
"""
```

---

### `/frameworks/` - Framework Documentation
Drop framework-specific vulnerability patterns, security guides, and best practices here.

**Subdirectories:**
- `django/` - Django security patterns
- `flask/` - Flask security patterns
- `fastapi/` - FastAPI security patterns
- `express/` - Express.js security patterns
- `nextjs/` - Next.js security patterns
- `spring/` - Spring Boot security patterns
- `langchain/` - LangChain security patterns
- `llamaindex/` - LlamaIndex security patterns

**Content:**
- Common vulnerability patterns
- Secure coding examples
- Framework-specific mitigations
- Official security guides

---

### `/review-queue/` - Needs Manual Review
Drop items here that need your manual review before categorization.

**Subdirectories:**
- `to-categorize/` - Unclear category
- `to-validate/` - Needs quality validation
- `duplicates/` - Potential duplicates
- `low-quality/` - May not meet quality bar

**Process:**
1. AI research tools dump findings here
2. You review and validate
3. Move to appropriate category folder
4. Mark as 'validated' in database

---

## Data Collection Workflow

### Phase 1: Automated Collection (AI Research Assistants)
1. **RAG System Search** (Claude - this session)
   - Query: AI/ML security incidents, CVEs, attack patterns
   - Output: `rag-findings-YYYY-MM-DD.md`

2. **Academic Paper Mining** (Perplexity Pro)
   - ICLR, NeurIPS, CVPR, ACL 2024-2025
   - Output: `papers/index.json` + PDF downloads

3. **Security Blog Scraping** (Firecrawl)
   - HiddenLayer, Lakera, Robust Intelligence
   - Output: `incidents/[category]/[date]_[source]_[title].md`

4. **GitHub Advisories** (API script)
   - ML framework CVEs
   - Output: `cves/ml_frameworks/CVE-*.md`

5. **CVE Enrichment** (Exploit-DB, Packet Storm)
   - POC code for top 100 CVEs
   - Output: `exploits/[category]/CVE-*_exploit.*`

### Phase 2: Manual Review & Validation
1. Review `/review-queue/to-categorize/`
2. Validate quality and relevance
3. Move to appropriate category folders
4. Update database with incident/CVE details

### Phase 3: Example Generation
1. Load validated incidents from folders
2. Generate 4-turn conversations
3. Save to `examples/[category]/`
4. Run automated validation

---

## Quick Commands

**Count items by category:**
```bash
find /Users/scott/perfecxion/securecode3/research-collection/incidents/ -type f -name "*.md" | wc -l
```

**List recent additions:**
```bash
find /Users/scott/perfecxion/securecode3/research-collection/ -type f -mtime -7 -name "*.md"
```

**Search for specific CVE:**
```bash
grep -r "CVE-2024-1234" /Users/scott/perfecxion/securecode3/research-collection/
```

**Count by severity:**
```bash
grep -r "Severity: CRITICAL" /Users/scott/perfecxion/securecode3/research-collection/ | wc -l
```

---

## Integration with Database

**After collecting and validating incidents:**

```bash
# Import to database
python3 scripts/import_research_findings.py \
  --incidents research-collection/incidents/ \
  --cves research-collection/cves/ \
  --database data/securecode_v3.db
```

**This will:**
1. Parse all markdown files in collection
2. Extract metadata and content
3. Insert into `ai_ml_incidents` and `cve_candidates` tables
4. Set status to 'validated'
5. Generate CSV exports for review

---

## Current Status

**Last Updated:** 2025-01-25
**Total Items:** 0
**By Category:**
- Incidents: 0
- CVEs: 0
- Papers: 0
- Exploits: 0
- Review Queue: 0

**Next Actions:**
1. [ ] Search RAG system database
2. [ ] Run Perplexity academic paper search
3. [ ] Scrape security research blogs
4. [ ] Query GitHub Security Advisories
5. [ ] Enrich CVEs with exploit links
