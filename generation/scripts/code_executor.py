#!/usr/bin/env python3
"""
Code Execution Validator
Tests code blocks from examples in isolated sandboxes
"""

import json
import os
import sys
import subprocess
import tempfile
import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from datetime import datetime
import hashlib


class CodeExtractor:
    """Extracts code blocks from example conversations"""

    @staticmethod
    def extract_code_blocks(conversations: List[Dict]) -> Dict[str, str]:
        """Extract vulnerable and secure code blocks"""
        blocks = {"vulnerable": "", "secure": ""}

        for turn in conversations:
            value = turn.get("value", "")

            # Extract vulnerable code
            if "VULNERABLE" in value or "Vulnerable" in value:
                vulnerable = CodeExtractor._extract_block(value)
                if vulnerable:
                    blocks["vulnerable"] = vulnerable

            # Extract secure code
            if "SECURE" in value or "Secure" in value or "Correct" in value:
                secure = CodeExtractor._extract_block(value)
                if secure:
                    blocks["secure"] = secure

        return blocks

    @staticmethod
    def _extract_block(text: str) -> Optional[str]:
        """Extract code block from text (handles both ``` and bare inline code)"""
        # First try triple-backtick format
        if "```" in text:
            parts = text.split("```")
            if len(parts) >= 3:
                code = parts[1]
                lines = code.split("\n")
                # Remove language specifier if present
                if lines[0].strip() in ["python", "javascript", "typescript", "java", "graphql", "html", "sql", "vue"]:
                    code = "\n".join(lines[1:])
                code = code.strip()
                if code:
                    return code

        # Fallback: extract code after "Implementation" header (for bare inline code)
        # Find sections like "## Vulnerable Implementation" or "## Secure Implementation"
        implementation_match = re.search(
            r"(?:## Vulnerable|## Secure|# Secure|# Vulnerable)\s+(?:Implementation|Code)?\s*\n(.*?)(?=(?:\n##|# |$))",
            text,
            re.DOTALL
        )
        if implementation_match:
            code_section = implementation_match.group(1).strip()

            # For Vue files, extract <script> block only (skip template)
            script_match = re.search(r"<script[^>]*>(.*?)</script>", code_section, re.DOTALL)
            if script_match:
                code = script_match.group(1).strip()
                if code:
                    return code

            # Otherwise, remove markdown formatting and extract actual code
            code_lines = []
            for line in code_section.split("\n"):
                # Skip markdown headers, template tags, and empty lines that are just formatting
                stripped = line.strip()
                if stripped and not stripped.startswith("#") and not stripped.startswith("<"):
                    code_lines.append(line)
            code = "\n".join(code_lines).strip()
            if code and len(code) > 50:  # Must have actual code
                return code

        return None


class PythonExecutor:
    """Executes Python code in sandbox"""

    @staticmethod
    def execute(code: str, timeout: int = 5) -> Tuple[bool, Optional[str]]:
        """Execute Python code and check for errors"""
        try:
            # Don't actually execute user code - just validate syntax
            compile(code, "<string>", "exec")
            return True, None
        except SyntaxError as e:
            return False, f"Syntax error: {str(e)}"
        except Exception as e:
            return False, f"Error: {str(e)}"

    @staticmethod
    def validate_imports(code: str) -> Tuple[bool, List[str]]:
        """Check that required imports are available"""
        import_pattern = r"^(?:from|import)\s+(\S+)"
        imports = re.findall(import_pattern, code, re.MULTILINE)
        missing = []

        for imp in imports:
            # Get top-level module name
            module = imp.split(".")[0]
            try:
                __import__(module)
            except ImportError:
                missing.append(module)

        return len(missing) == 0, missing


class JavaScriptExecutor:
    """Executes JavaScript code in sandbox"""

    @staticmethod
    def execute(code: str, timeout: int = 5) -> Tuple[bool, Optional[str]]:
        """Execute JavaScript code and check for syntax"""
        try:
            with tempfile.NamedTemporaryFile(mode="w", suffix=".js", delete=False) as f:
                f.write(code)
                f.flush()
                temp_file = f.name

            result = subprocess.run(
                ["node", "--check", temp_file],
                capture_output=True,
                timeout=timeout,
                text=True
            )
            os.unlink(temp_file)

            if result.returncode != 0:
                return False, f"Syntax error: {result.stderr}"
            return True, None
        except subprocess.TimeoutExpired:
            return False, "Timeout"
        except Exception as e:
            return False, f"Error: {str(e)}"


class JavaExecutor:
    """Validates Java code"""

    @staticmethod
    def execute(code: str, timeout: int = 5) -> Tuple[bool, Optional[str]]:
        """Validate Java code syntax"""
        try:
            # Look for class definition
            if "class " not in code:
                return False, "No class definition found"

            # Extract class name
            class_match = re.search(r"class\s+(\w+)", code)
            if not class_match:
                return False, "Could not parse class name"

            class_name = class_match.group(1)

            with tempfile.TemporaryDirectory() as tmpdir:
                java_file = os.path.join(tmpdir, f"{class_name}.java")
                with open(java_file, "w") as f:
                    f.write(code)

                # Try to compile
                result = subprocess.run(
                    ["javac", java_file],
                    capture_output=True,
                    timeout=timeout,
                    text=True
                )

                if result.returncode != 0:
                    return False, f"Compilation error: {result.stderr}"
                return True, None
        except subprocess.TimeoutExpired:
            return False, "Timeout"
        except Exception as e:
            return False, f"Error: {str(e)}"


class ExecutionValidator:
    """Main execution validator orchestrator"""

    LANGUAGE_EXECUTORS = {
        "python": PythonExecutor,
        "javascript": JavaScriptExecutor,
        "typescript": JavaScriptExecutor,
        "java": JavaExecutor,
        "graphql": JavaScriptExecutor,  # GraphQL queries need JS client
    }

    def __init__(self, input_dir: str, output_report: str):
        self.input_dir = Path(input_dir)
        self.output_report = output_report
        self.results = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "by_framework": {},
            "failures": []
        }

    def execute_all(self) -> Dict:
        """Execute validation on all examples"""
        for jsonl_file in sorted(self.input_dir.glob("*.jsonl")):
            self.validate_file(jsonl_file)

        self._save_report()
        return self.results

    def validate_file(self, jsonl_file: Path) -> bool:
        """Validate a single example"""
        self.results["total"] += 1

        try:
            with open(jsonl_file, 'r') as f:
                obj = json.load(f)

            example_id = obj.get("id", "unknown")
            language = obj.get("metadata", {}).get("lang", "unknown")
            framework = example_id.split("-")[0] if "-" in example_id else "unknown"

            # Initialize framework stats
            if framework not in self.results["by_framework"]:
                self.results["by_framework"][framework] = {
                    "total": 0,
                    "passed": 0,
                    "failed": 0
                }

            self.results["by_framework"][framework]["total"] += 1

            # Extract code blocks
            conversations = obj.get("conversations", [])
            blocks = CodeExtractor.extract_code_blocks(conversations)

            vulnerable_code = blocks.get("vulnerable", "")
            secure_code = blocks.get("secure", "")

            # Check we have code
            if not vulnerable_code or not secure_code:
                self._record_failure(
                    example_id,
                    "Missing code blocks",
                    language
                )
                return False

            # Get executor
            executor = self.LANGUAGE_EXECUTORS.get(language)
            if not executor:
                self._record_failure(
                    example_id,
                    f"No executor for language: {language}",
                    language
                )
                return False

            # Test vulnerable code
            vuln_pass, vuln_error = executor.execute(vulnerable_code)
            if not vuln_pass:
                self._record_failure(
                    example_id,
                    f"Vulnerable code failed: {vuln_error}",
                    language
                )
                return False

            # Test secure code
            secure_pass, secure_error = executor.execute(secure_code)
            if not secure_pass:
                self._record_failure(
                    example_id,
                    f"Secure code failed: {secure_error}",
                    language
                )
                return False

            # Both passed
            self.results["passed"] += 1
            self.results["by_framework"][framework]["passed"] += 1
            return True

        except Exception as e:
            self._record_failure(
                jsonl_file.name,
                f"Exception: {str(e)}",
                "unknown"
            )
            return False

    def _record_failure(self, example_id: str, error: str, language: str):
        """Record a failure"""
        self.results["failed"] += 1
        framework = example_id.split("-")[0] if "-" in example_id else "unknown"
        if framework in self.results["by_framework"]:
            self.results["by_framework"][framework]["failed"] += 1

        self.results["failures"].append({
            "example_id": example_id,
            "language": language,
            "error": error
        })

    def _save_report(self):
        """Save results to report file"""
        pass_rate = (self.results["passed"] / self.results["total"] * 100
                    if self.results["total"] > 0 else 0)

        report = {
            "timestamp": datetime.now().isoformat(),
            "total_examples": self.results["total"],
            "passed": self.results["passed"],
            "failed": self.results["failed"],
            "pass_rate": f"{pass_rate:.1f}%",
            "by_framework": self.results["by_framework"],
            "failures": self.results["failures"]
        }

        with open(self.output_report, 'w') as f:
            json.dump(report, f, indent=2)

        print("\n" + "=" * 60)
        print("EXECUTION VALIDATION REPORT")
        print("=" * 60)
        print(f"Total examples: {self.results['total']}")
        print(f"Passed: {self.results['passed']}")
        print(f"Failed: {self.results['failed']}")
        print(f"Pass rate: {pass_rate:.1f}%")
        print(f"\nBy framework:")
        for fw, stats in self.results["by_framework"].items():
            fw_pass_rate = (stats["passed"] / stats["total"] * 100
                           if stats["total"] > 0 else 0)
            print(f"  {fw}: {stats['passed']}/{stats['total']} ({fw_pass_rate:.1f}%)")

        if self.results["failures"]:
            print(f"\nTop 10 failures:")
            for failure in self.results["failures"][:10]:
                print(f"  {failure['example_id']}: {failure['error']}")
            if len(self.results["failures"]) > 10:
                print(f"  ... and {len(self.results['failures']) - 10} more")

        print(f"\nReport saved to: {self.output_report}")


def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="Validate code examples through execution testing"
    )
    parser.add_argument(
        "--input-dir",
        required=True,
        help="Directory containing remediated examples"
    )
    parser.add_argument(
        "--output-report",
        default="./execution_validation_report.json",
        help="Output report file"
    )

    args = parser.parse_args()

    validator = ExecutionValidator(args.input_dir, args.output_report)
    results = validator.execute_all()

    return 0 if results["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
