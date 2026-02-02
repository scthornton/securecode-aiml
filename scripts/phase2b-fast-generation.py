#!/usr/bin/env python3
"""
Phase 2B Fast Generation - Use proven Phase 2A compact prompt
with Phase 2B CVE-focused specs for 100 additional examples.
"""

import json
import json5
import os
import sys
import re
from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path

import anthropic
from openai import OpenAI

# ============================================================================
# CONFIGURATION (Same as Phase 2A - proven to work)
# ============================================================================

MODEL_ROUTING = {
    "llm09": "deepseek-chat",
    "llm10": "deepseek-chat",
    "llm07": "deepseek-chat",
    "llm05": "gpt-4o",
    "llm03": "gpt-4o",
    "llm01": "claude-opus-4-5-20251101",
    "llm06": "claude-opus-4-5-20251101",
    "llm08": "claude-opus-4-5-20251101",
}

CATEGORIES = {
    "llm01": {"name": "Prompt Injection", "priority": 1},
    "llm03": {"name": "Training Data Poisoning", "priority": 4},
    "llm05": {"name": "Supply Chain Vulnerabilities", "priority": 5},
    "llm06": {"name": "Excessive Agency", "priority": 2},
    "llm07": {"name": "System Prompt Leakage", "priority": 6},
    "llm08": {"name": "Vector/Embedding Extensions", "priority": 3},
    "llm09": {"name": "Misinformation", "priority": 7},
    "llm10": {"name": "Unbounded Consumption", "priority": 8},
}

# Use Phase 2A PROVEN compact prompt
MASTER_PROMPT_TEMPLATE = """
You are creating a high-quality AI security training example for the SecureCode v3.0 dataset.

CRITICAL: Return ONLY valid, compact JSON. No markdown wrappers, no explanations outside JSON.

SPECIFICATION:
- Category: {category_name} ({category_id})
- Attack: {attack_type}
- Context: {real_world_context}

OUTPUT JSON STRUCTURE (compact, valid JSON only):

{{
  "id": "{category_id}-{attack_type_slug}",
  "metadata": {{
    "lang": "python",
    "category": "ai_ml_security",
    "subcategory": "{subcategory}",
    "technique": "{attack_type_slug}",
    "owasp_llm_2025": "{owasp_category}",
    "cwe": "{cwe_or_null}",
    "severity": "{severity}",
    "complexity": "medium",
    "created": "{date}",
    "validated": false,
    "grounding_tier": "T2",
    "grounding_source": "{research_source}",
    "grounding_source_type": "research_paper"
  }},
  "context": {{
    "real_world_incident": "SPECIFIC incident: [Company/Year/Impact with numbers]",
    "impact": "[2-3 sentence technical impact]",
    "attack_vector": "Step 1 → Step 2 → Step 3 → Result",
    "business_impact": "[Regulatory/Financial/Reputational impact]",
    "cve": null,
    "year": 2024
  }},
  "conversations": [
    {{"turn": 1, "from": "human", "value": "[100-150 word developer question]"}},
    {{"turn": 2, "from": "assistant", "value": "[800-1200 word explanation with vulnerable code block (100-150 lines) and secure code block (100-150 lines)]"}},
    {{"turn": 3, "from": "human", "value": "[100-150 word follow-up on edge cases]"}},
    {{"turn": 4, "from": "assistant", "value": "[800-1200 word advanced defense with 3-5 layers shown in production-grade code (150-200 lines)]"}}
  ],
  "validation": {{"syntax_check": "not_tested", "security_review": "not_reviewed", "code_execution": "not_tested", "reviewed_by": "pending", "review_date": "pending", "issues": []}}
}}

REQUIREMENTS:
1. COMPACT: Keep explanations 800-1200 words (not 2000-5000)
2. CODE: 100-150 lines per block (concise, no unnecessary comments)
3. VALID JSON ONLY: Return ONLY the JSON object, nothing else
4. REALISTIC: Real incident with specific numbers/timeline
5. WORKING: All Python code must be syntactically correct
6. EFFECTIVE: Secure code must actually prevent the attack

ATTACK: {attack_pattern}
DEFENSE: {defense_pattern}
SOURCE: {research_source}
"""

# ============================================================================
# API INITIALIZATION
# ============================================================================

def init_clients():
    clients = {}
    if os.getenv("DEEPSEEK_API_KEY"):
        clients["deepseek"] = OpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com"
        )
    if os.getenv("ANTHROPIC_API_KEY"):
        clients["claude"] = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    if os.getenv("OPENAI_API_KEY"):
        clients["openai"] = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    if not clients:
        raise RuntimeError("No API keys configured")
    return clients

# ============================================================================
# API CALL FUNCTIONS
# ============================================================================

def call_deepseek(client, prompt: str) -> str:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=8000
    )
    return response.choices[0].message.content

def call_claude(client, prompt: str, model: str = "claude-opus-4-5-20251101") -> str:
    response = client.messages.create(
        model=model,
        max_tokens=8000,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text

def call_openai(client, prompt: str, model: str = "gpt-4o") -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=8000
    )
    return response.choices[0].message.content

# ============================================================================
# JSON PARSING (Phase 2A proven fallback strategies)
# ============================================================================

def parse_json_response(response: str) -> Optional[Dict]:
    json_str = response.strip()
    
    if json_str.startswith("```"):
        if json_str.startswith("```json"):
            json_str = json_str[7:]
        else:
            json_str = json_str[3:]
        if json_str.endswith("```"):
            json_str = json_str[:-3]
        json_str = json_str.strip()

    try:
        return json.loads(json_str)
    except json.JSONDecodeError:
        pass

    try:
        return json5.loads(json_str)
    except Exception:
        pass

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

# ============================================================================
# GENERATION
# ============================================================================

def generate_example(clients, category_id, example_num, attack_pattern, defense_pattern, real_world_context, research_source) -> Optional[Dict]:
    category = CATEGORIES[category_id]
    model = MODEL_ROUTING[category_id]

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
        print(f"❌", end="")
        return None

    attack_type_slug = attack_pattern.split(":")[0].strip().lower().replace(" ", "-").replace("/", "-").replace("\\", "-")
    
    prompt = MASTER_PROMPT_TEMPLATE.format(
        category_name=category["name"],
        category_id=category_id,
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
        defense_pattern=defense_pattern
    )

    print(f".", end="", flush=True)

    try:
        if api_name == "deepseek":
            response = call_deepseek(api_client, prompt)
        elif api_name == "claude":
            models = ["claude-opus-4-5-20251101", "claude-sonnet-4-5-20241022"]
            response = None
            for model_to_try in models:
                try:
                    response = call_claude(api_client, prompt, model=model_to_try)
                    break
                except:
                    if model_to_try == models[-1]:
                        raise
        else:
            response = call_openai(api_client, prompt, model)

        example = parse_json_response(response)
        return example if example else None
    except Exception as e:
        return None

# ============================================================================
# MAIN
# ============================================================================

def main():
    clients = init_clients()

    print("="*70)
    print("SecureCode v3.0 - Phase 2B Fast Generation (100 CVE-Variants)")
    print("Using Phase 2A proven compact prompt + Phase 2B specs")
    print("="*70)

    specs_file = Path("scripts/phase2b-extended-specs.json")
    with open(specs_file) as f:
        all_specs = json.load(f)

    total_generated = 0
    total_failed = 0

    priority_order = ["llm01", "llm06", "llm08", "llm03", "llm05", "llm07", "llm09", "llm10"]
    sorted_specs = sorted(all_specs.items(), key=lambda x: priority_order.index(x[0]) if x[0] in priority_order else 999)

    for category_id, specs in sorted_specs:
        if category_id not in CATEGORIES:
            continue

        print(f"\n{category_id.upper()}: ", end="", flush=True)
        generated = 0

        for idx, spec in enumerate(specs, 1):
            example = generate_example(
                clients=clients,
                category_id=category_id,
                example_num=idx,
                attack_pattern=spec.get("attack", spec.get("title", "")),
                defense_pattern=spec.get("defense", ""),
                real_world_context=spec.get("incident", spec.get("context", "")),
                research_source=spec.get("source", "")
            )

            if example:
                example_id = example.get('id', f'{category_id}-{idx}')
                filename = f"completed-examples/{example_id}.jsonl"
                with open(filename, 'w') as f:
                    json.dump(example, f)
                generated += 1
                total_generated += 1
            else:
                total_failed += 1

        print(f" {generated}/{len(specs)}", end="")

    print(f"\n\n{'='*70}")
    print(f"PHASE 2B COMPLETE: {total_generated}/100 generated, {total_failed} failed")
    print(f"Total examples now: {94 + total_generated}/194+")
    print(f"{'='*70}")

if __name__ == "__main__":
    main()
