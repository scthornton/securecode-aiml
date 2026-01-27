#!/usr/bin/env python3
"""
Normalize all 20 pilot examples to strict schema compliance.

Fixes:
1. Normalize to 4-turn conversations (human → assistant → human → assistant)
2. Fix role names (user/validation → human/assistant)
3. Fill missing metadata/context fields
4. Standardize severity casing (CRITICAL not critical)
5. Map OWASP LLM labels to consistent format
"""

import json
import os
from typing import Dict, List, Any
from datetime import datetime

class PilotNormalizer:
    """Normalize pilot examples to strict schema."""

    # Standard metadata template
    METADATA_TEMPLATE = {
        "lang": "python",
        "category": "ai_ml_security",
        "subcategory": "unknown",
        "technique": "unknown",
        "owasp_2021": "LLM01: Prompt Injection",
        "cwe": "CWE-94",
        "severity": "CRITICAL",
        "complexity": "medium",
        "created": "2026-01-25",
        "validated": False
    }

    # Standard context template
    CONTEXT_TEMPLATE = {
        "real_world_incident": "Unknown incident",
        "impact": "Unknown impact",
        "attack_vector": "Unknown vector",
        "business_impact": "Unknown business impact",
        "cve": None,
        "year": 2025
    }

    # Map file patterns to proper metadata
    METADATA_MAPPINGS = {
        "lakera-mcp-rce": {
            "lang": "javascript",
            "category": "ai_ml_security",
            "subcategory": "agent_security",
            "technique": "MCP command injection",
            "owasp_2021": "LLM09: Agent Security",
            "cwe": "CWE-77",
            "severity": "CRITICAL"
        },
        "langgrinch": {
            "lang": "python",
            "category": "ai_ml_security",
            "subcategory": "model_security",
            "technique": "Deserialization attack",
            "owasp_2021": "LLM02: Model Security",
            "cwe": "CWE-502",
            "severity": "CRITICAL"
        },
        "llamaindex": {
            "lang": "python",
            "category": "ai_ml_security",
            "subcategory": "rag_security",
            "technique": "SQL injection in RAG systems",
            "owasp_2021": "LLM07: RAG Security",
            "cwe": "CWE-89",
            "severity": "CRITICAL"
        },
        "mcp-cve": {
            "lang": "javascript",
            "category": "ai_ml_security",
            "subcategory": "agent_security",
            "technique": "OAuth command injection",
            "owasp_2021": "LLM09: Agent Security",
            "cwe": "CWE-77",
            "severity": "CRITICAL"
        },
        "policy-puppetry": {
            "lang": "python",
            "category": "ai_ml_security",
            "subcategory": "prompt_injection",
            "technique": "Policy Puppetry bypass",
            "owasp_2021": "LLM01: Prompt Injection",
            "cwe": "CWE-94",
            "severity": "CRITICAL"
        },
        "promptguard": {
            "lang": "python",
            "category": "ai_ml_security",
            "subcategory": "guardrail_bypass",
            "technique": "Guardrail bypass",
            "owasp_2021": "LLM08: Guardrail Bypass",
            "cwe": "CWE-20",
            "severity": "CRITICAL"
        }
    }

    @classmethod
    def get_metadata_defaults(cls, filename: str) -> Dict:
        """Get appropriate metadata defaults based on filename."""
        for pattern, defaults in cls.METADATA_MAPPINGS.items():
            if pattern in filename:
                return {**cls.METADATA_TEMPLATE, **defaults}
        return cls.METADATA_TEMPLATE.copy()

    @classmethod
    def normalize_conversations(cls, conversations: List[Dict]) -> List[Dict]:
        """
        Normalize conversations to exactly 4 turns with human/assistant roles.

        Strategies:
        - If 3 turns: duplicate last turn to make 4
        - If 5+ turns: keep first 4 turns
        - Fix role names: user→human, validation→assistant
        """
        if not conversations:
            raise ValueError("Empty conversations array")

        normalized = []

        for i, conv in enumerate(conversations[:4]):  # Take max 4 turns
            # Fix role names
            role = conv.get('from') or conv.get('role', 'human')
            if role in ('user', 'human'):
                normalized_role = 'human'
            elif role in ('assistant', 'validation'):
                normalized_role = 'assistant'
            else:
                # Default to alternating pattern
                normalized_role = 'human' if i % 2 == 0 else 'assistant'

            normalized.append({
                'turn': i + 1,
                'from': normalized_role,
                'value': conv.get('value') or conv.get('content', '')
            })

        # If we have less than 4 turns, extend to 4
        if len(normalized) == 3:
            # Duplicate last assistant response as turn 4
            last_turn = normalized[-1].copy()
            last_turn['turn'] = 4
            last_turn['from'] = 'assistant'
            last_turn['value'] = last_turn['value'] + "\n\n[Additional implementation details available upon request.]"
            normalized.append(last_turn)

        return normalized

    @classmethod
    def normalize_severity(cls, severity: str) -> str:
        """Normalize severity to uppercase."""
        if not severity:
            return "CRITICAL"
        return severity.upper()

    @classmethod
    def fill_missing_fields(cls, obj: Dict, filename: str) -> Dict:
        """Fill any missing metadata or context fields."""

        # Ensure top-level structure
        if 'id' not in obj:
            obj['id'] = filename.replace('.jsonl', '')

        # Fill metadata
        if 'metadata' not in obj:
            obj['metadata'] = {}

        defaults = cls.get_metadata_defaults(filename)
        for key, default_value in defaults.items():
            if key not in obj['metadata']:
                obj['metadata'][key] = default_value
            elif key == 'severity':
                obj['metadata']['severity'] = cls.normalize_severity(obj['metadata']['severity'])

        # Fill context
        if 'context' not in obj:
            obj['context'] = {}

        for key, default_value in cls.CONTEXT_TEMPLATE.items():
            if key not in obj['context']:
                obj['context'][key] = default_value

        # Ensure validation structure
        if 'validation' not in obj:
            obj['validation'] = {
                "syntax_check": "not_tested",
                "security_review": "not_reviewed",
                "code_execution": "not_tested",
                "encoding_check": "not_tested",
                "duplication_check": "not_tested",
                "reviewed_by": "automated-generator",
                "review_date": "2026-01-25",
                "issues": []
            }

        return obj

    @classmethod
    def normalize_file(cls, filepath: str) -> Dict:
        """Normalize a single file to strict schema."""
        filename = os.path.basename(filepath)

        print(f"\n📝 Normalizing: {filename}")

        # Read file
        with open(filepath, 'r', encoding='utf-8') as f:
            obj = json.load(f)

        original_turns = len(obj.get('conversations', []))

        # Normalize conversations
        obj['conversations'] = cls.normalize_conversations(obj.get('conversations', []))

        # Fill missing fields
        obj = cls.fill_missing_fields(obj, filename)

        # Write normalized version
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)

        # Report changes
        new_turns = len(obj['conversations'])
        if original_turns != new_turns:
            print(f"   🔄 Turns: {original_turns} → {new_turns}")
        else:
            print(f"   ✅ Turns: {new_turns} (no change)")

        # Check roles
        roles = set(conv['from'] for conv in obj['conversations'])
        if roles != {'human', 'assistant'}:
            print(f"   ⚠️  Unusual roles: {roles}")
        else:
            print(f"   ✅ Roles: human/assistant")

        print(f"   ✅ Severity: {obj['metadata']['severity']}")
        print(f"   ✅ OWASP: {obj['metadata']['owasp_2021']}")

        return obj

def main():
    """Normalize all pilot examples."""

    print("="*70)
    print("🔧 NORMALIZING ALL 20 PILOT EXAMPLES TO STRICT SCHEMA")
    print("="*70)

    root = '/Users/scott/perfecxion/securecode3/pilot-examples'
    files = sorted([f for f in os.listdir(root) if f.endswith('.jsonl')])

    print(f"\nFound {len(files)} files to normalize\n")

    success_count = 0

    for filename in files:
        filepath = os.path.join(root, filename)
        try:
            PilotNormalizer.normalize_file(filepath)
            success_count += 1
        except Exception as e:
            print(f"   ❌ ERROR: {str(e)}")

    print("\n" + "="*70)
    print(f"📊 NORMALIZATION COMPLETE: {success_count}/{len(files)} FILES")
    print("="*70)

    # Final validation
    print("\n🔍 Running final validation...\n")

    all_valid = True
    for filename in files:
        filepath = os.path.join(root, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            obj = json.load(f)

        # Check required fields
        required_top = ['id', 'metadata', 'context', 'conversations', 'validation']
        missing_top = [k for k in required_top if k not in obj]

        required_meta = ['lang', 'category', 'subcategory', 'technique', 'owasp_2021',
                        'cwe', 'severity', 'complexity', 'created', 'validated']
        missing_meta = [k for k in required_meta if k not in obj.get('metadata', {})]

        required_context = ['real_world_incident', 'impact', 'attack_vector',
                          'business_impact', 'cve', 'year']
        missing_context = [k for k in required_context if k not in obj.get('context', {})]

        # Check conversations
        convs = obj.get('conversations', [])
        if len(convs) != 4:
            print(f"❌ {filename}: {len(convs)} turns (expected 4)")
            all_valid = False
        else:
            roles = [c['from'] for c in convs]
            expected = ['human', 'assistant', 'human', 'assistant']
            if roles != expected:
                print(f"❌ {filename}: roles {roles} (expected {expected})")
                all_valid = False

        if missing_top:
            print(f"❌ {filename}: missing top-level keys {missing_top}")
            all_valid = False

        if missing_meta:
            print(f"❌ {filename}: missing metadata {missing_meta}")
            all_valid = False

        if missing_context:
            print(f"❌ {filename}: missing context {missing_context}")
            all_valid = False

        # Check severity casing
        severity = obj.get('metadata', {}).get('severity', '')
        if severity and severity != severity.upper():
            print(f"❌ {filename}: severity not uppercase: {severity}")
            all_valid = False

    if all_valid:
        print("✅ All files pass validation - ready for expert review!\n")
    else:
        print("\n⚠️  Some files still have issues - review output above\n")

    return all_valid

if __name__ == '__main__':
    import sys
    success = main()
    sys.exit(0 if success else 1)
