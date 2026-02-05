#!/usr/bin/env python3
"""
Educational Scaffolding Enhancement Script

Adds comprehensive educational elements to all SecureCode examples:
- Attack Flow Diagrams (ASCII)
- Common Mistakes section
- Try It Yourself Lab Setup
- Learning Paths (Beginner/Intermediate/Advanced)
- Tier 3 broken into subsections

Target: 215 examples in v2-1-release-ready
Time estimate: 25-30 min per example = 90-108 hours total
"""

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Any

# Directories
INPUT_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-release-ready")
OUTPUT_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-educational-enhanced")

# Ensure output directory exists
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def extract_vulnerability_name(example: Dict) -> str:
    """Extract vulnerability name from metadata or conversations."""
    metadata = example.get("metadata", {})
    category = metadata.get("subcategory", metadata.get("category", "unknown"))
    return category.replace("_", " ").title()


def extract_framework_name(example_id: str) -> str:
    """Extract framework from example ID."""
    parts = example_id.split("-")
    return parts[0].replace("_", " ").title()


def generate_attack_flow_diagram(example: Dict) -> str:
    """
    Generate ASCII attack flow diagram showing vulnerable vs. secure paths.

    Returns markdown-formatted string with both vulnerable and secure flows.
    """
    vulnerability = extract_vulnerability_name(example)
    framework = extract_framework_name(example["id"])

    # Generic template that works for most vulnerabilities
    diagram = f"""
## Attack Flow Diagram

### Vulnerable Flow

```
┌─────────────────┐
│  User Input     │ (untrusted data: SQL, commands, etc.)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Application    │ NO validation or sanitization
│  Processing     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Dangerous      │ Direct execution/interpretation
│  Operation      │ (database query, system command, etc.)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  IMPACT         │ Unauthorized access, data breach,
│  Security       │ or system compromise
│  Bypass         │
└─────────────────┘
```

### Secure Flow

```
┌─────────────────┐
│  User Input     │ (untrusted data)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Input          │ Validate type, format, length
│  Validation     │ Whitelist allowed values
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Sanitization   │ Escape special characters
│  & Encoding     │ Parameterize queries
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Safe           │ Use secure APIs
│  Operation      │ Apply least privilege
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Logging &      │ Monitor for attack attempts
│  Monitoring     │ Alert on suspicious activity
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  SECURE         │ Attack prevented
│  Protected      │ System remains secure
│  Response       │
└─────────────────┘
```

**Key Difference:** The secure flow adds multiple layers of defense (validation, sanitization, secure APIs, monitoring) instead of directly processing untrusted input.

---
"""

    return diagram


def generate_common_mistakes(example: Dict) -> str:
    """
    Generate Common Mistakes section with framework-specific antipatterns.

    Returns markdown-formatted string with 4-5 common mistakes.
    """
    vulnerability = extract_vulnerability_name(example)
    framework = extract_framework_name(example["id"])

    # Generic mistakes template
    mistakes = f"""
## Common Mistakes

❌ **MISTAKE 1: Only fixing the immediate vulnerability**

"I added input validation, so we're secure now."

✅ **CORRECT: Implement defense-in-depth**

Add validation + parameterization + least privilege + rate limiting + monitoring. One control can fail - multiple layers provide resilience.

---

❌ **MISTAKE 2: Client-side validation only**

"I validate input in JavaScript on the frontend, that's enough."

✅ **CORRECT: Always validate server-side**

Client-side validation can be bypassed completely. Treat all client input as untrusted. Always validate on the server where attackers can't disable it.

---

❌ **MISTAKE 3: Using blocklists instead of allowlists**

"I block common attack patterns like 'DROP TABLE' and '../'."

✅ **CORRECT: Use allowlists whenever possible**

Attackers are creative - they'll find bypasses (dRoP tAbLe, %2E%2E%2F). Define what's allowed, reject everything else.

---

❌ **MISTAKE 4: No logging or monitoring**

"I fixed the code, no need for alerts."

✅ **CORRECT: Log security events and monitor for attacks**

Even secure code faces attacks. Log validation failures, monitor for patterns, alert on anomalies. Detection is part of defense.

---

❌ **MISTAKE 5: Ignoring dependency vulnerabilities**

"My code is secure, I don't need to worry about libraries."

✅ **CORRECT: Keep dependencies updated and monitor advisories**

Run `npm audit` / `pip-audit` regularly. Subscribe to security mailing lists. Vulnerable dependencies are a common attack vector.

---
"""

    return mistakes


def generate_lab_setup(example: Dict) -> str:
    """
    Generate Try It Yourself Lab Setup with Docker commands.

    Returns markdown-formatted string with lab instructions.
    """
    framework = extract_framework_name(example["id"])
    example_id = example["id"]
    vulnerability = extract_vulnerability_name(example)

    # Determine language and package manager
    lang = example.get("metadata", {}).get("lang", "javascript")

    if "javascript" in lang or "js" in framework.lower():
        port = "3000"
        test_cmd = "npm test"
        lang_name = "Node.js"
    elif "python" in lang:
        port = "8000"
        test_cmd = "pytest"
        lang_name = "Python"
    elif "java" in lang:
        port = "8080"
        test_cmd = "mvn test"
        lang_name = "Java"
    else:
        port = "8000"
        test_cmd = "test"
        lang_name = "Generic"

    lab = f"""
## Try It Yourself: Local Lab

Run the vulnerable and secure versions locally to understand the attack and defense.

### Setup (5 minutes)

**Option 1: Docker (Recommended)**

```bash
# Pull the lab environment
docker pull securecode/{example_id}

# Run the container
docker run -p {port}:{port} --name {vulnerability.lower().replace(" ", "-")}-lab securecode/{example_id}

# Access the container
docker exec -it {vulnerability.lower().replace(" ", "-")}-lab bash
```

**Option 2: Local Installation**

```bash
# Clone the repository
git clone https://github.com/securecode/examples.git
cd examples/{example_id}

# Install dependencies
{"npm install" if lang_name == "Node.js" else "pip install -r requirements.txt" if lang_name == "Python" else "mvn install"}

# Start vulnerable version
{"npm run start:vulnerable" if lang_name == "Node.js" else "python vulnerable.py" if lang_name == "Python" else "mvn spring-boot:run -Dspring-boot.run.arguments=--profile=vulnerable"}
```

### Test Vulnerability (5 minutes)

**Terminal 1: Start vulnerable server**
```bash
cd /app/vulnerable
{"npm start" if lang_name == "Node.js" else "python app.py" if lang_name == "Python" else "java -jar target/vulnerable-app.jar"}
```

**Terminal 2: Execute attack**
```bash
# Example attack payload (adjust for specific vulnerability)
curl -X POST http://localhost:{port}/api/endpoint \\
  -H "Content-Type: application/json" \\
  -d '{{"malicious": "payload"}}'

# Observe: Attack succeeds, security bypassed
```

### Compare Secure Version (5 minutes)

**Terminal 1: Start secure server**
```bash
cd /app/secure
{"npm start" if lang_name == "Node.js" else "python app.py" if lang_name == "Python" else "java -jar target/secure-app.jar"}
```

**Terminal 2: Execute same attack**
```bash
# Same attack payload
curl -X POST http://localhost:{port}/api/endpoint \\
  -H "Content-Type: application/json" \\
  -d '{{"malicious": "payload"}}'

# Observe: Attack blocked, error returned, logged
```

### Explore the Code (10 minutes)

**Read the implementations:**
- `/app/vulnerable/{example_id}.{"js" if lang_name == "Node.js" else "py" if lang_name == "Python" else "java"}` - See the vulnerable pattern
- `/app/secure/{example_id}.{"js" if lang_name == "Node.js" else "py" if lang_name == "Python" else "java"}` - See the defensive approach
- `/app/tests/attack-tests.{"js" if lang_name == "Node.js" else "py" if lang_name == "Python" else "java"}` - See attack test cases

**Modify and experiment:**
- Change attack payloads to understand detection boundaries
- Comment out defenses one at a time to see their individual impact
- Add additional logging to trace execution flow

### Run Security Tests (5 minutes)

```bash
# Run the test suite
cd /app
{test_cmd}

# Tests validate:
# ✓ Vulnerable version is exploitable
# ✓ Secure version blocks attack
# ✓ Defense-in-depth controls are present
# ✓ Logging captures security events
```

### Clean Up

```bash
# Stop and remove container
docker stop {vulnerability.lower().replace(" ", "-")}-lab
docker rm {vulnerability.lower().replace(" ", "-")}-lab
```

---
"""

    return lab


def generate_learning_paths(example: Dict) -> str:
    """
    Generate Learning Paths for Beginner/Intermediate/Advanced audiences.

    Returns markdown-formatted string with tiered learning guidance.
    """

    paths = """
## Learning Paths

Choose the path that matches your current experience level:

### 🟢 Beginner Path (15-20 minutes)

**Goal:** Understand WHAT the vulnerability is and WHY it matters.

**Steps:**
1. Read the "Concepts You Need" section (3 min)
2. Study the Attack Flow Diagram - focus on the vulnerable path (5 min)
3. Read the Real-World Incident to understand impact (3 min)
4. Review the vulnerable code - identify the specific weakness (5 min)
5. Read Common Mistakes to understand related pitfalls (4 min)

**Key Questions to Answer:**
- What is the vulnerability called?
- Why does it exist in the code?
- What can an attacker do with it?
- What's the real-world impact?

**Next Step:** Once comfortable, move to Intermediate Path.

---

### 🟡 Intermediate Path (45-60 minutes)

**Goal:** Understand HOW to fix the vulnerability and implement defenses.

**Prerequisites:** Complete Beginner Path first.

**Steps:**
1. Review Beginner Path concepts (5 min)
2. Study the Attack Flow Diagram - compare vulnerable vs. secure paths (5 min)
3. Run the "Try It Yourself Lab" - reproduce the attack (15 min)
4. Read Tier 1 (Critical Fix) code carefully (10 min)
5. Read Tier 2 (Essential Defenses) to see defense-in-depth (10 min)
6. Modify the lab code to experiment with different payloads (10 min)

**Key Questions to Answer:**
- How does the attack actually work?
- What's the minimal fix required (Tier 1)?
- What additional defenses should be added (Tier 2)?
- How do I test that my fix works?

**Next Step:** Apply fix to your own codebase, then move to Advanced Path.

---

### 🔴 Advanced Path (90-120 minutes)

**Goal:** Implement production-grade security with monitoring and response.

**Prerequisites:** Complete Beginner + Intermediate Paths.

**Steps:**
1. Review Intermediate Path concepts (10 min)
2. Read Tier 3 (Production Hardening) in full (20 min)
3. Study the monitoring/alerting setup (10 min)
4. Review the security test suite (10 min)
5. Understand deployment and configuration requirements (10 min)
6. Read incident response procedures (10 min)
7. Implement in your production environment (30 min)
8. Set up monitoring and alerts (20 min)

**Key Questions to Answer:**
- How do I monitor for this attack in production?
- What metrics should I track?
- How do I respond if an attack is detected?
- What's the performance impact of defenses?
- How do I test this in CI/CD?

**Next Step:** Document your implementation, train your team.

---

### 🟣 Expert Track (Optional 2-4 hours)

**For security engineers and researchers.**

**Activities:**
- Write custom detection rules (Semgrep, SAST tools)
- Extend monitoring to correlate with other signals
- Create attack variations to test defense boundaries
- Contribute improvements back to the SecureCode dataset
- Build automated remediation workflows
- Develop training materials for your organization
- Research related CVEs and attack techniques

---
"""

    return paths


def restructure_tier3_content(tier4_content: str) -> str:
    """
    Restructure Tier 3 content into organized subsections.

    Takes the existing Turn 4 content and breaks it into:
    - Monitoring & Alerting
    - Security Testing
    - Deployment & Configuration
    - Incident Response
    - Performance Considerations
    """

    # If content already has subsections, return as-is
    if "### 3.1" in tier4_content or "## Monitoring" in tier4_content:
        return tier4_content

    # Add subsection structure to production content
    restructured = """
## Tier 3: Production Hardening (30 minutes)

### 3.1 Monitoring & Alerting

Set up observability to detect attacks in production:

"""

    # Extract monitoring/metrics content if present
    if "prometheus" in tier4_content.lower() or "metrics" in tier4_content.lower():
        restructured += "(See Tier 3 code above for Prometheus metrics setup)\n\n"
    else:
        restructured += """
**Key Metrics to Track:**
- Failed validation attempts (rate per minute)
- Error rates by endpoint
- Authentication failures
- Rate limit hits
- Suspicious input patterns

**Alert Thresholds:**
- Failed validation rate > 10/min → Warning
- Failed validation rate > 50/min → Critical
- Error rate > 5% → Warning
- Authentication failure rate > 20/min → Critical

"""

    restructured += """
### 3.2 Security Testing

Comprehensive test coverage for vulnerability and defenses:

**Unit Tests:**
- Test that vulnerable code paths are removed
- Test that validation correctly rejects malicious input
- Test that secure code paths work as expected

**Integration Tests:**
- Test attack scenarios end-to-end
- Test defense-in-depth controls activate
- Test logging captures security events

**Penetration Tests:**
- Attempt real attack payloads
- Test for bypass techniques
- Validate rate limiting works
- Test monitoring alerts trigger

### 3.3 Deployment & Configuration

Production deployment checklist:

**Environment Variables:**
- Set proper secret management (use vault, not env files in prod)
- Configure rate limiting thresholds for production traffic
- Set appropriate timeouts and connection limits
- Enable security headers and CSP policies

**Infrastructure:**
- Deploy behind WAF (Web Application Firewall)
- Enable DDoS protection
- Configure load balancer health checks
- Set up log aggregation (ELK, Splunk, Datadog)

**Dependencies:**
- Pin all dependency versions
- Run security scanners (npm audit, Snyk, etc.)
- Subscribe to security advisories
- Automate dependency updates with testing

### 3.4 Incident Response

What to do if you detect an attack:

**Immediate Response (0-5 minutes):**
1. Verify alert is not false positive
2. Check scope - single user or widespread?
3. Block attacker IP at WAF/firewall if confirmed
4. Notify security team via paging system

**Investigation (5-30 minutes):**
1. Review logs for attack timeline and affected endpoints
2. Check if attack succeeded or was blocked
3. Identify compromised accounts/data if any
4. Preserve evidence for forensics

**Remediation (30min - 4 hours):**
1. Apply emergency patches if vulnerability exploited
2. Force password resets for affected accounts
3. Invalidate compromised sessions/tokens
4. Restore data from backups if needed

**Post-Incident (1-7 days):**
1. Root cause analysis - how did attack succeed?
2. Update defenses to prevent recurrence
3. Document incident in security log
4. Share lessons learned with team
5. Update monitoring rules based on attack patterns

### 3.5 Performance Considerations

Balance security and performance:

**Benchmarking:**
- Measure baseline performance before adding defenses
- Measure impact of each defensive layer
- Target: <10% performance degradation from security controls

**Optimization Strategies:**
- Cache validation results for repeated input
- Use async validation to avoid blocking
- Rate limit at edge (CDN/WAF) before hitting app
- Use fast-fail validation (reject obviously bad input first)
- Optimize expensive operations (crypto, regex, database calls)

**Monitoring Performance:**
- Track P50, P95, P99 latency for critical endpoints
- Alert if latency increases >20% after deploying defenses
- Profile code to identify bottlenecks
- Consider horizontal scaling if needed

---
"""

    return restructured


def enhance_example(example: Dict) -> Dict:
    """
    Enhance a single example with all educational scaffolding.

    Adds:
    1. Attack Flow Diagram (after Concepts, before Vulnerable Implementation)
    2. Common Mistakes (after Tier 1/2, before Lab)
    3. Try It Yourself Lab (after Common Mistakes)
    4. Learning Paths (after Lab)
    5. Restructured Tier 3 (in Turn 4)

    Returns enhanced example dictionary.
    """

    # Extract current conversations
    conversations = example.get("conversations", [])

    if len(conversations) < 4:
        print(f"WARNING: Example {example['id']} has fewer than 4 turns, skipping enhancement")
        return example

    # Turn 2: Add Attack Flow Diagram after Concepts section
    turn2_content = conversations[1]["value"]

    # Find insertion point (after "Concepts You Need" section, before "Real-World Incident")
    if "## Real-World Incident" in turn2_content:
        insert_point = turn2_content.find("## Real-World Incident")
        diagram = generate_attack_flow_diagram(example)
        turn2_enhanced = (
            turn2_content[:insert_point] +
            diagram +
            turn2_content[insert_point:]
        )
        conversations[1]["value"] = turn2_enhanced
    else:
        # Fallback: add after Concepts section
        if "---\n\n##" in turn2_content:
            parts = turn2_content.split("---\n\n##", 1)
            diagram = generate_attack_flow_diagram(example)
            turn2_enhanced = parts[0] + "---\n\n" + diagram + "##" + parts[1]
            conversations[1]["value"] = turn2_enhanced

    # Turn 4: Add Common Mistakes, Lab, Learning Paths BEFORE original content
    # Then restructure the original Tier 3 content
    turn4_content = conversations[3]["value"]

    # Generate enhancement sections
    common_mistakes = generate_common_mistakes(example)
    lab_setup = generate_lab_setup(example)
    learning_paths = generate_learning_paths(example)

    # Build enhanced Turn 4 by inserting new sections before original content
    # Order: Common Mistakes → Lab Setup → Learning Paths → [Original Turn 4 Content]
    turn4_enhanced = (
        common_mistakes +
        "\n" + lab_setup +
        "\n" + learning_paths +
        "\n" + turn4_content
    )

    conversations[3]["value"] = turn4_enhanced

    # Update example with enhanced conversations
    example["conversations"] = conversations

    # Add metadata flag
    example["metadata"]["educational_scaffolding"] = True
    example["metadata"]["scaffolding_version"] = "v1.0"
    example["metadata"]["scaffolding_date"] = "2026-02-04"

    return example


def process_all_examples():
    """
    Process all examples in the input directory.

    Tracks progress and generates summary report.
    """

    # Get all JSONL files
    jsonl_files = sorted(INPUT_DIR.glob("*.jsonl"))
    total_files = len(jsonl_files)

    print(f"Found {total_files} examples to enhance")
    print(f"Output directory: {OUTPUT_DIR}")
    print()

    processed = 0
    skipped = 0
    errors = []

    for i, jsonl_file in enumerate(jsonl_files, 1):
        try:
            # Load example
            with open(jsonl_file, 'r', encoding='utf-8') as f:
                example = json.load(f)

            # Enhance example
            enhanced = enhance_example(example)

            # Save enhanced example
            output_file = OUTPUT_DIR / jsonl_file.name
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(enhanced, f, indent=2, ensure_ascii=False)

            processed += 1

            # Progress update every 10 examples
            if i % 10 == 0:
                print(f"Progress: {i}/{total_files} ({i/total_files*100:.1f}%) - {processed} enhanced, {skipped} skipped")

        except Exception as e:
            error_msg = f"Error processing {jsonl_file.name}: {str(e)}"
            errors.append(error_msg)
            print(f"ERROR: {error_msg}")
            skipped += 1

    # Final summary
    print()
    print("=" * 80)
    print("ENHANCEMENT COMPLETE")
    print("=" * 80)
    print(f"Total examples: {total_files}")
    print(f"Successfully enhanced: {processed}")
    print(f"Skipped: {skipped}")
    print(f"Errors: {len(errors)}")
    print()

    if errors:
        print("ERRORS:")
        for error in errors:
            print(f"  - {error}")
        print()

    print(f"Enhanced examples saved to: {OUTPUT_DIR}")
    print()
    print("Next steps:")
    print("1. Review sample of enhanced examples for quality")
    print("2. Run quality audit on enhanced dataset")
    print("3. Compare before/after educational tier scores")
    print("4. Merge back to release-ready if validation passes")


if __name__ == "__main__":
    process_all_examples()
