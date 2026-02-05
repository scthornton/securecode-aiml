#!/usr/bin/env python3
"""
Comprehensive Code Completeness Auditor

Creates detailed audit report identifying:
1. Missing imports with line numbers
2. Undefined symbols (classes, functions, variables) with usage context
3. Incomplete error handling (bare except/catch)
4. Missing configuration variables
5. Test fixture issues

Generates fix instructions for manual or semi-automated remediation.
"""

import json
import re
import ast
import os
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict
from dataclasses import dataclass, asdict


@dataclass
class CodeIssue:
    """Represents a code completeness issue"""
    type: str  # 'missing_import', 'undefined_symbol', 'incomplete_error', 'missing_config'
    severity: str  # 'critical', 'high', 'medium', 'low'
    symbol: str
    line_number: int
    context: str  # Surrounding code
    suggestion: str  # How to fix
    code_block_index: int  # Which code block in conversation


class PythonCodeAnalyzer:
    """Analyzes Python code for completeness issues"""

    STDLIB_MODULES = {
        'os', 'sys', 'json', 'time', 'datetime', 'logging', 'pathlib',
        'typing', 're', 'hashlib', 'secrets', 'uuid', 'asyncio',
    }

    COMMON_IMPORTS = {
        'FastAPI': 'from fastapi import FastAPI',
        'HTTPException': 'from fastapi import HTTPException',
        'Depends': 'from fastapi import Depends',
        'BaseModel': 'from pydantic import BaseModel',
        'Field': 'from pydantic import Field',
        'Session': 'from sqlalchemy.orm import Session',
        'Column': 'from sqlalchemy import Column',
        'select': 'from sqlalchemy import select',
        'AsyncSession': 'from sqlalchemy.ext.asyncio import AsyncSession',
        'create_engine': 'from sqlalchemy import create_engine',
        'declarative_base': 'from sqlalchemy.ext.declarative import declarative_base',
        'jwt': 'import jwt',
        'bcrypt': 'import bcrypt',
        'Flask': 'from flask import Flask',
        'request': 'from flask import request',
        'jsonify': 'from flask import jsonify',
    }

    COMMON_UNDEFINED = {
        'logger': 'logger = logging.getLogger(__name__)',
        'JWT_SECRET': 'JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-in-production")',
        'DATABASE_URL': 'DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")',
        'SECRET_KEY': 'SECRET_KEY = os.getenv("SECRET_KEY", secrets.token_hex(32))',
        'app': '# FastAPI/Flask app instance - define above',
        'Base': 'Base = declarative_base()',
        'engine': 'engine = create_engine(DATABASE_URL)',
        'SessionLocal': 'SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)',
        'get_db': '''def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()''',
        'get_current_user': '''async def get_current_user(token: str = Depends(oauth2_scheme)):
    # Implement token validation and user retrieval
    pass''',
    }

    def __init__(self):
        self.issues = []
        self.defined_names = set()
        self.imported_names = set()

    def analyze(self, code: str, code_block_index: int) -> List[CodeIssue]:
        """Analyze Python code and return list of issues"""
        self.issues = []
        self.defined_names = set()
        self.imported_names = set()

        try:
            tree = ast.parse(code)
            self._extract_definitions(tree)
            self._check_undefined_names(tree, code, code_block_index)
            self._check_imports(tree, code, code_block_index)
            self._check_error_handling(tree, code, code_block_index)
        except SyntaxError as e:
            self.issues.append(CodeIssue(
                type='syntax_error',
                severity='critical',
                symbol='',
                line_number=e.lineno or 0,
                context=e.text or '',
                suggestion='Fix Python syntax error',
                code_block_index=code_block_index
            ))

        return self.issues

    def _extract_definitions(self, tree: ast.AST):
        """Extract all defined names (functions, classes, variables)"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                self.defined_names.add(node.name)
            elif isinstance(node, ast.ClassDef):
                self.defined_names.add(node.name)
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    name = alias.asname if alias.asname else alias.name
                    self.imported_names.add(name)
            elif isinstance(node, ast.ImportFrom):
                for alias in node.names:
                    name = alias.asname if alias.asname else alias.name
                    self.imported_names.add(name)
            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        self.defined_names.add(target.id)

    def _check_undefined_names(self, tree: ast.AST, code: str, code_block_index: int):
        """Check for undefined names"""
        lines = code.split('\n')

        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                name = node.id
                # Skip builtins and standard library
                if name in dir(__builtins__):
                    continue

                # Check if defined or imported
                if name not in self.defined_names and name not in self.imported_names:
                    # Get context
                    line_num = getattr(node, 'lineno', 0)
                    context = lines[line_num - 1] if line_num > 0 and line_num <= len(lines) else ''

                    # Determine if it's a known pattern
                    suggestion = self.COMMON_UNDEFINED.get(name, f'# Define {name} before use')

                    severity = 'critical' if name in ['app', 'db', 'logger'] else 'high'

                    self.issues.append(CodeIssue(
                        type='undefined_symbol',
                        severity=severity,
                        symbol=name,
                        line_number=line_num,
                        context=context.strip(),
                        suggestion=suggestion,
                        code_block_index=code_block_index
                    ))

    def _check_imports(self, tree: ast.AST, code: str, code_block_index: int):
        """Check for missing imports based on usage patterns"""
        lines = code.split('\n')

        # Check for common patterns that indicate missing imports
        for name, import_stmt in self.COMMON_IMPORTS.items():
            if name in code and name not in self.imported_names:
                # Find first usage
                for i, line in enumerate(lines):
                    if name in line:
                        self.issues.append(CodeIssue(
                            type='missing_import',
                            severity='critical',
                            symbol=name,
                            line_number=i + 1,
                            context=line.strip(),
                            suggestion=import_stmt,
                            code_block_index=code_block_index
                        ))
                        break

    def _check_error_handling(self, tree: ast.AST, code: str, code_block_index: int):
        """Check for bare except blocks"""
        lines = code.split('\n')

        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler):
                if node.type is None:  # Bare except
                    line_num = getattr(node, 'lineno', 0)
                    context = lines[line_num - 1] if line_num > 0 and line_num <= len(lines) else ''

                    self.issues.append(CodeIssue(
                        type='incomplete_error',
                        severity='medium',
                        symbol='bare_except',
                        line_number=line_num,
                        context=context.strip(),
                        suggestion='except Exception as e:\n    logger.error(f"Error: {str(e)}")\n    raise',
                        code_block_index=code_block_index
                    ))


class JavaScriptCodeAnalyzer:
    """Analyzes JavaScript/TypeScript code for completeness issues"""

    COMMON_REQUIRES = {
        'express': "const express = require('express');",
        'jsonwebtoken': "const jwt = require('jsonwebtoken');",
        'bcrypt': "const bcrypt = require('bcrypt');",
        'helmet': "const helmet = require('helmet');",
        'express-rate-limit': "const rateLimit = require('express-rate-limit');",
        'validator': "const validator = require('validator');",
    }

    COMMON_UNDEFINED = {
        'app': 'const app = express();',
        'JWT_SECRET': "const JWT_SECRET = process.env.JWT_SECRET || 'dev-secret-change-in-production';",
        'BCRYPT_ROUNDS': 'const BCRYPT_ROUNDS = 12;',
        'users': 'const users = new Map();',
    }

    def __init__(self):
        self.issues = []

    def analyze(self, code: str, code_block_index: int) -> List[CodeIssue]:
        """Analyze JavaScript code and return list of issues"""
        self.issues = []
        lines = code.split('\n')

        self._check_requires(code, lines, code_block_index)
        self._check_undefined(code, lines, code_block_index)
        self._check_error_handling(code, lines, code_block_index)

        return self.issues

    def _check_requires(self, code: str, lines: List[str], code_block_index: int):
        """Check for missing require() statements"""
        for module, require_stmt in self.COMMON_REQUIRES.items():
            # Check if module is used
            patterns = [
                f"{module}(",  # Direct call
                f"{module.split('-')[-1]}(",  # Last part of module name
            ]

            used = any(pattern in code for pattern in patterns)
            imported = f"require('{module}')" in code

            if used and not imported:
                # Find first usage
                for i, line in enumerate(lines):
                    if any(pattern in line for pattern in patterns):
                        self.issues.append(CodeIssue(
                            type='missing_import',
                            severity='critical',
                            symbol=module,
                            line_number=i + 1,
                            context=line.strip(),
                            suggestion=require_stmt,
                            code_block_index=code_block_index
                        ))
                        break

    def _check_undefined(self, code: str, lines: List[str], code_block_index: int):
        """Check for undefined variables"""
        for symbol, definition in self.COMMON_UNDEFINED.items():
            # Check if symbol is used but not defined
            used = re.search(rf'\b{symbol}\b', code)
            defined = re.search(rf'(?:const|let|var)\s+{symbol}\s*=', code)

            if used and not defined:
                match = used
                line_num = code[:match.start()].count('\n') + 1
                context = lines[line_num - 1] if line_num <= len(lines) else ''

                self.issues.append(CodeIssue(
                    type='undefined_symbol',
                    severity='critical',
                    symbol=symbol,
                    line_number=line_num,
                    context=context.strip(),
                    suggestion=definition,
                    code_block_index=code_block_index
                ))

    def _check_error_handling(self, code: str, lines: List[str], code_block_index: int):
        """Check for bare catch blocks"""
        # Find bare catch blocks: catch () {} or catch {}
        bare_catch_pattern = r'catch\s*\(\s*\)\s*\{|catch\s*\{'

        for match in re.finditer(bare_catch_pattern, code):
            line_num = code[:match.start()].count('\n') + 1
            context = lines[line_num - 1] if line_num <= len(lines) else ''

            self.issues.append(CodeIssue(
                type='incomplete_error',
                severity='medium',
                symbol='bare_catch',
                line_number=line_num,
                context=context.strip(),
                suggestion="catch (err) {\n  console.error('Error:', err.message);\n  res.status(500).json({ error: 'Internal server error' });\n}",
                code_block_index=code_block_index
            ))


def extract_code_blocks(conversation_value: str) -> List[Tuple[str, str]]:
    """Extract code blocks from markdown with language"""
    pattern = r'```(\w+)?\n(.*?)```'
    matches = re.findall(pattern, conversation_value, re.DOTALL)
    return [(lang or 'unknown', code.strip()) for lang, code in matches]


def audit_example(file_path: Path) -> Dict:
    """Audit a single example file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        language = example['metadata'].get('lang', '')
        framework = file_path.stem.split('-')[0] if '-' in file_path.stem else ''

        all_issues = []
        code_blocks_analyzed = 0

        # Analyze code in conversations
        for conv in example.get('conversations', []):
            if 'value' in conv:
                code_blocks = extract_code_blocks(conv['value'])

                for idx, (lang, code) in enumerate(code_blocks):
                    code_blocks_analyzed += 1

                    # Choose analyzer based on language
                    if language == 'python' or lang in ['python', 'py', 'fastapi', 'flask']:
                        analyzer = PythonCodeAnalyzer()
                        issues = analyzer.analyze(code, idx)
                        all_issues.extend(issues)
                    elif language == 'javascript' or lang in ['javascript', 'js', 'typescript', 'ts', 'express', 'react', 'vue', 'nextjs']:
                        analyzer = JavaScriptCodeAnalyzer()
                        issues = analyzer.analyze(code, idx)
                        all_issues.extend(issues)

        # Categorize issues
        issue_counts = defaultdict(int)
        for issue in all_issues:
            issue_counts[issue.type] += 1

        return {
            'file': file_path.name,
            'framework': framework,
            'language': language,
            'code_blocks_analyzed': code_blocks_analyzed,
            'total_issues': len(all_issues),
            'issues_by_type': dict(issue_counts),
            'issues': [asdict(issue) for issue in all_issues],
            'pass': len(all_issues) == 0,
        }

    except Exception as e:
        return {
            'file': file_path.name,
            'error': str(e),
            'pass': False,
        }


def main():
    """Main execution"""
    input_dir = Path('outputs/v2-1-release-ready')
    output_file = Path('outputs/code-completeness-audit-detailed.json')

    print("Code Completeness Auditor")
    print("=" * 80)
    print(f"Input:  {input_dir}")
    print(f"Output: {output_file}")
    print()

    example_files = sorted(input_dir.glob('*.jsonl'))
    print(f"Found {len(example_files)} examples to audit")
    print()

    results = []
    stats = {
        'total': 0,
        'passed': 0,
        'failed': 0,
        'errors': 0,
        'total_issues': 0,
    }

    for file_path in example_files:
        stats['total'] += 1
        result = audit_example(file_path)

        if 'error' in result:
            print(f"❌ {result['file']}: {result['error']}")
            stats['errors'] += 1
        else:
            if result['pass']:
                print(f"✓ {result['file']}: PASS (0 issues)")
                stats['passed'] += 1
            else:
                print(f"⚠ {result['file']}: {result['total_issues']} issues")
                stats['failed'] += 1
                stats['total_issues'] += result['total_issues']

        results.append(result)

        # Progress every 10 files
        if stats['total'] % 10 == 0:
            pass_rate = stats['passed'] / stats['total'] * 100
            print(f"Progress: {stats['total']}/{len(example_files)} ({pass_rate:.1f}% pass rate)")

    # Save detailed results
    output_file.parent.mkdir(exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'summary': stats,
            'pass_rate': stats['passed'] / stats['total'] * 100,
            'results': results,
        }, f, indent=2)

    print()
    print("=" * 80)
    print("Summary:")
    print(f"  Total examples: {stats['total']}")
    print(f"  Passed:         {stats['passed']} ({stats['passed']/stats['total']*100:.1f}%)")
    print(f"  Failed:         {stats['failed']} ({stats['failed']/stats['total']*100:.1f}%)")
    print(f"  Errors:         {stats['errors']}")
    print(f"  Total issues:   {stats['total_issues']}")
    print(f"  Avg issues/example: {stats['total_issues']/stats['total']:.1f}")
    print()
    print(f"Detailed report saved to: {output_file}")


if __name__ == '__main__':
    main()
