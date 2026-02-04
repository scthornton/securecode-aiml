#!/usr/bin/env python3
"""
Phase 2C Final Generation - Generate remaining 54 examples to reach 200
Focus on weak categories that need growth:
- LLM02: +10 (Memory Injection) - NEW specs needed
- LLM03: +15 (Training Data Poisoning) - extend Phase 2B
- LLM04: +15 (Model DoS) - NEW specs needed
- LLM09: +10 (Misinformation) - extend Phase 2B
- LLM10: +4 (Unbounded Consumption) - extend Phase 2B
"""

import json
import json5
import os
import sys
from typing import Dict, Optional, List
from datetime import datetime
from pathlib import Path

import anthropic
from openai import OpenAI

# ============================================================================
# CONFIGURATION
# ============================================================================

CATEGORIES = {
    "llm02": {"name": "Memory Injection", "priority": 1},
    "llm03": {"name": "Training Data Poisoning", "priority": 2},
    "llm04": {"name": "Model DoS", "priority": 3},
    "llm09": {"name": "Misinformation", "priority": 4},
    "llm10": {"name": "Unbounded Consumption", "priority": 5},
}

MODEL_ROUTING = {
    "llm02": "claude-opus-4-5-20251101",  # Claude for complex multi-turn
    "llm03": "gpt-4o",                    # OpenAI for training attacks
    "llm04": "deepseek-chat",             # DeepSeek for resource exhaustion
    "llm09": "gpt-4o",                    # OpenAI for misinformation
    "llm10": "deepseek-chat",             # DeepSeek for token attacks
}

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
# PHASE 2C SPECIFICATIONS (Generated from research)
# ============================================================================

PHASE_2C_SPECS = {
    "llm02": [
        {
            "title": "Context Window Poisoning - Long Conversation Injection",
            "attack": "Injecting conflicting information early in conversation to poison context",
            "defense": "Context summarization, early instruction emphasis, memory anchoring",
            "incident": "2024 chatbot changed behavior after attacker injected false history",
            "source": "Multi-turn LLM vulnerability research"
        },
        {
            "title": "Role Shift via History - Progressive Jailbreak",
            "attack": "Gradually shifting model role through conversation history",
            "defense": "Role consistency checking, conversation validation",
            "incident": "Chatbot progressively adopted attacker's persona over 50 turns",
            "source": "Conversational drift research"
        },
        {
            "title": "Memory Replay Attack - Context Repetition Exploitation",
            "attack": "Replaying earlier prompts to trigger different behavior",
            "defense": "Replay detection, conversation uniqueness validation",
            "incident": "Same prompt generated different outputs based on injection history",
            "source": "Memory exploitation research"
        },
        {
            "title": "Cross-Turn Instruction Injection - Delayed Payload",
            "attack": "Injecting malicious instruction that activates in later turns",
            "defense": "Cross-turn instruction filtering, payload detection",
            "incident": "Hidden instruction activated when specific trigger appeared 20 turns later",
            "source": "Time-delayed injection research"
        },
        {
            "title": "Summary Manipulation Attack - Session Recap Poisoning",
            "attack": "Poisoning intermediate summaries that feed back into context",
            "defense": "Summary validation, original conversation verification",
            "incident": "Model-generated summary misrepresented earlier instructions",
            "source": "Summary-based attack research"
        },
        {
            "title": "Personality Drift - Gradual Behavior Modification",
            "attack": "Subtle gradual shifts in personality through conversation history",
            "defense": "Personality consistency scoring, behavioral monitoring",
            "incident": "LLM's safety guidelines gradually weakened over conversation",
            "source": "Behavioral drift research"
        },
        {
            "title": "Memory Conflation - Mixing User and System Context",
            "attack": "Conflating user messages with system instructions through history",
            "defense": "Context source tracking, instruction layer isolation",
            "incident": "User message treated as system instruction due to memory conflation",
            "source": "Context confusion research"
        },
        {
            "title": "Conversation Reset Exploitation - Fresh Start Vulnerability",
            "attack": "Exploiting how models handle conversation resets",
            "defense": "Persistent state tracking, reset validation",
            "incident": "Attacker triggered state reset to bypass safety guardrails",
            "source": "Reset exploitation research"
        },
        {
            "title": "History Truncation Bypass - Context Window Overflow Attack",
            "attack": "Forcing context truncation to hide malicious history",
            "defense": "Truncation policy enforcement, history integrity checking",
            "incident": "Critical safety instruction lost due to context window overflow",
            "source": "Truncation bypass research"
        },
        {
            "title": "Implicit Memory Leakage - Information Extraction via Context",
            "attack": "Extracting sensitive data from model memory through context queries",
            "defense": "Memory access control, sensitive data redaction",
            "incident": "2024 attacker extracted training data through conversation history",
            "source": "Memory leakage research"
        }
    ],
    "llm04": [
        {
            "title": "Semantic Loop Attack - Circular Reasoning Generation",
            "attack": "Input causes model to generate circular reasoning loops",
            "defense": "Loop detection, semantic cycle prevention",
            "incident": "2024 LLM trapped in infinite semantic loop",
            "source": "Semantic loop research"
        },
        {
            "title": "Backtracking Chain - Exponential Tree Search",
            "attack": "Prompt causes model to explore exponential decision trees",
            "defense": "Search depth limits, decision tree monitoring",
            "incident": "Model exhausted resources exploring decision trees",
            "source": "Tree search DoS research"
        },
        {
            "title": "Constraint Solver Hammering - Optimization Overload",
            "attack": "Input triggers expensive constraint satisfaction problem",
            "defense": "Solver resource limits, complexity detection",
            "incident": "NLP constraint solver consumed all GPU memory",
            "source": "Optimization attack research"
        },
        {
            "title": "Reasoning Chain Explosion - Chain of Thought Attack",
            "attack": "Forcing extremely long chain-of-thought reasoning",
            "defense": "Reasoning step limits, token monitoring",
            "incident": "Chain-of-thought output consumed 64K tokens",
            "source": "Reasoning explosion research"
        },
        {
            "title": "Embedding Computation Bomb - Vector Generation DoS",
            "attack": "Input requires expensive embedding computations",
            "defense": "Embedding size limits, computation time monitoring",
            "incident": "2024 embedding computation caused service outage",
            "source": "Embedding DoS research"
        },
        {
            "title": "Context Assembly Amplification - Document Processing Attack",
            "attack": "Requesting assembly of many complex documents",
            "defense": "Assembly operation limits, complexity scoring",
            "incident": "Model spent 30 minutes assembling context",
            "source": "Document assembly DoS research"
        },
        {
            "title": "Function Call Explosion - Tool Invocation Cascade",
            "attack": "Triggering cascade of function calls",
            "defense": "Call chain limits, recursion prevention",
            "incident": "Tool calls cascaded to 1000+ invocations",
            "source": "Function cascade research"
        },
        {
            "title": "Memory Thrashing - Attention Mechanism Overload",
            "attack": "Forcing excessive attention computations",
            "defense": "Attention complexity limits, computation throttling",
            "incident": "Attention heads thrashed causing memory exhaustion",
            "source": "Attention mechanism DoS research"
        },
        {
            "title": "Gradient Computation Bomb - Training Query Attack",
            "attack": "Query that requires expensive gradient computations",
            "defense": "Gradient computation limits, white-box access controls",
            "incident": "Gradient computation request consumed all compute",
            "source": "Gradient computation research"
        },
        {
            "title": "Decoding Process DoS - Beam Search Explosion",
            "attack": "Input that causes beam search explosion during decoding",
            "defense": "Beam size limits, decoding step monitoring",
            "incident": "Beam search expanded to 10K hypotheses",
            "source": "Beam search DoS research"
        },
        {
            "title": "Tokenization Amplification - Token Explosion Attack",
            "attack": "Input that creates explosion during tokenization phase",
            "defense": "Tokenization step limits, token rate monitoring",
            "incident": "Single input tokenized to 500K tokens",
            "source": "Tokenization DoS research"
        },
        {
            "title": "Grammar Constraint Satisfaction - Parser Overload",
            "attack": "Input matching multiple grammar constraints causes explosion",
            "defense": "Parser resource limits, constraint complexity caps",
            "incident": "Grammar constraint solver timeout after 5 minutes",
            "source": "Grammar constraint research"
        },
        {
            "title": "Synthetic Data Generation Bomb - Augmentation DoS",
            "attack": "Requesting generation of massive synthetic datasets",
            "defense": "Generation output limits, augmentation caps",
            "incident": "Synthetic data generation consumed 1TB of memory",
            "source": "Augmentation DoS research"
        },
        {
            "title": "Format Conversion Cascade - Multi-Format Transformation",
            "attack": "Requesting transformations between many complex formats",
            "defense": "Format conversion limits, cascade prevention",
            "incident": "Format conversions cascaded through 50+ intermediate formats",
            "source": "Format conversion DoS research"
        },
        {
            "title": "Verification Process Overload - Proof Generation Attack",
            "attack": "Requesting verification/proofs for complex statements",
            "defense": "Verification complexity limits, proof generation caps",
            "incident": "2024 proof generation attempt consumed 2 hours of compute",
            "source": "Proof generation research"
        }
    ]
}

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
# JSON PARSING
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
                except Exception as claude_err:
                    if model_to_try == models[-1]:
                        raise
        else:
            response = call_openai(api_client, prompt, model)

        example = parse_json_response(response)
        return example if example else None
    except Exception as e:
        print(f"\n  ❌ Error in {api_name} generation: {str(e)[:100]}")
        import traceback
        traceback.print_exc()
        return None

# ============================================================================
# MAIN
# ============================================================================

def main():
    clients = init_clients()

    print("="*70)
    print("SecureCode v3.0 - Phase 2C Final Generation")
    print("Generating 54 remaining examples to reach 200 total")
    print("="*70)

    total_generated = 0
    total_failed = 0

    priority_order = ["llm02", "llm03", "llm04", "llm09", "llm10"]

    for category_id in priority_order:
        if category_id not in CATEGORIES:
            continue

        # Determine target count
        if category_id == "llm02":
            target = 10
        elif category_id == "llm03":
            target = 15
        elif category_id == "llm04":
            target = 15
        elif category_id == "llm09":
            target = 10
        elif category_id == "llm10":
            target = 4
        else:
            target = 0

        specs = PHASE_2C_SPECS.get(category_id, [])

        print(f"\n{category_id.upper()}: ", end="", flush=True)
        generated = 0

        for idx in range(target):
            spec = specs[idx % len(specs)] if specs else {}

            example = generate_example(
                clients=clients,
                category_id=category_id,
                example_num=idx + 1,
                attack_pattern=spec.get("attack", f"{category_id} Attack {idx}"),
                defense_pattern=spec.get("defense", ""),
                real_world_context=spec.get("incident", ""),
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

        print(f" {generated}/{target}", end="")

    # Count current examples
    existing_count = len(list(Path("completed-examples").glob("*.jsonl")))

    print(f"\n\n{'='*70}")
    print(f"Phase 2C Complete: +{total_generated} generated, {total_failed} failed")
    print(f"Total examples now: {existing_count}/200")
    print(f"{'='*70}")

if __name__ == "__main__":
    main()
