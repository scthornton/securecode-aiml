#!/usr/bin/env python3
"""
Fix Code Completeness Issues Across All 150+ Examples

This script systematically fixes:
1. Missing imports
2. Undefined symbols (classes, functions, variables)
3. Incomplete error handling
4. Missing configuration variables
5. Test fixture definitions

Target: 90%+ pass rate on code completeness validation
"""

import json
import re
import os
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict

# Language-specific import templates
IMPORT_TEMPLATES = {
    'python': {
        'fastapi': [
            'from fastapi import FastAPI, HTTPException, Depends, status',
            'from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials',
            'from pydantic import BaseModel, Field, field_validator, ConfigDict',
            'from typing import Optional, List, Dict, Any, Annotated',
            'from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime',
            'from sqlalchemy.ext.declarative import declarative_base',
            'from sqlalchemy.orm import Session, sessionmaker',
            'from datetime import datetime, timedelta',
            'import logging',
            'import os',
            'import jwt',
            'import bcrypt',
            'import secrets',
        ],
        'flask': [
            'from flask import Flask, request, jsonify, session',
            'from flask_sqlalchemy import SQLAlchemy',
            'from flask_login import LoginManager, login_user, logout_user, login_required, current_user',
            'from werkzeug.security import generate_password_hash, check_password_hash',
            'from datetime import datetime, timedelta',
            'import logging',
            'import os',
            'import jwt',
            'import secrets',
        ],
        'sqlalchemy': [
            'from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Text, ForeignKey',
            'from sqlalchemy.ext.declarative import declarative_base',
            'from sqlalchemy.orm import Session, sessionmaker, relationship',
            'from datetime import datetime',
            'import logging',
            'import os',
        ],
        'graphql': [
            'import graphene',
            'from graphene import ObjectType, String, Int, Boolean, List, Field, Schema',
            'from graphql import GraphQLError',
            'from typing import Optional, List, Dict, Any',
            'import logging',
            'import os',
        ],
    },
    'javascript': {
        'express': [
            "const express = require('express');",
            "const jwt = require('jsonwebtoken');",
            "const bcrypt = require('bcrypt');",
            "const helmet = require('helmet');",
            "const rateLimit = require('express-rate-limit');",
            "const validator = require('validator');",
            "const crypto = require('crypto');",
        ],
        'react': [
            "import React, { useState, useEffect, useCallback, useMemo } from 'react';",
            "import PropTypes from 'prop-types';",
        ],
        'nextjs': [
            "import { NextApiRequest, NextApiResponse } from 'next';",
            "import Head from 'next/head';",
            "import { useRouter } from 'next/router';",
        ],
        'vue': [
            "import { ref, reactive, computed, onMounted } from 'vue';",
        ],
    },
    'java': {
        'spring_boot': [
            'import org.springframework.boot.SpringApplication;',
            'import org.springframework.boot.autoconfigure.SpringBootApplication;',
            'import org.springframework.web.bind.annotation.*;',
            'import org.springframework.stereotype.Controller;',
            'import org.springframework.stereotype.Service;',
            'import org.springframework.stereotype.Repository;',
            'import org.springframework.beans.factory.annotation.Autowired;',
            'import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;',
            'import org.springframework.security.crypto.password.PasswordEncoder;',
            'import org.springframework.http.ResponseEntity;',
            'import org.springframework.http.HttpStatus;',
            'import javax.persistence.*;',
            'import javax.validation.Valid;',
            'import javax.validation.constraints.*;',
            'import java.util.*;',
            'import java.time.LocalDateTime;',
            'import org.slf4j.Logger;',
            'import org.slf4j.LoggerFactory;',
        ],
    },
}

# Common undefined symbols and their fixes
COMMON_FIXES = {
    'python': {
        'logger': 'logger = logging.getLogger(__name__)',
        'JWT_SECRET': "JWT_SECRET = os.getenv('JWT_SECRET', 'dev-secret-change-in-production')",
        'DATABASE_URL': "DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./test.db')",
        'SECRET_KEY': "SECRET_KEY = os.getenv('SECRET_KEY', secrets.token_hex(32))",
        'app': '# FastAPI/Flask app instance',
        'Base': 'Base = declarative_base()',
        'engine': 'engine = create_engine(DATABASE_URL)',
        'SessionLocal': 'SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)',
    },
    'javascript': {
        'JWT_SECRET': "const JWT_SECRET = process.env.JWT_SECRET || 'dev-secret-change-in-production';",
        'BCRYPT_ROUNDS': 'const BCRYPT_ROUNDS = 12;',
        'app': "const app = express();",
        'users': 'const users = new Map();',
        'db': '// Database connection - see setup',
    },
    'java': {
        'logger': 'private static final Logger logger = LoggerFactory.getLogger(ClassName.class);',
        'passwordEncoder': 'private final PasswordEncoder passwordEncoder = new BCryptPasswordEncoder();',
    },
}

# Error handling patterns to fix
ERROR_HANDLING_FIXES = {
    'python': {
        'bare_except': '''except Exception as e:
    logger.error(f"Error: {str(e)}")
    raise HTTPException(status_code=500, detail="Internal server error")''',
        'bare_try': 'try:\n    pass\nexcept Exception as e:\n    logger.error(f"Error: {str(e)}")\n    raise',
    },
    'javascript': {
        'bare_catch': '''catch (err) {
  console.error('Error:', err.message);
  res.status(500).json({ error: 'Internal server error' });
}''',
    },
    'java': {
        'bare_catch': '''catch (Exception e) {
    logger.error("Error: {}", e.getMessage());
    return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body("Internal server error");
}''',
    },
}


class CodeCompletenessAnalyzer:
    """Analyzes code for completeness issues"""

    def __init__(self, language: str, framework: str):
        self.language = language
        self.framework = framework
        self.issues = []

    def analyze_code(self, code: str) -> Dict[str, List[str]]:
        """Find all code completeness issues"""
        issues = {
            'missing_imports': [],
            'undefined_symbols': [],
            'incomplete_errors': [],
            'missing_config': [],
        }

        if self.language == 'python':
            issues.update(self._analyze_python(code))
        elif self.language == 'javascript':
            issues.update(self._analyze_javascript(code))
        elif self.language == 'java':
            issues.update(self._analyze_java(code))

        return issues

    def _analyze_python(self, code: str) -> Dict[str, List[str]]:
        """Analyze Python code for issues"""
        issues = {
            'missing_imports': [],
            'undefined_symbols': [],
            'incomplete_errors': [],
            'missing_config': [],
        }

        # Check for common undefined symbols
        if 'HTTPException' in code and 'from fastapi import' not in code and 'import fastapi' not in code:
            issues['missing_imports'].append('fastapi.HTTPException')

        if 'BaseModel' in code and 'from pydantic import' not in code:
            issues['missing_imports'].append('pydantic.BaseModel')

        if 'jwt.encode' in code and 'import jwt' not in code:
            issues['missing_imports'].append('jwt')

        if 'bcrypt' in code and 'import bcrypt' not in code:
            issues['missing_imports'].append('bcrypt')

        if 'logger.' in code and 'logger = ' not in code and 'import logging' not in code:
            issues['undefined_symbols'].append('logger')

        if 'JWT_SECRET' in code and 'JWT_SECRET =' not in code:
            issues['missing_config'].append('JWT_SECRET')

        if 'DATABASE_URL' in code and 'DATABASE_URL =' not in code:
            issues['missing_config'].append('DATABASE_URL')

        # Check for bare except
        if re.search(r'except\s*:', code):
            issues['incomplete_errors'].append('bare_except')

        return issues

    def _analyze_javascript(self, code: str) -> Dict[str, List[str]]:
        """Analyze JavaScript code for issues"""
        issues = {
            'missing_imports': [],
            'undefined_symbols': [],
            'incomplete_errors': [],
            'missing_config': [],
        }

        # Check for common undefined symbols
        if 'express()' in code and "require('express')" not in code:
            issues['missing_imports'].append('express')

        if 'jwt.' in code and "require('jsonwebtoken')" not in code:
            issues['missing_imports'].append('jsonwebtoken')

        if 'bcrypt.' in code and "require('bcrypt')" not in code:
            issues['missing_imports'].append('bcrypt')

        if 'helmet()' in code and "require('helmet')" not in code:
            issues['missing_imports'].append('helmet')

        if 'rateLimit(' in code and "require('express-rate-limit')" not in code:
            issues['missing_imports'].append('express-rate-limit')

        if 'validator.' in code and "require('validator')" not in code:
            issues['missing_imports'].append('validator')

        if 'JWT_SECRET' in code and 'JWT_SECRET =' not in code and 'const JWT_SECRET' not in code:
            issues['missing_config'].append('JWT_SECRET')

        if 'app.listen' in code and 'const app = ' not in code and 'const app=' not in code:
            issues['undefined_symbols'].append('app')

        # Check for bare catch
        if re.search(r'catch\s*\(\s*\)\s*\{', code) or re.search(r'catch\s*\{\s*\}', code):
            issues['incomplete_errors'].append('bare_catch')

        return issues

    def _analyze_java(self, code: str) -> Dict[str, List[str]]:
        """Analyze Java code for issues"""
        issues = {
            'missing_imports': [],
            'undefined_symbols': [],
            'incomplete_errors': [],
            'missing_config': [],
        }

        # Check for Spring annotations without imports
        if '@RestController' in code and 'import org.springframework.web.bind.annotation.RestController' not in code:
            issues['missing_imports'].append('org.springframework.web.bind.annotation.RestController')

        if '@GetMapping' in code or '@PostMapping' in code:
            if 'import org.springframework.web.bind.annotation.*' not in code:
                issues['missing_imports'].append('org.springframework.web.bind.annotation.*')

        if 'BCryptPasswordEncoder' in code and 'import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder' not in code:
            issues['missing_imports'].append('org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder')

        if 'logger.' in code and 'Logger logger' not in code:
            issues['undefined_symbols'].append('logger')

        # Check for bare catch
        if re.search(r'catch\s*\([^)]*\)\s*\{\s*\}', code):
            issues['incomplete_errors'].append('bare_catch')

        return issues


class CodeCompletenessFixer:
    """Fixes code completeness issues"""

    def __init__(self, language: str, framework: str):
        self.language = language
        self.framework = framework

    def fix_code(self, code: str, issues: Dict[str, List[str]]) -> str:
        """Apply all fixes to code"""
        fixed_code = code

        # Add missing imports first
        if issues['missing_imports']:
            fixed_code = self._add_imports(fixed_code)

        # Define undefined symbols
        if issues['undefined_symbols'] or issues['missing_config']:
            fixed_code = self._define_symbols(fixed_code, issues)

        # Fix error handling
        if issues['incomplete_errors']:
            fixed_code = self._fix_error_handling(fixed_code)

        return fixed_code

    def _add_imports(self, code: str) -> str:
        """Add missing imports at the top of file"""
        if self.language not in IMPORT_TEMPLATES:
            return code

        framework_key = self.framework.lower().replace('.', '').replace('-', '_').replace(' ', '_')
        if framework_key not in IMPORT_TEMPLATES[self.language]:
            # Try without suffix
            framework_key = framework_key.replace('_js', '')

        if framework_key not in IMPORT_TEMPLATES[self.language]:
            return code

        imports = IMPORT_TEMPLATES[self.language][framework_key]

        # Find where to insert (after shebang/comments, before first code)
        lines = code.split('\n')
        insert_index = 0

        # Skip shebang and initial comments
        for i, line in enumerate(lines):
            stripped = line.strip()
            if stripped and not stripped.startswith('#') and not stripped.startswith('//') and not stripped.startswith('/*'):
                insert_index = i
                break

        # Check if imports already exist
        existing_imports = '\n'.join(lines[:insert_index + 10])
        imports_to_add = []

        for imp in imports:
            # Check if import already present
            if self.language == 'python':
                module = imp.split()[1]  # 'from X' or 'import X'
                if f'import {module}' not in existing_imports and f'from {module}' not in existing_imports:
                    imports_to_add.append(imp)
            elif self.language == 'javascript':
                # Extract module name from require('module')
                match = re.search(r"require\('([^']+)'\)", imp)
                if match:
                    module = match.group(1)
                    if f"require('{module}')" not in existing_imports:
                        imports_to_add.append(imp)
            elif self.language == 'java':
                if imp.strip() not in existing_imports:
                    imports_to_add.append(imp)

        if imports_to_add:
            import_block = '\n'.join(imports_to_add) + '\n\n'
            lines.insert(insert_index, import_block)
            return '\n'.join(lines)

        return code

    def _define_symbols(self, code: str, issues: Dict[str, List[str]]) -> str:
        """Define undefined symbols and config variables"""
        if self.language not in COMMON_FIXES:
            return code

        fixes = COMMON_FIXES[self.language]
        definitions = []

        # Collect all symbols that need definition
        all_symbols = issues['undefined_symbols'] + issues['missing_config']

        for symbol in all_symbols:
            if symbol in fixes:
                definitions.append(fixes[symbol])

        if not definitions:
            return code

        # Find where to insert (after imports, before main code)
        lines = code.split('\n')
        insert_index = 0

        # Find end of imports
        for i, line in enumerate(lines):
            stripped = line.strip()
            if self.language == 'python' and (stripped.startswith('from ') or stripped.startswith('import ')):
                insert_index = i + 1
            elif self.language == 'javascript' and 'require(' in stripped:
                insert_index = i + 1
            elif self.language == 'java' and stripped.startswith('import '):
                insert_index = i + 1

        # Insert definitions
        definition_block = '\n'.join(definitions) + '\n\n'
        lines.insert(insert_index, definition_block)

        return '\n'.join(lines)

    def _fix_error_handling(self, code: str) -> str:
        """Fix bare except/catch blocks"""
        if self.language not in ERROR_HANDLING_FIXES:
            return code

        fixes = ERROR_HANDLING_FIXES[self.language]

        if self.language == 'python':
            # Fix bare except
            code = re.sub(
                r'except\s*:',
                fixes['bare_except'].split('\n')[0],
                code
            )
        elif self.language == 'javascript':
            # Fix bare catch
            code = re.sub(
                r'catch\s*\(\s*\)\s*\{',
                fixes['bare_catch'].split('\n')[0],
                code
            )
        elif self.language == 'java':
            # Fix bare catch
            code = re.sub(
                r'catch\s*\([^)]*\)\s*\{\s*\}',
                fixes['bare_catch'],
                code
            )

        return code


def process_example(file_path: Path) -> Dict[str, any]:
    """Process a single example file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        language = example['metadata'].get('lang', '')

        # Determine framework from filename
        filename = file_path.stem
        framework = filename.split('-')[0] if '-' in filename else ''

        # Map language
        lang_map = {
            'javascript': 'javascript',
            'python': 'python',
            'java': 'java',
        }

        lang = lang_map.get(language, language)

        # Analyze and fix code in conversations
        analyzer = CodeCompletenessAnalyzer(lang, framework)
        fixer = CodeCompletenessFixer(lang, framework)

        changes_made = False

        for conv in example.get('conversations', []):
            if 'value' in conv:
                # Extract code blocks
                code_blocks = re.findall(r'```(?:\w+)?\n(.*?)```', conv['value'], re.DOTALL)

                for code_block in code_blocks:
                    # Analyze code
                    issues = analyzer.analyze_code(code_block)

                    # Check if fixes needed
                    if any(issues.values()):
                        # Fix code
                        fixed_code = fixer.fix_code(code_block, issues)

                        # Replace in conversation
                        if fixed_code != code_block:
                            conv['value'] = conv['value'].replace(code_block, fixed_code)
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
    output_dir = Path('outputs/v2-1-code-complete')
    output_dir.mkdir(exist_ok=True)

    print("Code Completeness Fixer")
    print("=" * 80)
    print(f"Input:  {input_dir}")
    print(f"Output: {output_dir}")
    print()

    # Process all examples
    example_files = sorted(input_dir.glob('*.jsonl'))
    print(f"Found {len(example_files)} examples to process")
    print()

    stats = {
        'total': 0,
        'changed': 0,
        'errors': 0,
    }

    for file_path in example_files:
        stats['total'] += 1
        result = process_example(file_path)

        if 'error' in result:
            print(f"❌ {result['file']}: {result['error']}")
            stats['errors'] += 1
        elif result['changed']:
            print(f"✓ {result['file']}: Fixed and saved")
            stats['changed'] += 1

            # Save fixed example
            output_path = output_dir / file_path.name
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(result['example'], f, indent=2)
        else:
            # Copy unchanged file
            output_path = output_dir / file_path.name
            with open(output_path, 'w', encoding='utf-8') as f:
                with open(file_path, 'r', encoding='utf-8') as src:
                    f.write(src.read())

        # Progress every 10 files
        if stats['total'] % 10 == 0:
            print(f"Progress: {stats['total']}/{len(example_files)} ({stats['changed']} changed, {stats['errors']} errors)")

    print()
    print("=" * 80)
    print("Summary:")
    print(f"  Total processed: {stats['total']}")
    print(f"  Changed:         {stats['changed']} ({stats['changed']/stats['total']*100:.1f}%)")
    print(f"  Errors:          {stats['errors']}")
    print(f"  Unchanged:       {stats['total'] - stats['changed'] - stats['errors']}")
    print()
    print(f"Output saved to: {output_dir}")


if __name__ == '__main__':
    main()
