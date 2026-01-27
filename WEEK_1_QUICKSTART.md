# SecureCode v3.0 - Week 1 Quickstart Guide

**Goal:** Gather 200+ AI/ML incidents + 5,000+ CVE candidates in 7 days

---

## Day 1-2: Project Infrastructure

### Setup Tasks
```bash
# 1. Create working directories
mkdir -p ~/perfecxion/securecode3/{incidents,cves,scripts,data}
cd ~/perfecxion/securecode3

# 2. Create incident tracking database
# Option A: Simple CSV for now
touch incidents/ai_ml_incidents.csv
touch incidents/cve_candidates.csv

# Option B: SQLite database (recommended)
sqlite3 data/securecode_v3.db < schema.sql
```

### Database Schema (create as `schema.sql`)
```sql
CREATE TABLE ai_ml_incidents (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    source TEXT NOT NULL,  -- arxiv, owasp, twitter, etc
    url TEXT,
    category TEXT,  -- prompt_injection, rag_security, etc
    severity TEXT,  -- CRITICAL, HIGH, MEDIUM
    cve_id TEXT,
    date_discovered DATE,
    notes TEXT,
    status TEXT DEFAULT 'candidate'  -- candidate, validated, excluded
);

CREATE TABLE cve_candidates (
    id INTEGER PRIMARY KEY,
    cve_id TEXT UNIQUE NOT NULL,
    cvss_score REAL,
    year INTEGER,
    category TEXT,
    language TEXT,
    framework TEXT,
    has_exploit BOOLEAN,
    url TEXT,
    description TEXT,
    status TEXT DEFAULT 'candidate'
);
```

---

## Day 3-4: AI/ML Incident Mining

### Academic Paper Mining

**arXiv Search Queries:**
```bash
# Search arXiv using their API or web interface
# Query 1: Prompt Injection
https://arxiv.org/search/?query=prompt+injection+LLM&searchtype=all&source=header&date-filter_by=specific_year&date-year=2024

# Query 2: LLM Security
https://arxiv.org/search/?query=LLM+security+jailbreak&searchtype=all&date-filter_by=specific_year&date-year=2024

# Query 3: RAG Security
https://arxiv.org/search/?query=RAG+retrieval+security+vulnerability&searchtype=all&date-filter_by=specific_year&date-year=2024
```

**Key Sources to Review:**
1. **OWASP Top 10 for LLM Applications**
   - URL: https://owasp.org/www-project-top-10-for-large-language-model-applications/
   - Document all 10 categories with examples

2. **AI Incident Database**
   - URL: https://incidentdatabase.ai/
   - Filter: LLM, prompt injection, AI safety

3. **Twitter/X Security Researchers**
   - @llm_sec (Simon Willison)
   - @goodside (Riley Goodside)
   - @elder_plinius
   - Search: "prompt injection", "jailbreak LLM", "RAG security"

4. **HackerOne/Bugcrowd**
   - Search disclosed reports: "ChatGPT", "LLM", "prompt injection"
   - Filter: severity >= medium

### Template for Incident Logging

```csv
title,source,url,category,severity,cve_id,date,notes,status
"ChatGPT Plugin Indirect Prompt Injection",arxiv,https://arxiv.org/abs/2302.12173,indirect_injection,HIGH,N/A,2023-02-21,"Demonstrates injection via external data sources",candidate
"RAG Document Poisoning via Vector DB",twitter,https://twitter.com/llm_sec/status/...,rag_security,CRITICAL,N/A,2024-03-15,"Attack on retrieval layer",candidate
```

**Target:** 200+ incidents by end of Day 4

---

## Day 5-7: CVE Mining Setup

### Step 1: Build CVE Mining Script

Create `scripts/mine_cves.py`:

```python
#!/usr/bin/env python3
"""
Mine CVE database for high-severity web/API vulnerabilities (2020-2025)
Target: 5,000+ candidates for SecureCode v3.0 expansion
"""

import requests
import json
import time
from datetime import datetime

# NVD API Configuration
NVD_API_BASE = "https://services.nvd.nist.gov/rest/json/cves/2.0"
API_KEY = None  # Get free API key from https://nvd.nist.gov/developers/request-an-api-key

# Target Configuration
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]
MIN_CVSS = 7.0  # HIGH or CRITICAL
MAX_RESULTS_PER_REQUEST = 2000

# Language/Framework Keywords
KEYWORDS = [
    "python", "javascript", "java", "php", "go", "ruby", "typescript", "c#",
    "django", "flask", "express", "spring", "laravel", "rails", "fastapi",
    "sql injection", "xss", "csrf", "authentication", "authorization",
    "ssrf", "deserialization", "xxe", "command injection"
]

def query_nvd_api(year, start_index=0):
    """Query NVD API for CVEs in a specific year"""

    params = {
        "pubStartDate": f"{year}-01-01T00:00:00.000",
        "pubEndDate": f"{year}-12-31T23:59:59.999",
        "cvssV3Severity": "HIGH,CRITICAL",  # CVSS >= 7.0
        "resultsPerPage": MAX_RESULTS_PER_REQUEST,
        "startIndex": start_index
    }

    headers = {}
    if API_KEY:
        headers["apiKey"] = API_KEY

    response = requests.get(NVD_API_BASE, params=params, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return None

def extract_cve_metadata(cve_item):
    """Extract relevant metadata from CVE JSON"""

    cve_id = cve_item.get("id", "")

    # Get CVSS score
    metrics = cve_item.get("metrics", {})
    cvss_v3 = metrics.get("cvssMetricV31", [])
    cvss_score = cvss_v3[0]["cvssData"]["baseScore"] if cvss_v3 else 0.0

    # Get description
    descriptions = cve_item.get("descriptions", [])
    description = descriptions[0]["value"] if descriptions else ""

    # Get references
    references = cve_item.get("references", [])
    urls = [ref["url"] for ref in references]

    # Check if has exploit
    has_exploit = any("exploit" in ref.get("tags", []) for ref in references)

    # Detect language/framework from description
    language = detect_language(description)
    framework = detect_framework(description)
    category = detect_category(description)

    return {
        "cve_id": cve_id,
        "cvss_score": cvss_score,
        "description": description,
        "urls": urls,
        "has_exploit": has_exploit,
        "language": language,
        "framework": framework,
        "category": category,
        "year": int(cve_id.split("-")[1]) if "-" in cve_id else 0
    }

def detect_language(description):
    """Detect programming language from description"""
    desc_lower = description.lower()

    languages = {
        "python": ["python", "django", "flask", "fastapi"],
        "javascript": ["javascript", "node.js", "express", "react", "vue"],
        "java": ["java", "spring", "struts", "tomcat"],
        "php": ["php", "laravel", "symfony", "wordpress"],
        "go": ["golang", "go "],
        "ruby": ["ruby", "rails"],
        "typescript": ["typescript", "angular"],
        "c#": ["c#", ".net", "asp.net"]
    }

    for lang, keywords in languages.items():
        if any(kw in desc_lower for kw in keywords):
            return lang

    return "unknown"

def detect_framework(description):
    """Detect framework from description"""
    desc_lower = description.lower()

    frameworks = [
        "django", "flask", "fastapi", "express", "spring boot", "spring",
        "laravel", "symfony", "rails", "asp.net", "react", "vue", "angular"
    ]

    for framework in frameworks:
        if framework in desc_lower:
            return framework

    return "unknown"

def detect_category(description):
    """Detect OWASP category from description"""
    desc_lower = description.lower()

    categories = {
        "injection": ["sql injection", "command injection", "ldap injection", "nosql injection"],
        "xss": ["cross-site scripting", "xss"],
        "auth": ["authentication", "authorization", "access control"],
        "crypto": ["cryptographic", "encryption", "weak cipher"],
        "ssrf": ["server-side request forgery", "ssrf"],
        "deserialization": ["deserialization", "insecure deserialization"],
        "xxe": ["xml external entity", "xxe"],
        "csrf": ["cross-site request forgery", "csrf"]
    }

    for category, keywords in categories.items():
        if any(kw in desc_lower for kw in keywords):
            return category

    return "unknown"

def mine_all_years():
    """Mine CVEs across all target years"""
    all_candidates = []

    for year in YEARS:
        print(f"\n📅 Mining CVEs from {year}...")

        data = query_nvd_api(year)

        if data:
            total = data.get("totalResults", 0)
            print(f"   Found {total} total CVEs in {year}")

            cves = data.get("vulnerabilities", [])

            for cve_wrapper in cves:
                cve = cve_wrapper.get("cve", {})
                metadata = extract_cve_metadata(cve)

                # Filter: only include if language detected and CVSS >= 7.0
                if metadata["language"] != "unknown" and metadata["cvss_score"] >= MIN_CVSS:
                    all_candidates.append(metadata)

            # Respect rate limits (5 requests/30sec without API key, 50/30sec with key)
            time.sleep(6 if not API_KEY else 1)

    return all_candidates

def save_candidates(candidates, output_file="cves/cve_candidates.json"):
    """Save candidates to JSON file"""
    with open(output_file, 'w') as f:
        json.dump(candidates, f, indent=2)

    print(f"\n✅ Saved {len(candidates)} CVE candidates to {output_file}")

if __name__ == "__main__":
    print("🔍 SecureCode v3.0: CVE Mining Script")
    print("=" * 60)

    # Mine all years
    candidates = mine_all_years()

    # Save results
    save_candidates(candidates)

    # Print summary statistics
    print("\n📊 Summary:")
    print(f"   Total candidates: {len(candidates)}")
    print(f"   Average CVSS: {sum(c['cvss_score'] for c in candidates) / len(candidates):.1f}")
    print(f"   With exploits: {sum(1 for c in candidates if c['has_exploit'])}")

    # Language breakdown
    languages = {}
    for c in candidates:
        lang = c["language"]
        languages[lang] = languages.get(lang, 0) + 1

    print("\n   Language breakdown:")
    for lang, count in sorted(languages.items(), key=lambda x: x[1], reverse=True):
        print(f"     {lang}: {count}")
```

### Step 2: Run CVE Mining

```bash
# Install dependencies
pip install requests

# Get NVD API key (recommended for faster mining)
# Visit: https://nvd.nist.gov/developers/request-an-api-key

# Run mining script
python3 scripts/mine_cves.py

# Expected runtime: 30-60 minutes (with API key)
# Expected output: 5,000-10,000 candidates
```

### Step 3: Review & Prioritize

```python
# scripts/prioritize_cves.py
"""
Review 5,000+ candidates and select top 600 for example generation
Scoring: exploit availability (40%) + impact (30%) + language diversity (20%) + recency (10%)
"""

import json

def score_cve(cve, language_counts):
    """Score CVE candidate (0-100)"""
    score = 0

    # Exploit availability (40 points)
    if cve["has_exploit"]:
        score += 40

    # Impact via CVSS (30 points)
    cvss = cve["cvss_score"]
    if cvss >= 9.0:
        score += 30  # CRITICAL
    elif cvss >= 7.0:
        score += 20  # HIGH

    # Language diversity (20 points)
    # Prefer underrepresented languages
    lang = cve["language"]
    lang_count = language_counts.get(lang, 0)

    if lang_count < 50:
        score += 20
    elif lang_count < 100:
        score += 10

    # Recency (10 points)
    year = cve["year"]
    if year >= 2024:
        score += 10
    elif year >= 2023:
        score += 7
    elif year >= 2022:
        score += 4

    return score

def prioritize(candidates_file, top_n=600):
    """Select top N candidates"""

    with open(candidates_file, 'r') as f:
        candidates = json.load(f)

    # Count languages
    language_counts = {}
    for c in candidates:
        lang = c["language"]
        language_counts[lang] = language_counts.get(lang, 0) + 1

    # Score all candidates
    for cve in candidates:
        cve["score"] = score_cve(cve, language_counts)

    # Sort by score
    candidates_sorted = sorted(candidates, key=lambda x: x["score"], reverse=True)

    # Select top N
    top_candidates = candidates_sorted[:top_n]

    # Save
    with open("cves/top_600_cves.json", 'w') as f:
        json.dump(top_candidates, f, indent=2)

    print(f"✅ Selected top {top_n} CVEs for example generation")
    return top_candidates

if __name__ == "__main__":
    prioritize("cves/cve_candidates.json", top_n=600)
```

---

## Week 1 Success Criteria

By end of Day 7, you should have:

✅ **200+ AI/ML incidents documented** in database
✅ **5,000+ CVE candidates** extracted from NVD
✅ **Top 600 CVEs prioritized** for example generation
✅ **3 expert reviewers recruited** (or identified for recruitment)
✅ **Project infrastructure set up** (directories, databases, scripts)

---

## Week 2 Preview: Example Generation Starts

Next week kicks off **parallel generation**:
- **AI/ML Track:** Generate first 50 prompt injection examples
- **CVE Track:** Generate first 100 CVE-based examples
- **Both use multi-LLM synthesis** (Claude Sonnet 4.5 + GPT-4)

---

## Quick Start Commands

```bash
# Full Week 1 setup
cd ~/perfecxion/securecode3

# 1. Create directories
mkdir -p {incidents,cves,scripts,data,examples}

# 2. Initialize database
sqlite3 data/securecode_v3.db < schema.sql

# 3. Start AI/ML mining (manual web research)
# - Visit OWASP Top 10 for LLM
# - Search arXiv for recent papers
# - Review AI Incident Database

# 4. Run CVE mining
python3 scripts/mine_cves.py

# 5. Prioritize CVEs
python3 scripts/prioritize_cves.py

# 6. Review first 50 incidents/CVEs manually
# - Validate quality
# - Check for duplicates
# - Assign categories
```

---

## Questions to Answer This Week

1. **Expert Reviewers:** Can you recruit 3 AI security experts for co-authorship?
   - Reach out to 5 candidates this week
   - Offer co-authorship on USENIX/IEEE S&P paper

2. **Resource Allocation:** Volunteer experts or paid ($21K)?
   - Volunteer = $642 total cost
   - Paid = $21,642 total cost

3. **Timeline Adjustment:** Is 6-month timeline realistic?
   - Can compress to 4 months if needed
   - Can extend to 8 months for thoroughness

---

**Let's start building SecureCode v3.0! 🚀**

Next: Execute Day 1-2 tasks, then move to incident mining.
