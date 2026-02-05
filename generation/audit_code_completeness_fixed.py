#!/usr/bin/env python3
"""
Fixed Code Completeness Auditor

Filters out false positives:
- Function parameters (self, request, response, etc.)
- Loop variables (i, j, col, v, etc.)
- Dependency injection patterns (get_db, get_current_user)
- Intentional placeholders (User, Product models)

Focuses on genuine issues:
- Missing imports that would cause ImportError
- Undefined config variables
- Bare exception handlers
"""

import json
import re
import ast
import os
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict
from dataclasses import dataclass, asdict


# Symbols to ignore (false positives)
IGNORE_SYMBOLS = {
    # Common function parameters
    'self', 'cls', 'request', 'response', 'req', 'res', 'next',
    'token', 'user', 'data', 'body', 'headers', 'params', 'query',
    'session', 'db', 'engine', 'conn', 'cursor',

    # Common loop variables
    'i', 'j', 'k', 'idx', 'index', 'item', 'key', 'value',
    'row', 'col', 'v', 'c', 'x', 'y', 'z',

    # Common temporary variables
    'result', 'results', 'output', 'temp', 'tmp',
    'err', 'error', 'e', 'ex', 'exception',

    # Common callback parameters
    'call_next', 'callback', 'cb', 'done',

    # Common SQL/ORM variables
    'table_name', 'column_name', 'cond', 'condition',
    'filter', 'filters', 'sort', 'limit', 'offset',
    'aggregates', 'agg_name', 'agg_func',

    # Common types/classes that should be defined by implementer
    'User', 'Product', 'Order', 'Account', 'Transaction',
    'Post', 'Comment', 'Article', 'Item',

    # Common middleware/framework variables
    'app', 'router', 'api', 'client',

    # Common timestamps/dates
    'now', 'timestamp', 'date', 'time', 'datetime',
}

# Dependency injection patterns (these are meant to be stubs)
DEPENDENCY_INJECTION_PATTERNS = {
    'get_db', 'get_session', 'get_current_user', 'get_user',
    'getCurrentUser', 'getDb', 'getSession',
    'decode_token', 'decodeToken', 'verify_token', 'verifyToken',
    'get_token_issued_at', 'getTokenIssuedAt',
    'get_db_session', 'getDbSession',
    'get_verified_tenant_id', 'getVerifiedTenantId',
}


@dataclass
class CodeIssue:
    """Represents a code completeness issue"""
    type: str
    severity: str
    symbol: str
    line_number: int
    context: str
    suggestion: str
    code_block_index: int


class PythonCodeAnalyzer:
    """Analyzes Python code for genuine completeness issues"""

    CRITICAL_IMPORTS = {
        'FastAPI': 'from fastapi import FastAPI',
        'HTTPException': 'from fastapi import HTTPException',
        'Flask': 'from flask import Flask',
        'SQLAlchemy': 'from flask_sqlalchemy import SQLAlchemy',
    }

    CRITICAL_UNDEFINED = {
        'logger': 'logger = logging.getLogger(__name__)',
        'JWT_SECRET': 'JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret")',
        'DATABASE_URL': 'DATABASE_URL = os.getenv("DATABASE_URL")',
        'SECRET_KEY': 'SECRET_KEY = os.getenv("SECRET_KEY")',
    }

    def __init__(self):
        self.issues = []
        self.defined_names = set()
        self.imported_names = set()
        self.function_params = set()

    def analyze(self, code: str, code_block_index: int) -> List[CodeIssue]:
        """Analyze Python code and return list of REAL issues only"""
        self.issues = []
        self.defined_names = set()
        self.imported_names = set()
        self.function_params = set()

        try:
            tree = ast.parse(code)
            self._extract_definitions(tree)
            self._check_critical_imports(tree, code, code_block_index)
            self._check_critical_undefined(tree, code, code_block_index)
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
        """Extract all defined names including function parameters"""
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                self.defined_names.add(node.name)
                # Extract parameters
                for arg in node.args.args:
                    self.function_params.add(arg.arg)
                if node.args.vararg:
                    self.function_params.add(node.args.vararg.arg)
                if node.args.kwarg:
                    self.function_params.add(node.args.kwarg.arg)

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

            elif isinstance(node, (ast.For, ast.comprehension)):
                # Extract loop variables
                if isinstance(node.target if hasattr(node, 'target') else node, ast.Name):
                    target_name = node.target.id if hasattr(node, 'target') else node.target
                    if isinstance(target_name, str):
                        self.function_params.add(target_name)

    def _check_critical_imports(self, tree: ast.AST, code: str, code_block_index: int):
        """Check only for critical missing imports"""
        lines = code.split('\n')

        for symbol, import_stmt in self.CRITICAL_IMPORTS.items():
            if symbol in code and symbol not in self.imported_names:
                # Find first usage
                for i, line in enumerate(lines):
                    if symbol in line:
                        self.issues.append(CodeIssue(
                            type='missing_import',
                            severity='critical',
                            symbol=symbol,
                            line_number=i + 1,
                            context=line.strip(),
                            suggestion=import_stmt,
                            code_block_index=code_block_index
                        ))
                        break

    def _check_critical_undefined(self, tree: ast.AST, code: str, code_block_index: int):
        """Check only for critical undefined symbols"""
        lines = code.split('\n')

        for symbol, definition in self.CRITICAL_UNDEFINED.items():
            if symbol in code and symbol not in self.defined_names:
                # Find first usage
                for i, line in enumerate(lines):
                    if symbol in line and '=' not in line:  # Not a definition line
                        self.issues.append(CodeIssue(
                            type='undefined_symbol',
                            severity='high',
                            symbol=symbol,
                            line_number=i + 1,
                            context=line.strip(),
                            suggestion=definition,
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
    """Analyzes JavaScript/TypeScript code for genuine completeness issues"""

    CRITICAL_REQUIRES = {
        'express': "const express = require('express');",
        'bcrypt': "const bcrypt = require('bcrypt');",
        'jsonwebtoken': "const jwt = require('jsonwebtoken');",
    }

    CRITICAL_UNDEFINED = {
        'JWT_SECRET': "const JWT_SECRET = process.env.JWT_SECRET || 'dev-secret';",
        'BCRYPT_ROUNDS': 'const BCRYPT_ROUNDS = 12;',
    }

    def __init__(self):
        self.issues = []

    def analyze(self, code: str, code_block_index: int) -> List[CodeIssue]:
        """Analyze JavaScript code and return list of REAL issues only"""
        self.issues = []
        lines = code.split('\n')

        self._check_critical_requires(code, lines, code_block_index)
        self._check_critical_undefined(code, lines, code_block_index)
        self._check_error_handling(code, lines, code_block_index)

        return self.issues

    def _check_critical_requires(self, code: str, lines: List[str], code_block_index: int):
        """Check only for critical missing require() statements"""
        for module, require_stmt in self.CRITICAL_REQUIRES.items():
            # Check if used
            if module in code and f"require('{module}')" not in code:
                for i, line in enumerate(lines):
                    if module in line:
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

    def _check_critical_undefined(self, code: str, lines: List[str], code_block_index: int):
        """Check only for critical undefined variables"""
        for symbol, definition in self.CRITICAL_UNDEFINED.items():
            used = re.search(rf'\b{symbol}\b', code)
            defined = re.search(rf'(?:const|let|var)\s+{symbol}\s*=', code)

            if used and not defined:
                match = used
                line_num = code[:match.start()].count('\n') + 1
                context = lines[line_num - 1] if line_num <= len(lines) else ''

                self.issues.append(CodeIssue(
                    type='undefined_symbol',
                    severity='high',
                    symbol=symbol,
                    line_number=line_num,
                    context=context.strip(),
                    suggestion=definition,
                    code_block_index=code_block_index
                ))

    def _check_error_handling(self, code: str, lines: List[str], code_block_index: int):
        """Check for bare catch blocks"""
        bare_catch_pattern = r'catch\s*\(\s*\)\s*\{'

        for match in re.finditer(bare_catch_pattern, code):
            line_num = code[:match.start()].count('\n') + 1
            context = lines[line_num - 1] if line_num <= len(lines) else ''

            self.issues.append(CodeIssue(
                type='incomplete_error',
                severity='medium',
                symbol='bare_catch',
                line_number=line_num,
                context=context.strip(),
                suggestion="catch (err) { console.error('Error:', err.message); }",
                code_block_index=code_block_index
            ))


def extract_code_blocks(conversation_value: str) -> List[Tuple[str, str]]:
    """Extract code blocks from markdown"""
    pattern = r'```(\w+)?\n(.*?)```'
    matches = re.findall(pattern, conversation_value, re.DOTALL)
    return [(lang or 'unknown', code.strip()) for lang, code in matches]


def audit_example(file_path: Path) -> Dict:
    """Audit single example with fixed validator"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            example = json.load(f)

        language = example['metadata'].get('lang', '')
        all_issues = []
        code_blocks_analyzed = 0

        for conv in example.get('conversations', []):
            if 'value' not in conv:
                continue

            code_blocks = extract_code_blocks(conv['value'])

            for idx, (lang, code) in enumerate(code_blocks):
                if len(code) < 20:  # Skip tiny code snippets
                    continue

                code_blocks_analyzed += 1

                # Choose analyzer
                if language == 'python' or lang in ['python', 'py', 'fastapi', 'flask']:
                    analyzer = PythonCodeAnalyzer()
                    issues = analyzer.analyze(code, idx)
                    all_issues.extend(issues)
                elif language == 'javascript' or lang in ['javascript', 'js', 'typescript', 'ts']:
                    analyzer = JavaScriptCodeAnalyzer()
                    issues = analyzer.analyze(code, idx)
                    all_issues.extend(issues)

        # Categorize
        issue_counts = defaultdict(int)
        for issue in all_issues:
            issue_counts[issue.type] += 1

        return {
            'file': file_path.name,
            'framework': file_path.stem.split('-')[0] if '-' in file_path.stem else '',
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
    output_file = Path('outputs/code-completeness-audit-fixed.json')

    print("Fixed Code Completeness Auditor (Filters False Positives)")
    print("=" * 80)

    example_files = sorted(input_dir.glob('*.jsonl'))
    print(f"Auditing {len(example_files)} examples...")
    print()

    results = []
    stats = {'total': 0, 'passed': 0, 'failed': 0, 'errors': 0, 'total_issues': 0}

    for file_path in example_files:
        stats['total'] += 1
        result = audit_example(file_path)

        if 'error' in result:
            stats['errors'] += 1
        else:
            if result['pass']:
                stats['passed'] += 1
            else:
                stats['failed'] += 1
                stats['total_issues'] += result['total_issues']

        results.append(result)

    # Save
    output_file.parent.mkdir(exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({
            'summary': stats,
            'pass_rate': stats['passed'] / stats['total'] * 100,
            'results': results,
        }, f, indent=2)

    print("=" * 80)
    print("Summary (False Positives Filtered):")
    print(f"  Total:        {stats['total']}")
    print(f"  Passed:       {stats['passed']} ({stats['passed']/stats['total']*100:.1f}%)")
    print(f"  Failed:       {stats['failed']} ({stats['failed']/stats['total']*100:.1f}%)")
    print(f"  Errors:       {stats['errors']}")
    print(f"  Total issues: {stats['total_issues']}")
    if stats['total'] > 0:
        print(f"  Avg issues:   {stats['total_issues']/stats['total']:.1f}")
    print()
    print(f"Report saved: {output_file}")


if __name__ == '__main__':
    main()
