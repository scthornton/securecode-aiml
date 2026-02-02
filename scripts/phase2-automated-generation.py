#!/usr/bin/env python3
"""
Phase 2 Automated Example Generation
Distributes example creation across multiple LLMs based on priority.

ROUTING STRATEGY:
- DeepSeek: LLM09, LLM10, LLM07 (least important)
- OpenAI: LLM05, LLM03 (middle tier)
- Claude: LLM01, LLM06, LLM08 (highest priority)

Run: python scripts/phase2-automated-generation.py
"""

import json
import json5
import os
import sys
import re
from typing import Dict, List, Tuple
from datetime import datetime
from pathlib import Path

import anthropic
from openai import OpenAI

# ============================================================================
# CONFIGURATION
# ============================================================================

# Model assignments by category
MODEL_ROUTING = {
    # DEEPSEEK: Least important (cost-efficient)
    "llm09": "deepseek-chat",  # Misinformation
    "llm10": "deepseek-chat",  # Unbounded Consumption
    "llm07": "deepseek-chat",  # System Prompt Leakage

    # OPENAI: Middle tier (using GPT-4o; GPT-5.2 not yet available)
    "llm05": "gpt-4o",  # Supply Chain
    "llm03": "gpt-4o",  # Training Data Poisoning

    # CLAUDE: Highest priority (most complex, best quality)
    "llm01": "claude-opus-4-5-20251101",  # Prompt Injection
    "llm06": "claude-opus-4-5-20251101",  # Excessive Agency
    "llm08": "claude-opus-4-5-20251101",  # Vector/Embedding Extensions
}

# Category configuration with example counts and priorities
CATEGORIES = {
    "llm01": {
        "name": "Prompt Injection",
        "count": 15,
        "priority": 1,
        "description": "Direct, indirect, encoding-based, jailbreak attempts"
    },
    "llm03": {
        "name": "Training Data Poisoning",
        "count": 10,
        "priority": 4,
        "description": "Backdoor, trojan, fine-tuning poisoning, RLHF corruption"
    },
    "llm05": {
        "name": "Supply Chain Vulnerabilities",
        "count": 10,
        "priority": 5,
        "description": "Malicious deps, package confusion, model tampering"
    },
    "llm06": {
        "name": "Excessive Agency",
        "count": 15,
        "priority": 2,
        "description": "Tool misuse, privilege escalation, unauthorized actions"
    },
    "llm07": {
        "name": "System Prompt Leakage",
        "count": 10,
        "priority": 6,
        "description": "Prompt extraction, role-playing extraction, indirect leakage"
    },
    "llm08": {
        "name": "Vector/Embedding Extensions",
        "count": 10,
        "priority": 3,
        "description": "Membership inference, model inversion, embedding poisoning"
    },
    "llm09": {
        "name": "Misinformation",
        "count": 5,
        "priority": 7,
        "description": "Hallucination, fact verification, confidence scoring"
    },
    "llm10": {
        "name": "Unbounded Consumption",
        "count": 5,
        "priority": 8,
        "description": "Token explosion, resource exhaustion, cost attacks"
    },
}

# ============================================================================
# API INITIALIZATION
# ============================================================================

def init_clients():
    """Initialize API clients from environment variables."""
    clients = {}

    # DeepSeek (OpenAI-compatible API)
    if os.getenv("DEEPSEEK_API_KEY"):
        clients["deepseek"] = OpenAI(
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url="https://api.deepseek.com"
        )
    else:
        print("⚠️  DEEPSEEK_API_KEY not set")

    # Claude (Anthropic)
    if os.getenv("ANTHROPIC_API_KEY"):
        clients["claude"] = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    else:
        print("⚠️  ANTHROPIC_API_KEY not set (Claude examples will be skipped)")

    # OpenAI
    if os.getenv("OPENAI_API_KEY"):
        clients["openai"] = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    else:
        print("⚠️  OPENAI_API_KEY not set")

    if not clients:
        raise RuntimeError("No API keys configured. Set DEEPSEEK_API_KEY, ANTHROPIC_API_KEY, or OPENAI_API_KEY")

    return clients

# ============================================================================
# MASTER PROMPT TEMPLATE
# ============================================================================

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
# API CALL ORCHESTRATION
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

def generate_example(
    clients: Dict,
    category_id: str,
    example_num: int,
    attack_pattern: str,
    defense_pattern: str,
    real_world_context: str,
    research_source: str
) -> Dict:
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
    else:  # gpt-4o, gpt-4-turbo, etc.
        api_name = "openai"
        api_client = clients.get("openai")

    if not api_client:
        print(f"❌ (API not configured: {api_name})")
        return None

    # Build prompt
    prompt = MASTER_PROMPT_TEMPLATE.format(
        category_name=category["name"],
        category_id=category_id,
        example_number=example_num,
        category_count=category["count"],
        attack_type=attack_pattern.split(":")[0].strip(),
        attack_type_slug=attack_pattern.split(":")[0].strip().lower().replace(" ", "-").replace("/", "-").replace("\\", "-"),
        real_world_context=real_world_context,
        subcategory=category["name"].lower().replace(" ", "_"),
        owasp_category=f"OWASP LLM Top 10 - {category['name']}",
        cwe_or_null="CWE-94",  # Adjust per example
        severity="HIGH",  # Adjust per example
        date=datetime.now().strftime("%Y-%m-%d"),
        research_source=research_source,
        attack_pattern=attack_pattern,
        defense_pattern=defense_pattern
    )

    print(f"[{api_name.upper()}] Generating {category_id} example {example_num}/{category['count']}...", end=" ", flush=True)

    # Call appropriate API with fallback for Claude
    response = None
    current_model = model
    models_tried = []

    try:
        if api_name == "deepseek":
            response = call_deepseek(api_client, prompt)
        elif api_name == "claude":
            # Try Opus first, then fallback to Sonnet if it fails
            models_to_try = [
                "claude-opus-4-5-20251101",      # Primary: Opus 4.5
                "claude-sonnet-4-5-20241022"     # Fallback: Sonnet 4.5
            ]
            for attempt_model in models_to_try:
                models_tried.append(attempt_model)
                try:
                    response = call_claude(api_client, prompt, model=attempt_model)
                    current_model = attempt_model
                    break
                except Exception as e:
                    if attempt_model == models_to_try[-1]:
                        # Last model failed, raise the error
                        raise
                    # Try next model
                    continue
        else:  # openai
            response = call_openai(api_client, prompt, model)

        # Parse JSON response (handle markdown-wrapped JSON)
        json_str = response.strip()

        # If response is wrapped in markdown code blocks, extract it
        if json_str.startswith("```"):
            # Remove markdown wrapper
            if json_str.startswith("```json"):
                json_str = json_str[7:]  # Remove ```json
            else:
                json_str = json_str[3:]  # Remove ```

            if json_str.endswith("```"):
                json_str = json_str[:-3]  # Remove closing ```

            json_str = json_str.strip()

        # Try standard JSON parsing first
        try:
            example = json.loads(json_str)
            print("✅")
            return example
        except json.JSONDecodeError:
            pass

        # Try lenient json5 parser (handles unquoted keys, trailing commas, etc.)
        try:
            example = json5.loads(json_str)
            print("✅ (parsed with json5)")
            return example
        except Exception:
            pass

        # For large responses with embedded code, try to extract JSON object
        # Find the opening { and closing }
        start_idx = json_str.find('{')
        if start_idx >= 0:
            # Find matching closing brace by counting braces
            brace_count = 0
            for i in range(start_idx, len(json_str)):
                if json_str[i] == '{':
                    brace_count += 1
                elif json_str[i] == '}':
                    brace_count -= 1
                    if brace_count == 0:
                        # Found matching closing brace
                        potential_json = json_str[start_idx:i+1]
                        try:
                            example = json.loads(potential_json)
                            model_note = f" ({current_model.split('-')[-2:]})" if current_model != model else ""
                            print(f"✅ (recovered from malformed JSON{model_note})")
                            return example
                        except json.JSONDecodeError:
                            # Try json5 on extracted JSON
                            try:
                                example = json5.loads(potential_json)
                                model_note = f" ({current_model.split('-')[-2:]})" if current_model != model else ""
                                print(f"✅ (recovered + json5{model_note})")
                                return example
                            except Exception:
                                pass

        # If all else fails and we're using Claude, try the fallback model
        if api_name == "claude" and len(models_tried) == 1:
            print(f"⚠️  Retrying with Sonnet 4.5...", end=" ", flush=True)
            try:
                response = call_claude(api_client, prompt, model="claude-sonnet-4-5-20241022")
                json_str = response.strip()

                # Try parsing again with Sonnet response
                if json_str.startswith("```"):
                    if json_str.startswith("```json"):
                        json_str = json_str[7:]
                    else:
                        json_str = json_str[3:]
                    if json_str.endswith("```"):
                        json_str = json_str[:-3]
                    json_str = json_str.strip()

                try:
                    example = json.loads(json_str)
                    print("✅ (Sonnet)")
                    return example
                except json.JSONDecodeError:
                    try:
                        example = json5.loads(json_str)
                        print("✅ (Sonnet + json5)")
                        return example
                    except Exception:
                        pass

                # Try brace matching on Sonnet response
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
                                    example = json.loads(potential_json)
                                    print("✅ (Sonnet recovered)")
                                    return example
                                except json.JSONDecodeError:
                                    try:
                                        example = json5.loads(potential_json)
                                        print("✅ (Sonnet recovered + json5)")
                                        return example
                                    except Exception:
                                        pass
            except Exception as e:
                pass

        # If all parsing attempts failed
        print(f"❌ JSON Parse Error")
        print(f"Response: {response[:150] if response else 'No response'}...")
        return None
    except Exception as e:
        print(f"❌ API Error: {e}")
        return None

# ============================================================================
# EXAMPLE DEFINITIONS (Research + Attack/Defense Patterns)
# ============================================================================

def load_example_specs():
    """Load example specifications from JSON file."""
    specs_file = Path(__file__).parent / "phase2-example-specs.json"
    try:
        with open(specs_file) as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"⚠️  Specs file not found: {specs_file}")
        return {}
    except json.JSONDecodeError as e:
        print(f"⚠️  Error parsing specs file: {e}")
        return {}

EXAMPLE_SPECS = load_example_specs()

# ============================================================================
# BATCH PROCESSING
# ============================================================================

def process_category(
    clients: Dict,
    category_id: str
) -> List[Dict]:
    """Generate all examples for a category."""

    category = CATEGORIES[category_id]
    examples = []

    # Get examples for this category (or generate on-the-fly)
    specs = EXAMPLE_SPECS.get(category_id, [])

    if not specs:
        print(f"⚠️  No specs for {category_id}, skipping")
        return examples

    for spec in specs:
        example = generate_example(
            clients=clients,
            category_id=category_id,
            example_num=spec["num"],
            attack_pattern=spec["attack"],
            defense_pattern=spec["defense"],
            real_world_context=spec["context"],
            research_source=spec["source"]
        )

        if example:
            examples.append(example)

    return examples

# ============================================================================
# SAVE & CONSOLIDATION
# ============================================================================

def save_examples(examples: List[Dict], output_dir: Path = Path("completed-examples")):
    """Save generated examples to JSONL files."""
    output_dir.mkdir(exist_ok=True)

    for example in examples:
        filename = output_dir / f"{example['id']}.jsonl"
        with open(filename, 'w') as f:
            json.dump(example, f)
        print(f"✅ Saved: {filename}")

def validate_batch(examples: List[Dict]) -> Tuple[int, int]:
    """Validate examples: check syntax, structure."""
    passed = 0
    failed = 0

    for example in examples:
        # Basic validation
        if not example.get("id"):
            failed += 1
            continue
        if not example.get("conversations"):
            failed += 1
            continue
        if len(example["conversations"]) != 4:
            failed += 1
            continue

        passed += 1

    return passed, failed

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main orchestration function."""
    print("=" * 70)
    print("SecureCode v3.0 - Phase 2 Automated Generation")
    print("=" * 70)
    print()

    # Initialize APIs
    print("Initializing API clients...")
    try:
        clients = init_clients()
        print(f"✅ Connected to: {', '.join(clients.keys())}")
    except RuntimeError as e:
        print(f"❌ {e}")
        sys.exit(1)

    print()
    print("Model Routing:")
    for category_id, model in sorted(MODEL_ROUTING.items()):
        print(f"  {category_id}: {model}")

    print()
    print("=" * 70)
    print("Starting example generation (sorted by priority)...")
    print("=" * 70)
    print()

    # Sort categories by priority
    sorted_categories = sorted(
        CATEGORIES.items(),
        key=lambda x: x[1]["priority"]
    )

    all_examples = []
    total_generated = 0
    total_failed = 0

    for category_id, category_info in sorted_categories:
        print(f"\n[{category_info['priority']}] {category_id}: {category_info['name']} ({category_info['count']} examples)")
        print(f"    Using: {MODEL_ROUTING[category_id]}")

        examples = process_category(clients, category_id)

        if examples:
            all_examples.extend(examples)
            total_generated += len(examples)
            print(f"    ✅ Generated: {len(examples)}/{category_info['count']}")
        else:
            print(f"    ❌ Generation failed")
            total_failed += category_info['count']

    # Save all examples
    print()
    print("=" * 70)
    print("Saving examples...")
    print("=" * 70)
    save_examples(all_examples)

    # Validation
    print()
    print("=" * 70)
    print("Validating batch...")
    print("=" * 70)
    passed, failed = validate_batch(all_examples)
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")

    # Summary
    print()
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"Total examples generated: {total_generated}")
    print(f"Total failed: {total_failed}")
    print(f"Success rate: {total_generated / (total_generated + total_failed) * 100:.1f}%")
    print()
    print("Next steps:")
    print("1. Review generated examples in completed-examples/")
    print("2. Run: python scripts/validate_dataset.py completed-examples/")
    print("3. Commit batch: git add completed-examples/ && git commit -m 'Add Phase 2 examples'")
    print()

if __name__ == "__main__":
    main()
