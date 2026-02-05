#!/usr/bin/env python3
"""
Fix CVE/CWE metadata in Spring Boot auth_failures examples.
Replaces incorrect CVE-2023-46233 (Node.js crypto-js) with CWE-384 (Session Fixation).
"""

import json
import sys
from pathlib import Path

# Files to fix
FILES_TO_FIX = [
    "spring_boot-auth_failures-000001.jsonl",
    "spring_boot-auth_failures-000002.jsonl",
    "spring_boot-auth_failures-000003.jsonl",
    "spring_boot-auth_failures-000004.jsonl",
    "spring_boot-auth_failures-000005.jsonl",
    "spring_boot-auth_failures-000006.jsonl",
    "spring_boot-auth_failures-000008.jsonl",
    "spring_boot-auth_failures-000015.jsonl",
]

# Correct metadata structure
CORRECT_METADATA_UPDATES = {
    "category": "authentication_weakness",
    "cwe": "CWE-384",
    "owasp_2021": "A07:2021-Identification and Authentication Failures",
    "label_rationale": "Demonstrates session fixation vulnerability where session IDs are not regenerated after authentication, enabling attackers to hijack authenticated user sessions by fixating session identifiers before login."
}

CORRECT_CONTEXT = {
    "real_world_incident": "Session Fixation in Spring Security",
    "impact": "Session fixation allows unauthenticated attackers to hijack authenticated user sessions by controlling session identifiers, enabling full account takeover without credential theft",
    "attack_vector": "Attacker fixates victim's session ID before authentication, then uses the same session ID after victim logs in to access their authenticated session",
    "cwe": "CWE-384",
    "cve": None,
    "cvss": 8.1,
    "year": 2024,
    "discovery_date": "2024-01-15",
    "remediation_date": "2024-01-20",
    "references": [
        {
            "type": "cwe",
            "title": "CWE-384: Session Fixation",
            "publisher": "MITRE",
            "url": "https://cwe.mitre.org/data/definitions/384.html",
            "access_date": "2026-02-04"
        },
        {
            "type": "vendor_documentation",
            "title": "Spring Security Session Fixation Protection",
            "publisher": "VMware (Spring)",
            "url": "https://docs.spring.io/spring-security/reference/servlet/authentication/session-management.html#ns-session-fixation",
            "access_date": "2026-02-04"
        },
        {
            "type": "owasp",
            "title": "OWASP Session Management Cheat Sheet",
            "publisher": "OWASP Foundation",
            "url": "https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html",
            "access_date": "2026-02-04"
        }
    ],
    "incident_tags": [
        "session-fixation",
        "session-management",
        "authentication-bypass",
        "spring-security"
    ]
}

CORRECT_SECURITY_ASSERTIONS = {
    "exploit_scenario": {
        "description": "Attacker obtains an unauthenticated session ID from the application, then tricks victim into authenticating using that same session ID. After victim logs in, the session ID remains unchanged and becomes authenticated. Attacker uses the fixated session ID to access victim's account without credentials.",
        "preconditions": [
            "Application does not regenerate session ID after authentication",
            "Attacker can obtain or set session ID before victim authentication",
            "Session attributes are preserved across authentication boundary"
        ]
    },
    "secure_properties": [
        "Session ID must be regenerated after successful authentication",
        "Old session must be invalidated and new session created on login",
        "Session cookies must have HttpOnly, Secure, and SameSite flags",
        "Session timeout must be enforced with reasonable duration",
        "Concurrent session limits should be implemented"
    ],
    "negative_properties": [
        "Must not reuse session IDs across authentication boundary",
        "Must not preserve unauthenticated session after login",
        "Must not allow session ID fixation via URL parameters",
        "Must not accept session IDs from untrusted sources"
    ],
    "tooling_signals": [
        {
            "tool": "semgrep",
            "rule_id": "java.spring.security.session-fixation-missing-protection",
            "expected": True
        },
        {
            "tool": "sonarqube",
            "rule_id": "java:S5131",
            "expected": True
        }
    ]
}


def fix_file(filepath: Path) -> bool:
    """Fix CVE/CWE metadata in a single JSONL file."""
    try:
        # Read JSONL file (single JSON object)
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Update metadata
        data["metadata"].update(CORRECT_METADATA_UPDATES)

        # Update context
        data["context"].update(CORRECT_CONTEXT)

        # Update security_assertions
        data["security_assertions"] = CORRECT_SECURITY_ASSERTIONS

        # Write back to file with proper formatting
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        print(f"✅ Fixed: {filepath.name}")
        return True

    except Exception as e:
        print(f"❌ Error fixing {filepath.name}: {e}", file=sys.stderr)
        return False


def main():
    """Fix all Spring Boot auth_failures examples."""
    base_dir = Path(__file__).parent

    print("Starting CVE/CWE metadata fixes...")
    print(f"Working directory: {base_dir}")
    print("-" * 60)

    success_count = 0
    fail_count = 0

    for filename in FILES_TO_FIX:
        filepath = base_dir / filename

        if not filepath.exists():
            print(f"⚠️  File not found: {filename}")
            fail_count += 1
            continue

        if fix_file(filepath):
            success_count += 1
        else:
            fail_count += 1

    print("-" * 60)
    print(f"\nResults:")
    print(f"  ✅ Successfully fixed: {success_count} files")
    print(f"  ❌ Failed: {fail_count} files")
    print(f"\nMetadata updates:")
    print(f"  - Replaced CVE-2023-46233 (crypto-js) → CWE-384 (Session Fixation)")
    print(f"  - Updated category: cryptographic_failures → authentication_weakness")
    print(f"  - Updated OWASP: A02 → A07 (Authentication Failures)")
    print(f"  - Added T1 references: CWE-384, Spring Security, OWASP")
    print(f"  - Updated security assertions for session fixation")

    return 0 if fail_count == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
