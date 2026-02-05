# Phase A Validation Report

## Overall Statistics

- **Total code blocks validated:** 300
- **Syntax valid:** 292 (97.3%)
- **Syntax invalid:** 8 (2.7%)
- **Has imports:** 254 (84.7%)
- **Has error handling:** 37 (12.3%)

## Language Breakdown

### Java
- Total blocks: 42
- Valid: 42 (100.0%)
- Invalid: 0

### Javascript
- Total blocks: 140
- Valid: 133 (95.0%)
- Invalid: 7

### Python
- Total blocks: 84
- Valid: 83 (98.8%)
- Invalid: 1

### Typescript
- Total blocks: 34
- Valid: 34 (100.0%)
- Invalid: 0

## Failed Validations

### Javascript (7 failures)

- **vue_js-composition_api_security-000007** (vulnerable)
  - Error: /private<code>:1
<script setup>
^

SyntaxError: Unexpected token '<'
    at wrapSafe (node:internal/
- **vue_js-composition_api_security-000007** (secure)
  - Error: /private<code>:1
<script setup>
^

SyntaxError: Unexpected token '<'
    at wrapSafe (node:internal/
- **express_js-logging_failures-000029** (secure)
  - Error: /private<code>:6
function logSecurity(event) { process.stdout.write(JSON.stringify(event) + "
      
- **vue_js-xss_v_html-000001** (vulnerable)
  - Error: /private<code>:1
<template>
^

SyntaxError: Unexpected token '<'
    at wrapSafe (node:internal/modu
- **vue_js-xss_v_html-000001** (secure)
  - Error: /private<code>:1
<template>
^

SyntaxError: Unexpected token '<'
    at wrapSafe (node:internal/modu
- **vue_js-xss_v_html-000005** (vulnerable)
  - Error: /private<code>:1
<template>
^

SyntaxError: Unexpected token '<'
    at wrapSafe (node:internal/modu
- **vue_js-xss_v_html-000005** (secure)
  - Error: /private<code>:1
<template>
^

SyntaxError: Unexpected token '<'
    at wrapSafe (node:internal/modu

### Python (1 failures)

- **fastapi-error_handling_disclosure-000023** (vulnerable)
  - Error: Line 28: unterminated f-string literal (detected at line 28)

## Quality Metrics

- **Average lines of code per block:** 24.0
- **Import coverage:** 84.7%
- **Error handling coverage:** 12.3%
