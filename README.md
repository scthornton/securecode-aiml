# SecureCode v3.0

> Production-grade security training dataset for AI coding assistants

SecureCode v3.0 is a comprehensive dataset of security code examples designed to fine-tune AI coding assistants (Claude, GPT, Gemini, Llama) for security-aware code generation. Each example includes vulnerable code, exploitation demonstrations, secure implementations, and real-world incident context.

## 🎯 What's New in v3.0

**Quality-First Enhancements:**
- ✅ **Grounding Tier System** - Every example traced to authoritative sources (CVE, vendor advisory, research paper)
- ✅ **OWASP LLM Top 10 (2025)** - Updated taxonomy for AI/ML security threats
- ✅ **Impact Citations** - Quantitative claims backed by sources or converted to qualitative risk language
- ✅ **AI/ML Security Focus** - Prompt injection, RAG poisoning, agent security, model exploitation
- ✅ **Defense-in-Depth Examples** - Production-ready secure implementations with multi-layer protections

## 📊 Dataset Statistics

**Pilot Examples (v3.0):**
- **20 examples** across 3 OWASP categories
- **4-turn conversational format** (question → vulnerable code → follow-up → advanced defense)
- **100% schema compliance** (validated with automated checks)
- **0% synthetic examples** (all grounded in T1/T2 sources)
- **Languages:** Python (75%), JavaScript (25%)

**Target (Full v3.0):**
- **1,750-2,500 examples** (quality threshold, not arbitrary target)
- **11 programming languages**
- **10 OWASP LLM categories**

## 🚀 Quick Start

```bash
# Validate pilot examples
python scripts/validate_dataset.py pilot-examples/

# Check grounding tier distribution
python scripts/tag_grounding_tiers.py pilot-examples/
```

## 📄 License

This dataset is released under the **MIT License**.

---

**Status:** ✅ Pilot examples complete (20/20 validated)
**Quality:** 100% schema compliance, 0% synthetic examples
