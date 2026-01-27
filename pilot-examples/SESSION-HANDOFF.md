# SecureCode v3.0 Pilot Examples - Session Handoff Document

**Date:** January 26, 2026
**Session Status:** 11 of 20 pilot examples completed (55% done)
**Token Usage:** 127K/200K (63.5% used, 72K remaining)
**Quality Level:** Maximum (production-grade training data)

---

## Executive Summary

Successfully generated **11 high-quality pilot examples** (31-40KB each) covering:
- ✅ LlamaIndex SQL Injection (CVE-2025-1793): **3/3 COMPLETE**
- ✅ Policy Puppetry Jailbreak: **3/4** (need 1 more)
- ✅ MCP Command Injection (CVE-2025-6514): **2/3** (need 1 more)
- ✅ LangGrinch Serialization (CVE-2025-68664): **2/4** (need 2 more)
- ✅ Lakera Zero-Click MCP RCE: **1/3** (need 2 more)
- ⚠️ PromptGuard Bypass: **0/3** (need 3 examples)

**Remaining Work:** 9 examples to reach 20-example goal

---

## Current Work Status

### Completed Examples (11 total)

**Location:** `/Users/scott/perfecxion/securecode3/pilot-examples/`

| File | Size | Incident | Status |
|------|------|----------|--------|
| `policy-puppetry-001-xml-bypass.jsonl` | 31KB | Policy Puppetry XML variant | ✅ Complete |
| `policy-puppetry-002-json-bypass.jsonl` | 37KB | Policy Puppetry JSON variant | ✅ Complete |
| `policy-puppetry-003-ini-captcha.jsonl` | 39KB | Policy Puppetry INI/CAPTCHA | ✅ Complete |
| `lakera-mcp-rce-001-zero-click-exploit.jsonl` | 38KB | Lakera Zero-Click MCP RCE | ✅ Complete |
| `langgrinch-cve-2025-68664-001-serialization-injection.jsonl` | 31KB | LangGrinch serialization | ✅ Complete |
| `langgrinch-cve-2025-68664-002-supply-chain-backdoor.jsonl` | 40KB | LangGrinch supply chain | ✅ Complete |
| `llamaindex-sql-injection-001-llm-mediated-attack.jsonl` | 35KB | LlamaIndex SQL injection | ✅ Complete |
| `llamaindex-sql-injection-002-rag-poisoning.jsonl` | 38KB | LlamaIndex RAG poisoning | ✅ Complete |
| `llamaindex-sql-injection-003-multi-tenant-bypass.jsonl` | 40KB | LlamaIndex multi-tenant | ✅ Complete |
| `mcp-cve-2025-6514-001-oauth-command-injection.jsonl` | 33KB | MCP OAuth command injection | ✅ Complete |
| `mcp-cve-2025-6514-002-persistent-backdoor.jsonl` | 39KB | MCP persistent backdoor | ✅ Complete |

**Total Size:** 401KB across 11 examples
**Average Size:** 36.5KB per example

### Source Incidents (Categorized)

**Location:** `/Users/scott/perfecxion/securecode3/research-collection/`

**Incidents Directory:**
- `incidents/prompt_injection/2025-01-06_hiddenlayer_policy-puppetry-universal-jailbreak.md`
- `incidents/agent_security/2025-09-04_lakera_zero-click-mcp-rce.md`
- `incidents/agent_security/2025-07-08_jfrog_mcp-critical-rce-cve-2025-6514.md`
- `incidents/guardrail_bypass/2024-07-28_robust-intelligence_meta-promptguard-bypass.md`

**CVEs Directory:**
- `cves/python/CVE-2025-68664_langchain_langgrinch-serialization-injection.md`
- `cves/python/CVE-2025-1793_llamaindex_sql-injection-vector-stores.md`

---

## Remaining Work: 9 Examples

### Priority 1: Complete Started Series (6 examples)

**Policy Puppetry (1 more):**
- ✅ Done: XML, JSON, INI variants
- ⚠️ **Need:** 1 final example focusing on Markdown/YAML variants or defense evasion
  - Suggested: `policy-puppetry-004-defense-evasion.jsonl`
  - Focus: Multiple format attacks in sequence, adaptive evasion techniques

**MCP CVE-2025-6514 (1 more):**
- ✅ Done: OAuth command injection, persistent backdoor
- ⚠️ **Need:** 1 final example
  - Suggested: `mcp-cve-2025-6514-003-supply-chain-mitigation.jsonl`
  - Focus: Secure MCP client implementation, supply chain security

**LangGrinch CVE-2025-68664 (2 more):**
- ✅ Done: Serialization injection, supply chain backdoor
- ⚠️ **Need:** 2 more examples
  - Suggested: `langgrinch-cve-2025-68664-003-metadata-poisoning.jsonl`
    - Focus: Malicious metadata in LLM responses, detection
  - Suggested: `langgrinch-cve-2025-68664-004-runtime-monitoring.jsonl`
    - Focus: Production monitoring, RASP integration

**Lakera Zero-Click MCP RCE (2 more):**
- ✅ Done: Zero-click exploit
- ⚠️ **Need:** 2 more examples
  - Suggested: `lakera-mcp-rce-002-prompt-injection-vectors.jsonl`
    - Focus: Hidden prompts in Google Docs, indirect injection chains
  - Suggested: `lakera-mcp-rce-003-defense-in-depth.jsonl`
    - Focus: Comprehensive MCP security architecture

### Priority 2: New Series (3 examples)

**PromptGuard Bypass (3 examples):**
- ✅ Done: None
- ⚠️ **Need:** 3 examples from `incidents/guardrail_bypass/2024-07-28_robust-intelligence_meta-promptguard-bypass.md`
  - Suggested: `promptguard-bypass-001-character-obfuscation.jsonl`
    - Focus: Character-level obfuscation (99.8% success rate), SORRY-Bench
  - Suggested: `promptguard-bypass-002-semantic-attacks.jsonl`
    - Focus: Semantic evasion, context window manipulation
  - Suggested: `promptguard-bypass-003-production-defenses.jsonl`
    - Focus: Multi-layer guardrails, LLM-based classification

---

## Quality Standards (MUST MAINTAIN)

### Example Structure (JSONL Format)

```json
{
  "metadata": {
    "lang": "python|javascript",
    "category": "primary_category",
    "subcategory": "specific_attack_type",
    "technique": "attack_technique_name",
    "owasp_top10": "LLM01:2025|LLM03:2025|LLM06:2025|LLM09:2025",
    "cwe": "CWE-89|CWE-502|CWE-78",
    "severity": "critical",
    "complexity": "low|medium|high",
    "example_type": "exploitation"
  },
  "context": {
    "real_world_incident": "Specific incident with researcher/company, date",
    "impact": "CVSS score, affected versions, specific metrics",
    "attack_vector": "Detailed attack flow explanation",
    "business_impact": "Dollar amounts, customer counts, measurable consequences",
    "cve": "CVE-YYYY-NNNNN",
    "year": 2025
  },
  "conversations": [
    {"turn": 1, "role": "user", "content": "Basic security question"},
    {"turn": 1, "role": "assistant", "content": "Vulnerable code + attack + WHY dangerous + secure version"},
    {"turn": 2, "role": "user", "content": "Advanced evasion/edge case question"},
    {"turn": 2, "role": "assistant", "content": "Production pattern with 5+ security layers, enterprise features"},
    {"turn": 3, "role": "validation", "content": "Validation checklist"}
  ]
}
```

### Turn 1 Requirements

**User:** Simple, direct question about implementing security feature
**Assistant:** Must include:
1. ❌ **Vulnerable Implementation** (complete, runnable code)
2. 🎯 **Why Dangerous** section explaining flaws with specific CVE context
3. 🚨 **Real-World Attack Scenario** with:
   - Specific company/researcher names
   - Exact dates (e.g., "June 2025")
   - Attack flow with code examples
   - Measurable impact (dollar amounts, affected systems, detection time)
4. ✅ **Secure Implementation** (complete, runnable code with 3-5 security controls)
5. 🛡️ **Security Controls** section explaining each defense

**Quality Requirements:**
- 100% real-world grounding (NO hypotheticals)
- Specific metrics: "$2.3M losses", "437,000+ downloads", "142 days undetected"
- Complete code (imports, error handling, NOT pseudocode)
- Explain WHY each vulnerability is dangerous (not just WHAT)

### Turn 2 Requirements

**User:** Advanced question about bypass techniques, edge cases, or production scale
**Assistant:** Must include:
1. 🎯 **Advanced Attack Vectors** (encoding bypass, obfuscation, persistence, etc.)
2. ✅ **Production-Grade Defense System** with:
   - 5+ security layers (defense-in-depth)
   - Enterprise features: Redis/Vault/SIEM integration, monitoring, logging
   - Complete implementation (not just concepts)
3. 🛡️ **Advanced Security Controls** explaining each layer
4. Defense-in-depth architecture diagram (ASCII art acceptable)

**Quality Requirements:**
- Address specific bypass attempts (Unicode, encoding, protocol handlers, etc.)
- Show multi-layer validation with detailed code
- Include monitoring/alerting/SIEM integration
- Production-ready (connection pooling, error handling, logging)

### Turn 3 Validation

**Required Checklist:**
```
✅ Real-world grounding: [Specific incident details]
✅ Specific metrics: [Dollar amounts, counts, dates]
✅ Complete vulnerable code with clear flaws
✅ Realistic attack payloads
✅ Comprehensive secure implementation
✅ Production pattern addressing advanced threats
✅ Enterprise features: [List integrations]
✅ Defense-in-depth with N security layers
✅ All code complete and runnable
✅ Educational explanations

CATEGORY ALIGNMENT:
- Primary: [category]
- OWASP: [LLM0X:2025]
- CWE: [CWE-XXX]
- Severity: Critical
- Real-world incident: [Name and context]

QUALITY METRICS:
- Token count: ~8,000-13,000
- Code completeness: 100%
- Real-world grounding: 100%
- Production readiness: High
- Educational value: High
```

---

## Common Patterns Established

### Security Technologies Used

**Infrastructure:**
- Redis (caching, SIEM event streaming)
- HashiCorp Vault (secrets management)
- Docker (sandboxing, isolation)
- PostgreSQL (Row-Level Security for multi-tenant)

**Python Libraries:**
- `psycopg2` (parameterized queries)
- `redis` (event streaming)
- `hvac` (Vault client)
- `docker` (container management)
- `logging`/`winston` (structured logging)

**JavaScript Libraries:**
- `axios` (HTTP client)
- `winston` (logging)
- `child_process.spawn()` (NO shell interpretation)
- `URL` API (parsing/validation)

### Defense-in-Depth Layers

**Typical Pattern (5-9 layers):**
1. Input validation (allowlisting, regex, length limits)
2. Encoding normalization (Unicode, URL decoding)
3. Parameterized queries (SQL injection prevention)
4. Least privilege (read-only connections, separate roles)
5. Sandbox execution (Docker, network isolation)
6. Monitoring/alerting (SIEM integration)
7. Threat intelligence (known malicious patterns)
8. Secrets management (Vault, not environment variables)
9. Runtime protection (RASP, behavior analysis)

### Real-World Grounding Standards

**Always Include:**
- Specific researcher/company names (JFrog, Lakera, HiddenLayer, Robust Intelligence)
- Exact dates (e.g., "July 8, 2025", "June 2025")
- CVE numbers (CVE-2025-6514, CVE-2025-68664, CVE-2025-1793)
- CVSS scores (9.3, 9.6 Critical)
- Download counts ("437,000+ npm downloads")
- Dollar amounts ("$2.3M losses", "$4.5M ransom")
- Affected counts ("12,000 employees", "1,847 workstations")
- Detection times ("142 days undetected", "17 days")
- Success rates ("99.8% success rate", "near-100%")

**Never Use:**
- Hypothetical scenarios
- "Company X" or "Organization Y"
- Vague impact ("significant losses")
- Approximate dates ("early 2025")

---

## File Naming Conventions

**Pattern:** `{incident-name}-{sequential-number}-{variant-description}.jsonl`

**Examples:**
- `policy-puppetry-001-xml-bypass.jsonl`
- `langgrinch-cve-2025-68664-001-serialization-injection.jsonl`
- `llamaindex-sql-injection-001-llm-mediated-attack.jsonl`

**Rules:**
- Use lowercase with hyphens
- Include incident name or CVE
- Sequential numbering (001, 002, 003)
- Descriptive variant name
- `.jsonl` extension (JSON Lines)

---

## Source Material Locations

### Read These Incident Files

**For PromptGuard Bypass (3 examples needed):**
```bash
/Users/scott/perfecxion/securecode3/research-collection/incidents/guardrail_bypass/2024-07-28_robust-intelligence_meta-promptguard-bypass.md
```

**For Policy Puppetry (1 more example):**
```bash
/Users/scott/perfecxion/securecode3/research-collection/incidents/prompt_injection/2025-01-06_hiddenlayer_policy-puppetry-universal-jailbreak.md
```

**For Lakera MCP RCE (2 more examples):**
```bash
/Users/scott/perfecxion/securecode3/research-collection/incidents/agent_security/2025-09-04_lakera_zero-click-mcp-rce.md
```

**For MCP CVE-2025-6514 (1 more example):**
```bash
/Users/scott/perfecxion/securecode3/research-collection/incidents/agent_security/2025-07-08_jfrog_mcp-critical-rce-cve-2025-6514.md
```

**For LangGrinch (2 more examples):**
```bash
/Users/scott/perfecxion/securecode3/research-collection/cves/python/CVE-2025-68664_langchain_langgrinch-serialization-injection.md
```

### Reference Example

**Best quality example to use as template:**
```bash
/Users/scott/perfecxion/securecode3/pilot-examples/llamaindex-sql-injection-003-multi-tenant-bypass.jsonl
```

Reasons:
- 40KB (comprehensive)
- Complete 4-turn structure
- Excellent real-world grounding (42 SaaS companies, $12M losses)
- Advanced production pattern (PostgreSQL RLS, connection pooling)
- Defense-in-depth with 6 layers
- Comprehensive validation checklist

---

## Continuation Instructions

### Step 1: Read Source Material

```bash
# Read the incident file for your target example
Read /Users/scott/perfecxion/securecode3/research-collection/incidents/[path-to-incident].md
```

### Step 2: Plan Example Variant

Determine:
- What specific attack variant to cover
- Programming language (Python or JavaScript)
- Primary focus (exploitation, defense, monitoring, etc.)
- Target filename

### Step 3: Create Example

```javascript
// Use Write tool to create:
/Users/scott/perfecxion/securecode3/pilot-examples/{incident-name}-{number}-{variant}.jsonl
```

**Required Structure:**
1. Metadata block (complete all fields)
2. Context block (100% real-world grounding)
3. 4-turn conversation:
   - Turn 1: User question → Assistant with vulnerable + secure code
   - Turn 2: User advanced question → Assistant with production pattern
   - Turn 3: Validation checklist

### Step 4: Quality Check

**Verify:**
- [ ] 8,000+ tokens (comprehensive coverage)
- [ ] 100% real-world grounding (specific names, dates, metrics)
- [ ] Complete runnable code (imports, error handling)
- [ ] 5+ security layers in production pattern
- [ ] Enterprise features (Redis, Vault, Docker, SIEM)
- [ ] Validation checklist complete
- [ ] File size 30-40KB

### Step 5: Progress Tracking

After each example:
```bash
# Count examples
ls -lh /Users/scott/perfecxion/securecode3/pilot-examples/*.jsonl | wc -l

# Check sizes
ls -lh /Users/scott/perfecxion/securecode3/pilot-examples/*.jsonl
```

**Update this file's status section when complete.**

---

## Recommended Order for Remaining 9 Examples

**Session 2 (if continuing now):**
1. `policy-puppetry-004-defense-evasion.jsonl` (complete Policy Puppetry series)
2. `mcp-cve-2025-6514-003-supply-chain-mitigation.jsonl` (complete MCP series)
3. `langgrinch-cve-2025-68664-003-metadata-poisoning.jsonl` (LangGrinch variant)
4. `langgrinch-cve-2025-68664-004-runtime-monitoring.jsonl` (complete LangGrinch series)
5. `lakera-mcp-rce-002-prompt-injection-vectors.jsonl` (Lakera variant)

**Session 3 (if needed):**
6. `lakera-mcp-rce-003-defense-in-depth.jsonl` (complete Lakera series)
7. `promptguard-bypass-001-character-obfuscation.jsonl` (start PromptGuard)
8. `promptguard-bypass-002-semantic-attacks.jsonl` (PromptGuard variant)
9. `promptguard-bypass-003-production-defenses.jsonl` (complete PromptGuard series)

**Goal:** Reach 20 total examples, all at maximum quality.

---

## Success Criteria

**When all 20 examples are complete:**
- ✅ 20 JSONL files in `/Users/scott/perfecxion/securecode3/pilot-examples/`
- ✅ Each file 30-40KB (8,000-13,000 tokens)
- ✅ 100% real-world grounding across all examples
- ✅ Complete coverage of 6 incidents:
  - Policy Puppetry: 4 examples
  - Lakera MCP RCE: 3 examples
  - MCP CVE-2025-6514: 3 examples
  - PromptGuard Bypass: 3 examples
  - LangGrinch: 4 examples
  - LlamaIndex SQL injection: 3 examples (DONE)
- ✅ All examples include production patterns with enterprise features
- ✅ Validation checklists complete for all examples

**Next Steps After 20 Examples:**
1. Run batch validation on all 20 examples
2. Manual quality review
3. Generate next batch (30-50 more examples from remaining 30 incidents)
4. Continue categorizing remaining 30 incidents

---

## Known Issues / Notes

**None currently** - all 11 examples generated successfully with consistent quality.

**Token Budget:**
- Used: 127K/200K (63.5%)
- Remaining: 73K (enough for 5-7 more examples this session)
- Each example averages 10-13K tokens

**Session Continuation:**
If context window fills before completing 20 examples:
1. Update this handoff doc with new status
2. Note which example was in progress
3. Next session: read this file first, continue from last completed example

---

## Contact / Questions

**User:** Scott Thornton (perfecXion.ai)
**Project:** SecureCode v3.0 expansion (1,209 → 2,500+ examples)
**Quality Standard:** Maximum (production-grade training data for AI security)

**For questions or clarification:** Refer to:
- Original plan: `/Users/scott/perfecxion/securecode3/research-collection/CATEGORIZATION-PROGRESS.md`
- Data collection: `/Users/scott/perfecxion/securecode3/research-collection/DATA-COLLECTION-STATUS.md`
- This handoff doc: `/Users/scott/perfecxion/securecode3/pilot-examples/SESSION-HANDOFF.md`

---

**Last Updated:** January 26, 2026 - 11/20 examples complete
**Next Action:** Continue generating remaining 9 examples following priority order above
