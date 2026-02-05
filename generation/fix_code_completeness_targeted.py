#!/usr/bin/env python3
"""
Targeted Code Completeness Fixer

Focuses on fixable issues only:
1. Add common missing imports
2. Add helper function stubs with comments
3. Fix bare except/catch blocks
4. Add config variable definitions

Does NOT try to:
- Define complex models (User, Product, etc.) - these should be comments
- Fix undefined dependencies - these should be marked as external
- Change code logic
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Tuple


# Framework-specific fixes
PYTHON_FASTAPI_IMPORTS = '''from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field, field_validator, ConfigDict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, Column, Integer, String, Boolean, DateTime
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta
import logging
import os
import jwt
import asyncio

logger = logging.getLogger(__name__)
'''

PYTHON_FLASK_IMPORTS = '''from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import logging
import os
import jwt

logger = logging.getLogger(__name__)
'''

JAVASCRIPT_EXPRESS_IMPORTS = '''const express = require('express');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcrypt');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');
const validator = require('validator');
const crypto = require('crypto');

const app = express();
app.use(express.json());
'''

# Helper function stubs
PYTHON_HELPERS = '''
# External dependencies - implement these based on your app structure
def get_current_user(token: str):
    """Validate JWT token and return current user"""
    # TODO: Implement token validation
    pass

def get_db():
    """Get database session"""
    # TODO: Implement database session management
    pass

async def get_db_session():
    """Get async database session"""
    # TODO: Implement async database session management
    pass

# Define your models here
# class User(Base):
#     id = Column(Integer, primary_key=True)
#     email = Column(String, unique=True)
#     ...
'''

JAVASCRIPT_HELPERS = '''
// External dependencies - implement these based on your app structure
function getCurrentUser(token) {
  // TODO: Implement token validation
}

function getDb() {
  // TODO: Implement database connection
}
'''


def has_imports(code: str, lang: str) -> bool:
    """Check if code already has imports"""
    if lang == 'python':
        return 'from ' in code or 'import ' in code
    elif lang in ['javascript', 'typescript']:
        return 'require(' in code or 'import ' in code
    return True


def needs_helpers(code: str) -> bool:
    """Check if code references helper functions that need stubs"""
    helper_patterns = [
        'get_current_user',
        'getCurrentUser',
        'get_db',
        'getDb',
        'decode_token',
        'decodeToken',
    ]
    return any(pattern in code for pattern in helper_patterns)


def fix_python_code(code: str) -> Tuple[str, bool]:
    """Fix Python code completeness issues"""
    changed = False
    lines = code.split('\n')
    output_lines = []

    # Detect framework
    is_fastapi = 'FastAPI' in code or '@app' in code or 'fastapi' in code.lower()
    is_flask = 'Flask' in code or 'flask' in code.lower()

    # Add imports at top if missing
    if not has_imports(code, 'python'):
        if is_fastapi:
            output_lines.append(PYTHON_FASTAPI_IMPORTS)
            changed = True
        elif is_flask:
            output_lines.append(PYTHON_FLASK_IMPORTS)
            changed = True

    # Process existing code
    in_import_section = True
    added_helpers = False

    for i, line in enumerate(lines):
        # Track when we're past imports
        if in_import_section and line.strip() and not line.strip().startswith(('from ', 'import ', '#')):
            in_import_section = False

            # Add helpers after imports if needed
            if not added_helpers and needs_helpers(code):
                output_lines.append(PYTHON_HELPERS)
                added_helpers = True
                changed = True

        # Fix bare except
        if re.match(r'\s*except\s*:', line):
            indent = len(line) - len(line.lstrip())
            output_lines.append(' ' * indent + 'except Exception as e:')
            output_lines.append(' ' * (indent + 4) + 'logger.error(f"Error: {str(e)}")')
            output_lines.append(' ' * (indent + 4) + 'raise')
            changed = True
            continue

        output_lines.append(line)

    return '\n'.join(output_lines), changed


def fix_javascript_code(code: str) -> Tuple[str, bool]:
    """Fix JavaScript code completeness issues"""
    changed = False
    lines = code.split('\n')
    output_lines = []

    # Add imports/requires at top if missing
    if not has_imports(code, 'javascript'):
        output_lines.append(JAVASCRIPT_EXPRESS_IMPORTS)
        changed = True

    # Process existing code
    in_require_section = True
    added_helpers = False

    for i, line in enumerate(lines):
        # Track when we're past requires
        if in_require_section and line.strip() and not ('require(' in line or 'const ' in line or '//' in line):
            in_require_section = False

            # Add helpers after requires if needed
            if not added_helpers and needs_helpers(code):
                output_lines.append(JAVASCRIPT_HELPERS)
                added_helpers = True
                changed = True

        # Fix bare catch
        if re.match(r'\s*catch\s*\(\s*\)\s*\{', line) or re.match(r'\s*catch\s*\{', line):
            indent = len(line) - len(line.lstrip())
            output_lines.append(' ' * indent + 'catch (err) {')
            output_lines.append(' ' * (indent + 2) + "console.error('Error:', err.message);")
            output_lines.append(' ' * (indent + 2) + "res.status(500).json({ error: 'Internal server error' });")
            output_lines.append(' ' * indent + '}')
            changed = True
            # Skip original catch block
            bracket_count = 1
            j = i + 1
            while j < len(lines) and bracket_count > 0:
                if '{' in lines[j]:
                    bracket_count += lines[j].count('{')
                if '}' in lines[j]:
                    bracket_count -= lines[j].count('}')
                j += 1
            continue

        output_lines.append(line)

    return '\n'.join(output_lines), changed


def process_example(file_path: Path) -> Dict:
    """Process single example and fix code completeness"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        language = example['metadata'].get('lang', '')
        changes_made = False

        for conv in example.get('conversations', []):
            if 'value' not in conv:
                continue

            # Extract code blocks
            pattern = r'```(\w+)?\n(.*?)```'
            matches = re.findall(pattern, conv['value'], re.DOTALL)

            for lang_hint, code_block in matches:
                original_code = code_block.strip()

                # Skip if code is very short (likely pseudocode)
                if len(original_code) < 50:
                    continue

                # Fix based on language
                fixed_code = None
                if language == 'python' or lang_hint in ['python', 'py', 'fastapi', 'flask']:
                    fixed_code, code_changed = fix_python_code(original_code)
                elif language == 'javascript' or lang_hint in ['javascript', 'js', 'typescript', 'ts']:
                    fixed_code, code_changed = fix_javascript_code(original_code)

                # Replace if changed
                if fixed_code and code_changed:
                    conv['value'] = conv['value'].replace(
                        f'```{lang_hint}\n{original_code}\n```',
                        f'```{lang_hint}\n{fixed_code}\n```'
                    )
                    changes_made = True

        return {
            'file': file_path.name,
            'changed': changes_made,
            'example': example if changes_made else None,
        }

    except Exception as e:
        return {
            'file': file_path.name,
            'error': str(e),
        }


def main():
    """Main execution"""
    input_dir = Path('outputs/v2-1-release-ready')
    output_dir = Path('outputs/v2-1-code-fixed')
    output_dir.mkdir(exist_ok=True)

    print("Targeted Code Completeness Fixer")
    print("=" * 80)
    print(f"Input:  {input_dir}")
    print(f"Output: {output_dir}")
    print()

    example_files = sorted(input_dir.glob('*.jsonl'))
    print(f"Found {len(example_files)} examples to process")
    print()

    stats = {
        'total': 0,
        'changed': 0,
        'errors': 0,
        'unchanged': 0,
    }

    for file_path in example_files:
        stats['total'] += 1
        result = process_example(file_path)

        if 'error' in result:
            print(f"❌ {result['file']}: {result['error']}")
            stats['errors'] += 1
        elif result['changed']:
            print(f"✓ {result['file']}: Fixed")
            stats['changed'] += 1

            # Save fixed example
            output_path = output_dir / file_path.name
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(result['example'], f, indent=2, ensure_ascii=False)
        else:
            stats['unchanged'] += 1
            # Copy unchanged
            output_path = output_dir / file_path.name
            with open(file_path, 'r', encoding='utf-8') as src:
                with open(output_path, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())

        if stats['total'] % 25 == 0:
            print(f"Progress: {stats['total']}/{len(example_files)}")

    print()
    print("=" * 80)
    print("Summary:")
    print(f"  Total:     {stats['total']}")
    print(f"  Fixed:     {stats['changed']} ({stats['changed']/stats['total']*100:.1f}%)")
    print(f"  Unchanged: {stats['unchanged']}")
    print(f"  Errors:    {stats['errors']}")
    print()
    print(f"Output saved to: {output_dir}")


if __name__ == '__main__':
    main()
