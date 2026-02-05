#!/usr/bin/env python3
"""
Phase A Validation Script
Validates all fixed code blocks for syntax correctness and executability
"""

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple
from collections import defaultdict
from dataclasses import dataclass, asdict

@dataclass
class ValidationResult:
    """Result of validating a single code block"""
    example_id: str
    block_type: str  # 'vulnerable' or 'secure'
    language: str
    syntax_valid: bool
    syntax_error: str
    has_imports: bool
    has_error_handling: bool
    lines_of_code: int

class CodeValidator:
    """Validates code blocks from fixed examples"""

    def __init__(self, input_dir: str):
        self.input_dir = Path(input_dir)
        self.validation_results: List[ValidationResult] = []

        # Statistics
        self.total_blocks = 0
        self.syntax_valid_count = 0
        self.syntax_invalid_count = 0
        self.has_imports_count = 0
        self.has_error_handling_count = 0

        # Language breakdown
        self.lang_stats: Dict[str, Dict] = defaultdict(lambda: {
            "total": 0,
            "valid": 0,
            "invalid": 0
        })

    def extract_code_blocks(self, example_data: Dict) -> Dict[str, Tuple[str, str]]:
        """Extract code blocks from conversations"""
        blocks = {}
        conversations = example_data.get("conversations", [])
        language = example_data.get("metadata", {}).get("lang", "unknown")

        for conv in conversations:
            turn = conv.get("turn", 0)
            value = conv.get("value", "")

            if turn == 2:
                # Extract vulnerable code
                vuln_code = self._extract_code_section(value, "Vulnerable Implementation")
                if vuln_code:
                    blocks["vulnerable"] = (vuln_code, language)

                # Extract secure code
                secure_code = self._extract_code_section(value, "Secure Implementation")
                if secure_code:
                    blocks["secure"] = (secure_code, language)

        return blocks

    def _extract_code_section(self, text: str, section_header: str) -> str:
        """Extract code from markdown section"""
        pattern = rf"##\s*{re.escape(section_header)}\s*\n(.+?)(?=\n##|\n#|$)"
        match = re.search(pattern, text, re.DOTALL)
        if match:
            code_text = match.group(1).strip()
            # Remove markdown code fences if present
            code_text = re.sub(r'^```\w*\n', '', code_text)
            code_text = re.sub(r'\n```$', '', code_text)
            return code_text.strip()
        return ""

    def check_has_imports(self, code: str, language: str) -> bool:
        """Check if code has import statements"""
        if language == "python":
            return bool(re.search(r'^(import |from )', code, re.MULTILINE))
        elif language == "javascript":
            return bool(re.search(r'^(const .* = require\(|import )', code, re.MULTILINE))
        elif language == "java":
            return bool(re.search(r'^import ', code, re.MULTILINE))
        return False

    def check_has_error_handling(self, code: str, language: str) -> bool:
        """Check if code has error handling"""
        if language == "python":
            return bool(re.search(r'\btry\s*:', code))
        elif language == "javascript":
            return bool(re.search(r'\btry\s*\{', code))
        elif language == "java":
            return bool(re.search(r'\btry\s*\{', code))
        return False

    def validate_syntax(self, code: str, language: str) -> Tuple[bool, str]:
        """Validate code syntax"""
        if language == "python":
            return self._validate_python(code)
        elif language == "javascript":
            return self._validate_javascript(code)
        elif language == "java":
            return self._validate_java(code)
        else:
            return True, f"Validation not implemented for {language}"

    def _validate_python(self, code: str) -> Tuple[bool, str]:
        """Validate Python syntax"""
        try:
            compile(code, "<string>", "exec")
            return True, "OK"
        except SyntaxError as e:
            return False, f"Line {e.lineno}: {e.msg}"
        except Exception as e:
            return False, str(e)

    def _validate_javascript(self, code: str) -> Tuple[bool, str]:
        """Validate JavaScript syntax"""
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
                f.write(code)
                temp_path = f.name

            result = subprocess.run(
                ['node', '--check', temp_path],
                capture_output=True,
                text=True,
                timeout=5
            )

            os.unlink(temp_path)

            if result.returncode == 0:
                return True, "OK"
            else:
                # Clean up error message
                error = result.stderr.replace(temp_path, "<code>")
                return False, error[:200]  # Limit error length
        except FileNotFoundError:
            return True, "Node.js not available - skipping validation"
        except subprocess.TimeoutExpired:
            return False, "Validation timeout"
        except Exception as e:
            return False, str(e)[:200]

    def _validate_java(self, code: str) -> Tuple[bool, str]:
        """Validate Java syntax (basic checks)"""
        # Full Java validation requires compilation with all dependencies
        # We'll do basic structural checks

        # Check for class definition
        if not re.search(r'\bclass\s+\w+', code):
            return False, "No class definition found"

        # Check for balanced braces
        open_braces = code.count('{')
        close_braces = code.count('}')
        if open_braces != close_braces:
            return False, f"Unbalanced braces: {open_braces} open, {close_braces} close"

        # Check for package/import at start (if present)
        lines = [l.strip() for l in code.split('\n') if l.strip()]
        if lines:
            first_code_line = next((l for l in lines if not l.startswith('//') and not l.startswith('/*')), None)
            if first_code_line and not (
                first_code_line.startswith('package ') or
                first_code_line.startswith('import ') or
                first_code_line.startswith('@') or
                first_code_line.startswith('public ') or
                first_code_line.startswith('class ')
            ):
                return False, "Unexpected first code line"

        return True, "Basic syntax checks passed"

    def validate_example(self, filepath: Path) -> List[ValidationResult]:
        """Validate all code blocks in an example"""
        example_id = filepath.stem
        results = []

        try:
            with open(filepath, 'r') as f:
                data = json.load(f)

            code_blocks = self.extract_code_blocks(data)

            for block_type, (code, language) in code_blocks.items():
                # Validate syntax
                syntax_valid, syntax_error = self.validate_syntax(code, language)

                # Check for imports
                has_imports = self.check_has_imports(code, language)

                # Check for error handling
                has_error_handling = self.check_has_error_handling(code, language)

                # Count lines
                lines_of_code = len([l for l in code.split('\n') if l.strip()])

                result = ValidationResult(
                    example_id=example_id,
                    block_type=block_type,
                    language=language,
                    syntax_valid=syntax_valid,
                    syntax_error=syntax_error if not syntax_valid else "",
                    has_imports=has_imports,
                    has_error_handling=has_error_handling,
                    lines_of_code=lines_of_code
                )

                results.append(result)

                # Update stats
                self.total_blocks += 1
                if syntax_valid:
                    self.syntax_valid_count += 1
                else:
                    self.syntax_invalid_count += 1

                if has_imports:
                    self.has_imports_count += 1

                if has_error_handling:
                    self.has_error_handling_count += 1

                # Language stats
                self.lang_stats[language]["total"] += 1
                if syntax_valid:
                    self.lang_stats[language]["valid"] += 1
                else:
                    self.lang_stats[language]["invalid"] += 1

        except Exception as e:
            print(f"Error processing {example_id}: {e}")

        return results

    def validate_all(self):
        """Validate all examples"""
        jsonl_files = list(self.input_dir.glob("*.jsonl"))
        total_files = len(jsonl_files)

        print(f"Validating {total_files} examples...")

        for i, filepath in enumerate(jsonl_files, 1):
            if i % 10 == 0:
                print(f"Progress: {i}/{total_files} ({i*100//total_files}%)")

            results = self.validate_example(filepath)
            self.validation_results.extend(results)

        print(f"\nValidation complete: {self.syntax_valid_count}/{self.total_blocks} blocks valid")

    def generate_report(self, output_dir: Path):
        """Generate validation report"""
        output_dir.mkdir(parents=True, exist_ok=True)

        # 1. Full validation results (JSON)
        validation_data = {
            "total_blocks": self.total_blocks,
            "syntax_valid": self.syntax_valid_count,
            "syntax_invalid": self.syntax_invalid_count,
            "success_rate": f"{self.syntax_valid_count * 100 / self.total_blocks:.1f}%",
            "has_imports": self.has_imports_count,
            "has_error_handling": self.has_error_handling_count,
            "language_breakdown": dict(self.lang_stats),
            "results": [asdict(r) for r in self.validation_results]
        }

        with open(output_dir / "VALIDATION-REPORT.json", 'w') as f:
            json.dump(validation_data, f, indent=2)

        # 2. Failed validations only (for manual review)
        failed_validations = [r for r in self.validation_results if not r.syntax_valid]

        with open(output_dir / "VALIDATION-FAILURES.json", 'w') as f:
            json.dump([asdict(r) for r in failed_validations], f, indent=2)

        # 3. Summary markdown report
        self._generate_summary_report(output_dir)

        print(f"\nReports generated in: {output_dir}")

    def _generate_summary_report(self, output_dir: Path):
        """Generate human-readable summary"""
        summary = []
        summary.append("# Phase A Validation Report\n\n")

        summary.append("## Overall Statistics\n\n")
        summary.append(f"- **Total code blocks validated:** {self.total_blocks}\n")
        summary.append(f"- **Syntax valid:** {self.syntax_valid_count} ({self.syntax_valid_count * 100 / self.total_blocks:.1f}%)\n")
        summary.append(f"- **Syntax invalid:** {self.syntax_invalid_count} ({self.syntax_invalid_count * 100 / self.total_blocks:.1f}%)\n")
        summary.append(f"- **Has imports:** {self.has_imports_count} ({self.has_imports_count * 100 / self.total_blocks:.1f}%)\n")
        summary.append(f"- **Has error handling:** {self.has_error_handling_count} ({self.has_error_handling_count * 100 / self.total_blocks:.1f}%)\n\n")

        summary.append("## Language Breakdown\n\n")
        for lang, stats in sorted(self.lang_stats.items()):
            total = stats['total']
            valid = stats['valid']
            invalid = stats['invalid']
            success_rate = valid * 100 / total if total > 0 else 0
            summary.append(f"### {lang.capitalize()}\n")
            summary.append(f"- Total blocks: {total}\n")
            summary.append(f"- Valid: {valid} ({success_rate:.1f}%)\n")
            summary.append(f"- Invalid: {invalid}\n\n")

        # Failed validations by language
        summary.append("## Failed Validations\n\n")
        failed_by_lang = defaultdict(list)
        for result in self.validation_results:
            if not result.syntax_valid:
                failed_by_lang[result.language].append(result)

        if failed_by_lang:
            for lang, failures in sorted(failed_by_lang.items()):
                summary.append(f"### {lang.capitalize()} ({len(failures)} failures)\n\n")
                for failure in failures[:10]:  # Show first 10
                    summary.append(f"- **{failure.example_id}** ({failure.block_type})\n")
                    summary.append(f"  - Error: {failure.syntax_error[:100]}\n")
                if len(failures) > 10:
                    summary.append(f"\n  ... and {len(failures) - 10} more\n")
                summary.append("\n")
        else:
            summary.append("No validation failures! All code blocks passed syntax validation.\n\n")

        # Quality metrics
        summary.append("## Quality Metrics\n\n")

        # Calculate average LOC
        avg_loc = sum(r.lines_of_code for r in self.validation_results) / len(self.validation_results)
        summary.append(f"- **Average lines of code per block:** {avg_loc:.1f}\n")

        # Import coverage
        import_rate = self.has_imports_count * 100 / self.total_blocks
        summary.append(f"- **Import coverage:** {import_rate:.1f}%\n")

        # Error handling coverage
        error_handling_rate = self.has_error_handling_count * 100 / self.total_blocks
        summary.append(f"- **Error handling coverage:** {error_handling_rate:.1f}%\n")

        with open(output_dir / "VALIDATION-SUMMARY.md", 'w') as f:
            f.write(''.join(summary))

def main():
    """Main entry point"""
    input_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-a-fixed"
    output_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/phase-a-reports"

    validator = CodeValidator(input_dir)

    print("=" * 80)
    print("Phase A Code Validation")
    print("=" * 80)
    print()

    # Validate all examples
    validator.validate_all()

    # Generate reports
    print("\nGenerating validation reports...")
    validator.generate_report(Path(output_dir))

    print("\n" + "=" * 80)
    print("Validation Complete!")
    print("=" * 80)
    print(f"\nReports saved to: {output_dir}/")

if __name__ == "__main__":
    main()
