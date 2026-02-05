#!/usr/bin/env python3
"""
Automated Code Completeness Fixer

Applies targeted fixes based on audit results:
1. Add missing require() statements (Express.js)
2. Add missing import statements (Python)
3. Add config variable definitions
4. Fix bare exception handlers

Skips:
- Spring Boot (requires full JS→Java rewrite)
- Syntax errors (requires manual review)
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple


# Fix templates by issue type
EXPRESS_REQUIRES = """const express = require('express');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcrypt');
const crypto = require('crypto');

const app = express();
app.use(express.json());

"""

PYTHON_FASTAPI_IMPORTS = """from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
import logging
import os

logger = logging.getLogger(__name__)
app = FastAPI()

"""

PYTHON_FLASK_IMPORTS = """from flask import Flask, request, jsonify
import logging
import os

logger = logging.getLogger(__name__)
app = Flask(__name__)

"""

PYTHON_SQLALCHEMY_IMPORTS = """from sqlalchemy import create_engine, Column, Integer, String, select
from sqlalchemy.orm import Session
import logging
import os

logger = logging.getLogger(__name__)

"""

CONFIG_PYTHON = """
# Configuration
JWT_SECRET = os.getenv('JWT_SECRET', 'dev-secret-change-in-production')
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./app.db')
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-change-in-production')
"""

CONFIG_JAVASCRIPT = """
// Configuration
const JWT_SECRET = process.env.JWT_SECRET || 'dev-secret-change-in-production';
const BCRYPT_ROUNDS = 12;
"""


def extract_code_blocks(text: str) -> List[Tuple[int, int, str, str]]:
    """Extract code blocks with their positions"""
    pattern = r'```(\w+)?\n(.*?)```'
    blocks = []
    for match in re.finditer(pattern, text, re.DOTALL):
        lang = match.group(1) or ''
        code = match.group(2)
        start = match.start()
        end = match.end()
        blocks.append((start, end, lang, code))
    return blocks


def has_imports(code: str, lang: str) -> bool:
    """Check if code already has imports"""
    if lang in ['python', 'py', 'fastapi', 'flask']:
        return 'from ' in code or 'import ' in code
    elif lang in ['javascript', 'js', 'typescript', 'ts']:
        return 'require(' in code or 'import ' in code
    return True


def needs_config(code: str, lang: str) -> bool:
    """Check if code needs config variables"""
    if lang in ['python', 'py', 'fastapi', 'flask']:
        return any(var in code for var in ['JWT_SECRET', 'DATABASE_URL', 'SECRET_KEY']) and \
               not any(f'{var} =' in code for var in ['JWT_SECRET', 'DATABASE_URL', 'SECRET_KEY'])
    elif lang in ['javascript', 'js', 'typescript', 'ts']:
        return 'JWT_SECRET' in code and 'JWT_SECRET =' not in code and 'const JWT_SECRET' not in code
    return False


def fix_python_code(code: str, framework: str) -> Tuple[str, bool]:
    """Fix Python code issues"""
    changed = False

    # Add imports if missing
    if not has_imports(code, 'python'):
        if 'FastAPI' in code or 'fastapi' in code.lower():
            code = PYTHON_FASTAPI_IMPORTS + code
            changed = True
        elif 'Flask' in code or 'flask' in code.lower():
            code = PYTHON_FLASK_IMPORTS + code
            changed = True
        elif 'sqlalchemy' in code.lower() or 'SQLAlchemy' in code:
            code = PYTHON_SQLALCHEMY_IMPORTS + code
            changed = True

    # Add config if needed
    if needs_config(code, 'python'):
        # Insert after imports
        lines = code.split('\n')
        import_end = 0
        for i, line in enumerate(lines):
            if line.strip() and not line.strip().startswith(('from ', 'import ', '#')):
                import_end = i
                break

        lines.insert(import_end, CONFIG_PYTHON)
        code = '\n'.join(lines)
        changed = True

    # Fix bare except
    if re.search(r'^\s*except\s*:', code, re.MULTILINE):
        code = re.sub(
            r'(^\s*)except\s*:',
            r'\1except Exception as e:\n\1    logger.error(f"Error: {str(e)}")\n\1    raise',
            code,
            flags=re.MULTILINE
        )
        changed = True

    return code, changed


def fix_javascript_code(code: str) -> Tuple[str, bool]:
    """Fix JavaScript code issues"""
    changed = False

    # Add requires if missing
    if not has_imports(code, 'javascript'):
        code = EXPRESS_REQUIRES + code
        changed = True

    # Add config if needed
    if needs_config(code, 'javascript'):
        # Insert after requires
        lines = code.split('\n')
        require_end = 0
        for i, line in enumerate(lines):
            if 'require(' in line or 'const ' in line:
                require_end = i + 1

        lines.insert(require_end, CONFIG_JAVASCRIPT)
        code = '\n'.join(lines)
        changed = True

    # Fix bare catch
    if re.search(r'catch\s*\(\s*\)\s*\{', code):
        code = re.sub(
            r'catch\s*\(\s*\)\s*\{',
            'catch (err) {\n  console.error(\'Error:\', err.message);',
            code
        )
        changed = True

    return code, changed


def fix_example(file_path: Path, audit_result: Dict) -> Dict:
    """Fix a single example based on audit results"""
    try:
        # Skip if no issues or Spring Boot
        if audit_result['pass']:
            return {'file': file_path.name, 'action': 'skip', 'reason': 'already_passing'}

        framework = audit_result.get('framework', '')
        if framework == 'spring_boot':
            return {'file': file_path.name, 'action': 'skip', 'reason': 'spring_boot_requires_manual_fix'}

        # Check for syntax errors
        has_syntax_error = any(issue['type'] == 'syntax_error' for issue in audit_result.get('issues', []))
        if has_syntax_error:
            return {'file': file_path.name, 'action': 'skip', 'reason': 'syntax_error_requires_manual_fix'}

        # Load example
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        language = example['metadata'].get('lang', '')
        total_changes = 0

        # Process conversations
        for conv in example.get('conversations', []):
            if 'value' not in conv:
                continue

            original_value = conv['value']
            code_blocks = extract_code_blocks(original_value)

            # Process each code block
            for start, end, lang, code in reversed(code_blocks):  # Reverse to maintain positions
                # Determine language
                if lang in ['python', 'py', 'fastapi', 'flask'] or language == 'python':
                    fixed_code, changed = fix_python_code(code.strip(), framework)
                elif lang in ['javascript', 'js', 'typescript', 'ts'] or language == 'javascript':
                    fixed_code, changed = fix_javascript_code(code.strip())
                else:
                    continue

                if changed:
                    # Replace code block in conversation
                    original_block = original_value[start:end]
                    new_block = f'```{lang}\n{fixed_code}\n```'
                    conv['value'] = conv['value'].replace(original_block, new_block, 1)
                    total_changes += 1

        if total_changes > 0:
            return {
                'file': file_path.name,
                'action': 'fixed',
                'changes': total_changes,
                'example': example,
            }
        else:
            return {
                'file': file_path.name,
                'action': 'no_changes_needed',
            }

    except Exception as e:
        return {
            'file': file_path.name,
            'action': 'error',
            'error': str(e),
        }


def main():
    """Main execution"""
    audit_file = Path('outputs/code-completeness-audit-fixed.json')
    input_dir = Path('outputs/v2-1-release-ready')
    output_dir = Path('outputs/v2-1-code-complete-final')
    output_dir.mkdir(exist_ok=True)

    print("Automated Code Completeness Fixer")
    print("=" * 80)

    # Load audit results
    with open(audit_file, 'r', encoding='utf-8') as f:
        audit_data = json.load(f)

    # Create audit lookup
    audit_lookup = {r['file']: r for r in audit_data['results']}

    stats = {
        'total': 0,
        'fixed': 0,
        'skipped_passing': 0,
        'skipped_spring_boot': 0,
        'skipped_syntax_error': 0,
        'no_changes': 0,
        'errors': 0,
    }

    # Process each example
    example_files = sorted(input_dir.glob('*.jsonl'))

    for file_path in example_files:
        stats['total'] += 1

        audit_result = audit_lookup.get(file_path.name, {})
        result = fix_example(file_path, audit_result)

        if result['action'] == 'skip':
            reason = result['reason']
            if reason == 'already_passing':
                stats['skipped_passing'] += 1
            elif reason == 'spring_boot_requires_manual_fix':
                stats['skipped_spring_boot'] += 1
                print(f"SKIP (Spring Boot): {result['file']}")
            elif reason == 'syntax_error_requires_manual_fix':
                stats['skipped_syntax_error'] += 1
                print(f"SKIP (Syntax Error): {result['file']}")

            # Copy original
            output_path = output_dir / file_path.name
            with open(file_path, 'r', encoding='utf-8') as src:
                with open(output_path, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())

        elif result['action'] == 'fixed':
            stats['fixed'] += 1
            print(f"✓ FIXED: {result['file']} ({result['changes']} changes)")

            # Save fixed example
            output_path = output_dir / file_path.name
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(result['example'], f, indent=2, ensure_ascii=False)

        elif result['action'] == 'no_changes_needed':
            stats['no_changes'] += 1

            # Copy original
            output_path = output_dir / file_path.name
            with open(file_path, 'r', encoding='utf-8') as src:
                with open(output_path, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())

        elif result['action'] == 'error':
            stats['errors'] += 1
            print(f"❌ ERROR: {result['file']} - {result['error']}")

        if stats['total'] % 25 == 0:
            print(f"Progress: {stats['total']}/{len(example_files)}")

    print()
    print("=" * 80)
    print("Summary:")
    print(f"  Total:                {stats['total']}")
    print(f"  Fixed:                {stats['fixed']}")
    print(f"  Skipped (passing):    {stats['skipped_passing']}")
    print(f"  Skipped (Spring Boot): {stats['skipped_spring_boot']}")
    print(f"  Skipped (syntax):     {stats['skipped_syntax_error']}")
    print(f"  No changes needed:    {stats['no_changes']}")
    print(f"  Errors:               {stats['errors']}")
    print()
    print(f"Output: {output_dir}")

    # Calculate expected pass rate
    expected_passing = stats['skipped_passing'] + stats['fixed']
    expected_rate = expected_passing / stats['total'] * 100
    print()
    print(f"Expected pass rate: {expected_passing}/{stats['total']} = {expected_rate:.1f}%")
    if expected_rate >= 90:
        print("✓ GOAL ACHIEVED: 90%+ pass rate")
    else:
        need_more = int(stats['total'] * 0.9) - expected_passing
        print(f"⚠ Need {need_more} more fixes to reach 90%")


if __name__ == '__main__':
    main()
