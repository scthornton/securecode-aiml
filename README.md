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

**SecureCode v3.0 (Current):**
- **1,288 examples** across 10 OWASP LLM 2025 categories
- **4-turn conversational format** (question → vulnerable code → follow-up → advanced defense)
- **97.8% T1-T3 grounding** (73.9% T1/CVE, 15.5% T2/Advisory, 8.4% T3/Research)
- **12 programming languages** (Python 24.2%, JavaScript 19.4%, Java 14.8%)
- **100% schema compliance** (validated with automated checks)

**Source Breakdown:**
- Pilot examples (validated): 20
- Upgraded v2.0: 1,216
- RAG-mined (skeletons): 52

**OWASP LLM 2025 Coverage:**
- LLM01: Prompt Injection (248 examples, 19.3%)
- LLM02: Insecure Output Handling (50, 3.9%)
- LLM03: Training Data Poisoning (82, 6.4%)
- LLM04: Model Denial of Service (5, 0.4%)
- LLM05: Supply Chain Vulnerabilities (220, 17.1%)
- LLM06: Excessive Agency (398, 30.9%)
- LLM07: Insecure Plugin Design (87, 6.8%)
- LLM08: Vector/Embedding Weaknesses (14, 1.1%)
- LLM09: Overreliance (64, 5.0%)
- LLM10: Model Theft (120, 9.3%)

**Target (Full v3.0):**
- **1,750-2,500 examples** (on track: 1,288/1,750 = 73.6% complete)
- Expand underrepresented categories (LLM04, LLM08)
- Complete RAG-mined skeletons (+40 examples)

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
