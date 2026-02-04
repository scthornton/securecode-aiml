#!/usr/bin/env python3
"""
SecureCode v2.1 Remediation Pipeline
Fixes JSON parsing errors and missing fields in generated examples
"""

import json
import os
import sys
import argparse
import re
from pathlib import Path
from typing import Dict, Tuple, Optional
from collections import defaultdict
from datetime import datetime


class JSONRepair:
    """Repairs malformed JSON from API responses"""

    @staticmethod
    def repair_unterminated_string(json_str: str) -> str:
        """Fix unterminated strings in JSON by finding matching braces"""
        # Try to find the end of the JSON object by matching braces
        depth = 0
        end_idx = 0

        for i, char in enumerate(json_str):
            if char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    end_idx = i + 1
                    break

        if end_idx > 0:
            return json_str[:end_idx]

        # Fallback: try to find the last complete object
        # This is a lossy repair - we'll try to salvage what we can
        return json_str

    @staticmethod
    def escape_unescaped_quotes(json_str: str) -> str:
        """Escape unescaped quotes in string values"""
        # This is a heuristic approach - find strings and ensure quotes are escaped
        result = []
        i = 0
        while i < len(json_str):
            if json_str[i] == '"':
                # Start of string
                result.append('"')
                i += 1
                # Scan until we find the closing quote
                while i < len(json_str):
                    if json_str[i] == '\\':
                        # Escape sequence
                        if i + 1 < len(json_str):
                            result.append(json_str[i])
                            result.append(json_str[i + 1])
                            i += 2
                        else:
                            result.append(json_str[i])
                            i += 1
                    elif json_str[i] == '"':
                        # End of string
                        result.append('"')
                        i += 1
                        break
                    elif json_str[i] == '\n':
                        # Newline in string - should be escaped
                        result.append('\\n')
                        i += 1
                    elif json_str[i] == '\r':
                        # Carriage return - should be escaped
                        result.append('\\r')
                        i += 1
                    else:
                        result.append(json_str[i])
                        i += 1
            else:
                result.append(json_str[i])
                i += 1

        return ''.join(result)

    @staticmethod
    def repair_json(json_str: str) -> Optional[str]:
        """Attempt to repair malformed JSON"""
        # First try as-is
        try:
            json.loads(json_str)
            return json_str
        except json.JSONDecodeError:
            pass

        # Try to truncate to last complete object
        repaired = JSONRepair.repair_unterminated_string(json_str)
        try:
            json.loads(repaired)
            return repaired
        except json.JSONDecodeError:
            pass

        # Try escaping quotes
        repaired = JSONRepair.escape_unescaped_quotes(json_str)
        try:
            json.loads(repaired)
            return repaired
        except json.JSONDecodeError:
            pass

        return None


class FieldCompletion:
    """Adds missing required fields to examples"""

    @staticmethod
    def add_validation_field(obj: Dict) -> Dict:
        """Add missing validation field with default values"""
        if "validation" not in obj:
            obj["validation"] = {
                "syntax_check": "not_tested",
                "security_review": "not_reviewed",
                "code_execution": "not_tested",
                "encoding_check": "not_tested",
                "duplication_check": "not_tested",
                "reviewed_by": "api_generated",
                "review_date": datetime.now().isoformat()[:10],
                "issues": []
            }
        return obj

    @staticmethod
    def ensure_has_variant_field(obj: Dict) -> Dict:
        """Ensure has_variants field exists in metadata"""
        if "metadata" in obj and "has_variants" not in obj["metadata"]:
            obj["metadata"]["has_variants"] = False
        return obj

    @staticmethod
    def ensure_grounding_tier(obj: Dict) -> Dict:
        """Ensure grounding_tier is set (default to T2)"""
        if "metadata" in obj and "grounding_tier" not in obj["metadata"]:
            obj["metadata"]["grounding_tier"] = "T2"
        return obj

    @staticmethod
    def complete_fields(obj: Dict) -> Dict:
        """Add all missing fields with sensible defaults"""
        obj = FieldCompletion.add_validation_field(obj)
        obj = FieldCompletion.ensure_has_variant_field(obj)
        obj = FieldCompletion.ensure_grounding_tier(obj)
        return obj


class RemediationPipeline:
    """Main remediation orchestrator"""

    def __init__(self, input_dir: str, output_dir: str):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.results = {
            "total": 0,
            "repaired": 0,
            "failed": 0,
            "by_type": defaultdict(int),
            "failures": []
        }

    def remediate_all(self) -> Dict:
        """Remediate all examples in directory"""
        for jsonl_file in sorted(self.input_dir.glob("*.jsonl")):
            self.remediate_file(jsonl_file)

        return self.results

    def remediate_file(self, jsonl_file: Path) -> bool:
        """Remediate a single JSONL file"""
        self.results["total"] += 1

        try:
            with open(jsonl_file, 'r') as f:
                content = f.read().strip()

            # Try to parse as JSON
            try:
                obj = json.loads(content)
            except json.JSONDecodeError as e:
                # Try to repair
                repaired_json = JSONRepair.repair_json(content)
                if repaired_json is None:
                    self.results["failed"] += 1
                    self.results["failures"].append({
                        "file": str(jsonl_file),
                        "error": f"Could not repair JSON: {str(e)}"
                    })
                    self.results["by_type"]["json_unrepairable"] += 1
                    return False

                try:
                    obj = json.loads(repaired_json)
                    self.results["by_type"]["json_repaired"] += 1
                except json.JSONDecodeError as repair_error:
                    self.results["failed"] += 1
                    self.results["failures"].append({
                        "file": str(jsonl_file),
                        "error": f"Could not parse repaired JSON: {str(repair_error)}"
                    })
                    self.results["by_type"]["json_unrepairable"] += 1
                    return False

            # Add missing fields
            obj = FieldCompletion.complete_fields(obj)
            self.results["by_type"]["fields_completed"] += 1

            # Write to output
            output_file = self.output_dir / jsonl_file.name
            with open(output_file, 'w') as f:
                json.dump(obj, f)

            self.results["repaired"] += 1
            return True

        except Exception as e:
            self.results["failed"] += 1
            self.results["failures"].append({
                "file": str(jsonl_file),
                "error": f"Unexpected error: {str(e)}"
            })
            return False

    def print_report(self):
        """Print remediation report"""
        print("\n" + "=" * 60)
        print("REMEDIATION REPORT")
        print("=" * 60)
        print(f"Total files: {self.results['total']}")
        print(f"Successfully remediated: {self.results['repaired']}")
        print(f"Failed: {self.results['failed']}")
        print(f"\nBy type:")
        for repair_type, count in self.results['by_type'].items():
            print(f"  {repair_type}: {count}")

        if self.results['failures']:
            print(f"\nFailures ({len(self.results['failures'])}):")
            for failure in self.results['failures'][:10]:  # Show first 10
                print(f"  {failure['file']}: {failure['error']}")
            if len(self.results['failures']) > 10:
                print(f"  ... and {len(self.results['failures']) - 10} more")


def main():
    parser = argparse.ArgumentParser(
        description="Remediate malformed SecureCode examples"
    )
    parser.add_argument(
        "--input-dir",
        required=True,
        help="Directory containing generated examples"
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        help="Output directory for remediated examples"
    )

    args = parser.parse_args()

    pipeline = RemediationPipeline(args.input_dir, args.output_dir)
    results = pipeline.remediate_all()
    pipeline.print_report()

    return 0 if results['failed'] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
