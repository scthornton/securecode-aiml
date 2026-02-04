#!/usr/bin/env python3
"""
SecureCode v2.1 Validation Pipeline
Validates generated examples for schema, syntax, and deduplication
"""

import json
import os
import sys
import argparse
import hashlib
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from collections import defaultdict


class SchemaValidator:
    """Validates JSON schema compliance"""

    OWASP_CATEGORIES = [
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

    SUBTYPES = [
        "jwt_aud_mismatch",
        "jwt_alg_confusion",
        "jwt_key_rotation",
        "jwt_clock_skew",
        "jwt_kid_trust",
        "oauth_redirect_uri_bypass",
        "oauth_state_not_validated",
        "session_fixation",
        "refresh_token_storage",
        "csrf_samesite_missing",
        "csrf_token_not_validated",
        "csrf_origin_check",
        "idor_bola",
        "idor_id_enumeration",
        "ssrf_allowlist_bypass",
        "ssrf_dns_rebind",
        "ssrf_ip_range_bypass",
        "xss_dangerously_set_inner_html",
        "xss_markdown_sanitize_bypass",
        "xss_dom_based",
        "sql_injection_orm_bypass",
        "sql_injection_string_concat",
        "sql_injection_order_by",
        "command_injection_unvalidated",
        "insecure_deserialization",
        "crypto_weak_random",
        "crypto_hardcoded_key",
        "graphql_depth_dos",
        "graphql_field_authz",
        "fastapi_depends_abuse",
        "fastapi_middleware_ordering",
        "next_js_server_action_authz",
        "next_js_token_storage",
        "cookie_scope_bypass",
        "security_misconfiguration_header",
        "pydantic_coercion",
        "async_authz_race",
        "error_handling_disclosure",
        "serialization_deserialization",
        "middleware_only_auth",
        "unsafe_ssr_exposure",
        "deserialization",
        "token_storage_insecure",
        "dependency_vulnerabilities",
        "introspection_exposure",
        "n_plus_one",
        "mutation_authz",
        "circular_reference_dos",
        "csrf",
        "error_disclosure",
        "where_clause_injection",
        "default_relationships",
        "bulk_operations",
        "session_scope",
        "query_builder",
        "xss_v_html",
        "composition_api_security",
        "ssrf_allowlist_bypass",
        "cookie_config",
        "broken_access_control",
        "auth_failures",
        "security_misconfiguration",
        "crypto_failures",
        "insecure_design",
        "integrity_failures",
        "logging_failures",
        "vulnerable_components",
    ]

    LANGUAGES = [
        "python",
        "javascript",
        "typescript",
        "java",
        "go",
        "php",
        "csharp",
        "ruby",
        "rust",
        "yaml",
        "kotlin",
    ]

    @staticmethod
    def validate(obj: Dict) -> Tuple[bool, List[str]]:
        """Validate JSON object"""
        errors = []

        # Top-level fields
        required_fields = {"id", "metadata", "context", "conversations", "security_assertions", "validation"}
        if not required_fields.issubset(obj.keys()):
            missing = required_fields - set(obj.keys())
            errors.append(f"Missing top-level fields: {missing}")
            return False, errors

        # Metadata validation
        metadata = obj.get("metadata", {})
        required_metadata = {
            "lang",
            "category",
            "subcategory",
            "label_rationale",
            "owasp_2021",
            "cwe",
            "severity",
            "complexity",
            "created",
            "validated",
            "grounding_tier",
            "framework_native",
        }

        if not required_metadata.issubset(metadata.keys()):
            missing = required_metadata - set(metadata.keys())
            errors.append(f"Missing metadata fields: {missing}")

        # Validate enum values
        if "lang" in metadata and metadata["lang"] not in SchemaValidator.LANGUAGES:
            errors.append(f"Invalid language: {metadata['lang']}")

        if "category" in metadata and metadata["category"] not in SchemaValidator.OWASP_CATEGORIES:
            errors.append(f"Invalid category: {metadata['category']}")

        if "subcategory" in metadata and metadata["subcategory"] not in SchemaValidator.SUBTYPES:
            errors.append(f"Invalid subtype: {metadata['subcategory']}")

        if "severity" in metadata and metadata["severity"] not in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
            errors.append(f"Invalid severity: {metadata['severity']}")

        if "grounding_tier" in metadata and metadata["grounding_tier"] not in ["T1", "T2", "T3", "T4"]:
            errors.append(f"Invalid grounding_tier: {metadata['grounding_tier']}")

        # Conversations validation
        conversations = obj.get("conversations", [])
        if len(conversations) != 4:
            errors.append(f"Expected 4 conversation turns, got {len(conversations)}")

        # Security assertions validation
        assertions = obj.get("security_assertions", {})
        if "exploit_scenario" not in assertions:
            errors.append("Missing exploit_scenario in security_assertions")
        if "secure_properties" not in assertions:
            errors.append("Missing secure_properties in security_assertions")
        if "negative_properties" not in assertions:
            errors.append("Missing negative_properties in security_assertions")

        return len(errors) == 0, errors


class SyntaxValidator:
    """Validates code syntax by execution"""

    @staticmethod
    def extract_code_blocks(conversations: List[Dict]) -> List[Tuple[str, str]]:
        """Extract vulnerable and secure code from conversations"""
        code_blocks = []

        for turn in conversations:
            value = turn.get("value", "")

            # Look for vulnerable code block
            if "VULNERABLE" in value or "vulnerable" in value.upper():
                lines = value.split("\n")
                in_code = False
                code = []
                for line in lines:
                    if "```" in line:
                        if in_code:
                            code_blocks.append(("vulnerable", "\n".join(code)))
                            code = []
                            in_code = False
                        else:
                            in_code = True
                    elif in_code:
                        code.append(line)

            # Look for secure code block
            if "SECURE" in value or "secure" in value.upper():
                lines = value.split("\n")
                in_code = False
                code = []
                for line in lines:
                    if "```" in line:
                        if in_code:
                            code_blocks.append(("secure", "\n".join(code)))
                            code = []
                            in_code = False
                        else:
                            in_code = True
                    elif in_code:
                        code.append(line)

        return code_blocks

    @staticmethod
    def validate_python(code: str) -> Tuple[bool, Optional[str]]:
        """Validate Python code syntax"""
        try:
            compile(code, "<string>", "exec")
            return True, None
        except SyntaxError as e:
            return False, f"Python syntax error: {str(e)}"

    @staticmethod
    def validate_javascript(code: str) -> Tuple[bool, Optional[str]]:
        """Validate JavaScript syntax via Node.js"""
        try:
            with tempfile.NamedTemporaryFile(mode="w", suffix=".js", delete=False) as f:
                f.write(code)
                f.flush()
                result = subprocess.run(
                    ["node", "--check", f.name],
                    capture_output=True,
                    timeout=5,
                )
                os.unlink(f.name)
                if result.returncode != 0:
                    return False, f"JavaScript syntax error: {result.stderr.decode()}"
                return True, None
        except Exception as e:
            return False, f"JavaScript validation error: {str(e)}"

    @staticmethod
    def validate_typescript(code: str) -> Tuple[bool, Optional[str]]:
        """Validate TypeScript syntax via Node.js/ts-node"""
        try:
            # TypeScript validation; fallback to JavaScript if ts-node not available
            return SyntaxValidator.validate_javascript(code)
        except Exception as e:
            return False, f"TypeScript validation error: {str(e)}"

    @staticmethod
    def validate(obj: Dict) -> Tuple[bool, List[str]]:
        """Validate code syntax"""
        errors = []
        language = obj.get("metadata", {}).get("lang", "unknown")
        conversations = obj.get("conversations", [])

        code_blocks = SyntaxValidator.extract_code_blocks(conversations)

        for code_type, code in code_blocks:
            if language == "python":
                is_valid, error = SyntaxValidator.validate_python(code)
            elif language in ["javascript", "typescript"]:
                is_valid, error = SyntaxValidator.validate_javascript(code)
            else:
                # Skip validation for languages we can't validate
                continue

            if not is_valid:
                errors.append(f"{code_type} code: {error}")

        return len(errors) == 0, errors


class DeduplicationValidator:
    """Detects duplicate examples using concept hash"""

    @staticmethod
    def calculate_concept_hash(obj: Dict) -> str:
        """Calculate concept hash for deduplication"""
        metadata = obj.get("metadata", {})
        category = metadata.get("category", "unknown")
        subcategory = metadata.get("subcategory", "unknown")

        # Extract framework from ID
        obj_id = obj.get("id", "unknown")
        framework = obj_id.split("-")[0] if "-" in obj_id else "unknown"

        # Calculate hash
        concept_string = f"{category}|{subcategory}|{framework}"
        return hashlib.sha256(concept_string.encode()).hexdigest()[:16]

    @staticmethod
    def check_duplicates(examples: List[Dict]) -> Tuple[int, List[str]]:
        """Check for duplicates in example list"""
        hashes = {}
        duplicates = []

        for example in examples:
            concept_hash = DeduplicationValidator.calculate_concept_hash(example)
            example_id = example.get("id", "unknown")

            if concept_hash in hashes:
                duplicates.append(f"{example_id} (hash: {concept_hash}) - duplicate of {hashes[concept_hash]}")
            else:
                hashes[concept_hash] = example_id

        return len(duplicates), duplicates


class ValidationPipeline:
    """Main validation orchestrator"""

    def __init__(self, input_dir: str):
        self.input_dir = Path(input_dir)
        self.results = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "by_check": defaultdict(lambda: {"passed": 0, "failed": 0}),
            "failures": defaultdict(list),
        }

    def validate_all(self) -> Dict:
        """Validate all examples in directory"""
        examples = []

        for jsonl_file in self.input_dir.glob("*.jsonl"):
            try:
                with open(jsonl_file) as f:
                    obj = json.load(f)
                    examples.append((jsonl_file.name, obj))
            except Exception as e:
                self.results["failed"] += 1
                self.results["by_check"]["load_json"]["failed"] += 1
                self.results["failures"]["load_json"].append(f"{jsonl_file.name}: {str(e)}")

        self.results["total"] = len(examples)

        print(f"Validating {self.results['total']} examples...")
        print(f"{'='*60}")

        for filename, obj in examples:
            print(f"Validating {filename}...", end=" ", flush=True)
            errors = []

            # Schema validation
            schema_valid, schema_errors = SchemaValidator.validate(obj)
            if not schema_valid:
                errors.extend(schema_errors)
                self.results["by_check"]["schema"]["failed"] += 1
            else:
                self.results["by_check"]["schema"]["passed"] += 1

            # Syntax validation (only if schema valid)
            if schema_valid:
                syntax_valid, syntax_errors = SyntaxValidator.validate(obj)
                if not syntax_valid:
                    errors.extend(syntax_errors)
                    self.results["by_check"]["syntax"]["failed"] += 1
                else:
                    self.results["by_check"]["syntax"]["passed"] += 1

            if errors:
                print(f"FAILED ({len(errors)} errors)")
                for error in errors:
                    self.results["failures"]["validation_errors"].append(f"{filename}: {error}")
                self.results["failed"] += 1
            else:
                print("OK")
                self.results["passed"] += 1

        # Check for duplicates
        print(f"\nChecking for duplicates...")
        dup_count, duplicates = DeduplicationValidator.check_duplicates([obj for _, obj in examples])
        self.results["by_check"]["deduplication"] = {
            "passed": self.results["total"] - dup_count,
            "failed": dup_count,
        }
        if duplicates:
            self.results["failures"]["duplicates"] = duplicates

        return self.results

    def print_report(self):
        """Print validation report"""
        print(f"\n{'='*60}")
        print("VALIDATION REPORT")
        print(f"{'='*60}")
        print(f"Total examples: {self.results['total']}")
        print(f"Passed: {self.results['passed']} ({self.results['passed'] / self.results['total'] * 100:.1f}%)")
        print(f"Failed: {self.results['failed']}")

        print(f"\nBy check:")
        for check, results in self.results["by_check"].items():
            total = results["passed"] + results["failed"]
            pct = results["passed"] / total * 100 if total > 0 else 0
            print(f"  {check}: {results['passed']}/{total} ({pct:.1f}%)")

        if self.results["failures"]:
            print(f"\nFailures:")
            for check, failures in self.results["failures"].items():
                print(f"  {check}:")
                for failure in failures[:5]:  # Show first 5
                    print(f"    - {failure}")
                if len(failures) > 5:
                    print(f"    ... and {len(failures) - 5} more")


def main():
    parser = argparse.ArgumentParser(description="SecureCode v2.1 Validation Pipeline")
    parser.add_argument("--input-dir", type=str, default="./v2-1-examples", help="Input directory")
    parser.add_argument("--output-report", type=str, default=None, help="Save report to file")

    args = parser.parse_args()

    validator = ValidationPipeline(args.input_dir)
    results = validator.validate_all()
    validator.print_report()

    if args.output_report:
        with open(args.output_report, "w") as f:
            json.dump(results, f, indent=2)
        print(f"\nReport saved to {args.output_report}")


if __name__ == "__main__":
    main()
