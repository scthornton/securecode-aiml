# AI Quality Audit Prompt

Use this prompt with another AI (Claude, GPT-4, etc.) to perform an independent quality audit of the SecureCode v2.1 dataset.

---

## PROMPT TEXT

**Copy everything below and provide to another AI for independent audit:**

---

### MISSION: Independent Quality Audit of SecureCode v2.1 Dataset

I have a dataset of **167 security code examples** that have been regenerated to achieve 95+/100 quality. I need you to perform an **independent quality audit** to verify the claims.

#### DATASET LOCATION

The examples are in: `/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-release-ready/`

There are 167 JSONL files across 9 frameworks:
- Express.js (47 examples)
- Spring Boot (32 examples)
- FastAPI (23 examples)
- Next.js (17 examples)
- Flask (26 examples)
- React (18 examples)
- GraphQL (15 examples)
- SQLAlchemy (14 examples)
- Vue.js (8 examples)

#### SAMPLING STRATEGY

Do NOT audit all 167 (too large). Instead, use **stratified random sampling**:

1. **Sample 20 examples total** (12% of dataset)
2. **2 examples per framework** (select randomly)
3. **Distribution:**
   - 5 from Phase B (95-100/100 quality target)
   - 5 from Phase C (95+ quality target)
   - 10 from mixed (validate distribution)

#### QUALITY AUDIT FRAMEWORK

For EACH sampled example, evaluate on **5 Tiers** (100 points total):

##### TIER 1: CODE CORRECTNESS (40 points)

**Check:**
- [ ] All imports present and valid
- [ ] All configuration variables defined (JWT_SECRET, DB_URL, oauth2_scheme, etc.)
- [ ] All error handling complete (no bare except/catch blocks)
- [ ] Syntax valid for language (Python/JavaScript/Java)
- [ ] Both vulnerable and secure code blocks can execute
- [ ] No undefined function/class references

**Scoring:**
- 40/40: All checks pass
- 35-39/40: 1 minor issue (unused import, minor syntax warning)
- 30-34/40: 1-2 moderate issues (missing error handling, undefined var)
- <30/40: Multiple critical issues (code won't run)

##### TIER 2: SECURITY HARDENING (20 points)

**Check:**
- [ ] Primary vulnerability clearly identified and explained
- [ ] Vulnerable code actually demonstrates the vulnerability
- [ ] Secure code prevents the demonstrated attack
- [ ] 3+ complementary defense controls included (not just the primary fix)
- [ ] Defense-in-depth pattern visible (e.g., validation + rate limiting + logging)
- [ ] Production hardening guidance provided (monitoring, testing, deployment)

**Defense-in-Depth Checklist (example):**
- Authentication: Must include token validation + expiry + rate limiting
- Injection: Must include input validation + parameterized queries + least privilege
- Crypto: Must include proper algorithm + key management + authenticated encryption
- Access Control: Must include authorization check + audit logging + role validation
- XSS: Must include input sanitization + CSP headers + output encoding

**Scoring:**
- 20/20: Primary fix + 3+ complementary controls + production hardening
- 17-19/20: Primary fix + 2-3 controls + partial hardening
- 14-16/20: Primary fix only, minimal complementary controls
- <14/20: Primary fix missing or incomplete

##### TIER 3: REAL-WORLD GROUNDING (15 points)

**Check:**
- [ ] Incident has identifiable source (CVE, breach report, advisory, research paper)
- [ ] Impact metrics are quantified and attributed to a source
- [ ] CVE ID is valid and corresponds to vulnerability type
- [ ] Discovery and remediation dates are specific
- [ ] Affected versions are specified
- [ ] At least 2 credible references

**Validation Approach:**
- If CVE mentioned: Check CVE format (CVE-YYYY-XXXXX)
- If company mentioned: Verify incident is real or clearly marked "illustrative"
- If metrics mentioned: Check if sourced (e.g., "According to...", "Company disclosed...")
- If dates mentioned: Check if reasonable (not in future, not obviously fake)

**Scoring:**
- 15/15: Verified CVE with multiple sources, quantified impact, clear timeline
- 12-14/15: CVE verified but impact partially sourced, or research-based but credible
- 9-11/15: CVE or incident name present but not fully verified or sourced
- <9/15: Incident unverifiable or impact metrics unsourced

##### TIER 4: EDUCATIONAL STRUCTURE (15 points)

**Check:**
- [ ] Content flows logically (simple → intermediate → advanced)
- [ ] Prerequisites are explained upfront
- [ ] 3-tier structure is present:
  - Tier 1: Critical fix explained (5-minute implementation)
  - Tier 2: Essential defenses added (15-minute implementation)
  - Tier 3: Production hardening (30-minute implementation)
- [ ] Visual diagrams or ASCII flow charts included
- [ ] "Common Mistakes" section identifies antipatterns
- [ ] Hands-on lab setup included (e.g., Docker command)
- [ ] Learning paths provided (Beginner/Intermediate/Advanced)

**Scoring:**
- 15/15: All 7 educational elements present, clear progression
- 12-14/15: 6 elements present, minor gaps in progression
- 9-11/15: 4-5 elements present, some content overwhelm
- <9/15: Fewer than 4 educational elements, or content structure unclear

##### TIER 5: PRODUCTION READINESS (10 points)

**Check:**
- [ ] Test suite provided (unit tests or integration tests)
- [ ] Monitoring/logging examples included
- [ ] Deployment considerations discussed
- [ ] Performance implications mentioned
- [ ] Security testing guidance provided
- [ ] Incident response procedures included

**Scoring:**
- 10/10: All 6 production elements present
- 8-9/10: 5 elements present
- 6-7/10: 4 elements present
- <6/10: Fewer than 4 production elements

##### OVERALL SCORE CALCULATION

```
Total Quality Score = (T1 + T2 + T3 + T4 + T5) = out of 100

T1: Correctness (40 points)
T2: Security (20 points)
T3: Grounding (15 points)
T4: Educational (15 points)
T5: Production (10 points)
= 100 total
```

**Quality Tiers:**
- 95-100: Excellent (meets 95+ target) ✅
- 90-94: Very Good (exceeds standards) ✅
- 85-89: Good (acceptable, needs minor polish)
- 80-84: Acceptable (below target, needs work)
- <80: Poor (significant issues)

#### WHAT TO LOOK FOR (SPECIFIC ISSUES)

**Red Flags (Critical Issues):**
- Code blocks that won't execute (syntax errors, missing imports)
- Primary vulnerability not actually exploitable
- Secure code still vulnerable to demonstrated attack
- CVE ID doesn't match vulnerability description
- Impact metrics completely unsourced
- No educational structure or extremely overwhelming

**Yellow Flags (Quality Issues):**
- Error handling could be more complete
- Defense-in-depth is 2 controls instead of 3+
- Real-world incident partially sourced
- 3-tier structure present but unclear
- Missing one educational element (like visual diagrams)

**Green Flags (Quality Indicators):**
- All code executes cleanly
- Attack demonstrations are clear and work
- Defense-in-depth is comprehensive (4+ controls)
- CVE verified with primary sources
- 3-tier structure is clear and well-organized
- Educational elements help learner progression

#### SAMPLING & REPORTING

**Step 1: Select 20 Examples**
- Randomly select 2 from each framework
- Record example IDs

**Step 2: Audit Each**
- Load JSONL file
- Extract conversations and code blocks
- Score on 5 tiers
- Note any issues

**Step 3: Report Format**

For each example, provide:

```
EXAMPLE: [example_id]
Framework: [framework]
Title: [vulnerability name]

TIER 1 - CORRECTNESS: [score]/40
Issues: [list any code problems]

TIER 2 - SECURITY HARDENING: [score]/20
Defense-in-Depth Controls: [list controls found]
Issues: [list any security gaps]

TIER 3 - REAL-WORLD GROUNDING: [score]/15
CVE: [CVE-ID or incident name]
Impact: [metric found]
Credibility: [T1/T2/T3 - primary/secondary/research]
Issues: [list any grounding issues]

TIER 4 - EDUCATIONAL: [score]/15
3-Tier Structure: [yes/no]
Educational Elements: [list which present]
Issues: [list any gaps]

TIER 5 - PRODUCTION: [score]/10
Elements: [list which present]
Issues: [list missing elements]

OVERALL QUALITY: [total]/100
Assessment: [Excellent/Very Good/Good/Acceptable/Poor]
```

**Step 4: Summary Report**

After auditing all 20 examples, provide:

```
AUDIT SUMMARY

Total Examples Audited: 20/167
Average Quality Score: [X]/100

Distribution:
- 95-100 (Excellent): [X] examples
- 90-94 (Very Good): [X] examples
- 85-89 (Good): [X] examples
- 80-84 (Acceptable): [X] examples
- <80 (Poor): [X] examples

FRAMEWORK BREAKDOWN:
Express.js (2 sampled): [avg] quality
Spring Boot (2 sampled): [avg] quality
FastAPI (2 sampled): [avg] quality
[etc.]

COMMON PATTERNS:
Strengths:
- [What the dataset does well]

Gaps:
- [What could be improved]

Red Flags Found:
- [Critical issues, if any]

Yellow Flags Found:
- [Quality issues, if any]

OVERALL ASSESSMENT:
[Is the 95+ quality claim validated?]
[Confidence level: High/Medium/Low]
[Recommendations for improvements]
```

#### VERIFICATION CRITERIA

**To validate the "95+/100 quality" claim:**

1. **Correctness:** At least 90% of sampled examples score 35+/40 ✅
2. **Security:** At least 90% score 17+/20 ✅
3. **Grounding:** At least 85% score 12+/15 ✅
4. **Educational:** At least 90% score 13+/15 ✅
5. **Production:** At least 80% score 7+/10 ✅
6. **Overall:** Average across 20 examples ≥ 93/100 ✅

**If these pass, the 95+ claim is VALIDATED.**
**If 2+ categories fail, recommend improvements before release.**

#### EXAMPLE FILE STRUCTURE

Each JSONL file has this structure:

```json
{
  "id": "express_js-auth_failures-000001",
  "metadata": {
    "lang": "javascript",
    "category": "auth_failures",
    "cve": "CVE-2024-XXXXX",
    "severity": "critical"
  },
  "context": {
    "real_world_incident": "[incident name]",
    "impact": "[quantified metric]",
    "cve": "[CVE-ID]",
    "references": [...]
  },
  "conversations": [
    {"turn": 1, "from": "human", "value": "[question]"},
    {"turn": 2, "from": "assistant", "value": "[vulnerable code + attack]"},
    {"turn": 3, "from": "human", "value": "[follow-up question]"},
    {"turn": 4, "from": "assistant", "value": "[secure code + production hardening]"}
  ]
}
```

To extract code blocks:
- Turn 2: Contains "VULNERABLE" or "Vulnerable Implementation" heading + code block
- Turn 4: Contains "SECURE" or "Secure Implementation" heading + code block (usually 3-tier)

#### YOUR TASK

1. **Sample 20 examples** from the 167 total (2 per framework)
2. **Audit each** on 5-tier framework
3. **Score each** on 100-point scale
4. **Report findings** in summary format
5. **Validate or challenge** the 95+/100 quality claim

**Questions to Answer:**
- Do the examples actually achieve 95+/100 quality?
- Are there consistent patterns of quality across frameworks?
- What are the main strengths and gaps?
- Would you recommend release or request improvements?
- What is your confidence in the 95+ rating? (High/Medium/Low)

#### IMPORTANT NOTES

- Be rigorous but fair - look for actual issues, not nitpicks
- If unsure about CVE validity, note it but continue (can be verified separately)
- Focus on whether examples achieve the stated quality goals
- Provide actionable feedback if gaps found
- Be specific about what works well and what needs work

---

### END OF PROMPT

**How to use:**
1. Copy the prompt text above
2. Paste into another AI (Claude, GPT-4, etc.)
3. Ask it to perform the audit with the specified dataset location
4. It will sample examples and score them independently
5. Review the summary report for gaps or confirmations

**Expected Output:**
- 20 examples audited
- Quality scores for each
- Summary report with overall assessment
- Validation of 95+ claim (or recommendations for improvement)

---

## NOTES FOR YOU

**What this audit validates:**
- ✅ Code actually executes (no syntax errors, all imports present)
- ✅ Security is actually hardened (3+ controls, not just primary fix)
- ✅ Real-world incidents are credible (verifiable CVEs, sourced metrics)
- ✅ Educational structure is clear (3-tier, progression, scaffolding)
- ✅ Production-ready (monitoring, testing, deployment guidance)

**What this audit does NOT verify:**
- ❌ Whether every single code example is tested (requires live execution)
- ❌ Whether CVE details are 100% accurate (would need NVD database access)
- ❌ Whether attack demonstrations would work in real environments (requires execution)

**If the audit returns:**
- **95+/100 average:** Release as-is, claim is validated ✅
- **90-94/100 average:** Good quality, minor improvements recommended
- **85-89/100 average:** Acceptable but below target, improvements needed
- **<85/100 average:** Significant gaps, request improvements before release

This gives you an independent verification that the work meets your quality standards.
