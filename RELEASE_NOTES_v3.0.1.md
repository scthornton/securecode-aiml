## SecureCode AI/ML (v3.0.1)

Production-grade AI/ML security training dataset for AI coding assistants.

### Dataset

- **750 examples** across all 10 OWASP LLM Top 10 2025 categories (75 per category)
- **40+ AI/ML frameworks**: LangChain, OpenAI, Anthropic, HuggingFace, LlamaIndex, FastAPI, Flask, Django, ChromaDB, Pinecone, Qdrant, Weaviate, vLLM, CrewAI, AutoGen, Gradio, Streamlit, Electron, Vue.js, Angular, Svelte, and more
- **Languages**: Python (primary), TypeScript, JavaScript, Java, Swift, Kotlin, PHP, Dart
- **4-turn conversation format**: developer question → vulnerable + secure code → follow-up → testing/monitoring

### Quality

- **Mean quality score**: 93.8/100
- **Score range**: 92–99
- **0 parse errors**, 100% schema compliance, 750/750 unique IDs
- **Multi-agent review**: 7 specialist perspectives × 2 batches = 10,500+ assessments
- **8-phase remediation pipeline**: regeneration, revision, scripted fixes, CWE corrections, deduplication, reference enhancement, content enhancement, final validation

### What's New in v3.0.1

- **OWASP 2025 category alignment**: Fixed three-way mismatch between LLM03/LLM04/LLM05 categories — 198 files moved to correct OWASP 2025 categories via staging directory rotation
- **71 new examples generated**: 5 LLM03 (Supply Chain) + 66 LLM05 (Improper Output Handling) to fill depleted categories
- **71 overflow files archived**: 68 LLM10 + 3 LLM04 moved to archive/ (not deleted, available for future use)
- **Fabricated incident remediation**: 400+ fabricated temporal incidents reframed to representative scenarios
- **Reference normalization**: 2,200+ reference types normalized to 8 canonical types (cve, cwe, owasp, research_paper, vendor_advisory, blog_post, documentation, tool)
- **Role-inverted file fixed**: llm06-autogen-group-chat-unrestricted-tool-sharing conversation turns corrected
- **LLM05 subcategory standardization**: Consistent output-handling terminology across all 75 files
- Updated quality metrics, DATASET_CARD.md, README.md

### Links

- **Dataset Paper**: [perfecxion.ai/articles/securecode-v3-dataset-paper.html](https://perfecxion.ai/articles/securecode-v3-dataset-paper.html)
- **HuggingFace**: [huggingface.co/datasets/scthornton/securecode-aiml](https://huggingface.co/datasets/scthornton/securecode-aiml)
- **Unified Dataset**: [SecureCode (all examples)](https://huggingface.co/datasets/scthornton/securecode)
- **Web Security**: [SecureCode Web](https://huggingface.co/datasets/scthornton/securecode-web)
