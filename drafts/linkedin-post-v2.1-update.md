# LinkedIn Post Draft — SecureCode v2.1 Update

---

SecureCode v2.1 is live on HuggingFace. 🚀
https://huggingface.co/datasets/scthornton/securecode-v2.1

After publishing v2.0 and testing the fine-tuned models against real production codebases, one gap kept showing up:

The models knew *what* was insecure — but gave generic fixes.

A Spring Boot developer doesn't need "use parameterized queries." They need `@PreAuthorize` annotations, `SecurityFilterChain` beans, and `BCryptPasswordEncoder` wired correctly. An Express.js team needs `helmet()` middleware chains, not "set security headers."

So I built v2.1 to close that gap.

What's new:
⎿  1,435 total examples (v2.0's 1,216 baseline + 219 new framework-specific additions)
⎿  9 production frameworks: Express.js, Spring Boot, React, Next.js, FastAPI, GraphQL, SQLAlchemy, Flask, Vue.js
⎿  475 unique CVEs with structured references (advisory URLs, dates, affected versions)
⎿  5-tier quality rubric — every new example scores 90+/100, dataset average nearly 97
⎿  Framework-native secure code you can actually deploy, not language-generic pseudocode

What stayed the same:
⎿  Full v2.0 baseline included — one download, everything you need
⎿  Same 4-turn conversation format (drop-in compatible with existing fine-tuning)
⎿  All 8 fine-tuned models (3B–20B) still work; updated fine-tuning coming soon

The lesson that drove this update: developers don't write vulnerable code because they don't care about security. They write vulnerable code because the secure pattern looks identical to the insecure one — unless you show them the framework-specific way to do it right.

If you're training code models, building security tooling, or using LLMs in your CI/CD pipeline — I'd love to hear what framework patterns you wish existed. We're continuing to expand, and community feedback directly shapes what gets built next.

Dataset: https://huggingface.co/datasets/scthornton/securecode-v2.1
Models: https://huggingface.co/collections/scthornton/securecode
Paper: https://arxiv.org/html/2512.18542v1

#AppSec #AISecurity #SecureCoding #LLM #MachineLearning #DevSecOps #OWASP #HuggingFace #OpenSource #CyberSecurity
