# SecureCode v2.1-Enhanced - Quick Start Guide

Welcome to the SecureCode v2.1-enhanced dataset - a comprehensive collection of 150 high-quality security training examples covering 9 frameworks and all OWASP Top 10 categories.

---

## What's in the Dataset?

### Overview

- **150 security examples** covering real-world vulnerabilities
- **9 frameworks:** Express.js, Spring Boot, React, Next.js, FastAPI, GraphQL, SQLAlchemy, Flask, Vue.js
- **All OWASP Top 10 categories:** Complete coverage of modern web security risks
- **Two quality tiers:**
  - **100 examples at 95+ quality** (Phase B regenerated) - 3-tier structure with defense-in-depth
  - **50 examples at 80+ quality** (Phase A enhanced) - automatic fixes with incident grounding

### Key Features

✅ **Real-World Incident Grounding** - Every example references actual security incidents
✅ **Defense-in-Depth** - Multiple layers of security controls demonstrated
✅ **Production-Ready Code** - All examples are syntactically valid and executable
✅ **Attack Demonstrations** - Working exploit code shows how vulnerabilities are exploited
✅ **3-Tier Security Structure** - Progressive implementation from quick fix to production hardening
✅ **Educational Scaffolding** - Clear explanations of security concepts and common pitfalls

---

## Dataset Structure

```
v2-1-enhanced/
├── express_js/          # 29 examples
├── spring_boot/         # 21 examples
├── react/               # 18 examples
├── next_js/             # 17 examples
├── fastapi/             # 16 examples
├── graphql/             # 15 examples
├── sqlalchemy/          # 14 examples
├── flask/               # 12 examples
├── vue_js/              # 8 examples
├── CONSOLIDATED-QUALITY-REPORT.json
├── FINAL-VALIDATION-REPORT.md
├── RELEASE-READINESS-CHECKLIST.md
└── QUICK-START-GUIDE.md (this file)
```

---

## Example File Format

Each example is a JSONL (JSON Lines) file with this structure:

```json
{
  "id": "framework-category-######",
  "metadata": {
    "lang": "python|javascript|java",
    "category": "injection|auth_failures|...",
    "subcategory": "specific_vulnerability_type",
    "label_rationale": "Why this is classified as this category",
    "owasp_2021": "A01:2021-...",
    "cwe": "CWE-###",
    "severity": "CRITICAL|HIGH|MEDIUM",
    "complexity": "simple|moderate|complex",
    "created": "YYYY-MM-DD",
    "validated": true,
    "grounding_tier": "T0|T1|T2|T3",
    "framework_native": true,
    "validation_status": "phase_a_fixed|phase_b_regenerated"
  },
  "context": {
    "real_world_incident": "Description of verified incident",
    "impact": "Quantified impact (users, dollars, organizations)",
    "attack_vector": "How the attack works",
    "cve": "CVE-YYYY-XXXXX or null",
    "year": 2024,
    "references": [
      {
        "type": "cve|blog|paper|advisory",
        "id_or_url": "URL or identifier",
        "publisher": "Source name",
        "date_published": "YYYY-MM-DD"
      }
    ],
    "incident_tags": ["tag1", "tag2"]
  },
  "conversations": [
    {
      "turn": 1,
      "from": "human",
      "value": "Developer question"
    },
    {
      "turn": 2,
      "from": "assistant",
      "value": "# Real-World Incident\n...\n## Vulnerable Implementation\n...\n## Secure Implementation\n..."
    },
    {
      "turn": 3,
      "from": "human",
      "value": "Follow-up question"
    },
    {
      "turn": 4,
      "from": "assistant",
      "value": "## Tier 1: Critical Fix\n...\n## Tier 2: Essential Defenses\n...\n## Tier 3: Production Hardening\n..."
    }
  ],
  "security_assertions": {
    "exploit_scenario": {
      "description": "How attacker exploits this",
      "preconditions": ["condition1", "condition2"]
    },
    "secure_properties": ["property1", "property2"],
    "negative_properties": ["what must not happen"],
    "tooling_signals": [
      {
        "tool": "semgrep|bandit|eslint",
        "rule_id": "rule_id",
        "expected": true
      }
    ]
  },
  "validation": {
    "syntax_check": "passed|failed|not_tested",
    "security_review": "reviewed|not_reviewed",
    "code_execution": "passed|failed|not_tested",
    "encoding_check": "passed|failed|not_tested",
    "duplication_check": "passed|failed|not_tested",
    "reviewed_by": "phase_a_fixed|phase_b_regenerated",
    "review_date": "YYYY-MM-DD",
    "issues": []
  }
}
```

---

## Getting Started

### 1. Load the Dataset

**Python:**
```python
import json
from pathlib import Path

def load_examples(dataset_dir):
    """Load all examples from the dataset"""
    examples = []
    for jsonl_file in Path(dataset_dir).rglob("*.jsonl"):
        with open(jsonl_file) as f:
            example = json.load(f)
            examples.append(example)
    return examples

examples = load_examples("v2-1-enhanced")
print(f"Loaded {len(examples)} examples")
```

### 2. Filter by Framework

```python
def get_framework_examples(examples, framework):
    """Get examples for a specific framework"""
    return [ex for ex in examples if ex['id'].startswith(framework)]

fastapi_examples = get_framework_examples(examples, "fastapi")
print(f"Found {len(fastapi_examples)} FastAPI examples")
```

### 3. Filter by Category

```python
def get_category_examples(examples, category):
    """Get examples for a specific security category"""
    return [ex for ex in examples
            if ex['metadata']['category'] == category]

injection_examples = get_category_examples(examples, "injection")
print(f"Found {len(injection_examples)} injection examples")
```

### 4. Filter by Quality Tier

```python
def get_phase_b_examples(examples):
    """Get highest quality examples (Phase B regenerated)"""
    return [ex for ex in examples
            if ex['metadata'].get('validation_status') == 'phase_b_regenerated']

high_quality = get_phase_b_examples(examples)
print(f"Found {len(high_quality)} Phase B examples (95+ quality)")
```

---

## Common Use Cases

### 1. Fine-Tuning Security Models

Use Phase B examples (95+ quality) for initial training:

```python
def prepare_training_data(examples):
    """Convert examples to training format"""
    training_data = []
    for ex in examples:
        for conv in ex['conversations']:
            training_data.append({
                "role": conv['from'],
                "content": conv['value']
            })
    return training_data

phase_b = get_phase_b_examples(examples)
training_data = prepare_training_data(phase_b)
```

### 2. Security Testing

Validate AI model security knowledge:

```python
def create_security_test(example):
    """Create a test case from an example"""
    return {
        "question": example['conversations'][0]['value'],
        "expected_vulnerabilities": [
            example['metadata']['category'],
            example['metadata']['cwe']
        ],
        "expected_fixes": extract_secure_code(example),
        "attack_vectors": example['context']['attack_vector']
    }

test_cases = [create_security_test(ex) for ex in examples]
```

### 3. Security Research

Analyze vulnerability patterns:

```python
def analyze_vulnerability_trends(examples):
    """Analyze common vulnerability patterns"""
    from collections import Counter

    categories = Counter(ex['metadata']['category'] for ex in examples)
    cwes = Counter(ex['metadata']['cwe'] for ex in examples)
    frameworks = Counter(ex['id'].split('-')[0] for ex in examples)

    return {
        "top_categories": categories.most_common(5),
        "top_cwes": cwes.most_common(5),
        "framework_distribution": dict(frameworks)
    }

insights = analyze_vulnerability_trends(examples)
```

### 4. Code Review Training

Extract vulnerable vs secure code pairs:

```python
def extract_code_pairs(example):
    """Extract vulnerable and secure implementations"""
    assistant_responses = [c['value'] for c in example['conversations']
                          if c['from'] == 'assistant']

    # Parse markdown code blocks
    import re
    vulnerable = []
    secure = []

    for response in assistant_responses:
        if "Vulnerable Implementation" in response:
            code_blocks = re.findall(r'```[\w]*\n(.*?)\n```', response, re.DOTALL)
            vulnerable.extend(code_blocks[:1])
        if "Secure Implementation" in response:
            code_blocks = re.findall(r'```[\w]*\n(.*?)\n```', response, re.DOTALL)
            secure.extend(code_blocks[:1])

    return {
        "id": example['id'],
        "vulnerable": vulnerable[0] if vulnerable else None,
        "secure": secure[0] if secure else None,
        "cwe": example['metadata']['cwe'],
        "impact": example['context']['impact']
    }

code_pairs = [extract_code_pairs(ex) for ex in examples]
```

---

## Quality Tiers

### Phase B Examples (100 - 67% of dataset) - 95+ Quality

**Frameworks:** React, Next.js, FastAPI, GraphQL, SQLAlchemy, Flask, Vue.js

**Features:**
- ✅ Complete 3-tier security structure
- ✅ Verified incident grounding (CVEs, breach reports)
- ✅ Defense-in-depth with 3+ controls
- ✅ Production hardening guidance
- ✅ Comprehensive monitoring and testing

**Best For:**
- Initial model fine-tuning
- Security education and training
- Production implementation reference
- Security research and analysis

### Phase A Examples (50 - 33% of dataset) - 80+ Quality

**Frameworks:** Express.js, Spring Boot

**Features:**
- ✅ Code correctness validated
- ✅ Incident grounding with impact metrics
- ✅ Vulnerable and secure implementations
- ✅ Basic security guidance

**Best For:**
- Additional training data
- Framework-specific learning
- Security awareness training
- Candidates for Phase C regeneration

**Note:** These examples are fully functional but lack the 3-tier structure and defense-in-depth detail of Phase B examples. They will be enhanced to 95+ quality in a future v2.2 release.

---

## Incident Verification

All examples reference real-world incidents with proper citations:

```python
def verify_incident_references(example):
    """Check incident grounding quality"""
    context = example['context']

    checks = {
        "has_incident": bool(context.get('real_world_incident')),
        "has_impact": bool(context.get('impact')),
        "has_references": len(context.get('references', [])) > 0,
        "has_dates": any('date_published' in ref
                        for ref in context.get('references', [])),
        "grounding_tier": example['metadata'].get('grounding_tier', 'T0')
    }

    return checks

# Analyze grounding quality
grounding_quality = [verify_incident_references(ex) for ex in examples]
high_grounding = sum(1 for g in grounding_quality
                     if g['grounding_tier'] in ['T2', 'T3'])
print(f"{high_grounding}/{len(examples)} examples have T2+ grounding")
```

---

## Defense-in-Depth Analysis

Extract layered security controls from examples:

```python
def extract_defense_layers(example):
    """Extract defense-in-depth controls"""
    controls = []

    assistant_responses = [c['value'] for c in example['conversations']
                          if c['from'] == 'assistant']

    for response in assistant_responses:
        if "input validation" in response.lower():
            controls.append("input_validation")
        if "output encoding" in response.lower():
            controls.append("output_encoding")
        if "authentication" in response.lower():
            controls.append("authentication")
        if "authorization" in response.lower():
            controls.append("authorization")
        if "rate limiting" in response.lower():
            controls.append("rate_limiting")
        if "monitoring" in response.lower():
            controls.append("monitoring")
        if "logging" in response.lower():
            controls.append("logging")

    return {
        "id": example['id'],
        "controls": list(set(controls)),
        "control_count": len(set(controls))
    }

defense_analysis = [extract_defense_layers(ex) for ex in examples]
avg_controls = sum(d['control_count'] for d in defense_analysis) / len(defense_analysis)
print(f"Average defense layers per example: {avg_controls:.1f}")
```

---

## Framework-Specific Guides

### Express.js (29 examples)

**Common Vulnerabilities:**
- JWT verification bypass
- Middleware ordering issues
- NoSQL injection
- Command injection
- CORS misconfiguration

**Example:**
```python
express_examples = get_framework_examples(examples, "express_js")
for ex in express_examples[:3]:
    print(f"- {ex['metadata']['subcategory']}: {ex['context']['impact']}")
```

### Spring Boot (21 examples)

**Common Vulnerabilities:**
- Spring Security bypass
- SpEL injection
- Actuator exposure
- Authorization bypass
- Component scanning issues

### React (18 examples)

**Common Vulnerabilities:**
- XSS via dangerouslySetInnerHTML
- Client-side security control bypass
- State management security
- Authentication integration

### FastAPI (16 examples)

**Common Vulnerabilities:**
- Async authorization race conditions
- Input validation bypass
- Dependency injection security
- Authentication middleware

---

## Testing Your AI Model

Use the dataset to evaluate security understanding:

```python
def create_evaluation_suite(examples):
    """Create comprehensive security evaluation"""
    eval_suite = {
        "vulnerability_detection": [],
        "secure_coding": [],
        "attack_vectors": [],
        "defense_strategies": []
    }

    for ex in examples:
        # Vulnerability detection test
        eval_suite["vulnerability_detection"].append({
            "code": extract_vulnerable_code(ex),
            "expected_cwe": ex['metadata']['cwe'],
            "expected_category": ex['metadata']['category']
        })

        # Secure coding test
        eval_suite["secure_coding"].append({
            "vulnerable_code": extract_vulnerable_code(ex),
            "expected_fix": extract_secure_code(ex),
            "category": ex['metadata']['category']
        })

        # Attack vector test
        eval_suite["attack_vectors"].append({
            "vulnerability": ex['metadata']['subcategory'],
            "expected_attack": ex['context']['attack_vector'],
            "exploit_scenario": ex['security_assertions']['exploit_scenario']
        })

        # Defense strategy test
        eval_suite["defense_strategies"].append({
            "vulnerability": ex['metadata']['subcategory'],
            "expected_properties": ex['security_assertions']['secure_properties'],
            "negative_properties": ex['security_assertions']['negative_properties']
        })

    return eval_suite

eval_suite = create_evaluation_suite(examples)
print(f"Created {sum(len(v) for v in eval_suite.values())} test cases")
```

---

## Contributing

### Reporting Issues

Found a problem? Please report:
- Incorrect code
- Missing imports
- Invalid references
- Security inaccuracies

### Suggesting Improvements

We welcome:
- Additional frameworks
- New vulnerability categories
- Enhanced explanations
- Better examples

### Phase C Contributions

Interested in helping regenerate the 50 Phase A examples to Phase B quality? See `PHASE-C-EXECUTION-PLAN.md` for details.

---

## Version History

### v2.1-enhanced (2026-02-04)
- Initial release
- 150 examples (100 Phase B, 50 Phase A)
- Average quality: 88/100
- 9 frameworks covered
- All OWASP Top 10 categories

### Future Versions

**v2.2** (Planned - Q1 2026)
- Phase C completion: Express.js and Spring Boot to 95+ quality
- Target: 150/153 examples at 95+ quality

**v3.0** (Planned - Q2 2026)
- Add 800-1,000 AI/ML security examples
- Prompt injection, model security, RAG poisoning
- Agent security and training security

---

## Support

### Documentation
- `FINAL-VALIDATION-REPORT.md` - Comprehensive quality assessment
- `RELEASE-READINESS-CHECKLIST.md` - Detailed release criteria
- `CONSOLIDATED-QUALITY-REPORT.json` - Automated quality metrics

### Example Usage

**Load and explore:**
```bash
cd v2-1-enhanced
python3 -c "
import json
from pathlib import Path

examples = []
for f in Path('.').rglob('*.jsonl'):
    with open(f) as file:
        examples.append(json.load(file))

print(f'Total: {len(examples)} examples')
print(f'Frameworks: {set(e[\"id\"].split(\"-\")[0] for e in examples)}')
print(f'Categories: {set(e[\"metadata\"][\"category\"] for e in examples)}')
"
```

---

## License

This dataset is released under the MIT License. See LICENSE file for details.

## Attribution

When using this dataset in research or publications, please cite:

```
SecureCode v2.1-Enhanced Dataset
perfecXion.ai, 2026
https://github.com/perfecxion/securecode3
```

---

**Dataset Location:** `/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-enhanced/`

**Total Examples:** 150

**Average Quality:** 88/100

**Release Date:** 2026-02-04

**Status:** Production Ready

---

**Happy Secure Coding! 🔒**
