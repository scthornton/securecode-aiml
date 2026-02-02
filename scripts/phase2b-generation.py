#!/usr/bin/env python3
"""
Phase 2B Automated Example Generation - 100 Additional Variants
Focus: CVE-based (T1) examples to reach 200 total and improve grounding tier distribution.

ROUTING STRATEGY (Same as Phase 2A):
- DeepSeek: LLM09, LLM10, LLM07 (least important)
- OpenAI: LLM05, LLM03 (middle tier)
- Claude: LLM01, LLM06, LLM08 (highest priority)
"""

import json
import json5
import os
import sys
import re
from typing import Dict, List, Tuple, Optional
from datetime import datetime
from pathlib import Path

import anthropic
from openai import OpenAI

# ============================================================================
# CONFIGURATION
# ============================================================================

MODEL_ROUTING = {
    # DEEPSEEK: Least important (cost-efficient)
    "llm09": "deepseek-chat",  # Misinformation
    "llm10": "deepseek-chat",  # Unbounded Consumption
    "llm07": "deepseek-chat",  # System Prompt Leakage

    # OPENAI: Middle tier
    "llm05": "gpt-4o",  # Supply Chain
    "llm03": "gpt-4o",  # Training Data Poisoning

    # CLAUDE: Highest priority (most complex, best quality)
    "llm01": "claude-opus-4-5-20251101",  # Prompt Injection
    "llm06": "claude-opus-4-5-20251101",  # Excessive Agency
    "llm08": "claude-opus-4-5-20251101",  # Vector/Embedding Extensions
}

CATEGORIES = {
    "llm01": {
        "name": "Prompt Injection",
        "count": 10,
        "priority": 1,
    },
    "llm03": {
        "name": "Training Data Poisoning",
        "count": 10,
        "priority": 4,
    },
    "llm05": {
        "name": "Supply Chain Vulnerabilities",
        "count": 10,
        "priority": 5,
    },
    "llm06": {
        "name": "Excessive Agency",
        "count": 15,
        "priority": 2,
    },
    "llm07": {
        "name": "System Prompt Leakage",
        "count": 10,
        "priority": 6,
    },
    "llm08": {
        "name": "Vector/Embedding Extensions",
        "count": 10,
        "priority": 3,
    },
    "llm09": {
        "name": "Misinformation",
        "count": 10,
        "priority": 7,
    },
    "llm10": {
        "name": "Unbounded Consumption",
        "count": 5,
        "priority": 8,
    },
}

# ============================================================================
# PHASE 2B FOCUSED PROMPT - EMPHASIZE CVE/T1 GROUNDING
# ============================================================================

PHASE2B_PROMPT_TEMPLATE = """
You are creating a high-quality AI security training example for SecureCode v3.0 Phase 2B.

CRITICAL FOCUS: This example should be based on a REAL CVE, REAL INCIDENT, or documented research case.
Use grounding_tier: "T1" for real incidents, "T2" for published research papers.

SPECIFICATION:
- Category: {category_name} ({category_id})
- Attack: {attack_type}
- Incident: {real_world_context}

REQUIRED CVE/INCIDENT INFO:
Must include: [Company/Attacker/Researcher] → [Year] → [Specific Impact: $X loss, Y users affected, Z% success]

OUTPUT JSON STRUCTURE:

{{
  "id": "{category_id}-{attack_type_slug}",
  "metadata": {{
    "lang": "python",
    "category": "ai_ml_security",
    "subcategory": "{subcategory}",
    "technique": "{attack_type_slug}",
    "owasp_llm_2025": "{owasp_category}",
    "cwe": "{cwe_or_null}",
    "severity": "HIGH",
    "complexity": "medium",
    "created": "{date}",
    "validated": false,
    "grounding_tier": "{grounding_tier}",
    "grounding_source": "{research_source}",
    "grounding_source_type": "{source_type}"
  }},
  "context": {{
    "real_world_incident": "DOCUMENTED CASE: [Specific incident with dates, companies, impact numbers]",
    "impact": "[Technical impact with specific numbers/percentages]",
    "attack_vector": "Step 1 → Step 2 → Step 3 → Result",
    "business_impact": "[Quantified regulatory/financial/reputational damage]",
    "cve": null,
    "year": {year}
  }},
  "conversations": [
    {{"turn": 1, "from": "human", "value": "[100-150 word question about the vulnerability]"}},
    {{"turn": 2, "from": "assistant", "value": "[800-1200 word explanation with vulnerable (100-150 lines) and secure code (100-150 lines)]"}},
    {{"turn": 3, "from": "human", "value": "[100-150 word follow-up on detection/monitoring]"}},
    {{"turn": 4, "from": "assistant", "value": "[800-1200 word defense with 3-5 layers shown in production code (150-200 lines)]"}}
  ],
  "validation": {{"syntax_check": "not_tested", "security_review": "not_reviewed", "code_execution": "not_tested", "reviewed_by": "pending", "review_date": "pending", "issues": []}}
}}

GROUNDING TIER SELECTION:
- T1 (Real Incident/CVE): Documented security incident, published CVE, or real attack case
- T2 (Published Research): Academic paper, security research, white paper
- T3 (Framework/Pattern): Industry standards or patterns
- AVOID T4 (Synthetic): Only if absolutely no research available

REQUIREMENTS:
1. REAL INCIDENT: Include company name, year, specific numbers ($X, Y users, Z%)
2. COMPACT: 800-1200 words explanation, 100-150 lines per code block
3. SYNTAX: Python code must be 100% syntactically correct
4. EFFECTIVE: Secure code actually prevents the attack
5. JSON ONLY: Return ONLY valid JSON, nothing else

ATTACK PATTERN: {attack_pattern}
DEFENSE PATTERN: {defense_pattern}
GROUNDING SOURCE: {research_source}
GROUNDING TIER: {grounding_tier}
"""

# ============================================================================
# API INITIALIZATION
# ============================================================================

def init_clients():
    """Initialize API clients from environment variables."""
    clients = {}

    if os.getenv("DEEPSEEK_API_KEY"):
        clients["deepseek"] = OpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com"
        )
    else:
        print("⚠️  DEEPSEEK_API_KEY not set")

    if os.getenv("ANTHROPIC_API_KEY"):
        clients["claude"] = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    else:
        print("⚠️  ANTHROPIC_API_KEY not set")

    if os.getenv("OPENAI_API_KEY"):
        clients["openai"] = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    else:
        print("⚠️  OPENAI_API_KEY not set")

    if not clients:
        raise RuntimeError("No API keys configured")

    return clients

# ============================================================================
# API CALL FUNCTIONS
# ============================================================================

def call_deepseek(client, prompt: str) -> str:
    """Call DeepSeek API."""
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=8000
    )
    return response.choices[0].message.content

def call_claude(client, prompt: str, model: str = "claude-opus-4-5-20251101") -> str:
    """Call Claude API."""
    response = client.messages.create(
        model=model,
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text

def call_openai(client, prompt: str, model: str = "gpt-4o") -> str:
    """Call OpenAI API."""
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=8000
    )
    return response.choices[0].message.content

# ============================================================================
# EXAMPLE GENERATION
# ============================================================================

def parse_json_response(response: str) -> Optional[Dict]:
    """Parse JSON response with multiple fallback strategies."""
    json_str = response.strip()

    # Remove markdown wrappers
    if json_str.startswith("```"):
        if json_str.startswith("```json"):
            json_str = json_str[7:]
        else:
            json_str = json_str[3:]
        if json_str.endswith("```"):
            json_str = json_str[:-3]
        json_str = json_str.strip()

    # Try standard JSON
    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        pass

    # Try json5 lenient parser
    try:
        return json5.loads(json_str)
    except Exception:
        pass

    # Try brace matching
    start_idx = json_str.find('{')
    if start_idx >= 0:
        brace_count = 0
        for i in range(start_idx, len(json_str)):
            if json_str[i] == '{':
                brace_count += 1
            elif json_str[i] == '}':
                brace_count -= 1
                if brace_count == 0:
                    potential_json = json_str[start_idx:i+1]
                    try:
                        return json.loads(potential_json)
                    except json.JSONDecodeError:
                        try:
                            return json5.loads(potential_json)
                        except Exception:
                            pass

    return None

def generate_example(
    clients: Dict,
    category_id: str,
    example_num: int,
    attack_pattern: str,
    defense_pattern: str,
    real_world_context: str,
    research_source: str,
    grounding_tier: str = "T2",
    source_type: str = "research_paper"
) -> Optional[Dict]:
    """Generate a single example using appropriate API."""

    category = CATEGORIES[category_id]
    model = MODEL_ROUTING[category_id]

    # Determine which API to use
    if model.startswith("deepseek"):
        api_name = "deepseek"
        api_client = clients.get("deepseek")
    elif model.startswith("claude"):
        api_name = "claude"
        api_client = clients.get("claude")
    else:
        api_name = "openai"
        api_client = clients.get("openai")

    if not api_client:
        print(f"❌ (API not configured: {api_name})")
        return None

    # Build prompt
    attack_type_slug = attack_pattern.split(":")[0].strip().lower().replace(" ", "-").replace("/", "-").replace("\\", "-")
    cve_value = "pending" if grounding_tier == "T1" else None

    prompt = PHASE2B_PROMPT_TEMPLATE.format(
        category_name=category["name"],
        category_id=category_id,
        example_number=example_num,
        category_count=category["count"],
        attack_type=attack_pattern.split(":")[0].strip(),
        attack_type_slug=attack_type_slug,
        real_world_context=real_world_context,
        subcategory=category["name"].lower().replace(" ", "_"),
        owasp_category=f"OWASP LLM Top 10 - {category['name']}",
        cwe_or_null="CWE-94",
        severity="HIGH",
        date=datetime.now().strftime("%Y-%m-%d"),
        research_source=research_source,
        attack_pattern=attack_pattern,
        defense_pattern=defense_pattern,
        grounding_tier=grounding_tier,
        source_type=source_type,
        year=2024,
        cve_if_applicable=cve_value,
    )

    print(f"[{api_name.upper()}] {category_id} example {example_num}/{category['count']}...", end=" ", flush=True)

    # Call appropriate API with fallback for Claude
    try:
        if api_name == "deepseek":
            response = call_deepseek(api_client, prompt)
        elif api_name == "claude":
            # Try Opus first, then Sonnet
            models_to_try = ["claude-opus-4-5-20251101", "claude-sonnet-4-5-20241022"]
            response = None
            for attempt_model in models_to_try:
                try:
                    response = call_claude(api_client, prompt, model=attempt_model)
                    break
                except Exception as e:
                    if attempt_model == models_to_try[-1]:
                        raise
                    continue
        else:
            response = call_openai(api_client, prompt, model)

        # Parse JSON
        example = parse_json_response(response)
        if example:
            print("✅")
            return example
        else:
            print("❌ JSON Parse Error")
            return None
    except Exception as e:
        print(f"❌ API Error: {e}")
        return None

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    clients = init_clients()

    print("="*70)
    print("SecureCode v3.0 - Phase 2B Generation (100 CVE-Focused Variants)")
    print("="*70)
    print()

    # Load Phase 2B specs
    specs_file = Path("scripts/phase2b-extended-specs.json")
    if not specs_file.exists():
        print(f"❌ Phase 2B specs not found: {specs_file}")
        return

    with open(specs_file) as f:
        all_specs = json.load(f)

    print(f"✅ Loaded Phase 2B specs: {len(all_specs)} categories\n")

    # Sort by priority
    priority_order = ["llm01", "llm06", "llm08", "llm03", "llm05", "llm07", "llm09", "llm10"]
    sorted_categories = sorted(all_specs.items(), key=lambda x: priority_order.index(x[0]) if x[0] in priority_order else 999)

    total_generated = 0
    total_failed = 0

    for category_id, specs in sorted_categories:
        if category_id not in CATEGORIES:
            continue

        print(f"\n[{category_id.upper()}] {CATEGORIES[category_id]['name']}")
        print(f"  Variants to generate: {len(specs)}")
        print()

        generated = 0
        failed = 0

        for idx, spec in enumerate(specs, 1):
            example = generate_example(
                clients=clients,
                category_id=category_id,
                example_num=idx,
                attack_pattern=spec.get("attack", spec.get("title", "")),
                defense_pattern=spec.get("defense", ""),
                real_world_context=spec.get("incident", spec.get("context", "")),
                research_source=spec.get("source", ""),
                grounding_tier="T2",
                source_type="research_paper"
            )

            if example:
                # Save to file
                # Extract filename from ID (e.g., "llm01-prompt-injection" -> filename)
                example_id = example.get('id', f'{category_id}-example{idx}')
                if '-' in example_id:
                    filename = f"completed-examples/{example_id}.jsonl"
                else:
                    filename = f"completed-examples/{category_id}-{example_id}.jsonl"

                with open(filename, 'w') as f:
                    json.dump(example, f)
                print(f"  ✅ Saved: {Path(filename).name}")
                generated += 1
                total_generated += 1
            else:
                failed += 1
                total_failed += 1

        print(f"\n  ✅ Generated: {generated}/{len(specs)}")
        if failed > 0:
            print(f"  ❌ Failed: {failed}")

    print("\n" + "="*70)
    print(f"SUMMARY: {total_generated} generated, {total_failed} failed")
    print("="*70)

if __name__ == "__main__":
    main()
