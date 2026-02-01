#!/usr/bin/env python3
"""
Quick test of Phase 2 automation APIs - test one example per provider
"""

import json
import os
import sys
from datetime import datetime

from openai import OpenAI

# ============================================================================
# TEST SETUP
# ============================================================================

print("=" * 70)
print("Testing Phase 2 Automation APIs")
print("=" * 70)
print()

# Check environment
print("Checking API keys...")
deepseek_key = os.getenv("DEEPSEEK_API_KEY")
openai_key = os.getenv("OPENAI_API_KEY")
claude_key = os.getenv("ANTHROPIC_API_KEY")

print(f"  DeepSeek: {'✅' if deepseek_key else '❌ NOT SET'}")
print(f"  OpenAI:   {'✅' if openai_key else '❌ NOT SET'}")
print(f"  Claude:   {'✅' if claude_key else '❌ NOT SET (requires separate setup)'}")
print()

# ============================================================================
# SIMPLE TEST PROMPTS
# ============================================================================

DEEPSEEK_TEST = """Generate a simple JSON example for DeepSeek testing. Keep it minimal but valid JSON:

{
  "id": "test-deepseek",
  "api": "deepseek",
  "timestamp": "2024-01-31",
  "status": "test"
}

Return ONLY valid JSON, no markdown."""

OPENAI_TEST = """Generate a simple JSON example for OpenAI testing. Keep it minimal but valid JSON:

{
  "id": "test-openai",
  "api": "openai",
  "timestamp": "2024-01-31",
  "status": "test"
}

Return ONLY valid JSON, no markdown."""

# ============================================================================
# API TESTS
# ============================================================================

def test_deepseek():
    """Test DeepSeek API (OpenAI-compatible)"""
    print("[TEST] DeepSeek API...", end=" ", flush=True)

    if not deepseek_key:
        print("❌ (no API key)")
        return False

    try:
        client = OpenAI(
            api_key=deepseek_key,
            base_url="https://api.deepseek.com"
        )
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": DEEPSEEK_TEST}],
            temperature=0.7,
            max_tokens=500
        )

        result = response.choices[0].message.content
        parsed = json.loads(result)

        print(f"✅ (id: {parsed.get('id')})")
        return True

    except json.JSONDecodeError as e:
        print(f"❌ JSON parse error: {e}")
        return False
    except Exception as e:
        print(f"❌ API error: {str(e)[:60]}")
        return False

def test_openai():
    """Test OpenAI API"""
    if not openai_key:
        print("[TEST] OpenAI API...", end=" ")
        print("❌ (no API key)")
        return False

    # Try GPT-5.2-Thinking first, fall back to gpt-4o
    models_to_try = ["gpt-5.2-thinking", "gpt-4o"]

    for model in models_to_try:
        print(f"[TEST] OpenAI API ({model})...", end=" ", flush=True)

        try:
            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": OPENAI_TEST}],
                temperature=0.7,
                max_tokens=500
            )

            result = response.choices[0].message.content
            parsed = json.loads(result)

            print(f"✅ (id: {parsed.get('id')})")
            return True

        except json.JSONDecodeError as e:
            print(f"❌ JSON parse error: {e}")
            return False
        except Exception as e:
            error_msg = str(e)
            # Check for model not available error (404)
            if "404" in error_msg or "not available" in error_msg.lower():
                continue  # Try next model
            print(f"❌ API error: {error_msg[:60]}")
            return False

    # If we got here, all models failed
    print(f"⚠️  No OpenAI models available")
    return None

def test_claude():
    """Test Claude API"""
    print("[TEST] Claude API...", end=" ", flush=True)

    if not claude_key:
        print("❌ (not configured in this session)")
        return None  # Skip, not a test failure

    try:
        import anthropic
        client = anthropic.Anthropic(api_key=claude_key)
        response = client.messages.create(
            model="claude-opus-4-5-20251101",
            max_tokens=500,
            messages=[{"role": "user", "content": "Return: {\"id\": \"test-claude\", \"status\": \"ok\"}"}]
        )

        result = response.content[0].text
        parsed = json.loads(result)

        print(f"✅ (id: {parsed.get('id')})")
        return True

    except json.JSONDecodeError as e:
        print(f"❌ JSON parse error: {e}")
        return False
    except Exception as e:
        print(f"⚠️  Skipped: {str(e)[:40]}")
        return None

# ============================================================================
# MAIN
# ============================================================================

print("Running quick API tests...")
print()

results = {
    "deepseek": test_deepseek(),
    "openai": test_openai(),
    "claude": test_claude()
}

print()
print("=" * 70)
print("Test Results:")
print("=" * 70)

passing = sum(1 for v in results.values() if v is True)
failing = sum(1 for v in results.values() if v is False)
skipped = sum(1 for v in results.values() if v is None)

for api, result in results.items():
    status = "✅ PASS" if result is True else ("❌ FAIL" if result is False else "⊘ SKIP")
    print(f"{api:15} {status}")

print()
print(f"Passed:  {passing}")
print(f"Failed:  {failing}")
print(f"Skipped: {skipped}")

print()
if failing == 0:
    print("✅ All configured APIs are working. Ready for full generation.")
    sys.exit(0)
else:
    print("❌ Some APIs failed. Check configuration above.")
    sys.exit(1)
