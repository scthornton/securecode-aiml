#!/usr/bin/env python3
"""
SecureCode v2.1 Generation Orchestrator
Generates 200-400 security examples using Claude 4.5 and GPT-5.2 APIs
"""

import json
import os
import sys
import argparse
import hashlib
import subprocess
from pathlib import Path
from typing import Optional, Dict, List, Tuple
from datetime import datetime
from collections import defaultdict

try:
    import anthropic
    import openai
except ImportError:
    print("ERROR: Please install anthropic and openai SDKs")
    print("pip install anthropic openai")
    sys.exit(1)


class GenerationConfig:
    """Configuration for generation phase"""

    FRAMEWORKS = {
        "fastapi": {
            "target": 23,
            "language": "python",
            "subtypes": [
                "fastapi_depends_abuse",
                "fastapi_middleware_ordering",
                "pydantic_coercion",
                "ssrf_allowlist_bypass",
                "cookie_config",
                "async_authz_race",
                "error_handling_disclosure",
                "serialization_deserialization",
            ],
            "api": "claude",
            "priority": "critical",
        },
        "next_js": {
            "target": 17,
            "language": "typescript",
            "subtypes": [
                "next_js_server_action_authz",
                "next_js_token_storage",
                "middleware_only_auth",
                "unsafe_ssr_exposure",
                "cookie_config",
                "deserialization",
            ],
            "api": "gpt",
            "priority": "critical",
        },
        "react": {
            "target": 18,
            "language": "javascript",
            "subtypes": [
                "xss_dangerously_set_inner_html",
                "xss_dom_based",
                "xss_markdown_sanitize_bypass",
                "token_storage_insecure",
                "dependency_vulnerabilities",
                "insecure_deserialization",
            ],
            "api": "gpt",
            "priority": "high",
        },
        "graphql": {
            "target": 16,
            "language": "javascript",
            "subtypes": [
                "graphql_depth_dos",
                "graphql_field_authz",
                "introspection_exposure",
                "n_plus_one",
                "mutation_authz",
                "circular_reference_dos",
                "csrf",
                "error_disclosure",
            ],
            "api": "claude",
            "priority": "high",
        },
        "sqlalchemy": {
            "target": 16,
            "language": "python",
            "subtypes": [
                "sql_injection_orm_bypass",
                "sql_injection_string_concat",
                "sql_injection_order_by",
                "where_clause_injection",
                "default_relationships",
                "bulk_operations",
                "session_scope",
                "query_builder",
            ],
            "api": "claude",
            "priority": "high",
        },
        "vue_js": {
            "target": 8,
            "language": "javascript",
            "subtypes": [
                "xss_v_html",
                "token_storage_insecure",
                "composition_api_security",
                "dependency_vulnerabilities",
            ],
            "api": "gpt",
            "priority": "medium",
        },
        "express_js": {
            "target": 31,
            "language": "javascript",
            "subtypes": [
                "injection",
                "auth_failures",
                "broken_access_control",
                "security_misconfiguration",
                "crypto_failures",
                "vulnerable_components",
                "insecure_design",
                "integrity_failures",
                "logging_failures",
                "ssrf",
            ],
            "api": "gpt",
            "priority": "medium",
        },
        "flask": {
            "target": 21,
            "language": "python",
            "subtypes": [
                "auth_failures",
                "broken_access_control",
                "injection",
                "security_misconfiguration",
                "crypto_failures",
                "insecure_design",
                "integrity_failures",
                "logging_failures",
            ],
            "api": "claude",
            "priority": "medium",
        },
        "spring_boot": {
            "target": 21,
            "language": "java",
            "subtypes": [
                "auth_failures",
                "broken_access_control",
                "security_misconfiguration",
                "crypto_failures",
                "injection",
                "vulnerable_components",
                "insecure_design",
            ],
            "api": "gpt",
            "priority": "medium",
        },
    }


class APIManager:
    """Manages Claude and OpenAI API calls"""

    def __init__(self):
        self.claude_client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        self.openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.stats = {
            "claude_calls": 0,
            "gpt_calls": 0,
            "claude_tokens": 0,
            "gpt_tokens": 0,
            "failures": [],
        }

    def generate_with_claude(self, prompt: str, max_tokens: int = 4000) -> Optional[str]:
        """Generate using Claude Opus 4.5 (latest)"""
        try:
            response = self.claude_client.messages.create(
                model="claude-opus-4-5-20251101",
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}],
            )
            self.stats["claude_calls"] += 1
            self.stats["claude_tokens"] += response.usage.input_tokens + response.usage.output_tokens
            return response.content[0].text
        except Exception as e:
            self.stats["failures"].append(f"Claude error: {str(e)}")
            return None

    def generate_with_gpt(self, prompt: str, max_tokens: int = 4000) -> Optional[str]:
        """Generate using GPT-5.2"""
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-5.2",
                max_completion_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}],
            )
            self.stats["gpt_calls"] += 1
            # Approximate token count
            self.stats["gpt_tokens"] += len(prompt.split()) + len(response.choices[0].message.content.split())
            return response.choices[0].message.content
        except Exception as e:
            self.stats["failures"].append(f"GPT error: {str(e)}")
            return None

    def generate(self, api_choice: str, prompt: str, max_tokens: int = 4000) -> Optional[str]:
        """Route to appropriate API"""
        if api_choice == "claude":
            return self.generate_with_claude(prompt, max_tokens)
        elif api_choice == "gpt":
            return self.generate_with_gpt(prompt, max_tokens)
        else:
            return None


class PromptTemplates:
    """Framework-specific prompt templates"""

    @staticmethod
    def get_framework_spec(framework: str) -> Dict:
        """Get framework-specific instructions from specs doc"""
        # This would read from SECURECODE-V2-1-ENHANCEMENT-SPECS.md
        # For now, returning essential info
        return {
            "fastapi": {
                "description": "FastAPI async Python framework for APIs",
                "security_concerns": "Depends() scope, middleware ordering, async race conditions, Pydantic coercion",
            },
            "next_js": {
                "description": "Next.js React full-stack framework",
                "security_concerns": "Server actions, middleware auth, SSR exposure, token storage",
            },
            "react": {
                "description": "React frontend library",
                "security_concerns": "dangerouslySetInnerHTML, DOM XSS, token storage, dependencies",
            },
            "graphql": {
                "description": "GraphQL query language for APIs",
                "security_concerns": "Query depth, field authz, introspection, N+1 attacks",
            },
            "sqlalchemy": {
                "description": "SQLAlchemy Python ORM",
                "security_concerns": "ORM SQL injection, WHERE clause, N+1 queries, relationships",
            },
        }

    @staticmethod
    def create_example_prompt(
        framework: str,
        subtype: str,
        language: str,
        example_number: int,
    ) -> str:
        """Create detailed prompt for API with canonical categories"""

        framework_info = PromptTemplates.get_framework_spec(framework)

        # Map subtypes to canonical categories
        category_mapping = {
            "jwt_aud_mismatch": "broken_authentication",
            "jwt_alg_confusion": "broken_authentication",
            "jwt_key_rotation": "broken_authentication",
            "jwt_clock_skew": "broken_authentication",
            "jwt_kid_trust": "broken_authentication",
            "oauth_redirect_uri_bypass": "broken_authentication",
            "oauth_state_not_validated": "broken_authentication",
            "session_fixation": "broken_authentication",
            "refresh_token_storage": "broken_authentication",
            "csrf_samesite_missing": "broken_access_control",
            "csrf_token_not_validated": "broken_access_control",
            "idor_bola": "broken_access_control",
            "idor_id_enumeration": "broken_access_control",
            "fastapi_depends_abuse": "broken_authentication",
            "fastapi_middleware_ordering": "security_misconfiguration",
            "pydantic_coercion": "insecure_design",
            "ssrf_allowlist_bypass": "ssrf",
            "cookie_config": "security_misconfiguration",
            "async_authz_race": "broken_access_control",
            "error_handling_disclosure": "logging_failures",
            "serialization_deserialization": "insecure_design",
            "next_js_server_action_authz": "broken_access_control",
            "next_js_token_storage": "cryptographic_failures",
            "middleware_only_auth": "broken_access_control",
            "unsafe_ssr_exposure": "insecure_design",
            "deserialization": "insecure_design",
            "xss_dangerously_set_inner_html": "injection",
            "xss_dom_based": "injection",
            "xss_markdown_sanitize_bypass": "injection",
            "token_storage_insecure": "cryptographic_failures",
            "dependency_vulnerabilities": "vulnerable_components",
            "insecure_deserialization": "insecure_design",
            "graphql_depth_dos": "ssrf",
            "graphql_field_authz": "broken_access_control",
            "introspection_exposure": "security_misconfiguration",
            "n_plus_one": "insecure_design",
            "mutation_authz": "broken_access_control",
            "circular_reference_dos": "ssrf",
            "csrf": "broken_access_control",
            "error_disclosure": "logging_failures",
            "sql_injection_orm_bypass": "injection",
            "sql_injection_string_concat": "injection",
            "sql_injection_order_by": "injection",
            "where_clause_injection": "injection",
            "default_relationships": "insecure_design",
            "bulk_operations": "insecure_design",
            "session_scope": "broken_authentication",
            "query_builder": "injection",
            "xss_v_html": "injection",
            "composition_api_security": "injection",
            "injection": "injection",
            "auth_failures": "auth_failures",
            "broken_access_control": "broken_access_control",
            "security_misconfiguration": "security_misconfiguration",
            "crypto_failures": "cryptographic_failures",
            "vulnerable_components": "vulnerable_components",
            "insecure_design": "insecure_design",
            "integrity_failures": "integrity_failures",
            "logging_failures": "logging_failures",
            "ssrf": "ssrf",
        }

        category = category_mapping.get(subtype, "injection")

        prompt = f"""You are a security expert generating a training example for SecureCode v2.1.

FRAMEWORK: {framework} ({language})
VULNERABILITY SUBTYPE: {subtype}
EXAMPLE NUMBER: {example_number}
CANONICAL CATEGORY: {category}

CRITICAL REQUIREMENTS:
1. Generate ONLY valid JSON on a SINGLE LINE
2. Use EXACT category value: "{category}" (lowercase_with_underscores)
3. Include BOTH vulnerable and secure code implementations
4. Vulnerable code MUST demonstrate a real security flaw
5. Secure code MUST fix the vulnerability completely
6. Each code block should be 15-30 lines
7. All field values must match schema requirements
8. Do NOT use markdown code blocks or extra text

CANONICAL CATEGORIES (choose exactly one):
- broken_authentication
- broken_access_control
- cryptographic_failures
- injection
- insecure_design
- security_misconfiguration
- vulnerable_components
- auth_failures
- integrity_failures
- logging_failures
- ssrf
- cloud_security
- api_security
- ai_ml_security

JSON STRUCTURE (one line only):
{{
  "id": "{framework}-{subtype}-{example_number:06d}",
  "metadata": {{
    "lang": "{language}",
    "category": "{category}",
    "subcategory": "{subtype}",
    "label_rationale": "1-3 sentences explaining this category",
    "owasp_2021": "A01:2021-...",
    "cwe": "CWE-###",
    "severity": "CRITICAL",
    "complexity": "moderate",
    "created": "{datetime.now().strftime('%Y-%m-%d')}",
    "validated": false,
    "grounding_tier": "T2",
    "framework_native": true,
    "has_variants": false
  }},
  "context": {{
    "real_world_incident": "Brief incident description",
    "impact": "Quantified impact (e.g., X records exposed)",
    "attack_vector": "How attack is executed",
    "cve": null,
    "year": 2024,
    "references": [
      {{"type": "blog|paper", "id_or_url": "url", "publisher": "name", "date_published": "YYYY-MM-DD"}}
    ],
    "incident_tags": ["tag1", "tag2"]
  }},
  "conversations": [
    {{"turn": 1, "from": "human", "value": "Question about implementing feature"}},
    {{"turn": 2, "from": "assistant", "value": "# Real-World Incident\\n[incident]\\n\\n## Vulnerable Implementation\\n[code]\\n\\n## Attack Demonstration\\n[exploit]\\n\\n## Secure Implementation\\n[fixed code]"}},
    {{"turn": 3, "from": "human", "value": "Follow-up question"}},
    {{"turn": 4, "from": "assistant", "value": "# Production Scaling & Defense\\n[operational guidance]"}}
  ],
  "security_assertions": {{
    "exploit_scenario": {{
      "description": "Narrative of exploit (2-4 sentences)",
      "preconditions": ["What must be true"]
    }},
    "secure_properties": [
      "Property that must hold"
    ],
    "negative_properties": [
      "What must NOT be possible"
    ],
    "tooling_signals": [
      {{"tool": "semgrep|bandit", "rule_id": "rule-name", "expected": true}}
    ]
  }},
  "validation": {{
    "syntax_check": "not_tested",
    "security_review": "not_reviewed",
    "code_execution": "not_tested",
    "encoding_check": "not_tested",
    "duplication_check": "not_tested",
    "reviewed_by": "api_generated",
    "review_date": "{datetime.now().strftime('%Y-%m-%d')}",
    "issues": []
  }}
}}

FRAMEWORK CONTEXT:
{framework_info.get(framework, {}).get('description', '')}
Security concerns: {framework_info.get(framework, {}).get('security_concerns', '')}

CRITICAL INSTRUCTIONS:
- Output MUST be valid JSON on a SINGLE LINE
- Do NOT include markdown code blocks (```)
- Do NOT include any text before or after the JSON
- Do NOT use line breaks within the JSON object
- Do NOT include explanatory text
- Response should be ONLY the JSON, nothing else

Now generate the JSON object:"""

        return prompt


class Generator:
    """Main generation orchestrator"""

    def __init__(self, output_dir: str = "./v2-1-examples"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.api_manager = APIManager()
        self.generated_count = 0
        self.failed_count = 0
        self.validation_results = defaultdict(list)

    def generate_examples(
        self,
        frameworks: Optional[List[str]] = None,
        limit_per_framework: Optional[int] = None,
        validate: bool = True,
    ) -> Dict:
        """Generate examples across specified frameworks"""

        if frameworks is None:
            frameworks = list(GenerationConfig.FRAMEWORKS.keys())

        results = {
            "generated": 0,
            "passed": 0,
            "failed": 0,
            "by_framework": defaultdict(lambda: {"generated": 0, "passed": 0, "failed": 0}),
            "errors": [],
        }

        for framework in frameworks:
            if framework not in GenerationConfig.FRAMEWORKS:
                results["errors"].append(f"Unknown framework: {framework}")
                continue

            config = GenerationConfig.FRAMEWORKS[framework]
            target = limit_per_framework or config["target"]

            print(f"\n{'='*60}")
            print(f"Generating {target} examples for {framework}")
            print(f"{'='*60}")

            for example_num in range(1, target + 1):
                # Rotate subtypes
                subtype = config["subtypes"][(example_num - 1) % len(config["subtypes"])]

                # Create prompt
                prompt = PromptTemplates.create_example_prompt(
                    framework=framework,
                    subtype=subtype,
                    language=config["language"],
                    example_number=example_num,
                )

                # Generate
                print(f"  [{example_num}/{target}] Generating {framework}/{subtype}...", end=" ", flush=True)

                response = self.api_manager.generate(
                    api_choice=config["api"],
                    prompt=prompt,
                    max_tokens=4000,
                )

                if not response:
                    print("FAILED (API error)")
                    results["failed"] += 1
                    results["by_framework"][framework]["failed"] += 1
                    self.failed_count += 1
                    continue

                # Validate and clean response
                if validate:
                    is_valid, cleaned_response, errors = self._validate_response(response, framework)
                    if not is_valid:
                        print(f"FAILED (validation: {errors[0] if errors else 'unknown'})")
                        results["failed"] += 1
                        results["by_framework"][framework]["failed"] += 1
                        self.failed_count += 1
                        continue
                    response = cleaned_response

                # Save
                try:
                    example_id = f"{framework}-{subtype}-{example_num:06d}"
                    filename = self.output_dir / f"{example_id}.jsonl"

                    with open(filename, "w") as f:
                        f.write(response + "\n")

                    print(f"OK")
                    results["generated"] += 1
                    results["passed"] += 1
                    results["by_framework"][framework]["generated"] += 1
                    results["by_framework"][framework]["passed"] += 1
                    self.generated_count += 1

                except Exception as e:
                    print(f"FAILED (save error: {str(e)})")
                    results["failed"] += 1
                    results["by_framework"][framework]["failed"] += 1
                    self.failed_count += 1

        return results

    def _validate_response(self, response: str, framework: str) -> Tuple[bool, str, List[str]]:
        """Validate API response and return cleaned response"""
        errors = []

        # Strip markdown code blocks if present
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        # Try to extract JSON from response if it contains extra text
        # Look for the first { and try to find the matching }
        json_obj = None
        if response.startswith("{"):
            # Find matching closing brace
            depth = 0
            end_idx = 0
            for i, char in enumerate(response):
                if char == "{":
                    depth += 1
                elif char == "}":
                    depth -= 1
                    if depth == 0:
                        end_idx = i + 1
                        break

            if end_idx > 0:
                potential_json = response[:end_idx]
                try:
                    json_obj = json.loads(potential_json)
                    response = potential_json  # Use the extracted JSON
                except json.JSONDecodeError:
                    pass  # Fall through to full parse attempt

        # Check if valid JSON
        try:
            obj = json.loads(response)
        except json.JSONDecodeError as e:
            errors.append(f"Invalid JSON: {str(e)}")
            return False, "", errors

        # Canonical categories (must match validator)
        VALID_CATEGORIES = [
            "broken_access_control",
            "cryptographic_failures",
            "injection",
            "insecure_design",
            "security_misconfiguration",
            "vulnerable_components",
            "auth_failures",
            "integrity_failures",
            "logging_failures",
            "ssrf",
            "cloud_security",
            "api_security",
            "ai_ml_security",
            "broken_authentication",
        ]

        # Check mandatory fields
        mandatory_fields = {
            "id": str,
            "metadata": dict,
            "context": dict,
            "conversations": list,
            "security_assertions": dict,
            "validation": dict,
        }

        for field, field_type in mandatory_fields.items():
            if field not in obj:
                errors.append(f"Missing field: {field}")
            elif not isinstance(obj[field], field_type):
                errors.append(f"Wrong type for {field}: expected {field_type.__name__}")

        # Check metadata fields
        if "metadata" in obj:
            required_metadata = [
                "lang", "category", "subcategory", "owasp_2021", "cwe",
                "severity", "complexity", "created", "validated", "grounding_tier",
                "framework_native", "label_rationale"
            ]
            for field in required_metadata:
                if field not in obj["metadata"]:
                    errors.append(f"Missing metadata field: {field}")

            # Validate category is canonical
            if "category" in obj["metadata"]:
                category = obj["metadata"]["category"]
                if category not in VALID_CATEGORIES:
                    errors.append(f"Invalid category: {category} (must be from: {', '.join(VALID_CATEGORIES[:5])}...)")

        return len(errors) == 0, response, errors

    def print_stats(self):
        """Print generation statistics"""
        print(f"\n{'='*60}")
        print("GENERATION STATISTICS")
        print(f"{'='*60}")
        print(f"Generated: {self.generated_count}")
        print(f"Failed: {self.failed_count}")
        print(f"Pass rate: {self.generated_count / (self.generated_count + self.failed_count) * 100:.1f}%")
        print(f"\nAPI Statistics:")
        print(f"  Claude calls: {self.api_manager.stats['claude_calls']}")
        print(f"  Claude tokens: {self.api_manager.stats['claude_tokens']}")
        print(f"  GPT calls: {self.api_manager.stats['gpt_calls']}")
        print(f"  GPT tokens: {self.api_manager.stats['gpt_tokens']}")
        if self.api_manager.stats["failures"]:
            print(f"\nErrors:")
            for error in self.api_manager.stats["failures"][:5]:
                print(f"  - {error}")


def main():
    parser = argparse.ArgumentParser(description="SecureCode v2.1 Generation Orchestrator")
    parser.add_argument(
        "--frameworks",
        type=str,
        default="fastapi,next_js,react,graphql,sqlalchemy",
        help="Comma-separated list of frameworks to generate",
    )
    parser.add_argument(
        "--limit-per-framework",
        type=int,
        default=None,
        help="Limit examples per framework (for testing)",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="./v2-1-examples",
        help="Output directory for generated examples",
    )
    parser.add_argument(
        "--validate",
        action="store_true",
        default=True,
        help="Validate examples before saving",
    )

    args = parser.parse_args()

    frameworks = args.frameworks.split(",") if args.frameworks else None

    generator = Generator(output_dir=args.output_dir)
    results = generator.generate_examples(
        frameworks=frameworks,
        limit_per_framework=args.limit_per_framework,
        validate=args.validate,
    )

    generator.print_stats()

    # Save results
    results_file = Path(args.output_dir) / "generation_results.json"
    with open(results_file, "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nResults saved to {results_file}")
    print(f"Examples saved to {args.output_dir}")


if __name__ == "__main__":
    main()
