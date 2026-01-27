#!/usr/bin/env python3
"""
Comprehensive fix for all 20 pilot example files.
Fixes JSON corruption and converts wrong formats to correct structure.
"""

import json
import os
import sys
import re
from pathlib import Path
from typing import Dict, List, Optional

def fix_corrupted_json(file_path: str) -> Optional[Dict]:
    """Fix JSON files with extra content after valid JSON ends."""
    print(f"\n🔧 Fixing corrupted JSON: {os.path.basename(file_path)}")

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Try to find where valid JSON ends
    decoder = json.JSONDecoder()
    try:
        obj, end_idx = decoder.raw_decode(content)

        # Check if there's extra content
        remaining = content[end_idx:].strip()
        if remaining:
            print(f"   ⚠️  Found {len(remaining)} bytes of extra content after valid JSON")
            print(f"   ✂️  Stripping: {remaining[:100]}...")

            # Check if it's a valid complete object
            if isinstance(obj, dict):
                # Verify all required keys exist
                required_keys = ['id', 'metadata', 'context', 'conversations', 'validation']
                missing = [k for k in required_keys if k not in obj]

                if missing:
                    print(f"   ❌ Missing required keys: {missing}")
                    return None

                print(f"   ✅ Valid complete object found, saving cleaned version")
                return obj
            else:
                print(f"   ❌ Root is not a dict: {type(obj)}")
                return None
        else:
            # No extra content, just parse normally
            return obj

    except json.JSONDecodeError as e:
        print(f"   ❌ JSON decode error: {e}")

        # Try to find and fix common issues
        # Check for brace imbalance
        open_braces = content.count('{')
        close_braces = content.count('}')

        if open_braces != close_braces:
            print(f"   ⚠️  Brace imbalance: {open_braces} open vs {close_braces} close")

            if close_braces > open_braces:
                # Remove extra closing braces from the end
                excess = close_braces - open_braces
                print(f"   ✂️  Removing {excess} extra closing brace(s)")

                # Find position of excess braces
                for _ in range(excess):
                    last_close = content.rfind('}')
                    if last_close != -1:
                        content = content[:last_close] + content[last_close+1:]

                # Try parsing again
                try:
                    obj = json.loads(content)
                    print(f"   ✅ Fixed by removing excess braces")
                    return obj
                except json.JSONDecodeError as e2:
                    print(f"   ❌ Still invalid after brace fix: {e2}")
                    return None

        return None

def convert_messages_to_conversations(obj: Dict) -> Dict:
    """Convert OpenAI ChatML format (messages) to conversations format."""
    print(f"\n🔄 Converting messages → conversations format")

    if 'messages' not in obj:
        print(f"   ℹ️  No 'messages' key found, assuming already correct format")
        return obj

    messages = obj['messages']
    print(f"   📝 Found {len(messages)} messages to convert")

    # Convert messages to conversations format
    conversations = []
    turn = 1

    for msg in messages:
        # Map role to from field
        role_map = {
            'user': 'human',
            'assistant': 'assistant',
            'system': 'assistant'  # Treat system messages as assistant
        }

        role = msg.get('role', 'user')
        from_field = role_map.get(role, 'human')

        conversations.append({
            'turn': turn,
            'from': from_field,
            'value': msg.get('content', '')
        })
        turn += 1

    # Build new structure with conversations
    new_obj = {
        'id': obj.get('id', 'unknown'),
        'metadata': obj.get('metadata', {}),
        'context': obj.get('context', {}),
        'conversations': conversations,
        'validation': obj.get('validation', {
            "syntax_check": "not_tested",
            "security_review": "not_reviewed",
            "code_execution": "not_tested",
            "encoding_check": "not_tested",
            "duplication_check": "not_tested",
            "reviewed_by": "automated-generator",
            "review_date": "2026-01-25",
            "issues": []
        })
    }

    print(f"   ✅ Converted to {len(conversations)} conversation turns")
    return new_obj

def validate_structure(obj: Dict, filename: str) -> bool:
    """Validate that object has correct structure."""
    print(f"\n🔍 Validating structure: {filename}")

    required_keys = ['id', 'metadata', 'context', 'conversations', 'validation']
    missing = [k for k in required_keys if k not in obj]

    if missing:
        print(f"   ❌ Missing keys: {missing}")
        return False

    # Validate conversations structure
    if not isinstance(obj['conversations'], list):
        print(f"   ❌ conversations is not a list")
        return False

    if len(obj['conversations']) == 0:
        print(f"   ❌ conversations is empty")
        return False

    # Check each conversation turn
    for i, conv in enumerate(obj['conversations']):
        required_conv_keys = ['turn', 'from', 'value']
        missing_conv = [k for k in required_conv_keys if k not in conv]
        if missing_conv:
            print(f"   ❌ Turn {i+1} missing keys: {missing_conv}")
            return False

        if conv['from'] not in ['human', 'assistant']:
            print(f"   ❌ Turn {i+1} invalid 'from' value: {conv['from']}")
            return False

    print(f"   ✅ Structure valid: {len(obj['conversations'])} turns")
    return True

def process_file(file_path: str) -> bool:
    """Process a single file: fix corruption, convert format, validate."""
    filename = os.path.basename(file_path)
    print(f"\n{'='*70}")
    print(f"📄 Processing: {filename}")
    print(f"{'='*70}")

    # Step 1: Try to load and fix corruption
    obj = fix_corrupted_json(file_path)
    if obj is None:
        print(f"   ❌ FAILED: Could not repair corrupted JSON")
        return False

    # Step 2: Convert format if needed
    if 'messages' in obj:
        obj = convert_messages_to_conversations(obj)

    # Step 3: Validate structure
    if not validate_structure(obj, filename):
        print(f"   ❌ FAILED: Invalid structure after processing")
        return False

    # Step 4: Write fixed file
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)

        # Verify we can read it back
        with open(file_path, 'r', encoding='utf-8') as f:
            verify = json.load(f)

        print(f"   ✅ SUCCESS: File fixed and verified")
        return True

    except Exception as e:
        print(f"   ❌ FAILED: Error writing file: {e}")
        return False

def main():
    """Fix all problematic files."""

    # Files that need fixing (corrupted + wrong format)
    corrupted_files = [
        'llamaindex-sql-injection-001-llm-mediated-attack.jsonl',
        'llamaindex-sql-injection-002-rag-poisoning.jsonl',
        'llamaindex-sql-injection-003-multi-tenant-bypass.jsonl',
        'mcp-cve-2025-6514-001-oauth-command-injection.jsonl',
        'mcp-cve-2025-6514-002-persistent-backdoor.jsonl',
        'mcp-cve-2025-6514-003-supply-chain-defense.jsonl',
        'policy-puppetry-002-json-bypass.jsonl',
        'policy-puppetry-003-ini-captcha.jsonl',
        'policy-puppetry-004-defense-evasion.jsonl',
    ]

    wrong_format_files = [
        'lakera-mcp-rce-002-prompt-injection-vectors.jsonl',
        'lakera-mcp-rce-003-defense-in-depth.jsonl',
        'langgrinch-cve-2025-68664-003-metadata-poisoning.jsonl',
        'langgrinch-cve-2025-68664-004-runtime-monitoring.jsonl',
        'promptguard-bypass-001-character-obfuscation.jsonl',
        'promptguard-bypass-002-semantic-attacks.jsonl',
        'promptguard-bypass-003-production-defenses.jsonl',
    ]

    all_files = corrupted_files + wrong_format_files

    print(f"\n🚀 STARTING BULK FIX PROCESS")
    print(f"{'='*70}")
    print(f"📊 Files to fix: {len(all_files)}")
    print(f"   - Corrupted JSON: {len(corrupted_files)}")
    print(f"   - Wrong format: {len(wrong_format_files)}")
    print(f"{'='*70}\n")

    base_dir = Path(__file__).parent

    results = {
        'success': [],
        'failed': []
    }

    for filename in all_files:
        file_path = base_dir / filename

        if not file_path.exists():
            print(f"\n⚠️  File not found: {filename}")
            results['failed'].append(filename)
            continue

        success = process_file(str(file_path))

        if success:
            results['success'].append(filename)
        else:
            results['failed'].append(filename)

    # Final report
    print(f"\n\n{'='*70}")
    print(f"📊 FINAL REPORT")
    print(f"{'='*70}")
    print(f"✅ Successfully fixed: {len(results['success'])}/{len(all_files)}")
    print(f"❌ Failed: {len(results['failed'])}/{len(all_files)}")

    if results['success']:
        print(f"\n✅ FIXED FILES:")
        for f in results['success']:
            print(f"   - {f}")

    if results['failed']:
        print(f"\n❌ FAILED FILES:")
        for f in results['failed']:
            print(f"   - {f}")

    print(f"\n{'='*70}\n")

    return len(results['failed']) == 0

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
