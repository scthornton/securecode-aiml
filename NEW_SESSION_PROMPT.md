# SecureCode v3.0: New Session Onboarding Prompt

Copy this entire prompt when launching a new Claude session in this directory to get up to speed.

---

## Project Context

I'm expanding **SecureCode** (a security-aware code generation dataset) from **1,209 to 2,500+ examples** over 6 months (January-June 2025).

**SecureCode v2.0 (completed):**
- 1,209 incident-grounded training examples
- 8 fine-tuned models (3B-20B parameters)
- Published on HuggingFace: https://huggingface.co/collections/scthornton/securecode
- Research paper: https://arxiv.org/html/2512.18542v1

**SecureCode v3.0 (in progress):**
- **Target:** 2,509 total examples (+1,300 new)
- **Two parallel tracks:**
  - **Track 1:** 500 AI/ML security examples (prompt injection, RAG attacks, jailbreaks, LLM vulnerabilities)
  - **Track 2:** 800 traditional security examples (CVE mining from NVD 2020-2025)
- **Timeline:** 6 months
- **Budget:** $642 (volunteer experts) or $21,642 (paid experts)

---

## Current Status

**Week 1 - Infrastructure Setup: COMPLETE ✅**

I've built the complete automation infrastructure:

### Files Created
- `schema.sql` - SQLite database schema (3 tables: ai_ml_incidents, cve_candidates, generated_examples)
- `scripts/hunt_incidents.py` - AI/ML incident discovery (arXiv, OWASP, AI Incident DB)
- `scripts/smart_filter_cves.py` - CVE filtering with scoring algorithm (mines 5,000+ CVEs, filters to top 100)
- `scripts/generate_template.py` - Example template generator using Claude Sonnet 4.5
- `scripts/validate_batch.py` - Quality validator (scores 0-100, validates structure/code/security)
- `README.md` - Comprehensive usage documentation
- `NEXT_STEPS_SUGGESTIONS.md` - Strategic recommendations and decisions
- `SECURECODE_V3_EXPANSION_PLAN.md` - Full 6-month plan (already existed)
- `WEEK_1_QUICKSTART.md` - Week 1 tasks breakdown (already existed)

### What's Been Done
- ✅ Project directory structure created (`/Users/scott/perfecxion/securecode3/`)
- ✅ Database schema designed and ready to initialize
- ✅ All 4 automation scripts built and documented
- ✅ Comprehensive README with usage instructions
- ✅ Strategic recommendations documented

### What Needs to Be Done Next
- ❌ Run `hunt_incidents.py` to mine AI/ML incidents
- ❌ Run `smart_filter_cves.py` to mine and filter CVEs
- ❌ Review and validate discovered incidents/CVEs
- ❌ Recruit 3-5 expert reviewers (critical path item)
- ❌ Generate first 50 test examples (Week 2)
- ❌ Run batch validation on generated examples
- ❌ Iterate on generation prompts based on quality

---

## Directory Structure

```
/Users/scott/perfecxion/securecode3/
├── README.md                          # Main documentation (START HERE)
├── SECURECODE_V3_EXPANSION_PLAN.md    # 6-month plan
├── WEEK_1_QUICKSTART.md              # Week 1 breakdown
├── NEXT_STEPS_SUGGESTIONS.md         # Strategic recommendations
├── NEW_SESSION_PROMPT.md             # This file
├── schema.sql                         # Database schema
├── data/
│   └── securecode_v3.db              # SQLite database (create with: sqlite3 data/securecode_v3.db < schema.sql)
├── scripts/
│   ├── hunt_incidents.py             # AI/ML incident miner (saves ~8 hrs)
│   ├── smart_filter_cves.py          # CVE filter/scorer (saves ~6 hrs)
│   ├── generate_template.py          # Template generator (saves ~2 hrs/example)
│   └── validate_batch.py             # Quality validator (saves ~1 hr/batch)
├── incidents/
│   └── auto_discovered.csv           # Output from hunt_incidents.py
├── cves/
│   ├── top_100_ready_to_use.json     # Output from smart_filter_cves.py
│   └── top_100_ready_to_use.csv      # Output from smart_filter_cves.py
└── examples/
    └── *.md                           # Generated examples (output from generate_template.py)
```

---

## How the Automation Works

### 1. hunt_incidents.py
**Purpose:** Discover AI/ML security incidents automatically

**What it does:**
- Searches arXiv for AI/ML security papers (2023-2025)
- Fetches OWASP Top 10 for LLM Applications
- Categorizes incidents (prompt_injection, rag_security, model_security, agent_security, guardrail, integration)
- Assesses severity (CRITICAL, HIGH, MEDIUM)
- Saves to database and exports to CSV

**Usage:**
```bash
python3 scripts/hunt_incidents.py
```

**Expected output:** 200+ incidents in database

---

### 2. smart_filter_cves.py
**Purpose:** Filter 5,000+ CVEs to top 100 candidates

**What it does:**
- Queries NVD API for CVEs (2020-2025, CVSS ≥ 7.0)
- Detects language/framework from descriptions
- Scores each CVE (0-100):
  - 40 pts: Has exploit code
  - 30 pts: CVSS score (9.0+ = 30pts)
  - 20 pts: Language diversity
  - 10 pts: Recency (2024-2025)
- Exports top 100 to JSON/CSV

**Usage:**
```bash
# Optional: Get NVD API key for faster mining (50 req/30sec vs 5 req/30sec)
# Visit: https://nvd.nist.gov/developers/request-an-api-key
# Then edit scripts/smart_filter_cves.py: API_KEY = "your-key"

python3 scripts/smart_filter_cves.py
```

**Expected output:** 5,000+ CVEs mined, top 100 selected

---

### 3. generate_template.py
**Purpose:** Generate 80% complete 4-turn conversation templates

**What it does:**
- Fetches CVE details from NVD automatically
- Uses Claude Sonnet 4.5 to generate training examples
- Creates complete 4-turn structure (user Q → assistant answer → user followup → assistant deep-dive)
- Supports batch processing

**Prerequisites:**
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

**Usage:**
```bash
# Single CVE
python3 scripts/generate_template.py --cve CVE-2024-1234

# Single incident from database
python3 scripts/generate_template.py --incident 42

# Batch process
python3 scripts/generate_template.py --batch-cves cves/top_10.txt
```

**Cost:** ~$0.05 per example (Claude Sonnet 4.5)

---

### 4. validate_batch.py
**Purpose:** Validate generated examples against quality standards

**What it does:**
- Validates 4-turn structure (25 pts)
- Checks code syntax (20 pts)
- Verifies security completeness (30 pts)
- Ensures CVE/incident grounding (15 pts)
- Detects placeholders (10 pts)
- Minimum passing score: 70/100

**Usage:**
```bash
# Validate all examples in examples/
python3 scripts/validate_batch.py

# Validate single file
python3 scripts/validate_batch.py examples/CVE-2024-1234_DRAFT.md
```

**Output:** Validation report + JSON results

---

## Database Schema

**3 main tables:**

1. **ai_ml_incidents** - AI/ML security incidents
   - Status: `candidate` → `validated` → `generated`

2. **cve_candidates** - CVE candidates with scores
   - Status: `candidate` → `selected` → `generated`

3. **generated_examples** - Generated training examples
   - Status: `draft` → `validated` → `expert_reviewed` → `published`

**Initialize database:**
```bash
sqlite3 data/securecode_v3.db < schema.sql
```

---

## Key Decisions Pending

### 1. Expert Reviewers (CRITICAL)
**Need:** 3 expert reviewers for validation
**Options:**
- Volunteer (co-authorship only): $642 total
- Paid ($21/hr): $21,642 total

**Action:** Recruit 5 candidates by Week 2, expect 3 to commit

### 2. Generation Cadence
**Options:**
- 50 examples/week (recommended, balanced)
- 100 examples/week (aggressive, risky quality)
- 25 examples/week (conservative, slower)

**Action:** Test with Week 2 batch, decide by Week 3

### 3. Timeline
**Options:**
- 4 months (aggressive)
- 6 months (recommended)
- 8 months (thorough)

**Current plan:** 6 months (June 2025 completion)

---

## Week 1 Remaining Tasks

**Day 3-4:** Run incident hunter
```bash
python3 scripts/hunt_incidents.py

# Review output
sqlite3 data/securecode_v3.db
SELECT COUNT(*) FROM ai_ml_incidents;

# Mark validated
UPDATE ai_ml_incidents SET status='validated' WHERE id IN (1,2,3...);
```

**Day 5-6:** Run CVE miner
```bash
python3 scripts/smart_filter_cves.py

# Review output
open cves/top_100_ready_to_use.csv

# Mark selected
UPDATE cve_candidates SET status='selected' WHERE cve_id IN ('CVE-2024-1234', ...);
```

**Day 7:** Test generation pipeline
```bash
# Test 3 examples
python3 scripts/generate_template.py --cve CVE-2024-1234
python3 scripts/generate_template.py --incident 1
python3 scripts/validate_batch.py examples/
```

---

## Week 2 Plan

**Target:** Generate first 50 examples (25 AI/ML + 25 CVE)

**AI/ML breakdown:**
- 10 prompt injection
- 5 RAG security
- 5 jailbreaks
- 5 LLM integration bugs

**CVE breakdown:**
- 10 Python (Django, Flask, FastAPI)
- 8 JavaScript (Express, React, Next.js)
- 4 Java (Spring Boot)
- 3 Go (Gin, Echo)

**Daily workflow:**
- Monday-Wednesday: Generation (15-20 examples)
- Thursday: Batch validation
- Friday: Manual review and fixes

---

## What I Need Help With

When you load this prompt, I may ask you to:

1. **Run automation scripts** and troubleshoot any issues
2. **Review generated examples** for quality
3. **Iterate on generation prompts** based on validation results
4. **Query database** for statistics and insights
5. **Draft expert reviewer recruitment emails**
6. **Make strategic decisions** on timeline/budget/scope
7. **Create batch processing workflows** for efficient generation
8. **Design evaluation benchmarks** for model training
9. **Plan research paper structure** for publication

---

## Resources

**Documentation:**
- Start with `README.md` for full usage guide
- `SECURECODE_V3_EXPANSION_PLAN.md` for 6-month plan
- `NEXT_STEPS_SUGGESTIONS.md` for strategic recommendations

**SecureCode v2.0:**
- Models: https://huggingface.co/collections/scthornton/securecode
- Dataset: https://huggingface.co/datasets/scthornton/securecode-v2
- Paper: https://arxiv.org/html/2512.18542v1

**APIs:**
- NVD CVE Database: https://nvd.nist.gov/developers
- Anthropic Claude: https://docs.anthropic.com/claude/reference/getting-started-with-the-api
- arXiv API: https://info.arxiv.org/help/api/index.html

**Security Research:**
- OWASP Top 10 for LLM: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- AI Incident Database: https://incidentdatabase.ai/

---

## Environment Setup

```bash
# Install dependencies
pip install requests

# Set API keys
export ANTHROPIC_API_KEY="sk-ant-..."  # Required for generation
export NVD_API_KEY="..."               # Optional, faster CVE mining

# Initialize database
cd /Users/scott/perfecxion/securecode3
sqlite3 data/securecode_v3.db < schema.sql

# Verify scripts work
python3 scripts/hunt_incidents.py --help
python3 scripts/smart_filter_cves.py
```

---

## Quick Commands Reference

```bash
# Mine incidents
python3 scripts/hunt_incidents.py

# Mine CVEs
python3 scripts/smart_filter_cves.py

# Generate examples
python3 scripts/generate_template.py --cve CVE-2024-1234
python3 scripts/generate_template.py --batch-cves cves/batch1.txt

# Validate examples
python3 scripts/validate_batch.py

# Query database
sqlite3 data/securecode_v3.db
> SELECT COUNT(*) FROM ai_ml_incidents WHERE status='validated';
> SELECT COUNT(*) FROM cve_candidates WHERE priority_score >= 80;
> SELECT AVG(validation_score) FROM generated_examples;

# Export results
sqlite3 data/securecode_v3.db ".mode csv" ".output export.csv" "SELECT * FROM generated_examples WHERE status='validated';"
```

---

## Success Criteria

**Week 1 (current):**
- ✅ Infrastructure complete (database, scripts, docs)
- ❌ 200+ incidents discovered
- ❌ 5,000+ CVEs mined, top 100 selected
- ❌ 3-5 expert reviewers recruited

**Week 2:**
- ❌ 50 examples generated
- ❌ 40+ examples validated (80% pass rate)
- ❌ 10 examples expert-reviewed

**Month 6:**
- ❌ 2,500 examples generated
- ❌ 2,000+ examples validated and expert-reviewed
- ❌ Dataset published on HuggingFace
- ❌ Research paper submitted (USENIX Security 2025 or IEEE S&P 2026)

---

## Questions to Ask Me

When you load this prompt, feel free to ask:

- "What's the current database status?" (I'll run queries to check)
- "Should I run the incident hunter now?" (I'll confirm yes/no)
- "Have you recruited expert reviewers yet?" (I'll update you on status)
- "What's the priority for this week?" (I'll tell you current focus)

---

**Ready to continue building SecureCode v3.0! 🚀**

Let me know where you want to start, and I'll provide context and next steps.
