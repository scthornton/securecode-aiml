# Automated Fix Specifications for SecureCode v2.1

**Document Version:** 1.0
**Date:** 2026-02-04
**Status:** Implementation Ready

---

## Overview

This document provides **detailed specifications** for automated improvements to the SecureCode v2.1 dataset. Each specification includes detection logic, fix templates, validation criteria, and success rate estimates.

**Target:** 153 remediated security examples
**Estimated Total Effort:** 105 hours across 3 tiers
**Expected Quality Improvement:** 68/100 → 78/100 average

---

## Fix Specification #1: Import Injection System

### Metadata
- **Fix ID:** FIX-001
- **Priority:** HIGH
- **Estimated Affected:** 15-25 examples (10-16%)
- **Success Rate:** 95%
- **Implementation Time:** 10 hours
- **Risk Level:** LOW

### Problem Description

Code blocks reference framework components without importing them, preventing execution.

**Example Issue:**
```python
# fastapi-pydantic_coercion-000011.jsonl
async def update_settings_secure(
    settings: SecureAccountSettings,
    current_user_id: int = Depends(get_current_user_id)  # ❌ Depends not imported
):
    ...
```

### Detection Logic

#### Python Detection
```python
import ast
from typing import List, Set

PYTHON_IMPORT_MAP = {
    # FastAPI
    'OAuth2PasswordBearer': 'from fastapi.security import OAuth2PasswordBearer',
    'Depends': 'from fastapi import Depends',
    'HTTPException': 'from fastapi import HTTPException',
    'FastAPI': 'from fastapi import FastAPI',
    'APIRouter': 'from fastapi import APIRouter',

    # Pydantic
    'BaseModel': 'from pydantic import BaseModel',
    'Field': 'from pydantic import Field',
    'ConfigDict': 'from pydantic import ConfigDict',
    'StrictBool': 'from pydantic import StrictBool',
    'StrictInt': 'from pydantic import StrictInt',
    'field_validator': 'from pydantic import field_validator',

    # SQLAlchemy
    'create_engine': 'from sqlalchemy import create_engine',
    'Session': 'from sqlalchemy.orm import Session',
    'sessionmaker': 'from sqlalchemy.orm import sessionmaker',
    'declarative_base': 'from sqlalchemy.orm import declarative_base',
    'Column': 'from sqlalchemy import Column',
    'Integer': 'from sqlalchemy import Integer',
    'String': 'from sqlalchemy import String',
    'Float': 'from sqlalchemy import Float',
    'DateTime': 'from sqlalchemy import DateTime',
    'text': 'from sqlalchemy import text',

    # Flask
    'Flask': 'from flask import Flask',
    'request': 'from flask import request',
    'jsonify': 'from flask import jsonify',
    'session': 'from flask import session',
    'redirect': 'from flask import redirect',
    'url_for': 'from flask import url_for',
    'abort': 'from flask import abort',

    # Standard library
    'secrets': 'import secrets',
    'hashlib': 'import hashlib',
    'hmac': 'import hmac',
    'os': 'import os',
    'redis': 'import redis',
}

def detect_missing_python_imports(code: str) -> List[str]:
    """
    Parse Python code and detect missing imports.

    Returns list of import statements to inject.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError:
        # Invalid Python, skip
        return []

    # Collect all names used in the code
    names_used: Set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names_used.add(node.id)
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name):
                names_used.add(node.value.id)

    # Collect all imported names
    imported: Set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.add(alias.asname if alias.asname else alias.name)
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                imported.add(alias.asname if alias.asname else alias.name)

    # Find missing imports
    missing_imports: List[str] = []
    seen_imports: Set[str] = set()

    for name in names_used:
        if name in PYTHON_IMPORT_MAP and name not in imported:
            import_stmt = PYTHON_IMPORT_MAP[name]
            if import_stmt not in seen_imports:
                missing_imports.append(import_stmt)
                seen_imports.add(import_stmt)

    return missing_imports
```

#### JavaScript/TypeScript Detection
```javascript
const JS_IMPORT_MAP = {
    // Express
    'express()': "const express = require('express');",
    'Router()': "const { Router } = require('express');",
    'app.use': "const express = require('express');",

    // Database
    'mysql.createPool': "const mysql = require('mysql2');",
    'mysql2.createPool': "const mysql = require('mysql2');",
    'pg.Pool': "const { Pool } = require('pg');",
    'MongoClient': "const { MongoClient } = require('mongodb');",

    // Next.js
    'NextRequest': "import { NextRequest, NextResponse } from 'next/server';",
    'NextResponse': "import { NextRequest, NextResponse } from 'next/server';",

    // React
    'useState': "import { useState } from 'react';",
    'useEffect': "import { useEffect } from 'react';",
    'useMemo': "import { useMemo } from 'react';",
    'useCallback': "import { useCallback } from 'react';",

    // GraphQL
    'ApolloServer': "const { ApolloServer } = require('apollo-server');",
    'DataLoader': "const DataLoader = require('dataloader');",
};

function detectMissingJsImports(code) {
    const missing = [];
    const seen = new Set();

    for (const [pattern, importStmt] of Object.entries(JS_IMPORT_MAP)) {
        if (code.includes(pattern)) {
            // Extract module name
            const moduleMatch = importStmt.match(/(?:require|from)\s*['"](.*?)['"]/);
            if (!moduleMatch) continue;

            const module = moduleMatch[1];

            // Check if already imported
            const requirePattern = new RegExp(`require\\s*\\(['"](${module})['"]\\)`);
            const importPattern = new RegExp(`from\\s*['"](${module})['"]`);

            if (!requirePattern.test(code) && !importPattern.test(code)) {
                if (!seen.has(importStmt)) {
                    missing.push(importStmt);
                    seen.add(importStmt);
                }
            }
        }
    }

    return missing;
}
```

### Injection Strategy

```python
def inject_imports(code: str, imports: List[str], language: str) -> str:
    """
    Inject missing imports at the appropriate position.

    Strategy:
    1. Find existing imports section
    2. Insert new imports at the end of that section
    3. If no imports exist, insert at top of code
    """
    if not imports:
        return code

    lines = code.split('\n')

    # Find last import line
    last_import_idx = -1
    for i, line in enumerate(lines):
        stripped = line.strip()
        if language == 'python':
            if stripped.startswith('import ') or stripped.startswith('from '):
                last_import_idx = i
        elif language in ['javascript', 'typescript']:
            if 'require(' in stripped or stripped.startswith('import '):
                last_import_idx = i

    # Find insertion point
    if last_import_idx >= 0:
        # Insert after last import, maintaining blank line
        insert_idx = last_import_idx + 1
        # Skip blank lines after imports
        while insert_idx < len(lines) and not lines[insert_idx].strip():
            insert_idx += 1
    else:
        # No existing imports, insert at top after shebang/encoding
        insert_idx = 0
        for i, line in enumerate(lines):
            if line.strip().startswith('#!') or 'coding:' in line:
                insert_idx = i + 1
            else:
                break

    # Insert imports
    import_block = imports + ['']  # Add blank line after
    lines[insert_idx:insert_idx] = import_block

    return '\n'.join(lines)
```

### Validation

```python
def validate_import_fix(original: str, fixed: str, language: str) -> bool:
    """Validate that the fix didn't break the code."""

    # Check 1: Syntax still valid
    try:
        if language == 'python':
            ast.parse(fixed)
        elif language == 'javascript':
            # Would use esprima or similar
            pass
    except SyntaxError:
        return False

    # Check 2: All original code still present
    original_without_imports = remove_imports(original, language)
    fixed_without_imports = remove_imports(fixed, language)

    if original_without_imports != fixed_without_imports:
        return False  # Code was modified beyond imports

    # Check 3: Only imports were added
    original_lines = set(original.split('\n'))
    fixed_lines = set(fixed.split('\n'))

    new_lines = fixed_lines - original_lines
    for line in new_lines:
        if not is_import_line(line, language):
            return False  # Non-import line was added

    return True
```

### Test Cases

#### Test 1: FastAPI Missing Depends
```python
# Input
code = """
@app.put("/api/settings")
async def update(settings: Settings, user: int = Depends(get_user)):
    return {"ok": True}
"""

# Expected Output
expected = """
from fastapi import Depends

@app.put("/api/settings")
async def update(settings: Settings, user: int = Depends(get_user)):
    return {"ok": True}
"""

# Validation
imports = detect_missing_python_imports(code)
assert imports == ['from fastapi import Depends']
fixed = inject_imports(code, imports, 'python')
assert validate_import_fix(code, fixed, 'python')
assert fixed.strip() == expected.strip()
```

#### Test 2: Express Missing mysql2
```javascript
// Input
const code = `
const pool = mysql.createPool({
    host: 'localhost',
    user: 'app'
});
`;

// Expected Output
const expected = `
const mysql = require('mysql2');

const pool = mysql.createPool({
    host: 'localhost',
    user: 'app'
});
`;

// Validation
const imports = detectMissingJsImports(code);
assert(imports.length === 1);
assert(imports[0] === "const mysql = require('mysql2');");
```

### Edge Cases

1. **Aliased imports:** `from fastapi import HTTPException as HTTPExc`
   - **Handling:** Check both original and alias names

2. **Star imports:** `from fastapi import *`
   - **Handling:** Skip injection (all names already imported)

3. **Conditional imports:** `if TYPE_CHECKING: from typing import ...`
   - **Handling:** Preserve and inject after conditional block

4. **Multi-line imports:** `from fastapi import (Depends, HTTPException)`
   - **Handling:** Parse full statement before deciding

### Success Criteria

- ✅ Syntax remains valid after injection
- ✅ No duplicate imports added
- ✅ Import position follows PEP 8 / ESLint conventions
- ✅ Original code logic unchanged
- ✅ All missing imports detected (>90% recall)

---

## Fix Specification #2: Stub Function Generator

### Metadata
- **Fix ID:** FIX-002
- **Priority:** MEDIUM
- **Estimated Affected:** 40-60 examples (26-39%)
- **Success Rate:** 60% (manual review needed)
- **Implementation Time:** 20 hours
- **Risk Level:** MEDIUM

### Problem Description

Code blocks call helper functions that aren't defined, preventing execution.

**Example Issue:**
```python
# flask-auth_failures-000009.jsonl
if validate_credentials(username, password):  # ❌ Function not defined
    session['user'] = username
```

### Detection Logic

```python
import ast
from typing import List, Dict, Optional

def detect_undefined_functions(code: str, language: str) -> List[Dict]:
    """
    Find function calls without corresponding definitions.

    Returns list of {name, purpose, stub_template}
    """
    if language == 'python':
        return detect_undefined_python_functions(code)
    elif language in ['javascript', 'typescript']:
        return detect_undefined_js_functions(code)
    return []

def detect_undefined_python_functions(code: str) -> List[Dict]:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return []

    # Find all function calls
    calls = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                calls.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                calls.add(node.func.attr)

    # Find all function definitions
    definitions = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            definitions.add(node.name)

    # Filter out standard library and builtins
    STDLIB = {
        'print', 'len', 'str', 'int', 'float', 'bool', 'list', 'dict', 'set',
        'tuple', 'range', 'enumerate', 'zip', 'map', 'filter', 'sorted',
        'any', 'all', 'sum', 'min', 'max', 'abs', 'round', 'isinstance',
        'hasattr', 'getattr', 'setattr', # ... many more
    }

    undefined = []
    for func_name in calls - definitions - STDLIB:
        purpose = infer_function_purpose(func_name, code)
        template = get_stub_template(func_name, purpose)

        if template:
            undefined.append({
                'name': func_name,
                'purpose': purpose,
                'stub': template
            })

    return undefined

def infer_function_purpose(func_name: str, code: str) -> str:
    """Heuristically determine function purpose from name and usage."""

    # Database-related
    if 'db' in func_name.lower() or 'database' in func_name.lower():
        if 'get' in func_name.lower() or 'connect' in func_name.lower():
            return 'database_connection'
        elif 'session' in func_name.lower():
            return 'database_session'

    # Authentication-related
    if any(kw in func_name.lower() for kw in ['auth', 'login', 'validate', 'verify']):
        if 'credentials' in func_name.lower() or 'password' in func_name.lower():
            return 'validate_credentials'
        elif 'token' in func_name.lower() or 'jwt' in func_name.lower():
            return 'validate_token'
        elif 'user' in func_name.lower():
            return 'get_current_user'

    # Authorization-related
    if any(kw in func_name.lower() for kw in ['permission', 'role', 'authorize', 'can']):
        return 'check_authorization'

    # Data validation
    if any(kw in func_name.lower() for kw in ['sanitize', 'validate', 'clean']):
        return 'input_validation'

    return 'generic_helper'
```

### Stub Templates

```python
STUB_TEMPLATES = {
    'validate_credentials': '''
def validate_credentials(username: str, password: str) -> bool:
    """
    STUB: Validate user credentials against database.

    In production:
    - Query user from database by username
    - Verify password using bcrypt.checkpw() or argon2
    - Return True if valid, False otherwise
    - Implement rate limiting to prevent brute force
    """
    # TODO: Replace with actual database + password hash verification
    if username == "demo_user" and len(password) >= 8:
        return True
    return False
''',

    'get_db': '''
def get_db():
    """
    STUB: Return database session/connection.

    In production:
    - Use connection pooling (e.g., SQLAlchemy sessionmaker)
    - Implement proper session lifecycle (commit/rollback)
    - Add connection health checks
    """
    # TODO: Replace with actual database session
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker

    engine = create_engine('sqlite:///:memory:', echo=True)
    Session = sessionmaker(bind=engine)
    return Session()
''',

    'get_current_user': '''
async def get_current_user(token: str = Depends(oauth2_scheme)) -> Dict:
    """
    STUB: Extract and validate current user from JWT token.

    In production:
    - Decode JWT using PyJWT or similar
    - Verify signature with secret key
    - Check expiration and issuer claims
    - Query user from database
    - Handle token revocation
    """
    # TODO: Replace with actual JWT validation
    from fastapi import HTTPException

    if not token or token == "invalid":
        raise HTTPException(status_code=401, detail="Invalid authentication")

    # Mock user for demo
    return {"id": 123, "username": "demo_user", "role": "user"}
''',

    'check_authorization': '''
def check_authorization(user: Dict, resource: str, action: str) -> bool:
    """
    STUB: Check if user is authorized to perform action on resource.

    In production:
    - Implement RBAC or ABAC policy engine
    - Query permissions from database
    - Log authorization decisions for audit
    - Cache frequent checks
    """
    # TODO: Replace with policy-based authorization
    if user.get('role') == 'admin':
        return True
    if action == 'read' and resource.startswith('public/'):
        return True
    return False
''',

    'sanitize_input': '''
def sanitize_input(user_input: str) -> str:
    """
    STUB: Sanitize user input to prevent injection attacks.

    In production:
    - Use framework-provided sanitization (e.g., DOMPurify for HTML)
    - Validate against allowlist, not blocklist
    - Context-aware escaping (HTML, SQL, shell, etc.)
    - Log rejected inputs
    """
    # TODO: Replace with proper sanitization library
    import re

    # Remove common injection characters (NOT sufficient for production)
    dangerous_chars = ['<', '>', '"', "'", ';', '--', '/*', '*/', '\\x00']
    sanitized = user_input
    for char in dangerous_chars:
        sanitized = sanitized.replace(char, '')

    return sanitized
''',

    'oauth2_scheme': '''
# OAuth2 password flow configuration
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
''',

    'database_pool': '''
# Database connection pool setup
pool = mysql.createPool({
    host: process.env.DB_HOST || 'localhost',
    user: process.env.DB_USER || 'app',
    password: process.env.DB_PASSWORD || 'password',
    database: process.env.DB_NAME || 'demo_db',
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
});
''',
}

def get_stub_template(func_name: str, purpose: str) -> Optional[str]:
    """Return appropriate stub template for function."""

    # Direct match
    if func_name in STUB_TEMPLATES:
        return STUB_TEMPLATES[func_name]

    # Purpose-based match
    if purpose in STUB_TEMPLATES:
        return STUB_TEMPLATES[purpose]

    # Generic stub
    if purpose != 'generic_helper':
        return f'''
def {func_name}(*args, **kwargs):
    """
    STUB: {purpose.replace('_', ' ').title()} function.

    In production: Implement actual business logic.
    """
    # TODO: Implement {func_name}
    pass
'''

    return None
```

### Injection Strategy

```python
def inject_stubs(code: str, stubs: List[Dict], language: str) -> str:
    """
    Inject stub implementations before first usage.

    Strategy:
    1. Parse code to find first usage of each undefined function
    2. Insert stub just before first usage
    3. Add clear comment markers for visibility
    """
    if not stubs:
        return code

    lines = code.split('\n')

    # For each stub, find first usage line
    for stub_info in stubs:
        func_name = stub_info['name']
        stub_code = stub_info['stub']

        # Find first line that calls this function
        first_usage = -1
        for i, line in enumerate(lines):
            if func_name in line and 'def ' + func_name not in line:
                first_usage = i
                break

        if first_usage < 0:
            continue  # Not found, skip

        # Insert stub before first usage
        stub_lines = [
            '# ===== STUB IMPLEMENTATION =====',
            '# This is a placeholder for demonstration.',
            '# Replace with actual implementation for production.',
            '',
        ] + stub_code.strip().split('\n') + [
            '',
            '# ===== END STUB =====',
            ''
        ]

        lines[first_usage:first_usage] = stub_lines

    return '\n'.join(lines)
```

### Manual Review Checklist

**For each generated stub:**
- [ ] Stub purpose matches actual usage in code
- [ ] Stub parameters match function calls
- [ ] Stub return type matches expectations
- [ ] Stub doesn't introduce security vulnerabilities
- [ ] TODO comments are clear and actionable
- [ ] Stub works for the demonstration (doesn't need to be production-ready)

### Success Criteria

- ✅ Stub matches function signature from calls
- ✅ Stub purpose is clear from comments
- ✅ Stub enables code execution for demonstration
- ⚠️ **Manual review required** for 40% of stubs

---

## Fix Specification #3: Configuration Variable Initialization

### Metadata
- **Fix ID:** FIX-003
- **Priority:** HIGH
- **Estimated Affected:** 30-40 examples (20-26%)
- **Success Rate:** 90%
- **Implementation Time:** 8 hours
- **Risk Level:** LOW

### Problem Description

Code references environment variables or secrets without providing defaults, preventing execution.

**Example Issue:**
```python
# spring_boot-crypto_failures-000011.jsonl
SECRET_KEY = os.environ['SECRET_KEY']  # ❌ KeyError if not set
```

### Detection Logic

```python
import re
from typing import List, Dict

def detect_missing_config(code: str, language: str) -> List[Dict]:
    """Find referenced environment variables without defaults."""

    missing = []

    if language == 'python':
        # Pattern: os.environ['KEY'] or os.environ.get('KEY')
        patterns = [
            r"os\.environ\[['\"](\w+)['\"]\]",  # Direct access (no default)
            r"os\.getenv\(['\"](\w+)['\"]\)",    # getenv without default
        ]

        for pattern in patterns:
            matches = re.findall(pattern, code)
            for var_name in matches:
                # Check if default is provided
                if not has_default(code, var_name):
                    missing.append({
                        'name': var_name,
                        'type': infer_config_type(var_name),
                        'sensitive': is_sensitive(var_name)
                    })

    elif language in ['javascript', 'typescript']:
        # Pattern: process.env.KEY
        pattern = r"process\.env\.(\w+)"
        matches = re.findall(pattern, code)

        for var_name in matches:
            if not has_default(code, var_name):
                missing.append({
                    'name': var_name,
                    'type': infer_config_type(var_name),
                    'sensitive': is_sensitive(var_name)
                })

    return missing

def infer_config_type(var_name: str) -> str:
    """Infer configuration variable type from name."""

    name_lower = var_name.lower()

    if any(kw in name_lower for kw in ['secret', 'key', 'password', 'token']):
        return 'secret'
    elif any(kw in name_lower for kw in ['url', 'uri', 'host', 'endpoint']):
        return 'connection_string'
    elif any(kw in name_lower for kw in ['port', 'timeout', 'limit', 'max']):
        return 'integer'
    elif any(kw in name_lower for kw in ['enable', 'disable', 'flag']):
        return 'boolean'

    return 'string'

def is_sensitive(var_name: str) -> bool:
    """Check if variable contains sensitive data."""
    sensitive_keywords = [
        'secret', 'key', 'password', 'token', 'credential',
        'api_key', 'private', 'salt'
    ]
    return any(kw in var_name.lower() for kw in sensitive_keywords)
```

### Configuration Templates

```python
CONFIG_TEMPLATES = {
    'python': '''
# ============================================================
# Configuration (DEMO ONLY - Use secure secrets in production)
# ============================================================
import os
import secrets

# Security warning for development mode
DEVELOPMENT_MODE = os.environ.get('ENV', 'development') == 'development'

if DEVELOPMENT_MODE:
    print("⚠️  WARNING: Running in development mode with generated secrets")
    print("⚠️  Set environment variables for production deployment")

{config_vars}

# ============================================================
''',

    'javascript': '''
// ============================================================
// Configuration (DEMO ONLY - Use secure secrets in production)
// ============================================================

const DEVELOPMENT_MODE = process.env.NODE_ENV !== 'production';

if (DEVELOPMENT_MODE) {
    console.warn('⚠️  WARNING: Running in development mode with generated secrets');
    console.warn('⚠️  Set environment variables for production deployment');
}

{config_vars}

// ============================================================
'''
}

def generate_config_var(var_info: Dict, language: str) -> str:
    """Generate configuration variable with safe default."""

    name = var_info['name']
    var_type = var_info['type']
    sensitive = var_info['sensitive']

    if language == 'python':
        if var_type == 'secret':
            return f"{name} = os.environ.get('{name}', secrets.token_hex(32))"
        elif var_type == 'connection_string':
            # Database URLs
            if 'DATABASE' in name or 'DB' in name:
                return f"{name} = os.environ.get('{name}', 'sqlite:///:memory:')"
            # Redis URLs
            elif 'REDIS' in name:
                return f"{name} = os.environ.get('{name}', 'redis://localhost:6379')"
            # Generic URLs
            else:
                return f"{name} = os.environ.get('{name}', 'http://localhost:8000')"
        elif var_type == 'integer':
            default = '3000' if 'PORT' in name else '30'
            return f"{name} = int(os.environ.get('{name}', '{default}'))"
        elif var_type == 'boolean':
            return f"{name} = os.environ.get('{name}', 'False').lower() in ('true', '1', 'yes')"
        else:
            return f"{name} = os.environ.get('{name}', 'default_value')"

    elif language == 'javascript':
        if var_type == 'secret':
            return f"const {name} = process.env.{name} || require('crypto').randomBytes(32).toString('hex');"
        elif var_type == 'connection_string':
            if 'DATABASE' in name or 'DB' in name:
                return f"const {name} = process.env.{name} || 'sqlite://:memory:';"
            else:
                return f"const {name} = process.env.{name} || 'http://localhost:8000';"
        elif var_type == 'integer':
            default = '3000' if 'PORT' in name else '30'
            return f"const {name} = parseInt(process.env.{name} || '{default}', 10);"
        elif var_type == 'boolean':
            return f"const {name} = process.env.{name} === 'true';"
        else:
            return f"const {name} = process.env.{name} || 'default_value';"

    return ''
```

### Injection Strategy

```python
def inject_config(code: str, config_vars: List[Dict], language: str) -> str:
    """Inject configuration section after imports."""

    if not config_vars:
        return code

    # Generate config block
    var_lines = [generate_config_var(var, language) for var in config_vars]
    config_block = CONFIG_TEMPLATES[language].format(
        config_vars='\n'.join(var_lines)
    )

    # Find insertion point (after imports)
    lines = code.split('\n')
    insert_idx = find_end_of_imports(lines, language)

    # Insert config block
    lines.insert(insert_idx, config_block)

    return '\n'.join(lines)
```

### Validation

- ✅ All referenced environment variables have defaults
- ✅ Sensitive variables use secure random generation
- ✅ Warning messages alert developers about dev mode
- ✅ Production deployment instructions are clear

### Success Criteria

- ✅ Code executes without KeyError/undefined errors
- ✅ Secrets are generated securely (not hard-coded)
- ✅ Clear warnings about development vs production
- ✅ Easy to override with real environment variables

---

## Fix Specification #4: Database Connection Setup

### Metadata
- **Fix ID:** FIX-004
- **Priority:** HIGH
- **Estimated Affected:** 50-60 examples (33-39%)
- **Success Rate:** 70%
- **Implementation Time:** 16 hours
- **Risk Level:** MEDIUM

### Problem Description

Code executes database queries without showing connection setup, preventing execution.

**Example Issue:**
```javascript
// express_js-injection-000001.jsonl
pool.query(sql, (err, rows) => {  // ❌ pool not defined
    res.json({ results: rows });
});
```

### Framework-Specific Templates

See PHASE-A-BULK-ANALYSIS-REPORT.md for complete templates.

Key templates needed:
- Express.js + MySQL/PostgreSQL
- Flask + SQLAlchemy
- FastAPI + SQLAlchemy
- Spring Boot (application.properties)
- GraphQL + Prisma/TypeORM

### Detection Logic

```python
def needs_db_setup(code: str, framework: str) -> bool:
    """Check if code uses database without setup."""

    db_usage_patterns = {
        'express_js': [r'pool\.query', r'pool\.execute', r'db\.query'],
        'flask': [r'db\.session', r'db\.query', r'\.execute\('],
        'fastapi': [r'db\.query', r'session\.execute', r'session\.query'],
        'spring_boot': [r'@Repository', r'JpaRepository', r'\.save\('],
        'sqlalchemy': [r'session\.query', r'session\.execute', r'engine\.execute'],
    }

    db_setup_patterns = {
        'express_js': [r'createPool', r'mysql\.createConnection'],
        'flask': [r'SQLAlchemy\(', r'db\s*=\s*SQLAlchemy'],
        'fastapi': [r'create_engine', r'sessionmaker'],
        'spring_boot': [r'@Configuration', r'spring\.datasource'],
        'sqlalchemy': [r'create_engine', r'sessionmaker'],
    }

    usage = db_usage_patterns.get(framework, [])
    setup = db_setup_patterns.get(framework, [])

    has_usage = any(re.search(pattern, code) for pattern in usage)
    has_setup = any(re.search(pattern, code) for pattern in setup)

    return has_usage and not has_setup
```

### Success Criteria

- ✅ Database connection is properly configured
- ✅ Connection pooling is used where appropriate
- ✅ Environment variables used for credentials
- ✅ Error handling for connection failures
- ⚠️ **Manual review** needed for complex cases (30%)

---

## Fix Specification #5: Exploit Package Generator

### Metadata
- **Fix ID:** FIX-005
- **Priority:** CRITICAL
- **Estimated Affected:** 20-30 examples (13-20%)
- **Success Rate:** 90% (with validation)
- **Implementation Time:** 60 hours
- **Risk Level:** HIGH (requires careful security validation)

### Problem Description

Attack demonstrations reference `localhost` servers and test data that don't exist, preventing reproduction.

**Example Issue:**
```bash
# Attack won't work without running server
curl -X PUT http://localhost:3000/users/u2/address \
  -H 'x-session: s1' \
  -d '{"address":"Attacker changed this"}'
```

### Package Structure Template

```
exploits/<vulnerability-id>/
├── README.md              # Quick start guide
├── docker-compose.yml     # Orchestration
├── Dockerfile             # App container
├── package.json|requirements.txt  # Dependencies
├── vulnerable/            # Vulnerable implementation
│   ├── server.{js|py}
│   ├── routes/
│   └── models/
├── secure/                # Secure implementation
│   ├── server.{js|py}
│   ├── routes/
│   └── models/
├── database/
│   └── init.sql           # Test data
├── exploits/
│   ├── exploit.sh         # Attack script
│   ├── test-vulnerable.sh # Verify attack works
│   └── test-secure.sh     # Verify defense works
└── tests/
    └── integration.test.{js|py}  # Automated tests
```

### Priority Vulnerability Patterns

1. **SQL Injection** (Express + MySQL) - **4 hours**
2. **SQL Injection** (Flask + PostgreSQL) - **4 hours**
3. **Broken Access Control / IDOR** (Express) - **3 hours**
4. **XSS via dangerouslySetInnerHTML** (React) - **2.5 hours**
5. **DOM-based XSS** (React) - **2 hours**
6. **Session Fixation** (Flask) - **3 hours**
7. **GraphQL N+1** (Apollo Server) - **4 hours**
8. **Type Coercion** (FastAPI) - **3 hours**
9. **Command Injection** (Express) - **3 hours**
10. **Path Traversal** (Express) - **2.5 hours**

### Example: SQL Injection Exploit Package

```yaml
# docker-compose.yml
version: '3.8'
services:
  vulnerable-app:
    build:
      context: .
      args:
        MODE: vulnerable
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=development
      - DB_HOST=db
      - DB_USER=app
      - DB_PASSWORD=demo_password
      - DB_NAME=shop
    depends_on:
      db:
        condition: service_healthy

  secure-app:
    build:
      context: .
      args:
        MODE: secure
    ports:
      - "3001:3000"
    environment:
      - NODE_ENV=development
      - DB_HOST=db
      - DB_USER=app
      - DB_PASSWORD=demo_password
      - DB_NAME=shop
    depends_on:
      db:
        condition: service_healthy

  db:
    image: mysql:8.0
    environment:
      - MYSQL_ROOT_PASSWORD=rootpass
      - MYSQL_DATABASE=shop
      - MYSQL_USER=app
      - MYSQL_PASSWORD=demo_password
    volumes:
      - ./database/init.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD", "mysqladmin", "ping", "-h", "localhost"]
      interval: 5s
      timeout: 3s
      retries: 5
```

```bash
#!/bin/bash
# exploits/exploit.sh

set -e

echo "========================================="
echo "SQL Injection Exploit Demonstration"
echo "Target: express_js-injection-000001"
echo "========================================="

# Wait for services
echo "[1/5] Waiting for vulnerable app..."
until curl -s http://localhost:3000/health > /dev/null; do
    sleep 1
done

# Normal query
echo "[2/5] Testing normal query..."
curl -s "http://localhost:3000/search?q=laptop" | jq -r '.results | length'

# Injection attack
echo "[3/5] Attempting SQL injection..."
PAYLOAD="' OR 1=1 -- "
ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote(\"$PAYLOAD\"))")
RESULT=$(curl -s "http://localhost:3000/search?q=${ENCODED}" | jq -r '.results | length')

echo "[4/5] Attack result: $RESULT rows returned"

if [ "$RESULT" -gt 100 ]; then
    echo "[5/5] ✅ EXPLOIT SUCCESSFUL - SQL injection bypassed filter"
    echo "Expected: ~10 products matching 'laptop'"
    echo "Actual: $RESULT products (all rows returned)"
    exit 0
else
    echo "[5/5] ❌ EXPLOIT FAILED - Attack was blocked"
    exit 1
fi
```

### Automated Testing

```javascript
// tests/integration.test.js
const request = require('supertest');
const { expect } = require('chai');

describe('SQL Injection Vulnerability', () => {
    const vulnerableApp = 'http://localhost:3000';
    const secureApp = 'http://localhost:3001';

    it('should return limited results for normal query', async () => {
        const res = await request(vulnerableApp)
            .get('/search')
            .query({ q: 'laptop' });

        expect(res.status).to.equal(200);
        expect(res.body.results).to.have.lengthOf.lessThan(50);
    });

    it('should be vulnerable to SQL injection', async () => {
        const res = await request(vulnerableApp)
            .get('/search')
            .query({ q: "' OR 1=1 -- " });

        expect(res.status).to.equal(200);
        expect(res.body.results.length).to.be.greaterThan(100);
    });

    it('secure version should block SQL injection', async () => {
        const res = await request(secureApp)
            .get('/search')
            .query({ q: "' OR 1=1 -- " });

        expect(res.status).to.equal(200);
        expect(res.body.results).to.have.lengthOf(0);  // No results for garbage input
    });
});
```

### Validation Checklist

For each exploit package:
- [ ] Docker Compose brings up all services
- [ ] Database seeds with test data
- [ ] Vulnerable version demonstrates attack
- [ ] Secure version blocks attack
- [ ] Automated tests pass
- [ ] README has clear setup instructions
- [ ] Exploit script shows clear before/after
- [ ] Security warnings in prominent locations

### Success Criteria

- ✅ Complete package runs with `docker-compose up`
- ✅ Exploit script demonstrates attack successfully
- ✅ Secure version blocks the same attack
- ✅ Automated tests validate both vulnerable and secure
- ✅ Clear educational value (shows concept in action)

---

## Implementation Roadmap

### Week 1: Foundation (30 hours)
- **Day 1-2:** Build FIX-001 (Import Injection) - 10 hours
- **Day 3-4:** Build FIX-003 (Config Variables) - 8 hours
- **Day 5:** Build FIX-004 (Database Setup) - 12 hours

### Week 2: Advanced Fixes (35 hours)
- **Day 1-3:** Build FIX-002 (Stub Generator) - 20 hours
- **Day 4-5:** Testing & Validation - 15 hours

### Week 3-4: Exploit Packages (40 hours)
- **Week 3:** Build 10 exploit packages - 30 hours
- **Week 4:** Testing, documentation, polish - 10 hours

**Total:** 105 hours over 4 weeks

---

## Success Metrics

### Before Automation
- Average quality: 68/100
- Executable examples: 0%
- Reproducible exploits: 0%
- Import completeness: ~85%

### After Phase A Completion
- Average quality: **78/100** (+15%)
- Executable examples: **15-20%** (Tier 1)
- Reproducible exploits: **15-20%** (Top 20-30)
- Import completeness: **95%**
- Config completeness: **90%**
- Code blocks runnable: **80-85%**

---

**End of Automated Fix Specifications**

*Document Version: 1.0*
*Date: 2026-02-04*
*Next Update: After Phase A implementation*
