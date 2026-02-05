# Phase B Analysis Report

**Generated:** /Users/scott/perfecxion/securecode3/generation

## Overview

- **Total Examples Analyzed:** 150
- **Candidates for Regeneration:** 150
- **Regeneration Rate:** 100.0%

## Selection Criteria

Examples marked for regeneration if:
- Real-World Grounding < 10/15 points
- Security Hardening < 14/20 points
- Educational Structure < 12/15 points

## Score Distribution

| Category | Count | Percentage |
|----------|-------|------------|
| Excellent 95Plus | 0 | 0.0% |
| Good 90To95 | 0 | 0.0% |
| Acceptable 85To90 | 0 | 0.0% |
| Needs Work 80To85 | 0 | 0.0% |
| Poor Below80 | 150 | 100.0% |

## Candidates by Framework

| Framework | Count |
|-----------|-------|
| express_js | 29 |
| spring_boot | 21 |
| react | 18 |
| next_js | 17 |
| fastapi | 16 |
| graphql | 15 |
| sqlalchemy | 14 |
| flask | 12 |
| vue_js | 8 |

## Candidates by Category

| Category | Count |
|----------|-------|
| broken_access_control | 9 |
| injection | 8 |
| auth_failures | 8 |
| insecure_design | 7 |
| crypto_failures | 7 |
| security_misconfiguration | 7 |
| vulnerable_components | 6 |
| dependency_vulnerabilities | 5 |
| token_storage_insecure | 5 |
| integrity_failures | 5 |
| cookie_config | 4 |
| async_authz_race | 3 |
| fastapi_middleware_ordering | 3 |
| pydantic_coercion | 3 |
| error_handling_disclosure | 3 |
| xss_dom_based | 3 |
| xss_dangerously_set_inner_html | 3 |
| xss_markdown_sanitize_bypass | 3 |
| insecure_deserialization | 3 |
| logging_failures | 3 |
| unsafe_ssr_exposure | 3 |
| next_js_token_storage | 3 |
| next_js_server_action_authz | 3 |
| middleware_only_auth | 3 |
| csrf | 2 |
| serialization_deserialization | 2 |
| introspection_exposure | 2 |
| circular_reference_dos | 2 |
| graphql_depth_dos | 2 |
| mutation_authz | 2 |
| n_plus_one | 2 |
| graphql_field_authz | 2 |
| bulk_operations | 2 |
| query_builder | 2 |
| sql_injection_order_by | 2 |
| sql_injection_orm_bypass | 2 |
| composition_api_security | 2 |
| xss_v_html | 2 |
| ssrf | 2 |
| deserialization | 2 |
| default_relationships | 2 |
| session_scope | 2 |
| fastapi_depends_abuse | 1 |
| error_disclosure | 1 |
| sql_injection_string_concat | 1 |
| where_clause_injection | 1 |

## Top 20 Priority Candidates

| Rank | File | Framework | Category | Total Score | Priority |
|------|------|-----------|----------|-------------|----------|
| 1 | graphql-csrf-000007.jsonl | graphql | csrf | 38.0 | 72.0 |
| 2 | graphql-csrf-000015.jsonl | graphql | csrf | 35.0 | 75.0 |
| 3 | fastapi-async_authz_race-000014.jsonl | fastapi | async_authz_race | 32.5 | 87.5 |
| 4 | fastapi-fastapi_middleware_ordering-0000 | fastapi | fastapi_middleware_ordering | 32.0 | 88.0 |
| 5 | fastapi-cookie_config-000013.jsonl | fastapi | cookie_config | 31.5 | 88.5 |
| 6 | fastapi-serialization_deserialization-00 | fastapi | serialization_deserialization | 31.0 | 89.0 |
| 7 | fastapi-serialization_deserialization-00 | fastapi | serialization_deserialization | 31.0 | 89.0 |
| 8 | fastapi-async_authz_race-000022.jsonl | fastapi | async_authz_race | 29.5 | 90.5 |
| 9 | fastapi-fastapi_middleware_ordering-0000 | fastapi | fastapi_middleware_ordering | 29.5 | 90.5 |
| 10 | fastapi-pydantic_coercion-000003.jsonl | fastapi | pydantic_coercion | 29.0 | 91.0 |
| 11 | fastapi-pydantic_coercion-000011.jsonl | fastapi | pydantic_coercion | 29.0 | 91.0 |
| 12 | graphql-introspection_exposure-000011.js | graphql | introspection_exposure | 37.0 | 93.0 |
| 13 | fastapi-error_handling_disclosure-000023 | fastapi | error_handling_disclosure | 26.5 | 93.5 |
| 14 | fastapi-fastapi_middleware_ordering-0000 | fastapi | fastapi_middleware_ordering | 26.5 | 93.5 |
| 15 | fastapi-pydantic_coercion-000019.jsonl | fastapi | pydantic_coercion | 26.5 | 93.5 |
| 16 | fastapi-error_handling_disclosure-000015 | fastapi | error_handling_disclosure | 24.5 | 95.5 |
| 17 | graphql-circular_reference_dos-000006.js | graphql | circular_reference_dos | 34.5 | 95.5 |
| 18 | fastapi-async_authz_race-000006.jsonl | fastapi | async_authz_race | 23.5 | 96.5 |
| 19 | fastapi-fastapi_depends_abuse-000001.jso | fastapi | fastapi_depends_abuse | 23.5 | 96.5 |
| 20 | graphql-introspection_exposure-000003.js | graphql | introspection_exposure | 32.0 | 98.0 |

## Common Issues Found

### Real-World Grounding

- Incident lacks specific identifiers (CVE, company name): 130 examples
- Impact metrics not quantified: 117 examples

### Security Hardening

- Only one complementary control found: 74 examples
- No complementary controls (rate limiting, validation, etc): 34 examples
- No monitoring/logging discussed: 20 examples
- Primary security fix unclear: 15 examples

### Educational Structure

- Only 1 tier present: 150 examples
- No clear progression from simple to advanced: 137 examples
- Only 2 educational elements present: 117 examples
- Progression not clearly marked with time estimates: 13 examples

## Next Steps

1. Review top 20 priority candidates
2. Begin incident verification research
3. Regenerate examples in batches by framework
4. Target: 60-80 examples regenerated
5. Goal: Average quality 90-95/100