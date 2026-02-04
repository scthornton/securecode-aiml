#!/usr/bin/env python3
"""
SecureCode v3.0: Batch Example Validator

Validates generated training examples against quality standards:
- Structure compliance (4-turn conversation format)
- Code validity (syntax checking)
- Security completeness (vulnerability + fix + defense-in-depth)
- Incident grounding (CVE/incident references present)
- Production readiness (realistic frameworks, no placeholders)

Saves ~1 hour per 20-example batch validation.
"""

import os
import re
import json
import sqlite3
import ast
from pathlib import Path
from datetime import datetime

# Configuration
DB_PATH = "data/securecode_v3.db"
EXAMPLES_DIR = "examples"
MIN_SCORE = 70  # Minimum passing score (0-100)

# Validation criteria weights
WEIGHTS = {
    "structure": 25,      # Has 4-turn format
    "code_validity": 20,  # Code parses correctly
    "security": 30,       # Vulnerability + fix + defense
    "grounding": 15,      # CVE/incident reference
    "production": 10      # Realistic frameworks, no TODOs
}

class ExampleValidator:
    def __init__(self, file_path):
        self.file_path = file_path
        self.content = ""
        self.score = 0
        self.errors = []
        self.warnings = []

    def load(self):
        """Load example file"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.content = f.read()
            return True
        except Exception as e:
            self.errors.append(f"Failed to load file: {e}")
            return False

    def validate_structure(self):
        """Validate 4-turn conversation structure"""
        score = 0

        # Check for Turn markers
        turn_pattern = r'##\s*Turn\s+\d+\s*\([Uu]ser|[Aa]ssistant\):'
        turns = re.findall(turn_pattern, self.content, re.IGNORECASE)

        if len(turns) >= 4:
            score += 15
        elif len(turns) >= 3:
            score += 10
            self.warnings.append("Only 3 turns found (expected 4)")
        else:
            self.errors.append(f"Insufficient turns: {len(turns)} (expected 4)")

        # Check for required sections in Turn 2
        required_sections = [
            "VULNERABILITY ANALYSIS",
            "VULNERABLE CODE",
            "ATTACK DEMONSTRATION",
            "SECURE CODE",
            "WHY THIS FIX WORKS"
        ]

        found_sections = 0
        for section in required_sections:
            if section.lower() in self.content.lower():
                found_sections += 1
            else:
                self.warnings.append(f"Missing section: {section}")

        score += (found_sections / len(required_sections)) * 10

        return score

    def validate_code(self):
        """Validate code blocks for syntax correctness"""
        score = 0

        # Extract code blocks
        code_pattern = r'```(\w+)?\n(.*?)```'
        code_blocks = re.findall(code_pattern, self.content, re.DOTALL)

        if not code_blocks:
            self.errors.append("No code blocks found")
            return 0

        total_blocks = len(code_blocks)
        valid_blocks = 0

        for lang, code in code_blocks:
            if not code.strip():
                continue

            # Validate Python code
            if lang.lower() in ['python', 'py', '']:
                try:
                    ast.parse(code)
                    valid_blocks += 1
                except SyntaxError as e:
                    self.warnings.append(f"Python syntax error: {e}")
            else:
                # For other languages, just check it's not empty
                if len(code.strip()) > 10:
                    valid_blocks += 1

        if total_blocks > 0:
            score = (valid_blocks / total_blocks) * 20

        return score

    def validate_security(self):
        """Validate security content completeness"""
        score = 0

        # Check for vulnerability explanation
        vuln_keywords = ["vulnerability", "exploit", "attack", "weakness", "flaw"]
        if any(kw in self.content.lower() for kw in vuln_keywords):
            score += 10
        else:
            self.errors.append("No vulnerability explanation found")

        # Check for attack demonstration
        attack_keywords = ["attack demonstration", "exploit", "proof of concept", "poc"]
        if any(kw in self.content.lower() for kw in attack_keywords):
            score += 10
        else:
            self.errors.append("No attack demonstration found")

        # Check for secure fix
        fix_keywords = ["secure code", "fix", "mitigation", "remediation"]
        if any(kw in self.content.lower() for kw in fix_keywords):
            score += 10
        else:
            self.errors.append("No secure fix found")

        return score

    def validate_grounding(self):
        """Validate incident/CVE grounding"""
        score = 0

        # Check for CVE reference
        cve_pattern = r'CVE-\d{4}-\d{4,}'
        cves = re.findall(cve_pattern, self.content)

        if cves:
            score += 10
        else:
            # Check for other incident references
            incident_keywords = [
                "real-world incident", "breach", "attack on", "incident",
                "security failure", "vulnerability in production"
            ]
            if any(kw in self.content.lower() for kw in incident_keywords):
                score += 7
                self.warnings.append("Has incident reference but no CVE ID")
            else:
                self.errors.append("No CVE or incident reference found")

        # Check for specific company/product references
        if re.search(r'\b[A-Z][a-z]+\s+(Inc|Corp|Ltd|Company)\b', self.content):
            score += 5

        return score

    def validate_production_readiness(self):
        """Validate production-ready content"""
        score = 10

        # Check for placeholder content
        placeholders = ["TODO", "FIXME", "XXX", "[placeholder]", "[insert ", "..."]
        for placeholder in placeholders:
            if placeholder.lower() in self.content.lower():
                score -= 2
                self.warnings.append(f"Contains placeholder: {placeholder}")

        # Check for realistic framework references
        frameworks = [
            "django", "flask", "fastapi", "express", "spring", "laravel",
            "rails", "asp.net", "react", "vue", "angular", "next.js"
        ]
        if any(fw in self.content.lower() for fw in frameworks):
            score = max(score, 10)  # Restore points if good frameworks found

        return max(0, score)

    def validate(self):
        """Run all validations and calculate score"""
        if not self.load():
            return 0

        scores = {
            "structure": self.validate_structure(),
            "code_validity": self.validate_code(),
            "security": self.validate_security(),
            "grounding": self.validate_grounding(),
            "production": self.validate_production_readiness()
        }

        # Calculate weighted total
        self.score = sum(scores.values())

        return self.score

def validate_batch(directory=EXAMPLES_DIR, db_path=DB_PATH):
    """Validate all examples in directory"""

    print("=" * 70)
    print("🔍 SecureCode v3.0: Batch Example Validator")
    print("=" * 70)
    print()

    # Find all markdown files
    example_files = list(Path(directory).glob("**/*.md"))

    if not example_files:
        print(f"❌ No examples found in {directory}")
        return

    print(f"📁 Found {len(example_files)} examples to validate\n")

    # Validate each file
    results = []

    for file_path in example_files:
        print(f"📄 Validating: {file_path.name}")

        validator = ExampleValidator(file_path)
        score = validator.validate()

        status = "✅ PASS" if score >= MIN_SCORE else "❌ FAIL"
        print(f"   Score: {score:.1f}/100 - {status}")

        if validator.errors:
            print("   Errors:")
            for error in validator.errors:
                print(f"     • {error}")

        if validator.warnings:
            print("   Warnings:")
            for warning in validator.warnings[:3]:  # Limit to 3
                print(f"     • {warning}")

        print()

        results.append({
            "file": str(file_path),
            "score": score,
            "errors": validator.errors,
            "warnings": validator.warnings,
            "status": "pass" if score >= MIN_SCORE else "fail"
        })

    # Save results to database
    if os.path.exists(db_path):
        save_results_to_db(results, db_path)

    # Generate summary
    print("=" * 70)
    print("📊 VALIDATION SUMMARY")
    print("=" * 70)

    passed = sum(1 for r in results if r["status"] == "pass")
    failed = len(results) - passed
    avg_score = sum(r["score"] for r in results) / len(results) if results else 0

    print(f"Total examples: {len(results)}")
    print(f"Passed: {passed} ({passed/len(results)*100:.1f}%)")
    print(f"Failed: {failed} ({failed/len(results)*100:.1f}%)")
    print(f"Average score: {avg_score:.1f}/100")
    print()

    # Show failures
    if failed > 0:
        print("❌ Failed examples:")
        for result in results:
            if result["status"] == "fail":
                print(f"   • {Path(result['file']).name} (score: {result['score']:.1f})")
                print(f"     Issues: {len(result['errors'])} errors, {len(result['warnings'])} warnings")
        print()

    # Export to JSON
    output_file = f"validation_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"📄 Results saved to: {output_file}")
    print()

    return results

def save_results_to_db(results, db_path):
    """Save validation results to database"""
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        for result in results:
            file_name = Path(result["file"]).name

            # Try to find matching example in database
            cursor.execute("""
                SELECT id FROM generated_examples
                WHERE file_path LIKE ?
            """, (f"%{file_name}%",))

            row = cursor.fetchone()

            if row:
                example_id = row[0]

                # Update validation results
                cursor.execute("""
                    UPDATE generated_examples
                    SET validation_score = ?,
                        validation_errors = ?,
                        status = ?,
                        updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                """, (
                    result["score"],
                    json.dumps({
                        "errors": result["errors"],
                        "warnings": result["warnings"]
                    }),
                    "validated" if result["status"] == "pass" else "draft",
                    example_id
                ))

        conn.commit()
        conn.close()

        print("   ✓ Results saved to database")

    except Exception as e:
        print(f"   ⚠️  Failed to save to database: {e}")

def validate_single(file_path):
    """Validate a single example file"""
    print(f"🔍 Validating: {file_path}\n")

    validator = ExampleValidator(file_path)
    score = validator.validate()

    print(f"Score: {score:.1f}/100")
    print(f"Status: {'✅ PASS' if score >= MIN_SCORE else '❌ FAIL'}")
    print()

    if validator.errors:
        print("Errors:")
        for error in validator.errors:
            print(f"  • {error}")
        print()

    if validator.warnings:
        print("Warnings:")
        for warning in validator.warnings:
            print(f"  • {warning}")
        print()

    return score >= MIN_SCORE

def main():
    import sys

    if len(sys.argv) > 1:
        # Validate single file
        file_path = sys.argv[1]

        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            return

        validate_single(file_path)
    else:
        # Validate batch
        validate_batch()

if __name__ == "__main__":
    main()
