# HuggingFace Blog Article Draft — SecureCode v2.1

> For publishing at https://huggingface.co/blog/scthornton/securecode-v2-1-update

---

# SecureCode v2.1: Why Generic Security Advice Doesn't Work for Framework-Specific Code

When we released SecureCode v2.0 in December 2025, the goal was straightforward: train code models that understand security vulnerabilities as deeply as they understand syntax. The dataset covered 1,216 examples across 12 programming languages and 12 OWASP categories, grounded in real CVEs and breach incidents. Eight fine-tuned models followed, from 3B parameters for edge deployment to 20B for enterprise use.

Then we started testing those models against real production codebases. And one problem kept appearing.

## The Framework Gap

Ask a SecureCode v2.0 model about preventing SQL injection, and you'll get a solid answer: use parameterized queries, validate input types, apply least-privilege database permissions. All correct. All generic.

But a developer building an Express.js API doesn't write generic code. They use `express-validator` middleware chains, `helmet()` for security headers, and `express-rate-limit` for abuse prevention. A Spring Boot team works with `@PreAuthorize` annotations, `SecurityFilterChain` beans, and `@Valid` bean validation. A FastAPI developer relies on `Depends()` injection for authentication and Pydantic models for input validation.

The secure patterns that actually ship to production are framework-specific. And v2.0 didn't cover them.

This gap matters more than it sounds. When a model suggests "validate your input" without showing the Express.js developer exactly how `express-validator` chains work, two things happen: the developer writes a custom validator (which is probably wrong), or they skip validation entirely because the advice felt too abstract to act on.

## What v2.1 Adds

SecureCode v2.1 is a superset of v2.0. The complete v2.0 baseline (1,216 examples) is included, plus **219 new framework-specific examples** covering 9 production web frameworks. Total: **1,435 examples**.

The new examples aren't just the old ones rewritten with framework imports. Each one demonstrates **framework-native security patterns** — the actual middleware, decorators, configuration objects, and security APIs that the framework provides. Here's what that looks like across the lineup:

**Express.js** (69 examples): `helmet()` middleware configuration, `csurf` CSRF tokens, `express-rate-limit` with Redis backing, `express-validator` sanitization chains, secure cookie configuration with `cookie-parser`

**Spring Boot** (50 examples): `SecurityFilterChain` beans, `@PreAuthorize` with SpEL expressions, `BCryptPasswordEncoder` integration, `@Valid` with custom constraint validators, CORS configuration via `WebMvcConfigurer`

**React** (18 examples): `DOMPurify` for user-generated content, Content Security Policy meta tags, secure token storage patterns (not localStorage), XSS prevention in `dangerouslySetInnerHTML` alternatives

**Next.js** (17 examples): Server action authorization, `next-auth` session handling, middleware-only auth pitfalls, secure SSR data exposure patterns, cookie configuration in API routes

**FastAPI** (16 examples): `Depends()` authentication injection, Pydantic model validation with custom validators, `python-jose` JWT handling, async authorization race conditions, middleware ordering for security

**GraphQL** (15 examples): Query depth limiting with `graphql-depth-limit`, field-level authorization resolvers, introspection controls, N+1 query prevention, mutation authorization patterns

**SQLAlchemy** (14 examples): ORM bypass injection via `text()`, `order_by` injection, session scope security, bulk operation vulnerabilities, relationship default exposure

**Flask** (12 examples): Blueprint-level authentication, secure session configuration, Jinja2 template injection prevention, CSRF with Flask-WTF, debug mode exposure

**Vue.js** (8 examples): `v-html` XSS vectors, composition API security patterns, secure token storage, dependency vulnerability management

## Grounding and Quality

Every new example is tied to a real CVE with structured references — not just a CVE ID mentioned in passing, but advisory URLs, discovery and remediation dates, affected version ranges, and multiple reference sources.

We built a 5-tier quality rubric that scores each example across correctness (no placeholder code, no empty catch blocks), security hardening (5+ defense-in-depth categories), real-world grounding (valid CVE, dates, versions, references), educational scaffolding (tiered defense layers, common mistakes section), and production readiness (security testing checklists, monitoring guidance). Every v2.1 addition scores 90+/100. The average is 94.6.

The traditional v2.0 baseline maintains its original quality level. We didn't modify those examples — v2.1 is additive only.

## Deduplication

Before combining the datasets, we ran a full deduplication analysis. Zero ID overlaps. Ten shared CVEs between v2.0 and v2.1 (Log4Shell, Spring4Shell, and others) — which is intentional. The v2.0 version covers these vulnerabilities with language-generic examples. The v2.1 version provides framework-specific implementations with richer context, structured references, and operational guidance. Same vulnerability, different treatment, complementary training signal.

## How to Use It

The dataset ships as two configs on HuggingFace:

```python
from datasets import load_dataset

# v2.0 baseline (1,216 examples, 12 languages)
baseline = load_dataset("scthornton/securecode-v2.1", "v2.0-baseline")

# v2.1 additions (219 examples, 9 frameworks)
additions = load_dataset("scthornton/securecode-v2.1", "v2.1-additions")
```

Both configs use the same 4-turn conversation format. For fine-tuning, you can combine them directly:

```python
from datasets import concatenate_datasets

# Both share the same conversation structure
base_formatted = baseline["train"].map(format_conversation)
adds_formatted = additions["train"].map(format_conversation)
combined = concatenate_datasets([base_formatted, adds_formatted])
```

The v2.1 additions include extra fields (`quality_score`, `security_assertions`, structured `references`) that aren't present in the v2.0 baseline. For training on conversations only, this doesn't matter — the `conversations` field is identical in both configs. For building RAG systems or security tooling, the v2.1 additions give you richer metadata to work with.

All eight existing fine-tuned models (3B-20B) remain compatible. Updated fine-tuning with the v2.1 data is planned for an upcoming model release.

## What We Learned

Building framework-specific security examples is harder than building language-generic ones. Framework APIs change between major versions. Security middleware gets deprecated and replaced. Configuration patterns that were best practice in Express 4 are different in Express 5. Spring Security's API changed significantly between Spring Boot 2 and 3.

We handled this by targeting current stable versions and documenting `affected_versions` explicitly. When a security pattern is version-dependent, the example says so. This is information that language-generic examples can't provide.

The other lesson: educational structure matters as much as code correctness. Each v2.1 example includes a Common Mistakes section — the patterns developers consistently get wrong, with explanations of *why* the intuitive approach is insecure. In our experience, developers don't write vulnerable code because they don't care about security. They write vulnerable code because the insecure pattern looks correct.

## What's Coming

We're actively expanding the dataset based on community feedback from the v2.0 release. Framework coverage is getting broader, and we're working on AI/ML security coverage — prompt injection defenses, RAG security patterns, model extraction protections, and agentic AI guardrails. The OWASP LLM Top 10 identified ten categories of AI-specific vulnerabilities that most security training datasets don't touch. We're building the training data to change that.

If you've been testing the SecureCode models and have feedback — especially framework-specific patterns you wish existed, false positives on framework idioms, or sanitized code snippets that slipped through review — we want to hear it. The dataset gets better with every real-world pattern it learns from.

---

**Dataset:** [scthornton/securecode-v2.1](https://huggingface.co/datasets/scthornton/securecode-v2.1) (1,435 examples, 12 languages, 9 frameworks, 475 CVEs)

**Models:** [SecureCode Collection](https://huggingface.co/collections/scthornton/securecode) (8 models, 3B-20B)

**Paper:** [SecureCode v2.0 (arxiv.org/html/2512.18542v1)](https://arxiv.org/html/2512.18542v1)

**Organization:** [perfecXion.ai](https://perfecxion.ai/)

*Built by security researchers, for developers who care about writing secure code.*
