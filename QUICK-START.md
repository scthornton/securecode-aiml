# SecureCode v3.0 - Quick Start Guide

## What You Have Now

### 📄 Documents Created
1. **SECURECODE-V3-EXPANSION-PLAN-REVISED.md** (comprehensive 26-week plan)
2. **IMPLEMENTATION-SUMMARY.md** (detailed script documentation)
3. **QUICK-START.md** (this file)

### 🔧 Scripts Created (5 Priority Tools)
All in `scripts/` directory, ready to run:

| Script | Purpose | Runtime | Critical |
|--------|---------|---------|----------|
| `verify_v2_baseline.py` | Analyze what v2.0 actually contains | 2-5 min | ⚠️ Run first |
| `tag_grounding_tiers.py` | Add T1-T4 tier tags | 1-2 min | ✅ Yes |
| `audit_impact_claims.py` | Check citation compliance | 1-2 min | ✅ Yes |
| `remap_owasp_2025.py` | Update to OWASP 2025 taxonomy | 1-2 min | ✅ Yes |
| `validate_dataset.py` | Run full quality checks | 3-5 min | ✅ Yes |

---

## Run All Scripts (Copy-Paste Ready)

```bash
# Navigate to project directory
cd /Users/scott/perfecxion/securecode3

# 1. Verify v2.0 baseline (if you have v2.0 dataset)
# python scripts/verify_v2_baseline.py /path/to/securecode-v2.0/

# 2. Tag grounding tiers
python scripts/tag_grounding_tiers.py pilot-examples/

# 3. Audit impact claims
python scripts/audit_impact_claims.py pilot-examples/

# 4. Remap to OWASP 2025 (dry run first)
python scripts/remap_owasp_2025.py pilot-examples/ --dry-run
# If looks good, run for real:
python scripts/remap_owasp_2025.py pilot-examples/

# 5. Run comprehensive validation
python scripts/validate_dataset.py pilot-examples/

# Check results
ls -lh *-report.md
```

**Total time:** ~10 minutes of script runtime + review time

---

## Reports Generated

After running all scripts:

```
📊 baseline-report.md          # What v2.0 contains
📊 grounding-tier-report.md    # T1-T4 distribution
📊 impact-audit-report.md      # Citation compliance
📊 owasp-remapping-report.md   # Taxonomy updates
📊 validation-report.md        # Overall quality metrics
```

**Plus JSON versions for automation:**
- `baseline-report.json`
- `impact-audit-report.json`
- `validation-report.json`

---

## What Changed from Original Plan

### ✅ Improvements Made

1. **Grounding Tier System**
   - Every example MUST be T1-T3 (real sources)
   - T4 synthetic examples capped at 10%
   - No "made up" examples allowed

2. **Impact Citation Required**
   - Quantitative claims ($45M losses) MUST be cited
   - Or convert to qualitative ("potential for significant losses")
   - Added `impact_sources` field to schema

3. **OWASP 2025 Aligned**
   - Updated from 2023 taxonomy
   - Remapped: RAG Security → LLM08: Vector/Embedding Weaknesses
   - Remapped: Agent Security → LLM06: Excessive Agency

4. **Quality Over Quantity**
   - Target: "as many as evidence supports" not "2,500"
   - Hard stop if T4 >10% or quality plateau
   - Automated quality gates in CI/CD

5. **Realistic Timeline**
   - 26 weeks split into 5 phases
   - Phase 2A: Create grounding packs first
   - Phase 2B: Generate base conversations
   - Phase 2C: Create variations
   - Phase 3: QA and expert review

---

## Success Metrics (After Scripts)

You should see:

### Grounding Tiers
- ✅ T1: 60-70% (CVE/official advisories)
- ✅ T2: 20-30% (vendor advisories)
- ✅ T3: 10-15% (peer-reviewed papers)
- ✅ T4: 0-10% (synthetic, clearly labeled)

### Validation Pass Rates
- ✅ Schema compliance: >95%
- ✅ Syntax validation: >95%
- ✅ Impact citations: 100%
- ✅ Uniqueness: >90%
- ✅ T4 compliance: ≤10%

---

## What to Do After Scripts Complete

### If All Checks Pass ✅

1. Review all generated reports
2. Commit changes to git
3. Share pilots with expert reviewers
4. Proceed to Phase 1: Data Acquisition
   - Scrape 500+ CVEs
   - Download 90+ papers
   - Build ChromaDB index

### If Any Check Fails ❌

**Schema violations (<95%)**
→ Fix missing fields in failed examples

**Syntax errors (<95%)**
→ Fix code blocks with syntax issues

**Uncited impact claims**
→ Add `impact_sources` or convert to qualitative

**T4 >10%**
→ Replace synthetic examples with real sources

**Duplicates >10%**
→ Consolidate or remove near-duplicates

Then re-run `validate_dataset.py` until passing.

---

## Need Help?

### Script Help Text
```bash
python scripts/<script-name>.py  # No arguments = help
```

### View Script Source
```bash
cat scripts/<script-name>.py | head -30  # Read docstring
```

### Check Generated Reports
```bash
cat validation-report.md  # Human-readable summary
cat validation-report.json | jq  # Machine-readable (if jq installed)
```

---

## Key Files Reference

```
📁 securecode3/
├── 📄 SECURECODE-V3-EXPANSION-PLAN-REVISED.md    # Full 26-week plan
├── 📄 IMPLEMENTATION-SUMMARY.md                  # Detailed docs
├── 📄 QUICK-START.md                             # This file
├── 📁 scripts/
│   ├── 🔧 verify_v2_baseline.py                  # 1. Baseline check
│   ├── 🔧 tag_grounding_tiers.py                 # 2. Tier tagging
│   ├── 🔧 audit_impact_claims.py                 # 3. Citation audit
│   ├── 🔧 remap_owasp_2025.py                    # 4. Taxonomy update
│   └── 🔧 validate_dataset.py                    # 5. Full validation
└── 📁 pilot-examples/
    └── *.jsonl (20 files to be enhanced)
```

---

## Next Milestone

**Goal:** All 20 pilot examples pass validation with:
- Grounding tiers tagged
- OWASP 2025 taxonomy
- Impact claims cited
- 100% schema compliance
- >95% syntax validation

**Then:** Ready for expert review and Phase 1 data acquisition.

**Timeline:** Can complete all 5 scripts in 1-2 hours (including fixes).

---

**Last Updated:** 2026-01-26
