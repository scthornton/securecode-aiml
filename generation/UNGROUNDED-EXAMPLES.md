# Ungrounded Examples (Need CVE/CWE Research)

Total Found: 138/219

## Quick Summary

1. **express_js-auth_failures-000012.jsonl** - Missing: cve
2. **express_js-auth_failures-000022.jsonl** - Missing: cve
3. **express_js-broken_access_control-000013.jsonl** - Missing: cve
4. **express_js-broken_access_control-000023.jsonl** - Missing: cve
5. **express_js-crypto_failures-000005.jsonl** - Missing: cve
6. **express_js-crypto_failures-000015.jsonl** - Missing: cve
7. **express_js-crypto_failures-000025.jsonl** - Missing: cve
8. **express_js-injection-000011.jsonl** - Missing: cve
9. **express_js-injection-000021.jsonl** - Missing: cve
10. **express_js-injection-000031.jsonl** - Missing: cve
11. **express_js-injection-command-000002.jsonl** - Missing: cve, grounding_tier
12. **express_js-injection-ldap-000004.jsonl** - Missing: cve, grounding_tier
13. **express_js-injection-nosql-000003.jsonl** - Missing: cve, grounding_tier
14. **express_js-injection-path_traversal-000005.jsonl** - Missing: cve, grounding_tier
15. **express_js-injection-sql-000001.jsonl** - Missing: cve, grounding_tier
16. **express_js-injection-template-000006.jsonl** - Missing: cve, grounding_tier
17. **express_js-insecure_design-000007.jsonl** - Missing: cve
18. **express_js-insecure_design-000017.jsonl** - Missing: cve
19. **express_js-insecure_design-000027.jsonl** - Missing: cve
20. **express_js-integrity_failures-000008.jsonl** - Missing: cve
21. **express_js-integrity_failures-000018.jsonl** - Missing: cve
22. **express_js-integrity_failures-000028.jsonl** - Missing: cve
23. **express_js-logging_failures-000009.jsonl** - Missing: cve
24. **express_js-logging_failures-000029.jsonl** - Missing: cve
25. **express_js-security_misconfiguration-000004.jsonl** - Missing: cve
26. **express_js-security_misconfiguration-000014.jsonl** - Missing: cve
27. **express_js-security_misconfiguration-000024.jsonl** - Missing: cve
28. **express_js-ssrf-000010.jsonl** - Missing: cve
29. **express_js-ssrf-000030.jsonl** - Missing: cve
30. **express_js-vulnerable_components-000006.jsonl** - Missing: cve
31. **express_js-vulnerable_components-000016.jsonl** - Missing: cve
32. **express_js-vulnerable_components-000026.jsonl** - Missing: cve
33. **fastapi-async_authz_race-000006.jsonl** - Missing: cve
34. **fastapi-async_authz_race-000014.jsonl** - Missing: cve
35. **fastapi-async_authz_race-000022.jsonl** - Missing: cve
36. **fastapi-cookie_config-000013.jsonl** - Missing: cve
37. **fastapi-error_handling_disclosure-000007.jsonl** - Missing: cve
38. **fastapi-error_handling_disclosure-000015.jsonl** - Missing: cve
39. **fastapi-error_handling_disclosure-000023.jsonl** - Missing: cve
40. **fastapi-fastapi_depends_abuse-000001.jsonl** - Missing: cve
41. **fastapi-fastapi_middleware_ordering-000002.jsonl** - Missing: cve
42. **fastapi-fastapi_middleware_ordering-000010.jsonl** - Missing: cve
43. **fastapi-fastapi_middleware_ordering-000018.jsonl** - Missing: cve
44. **fastapi-pydantic_coercion-000003.jsonl** - Missing: cve
45. **fastapi-pydantic_coercion-000011.jsonl** - Missing: cve
46. **fastapi-pydantic_coercion-000019.jsonl** - Missing: cve
47. **fastapi-serialization_deserialization-000016.jsonl** - Missing: cve
48. **flask-auth_failures-000001.jsonl** - Missing: cve
49. **flask-auth_failures-000009.jsonl** - Missing: cve
50. **flask-broken_access_control-000002.jsonl** - Missing: cve
51. **flask-broken_access_control-000010.jsonl** - Missing: cve
52. **flask-broken_access_control-000018.jsonl** - Missing: cve
53. **flask-crypto_failures-000013.jsonl** - Missing: cve
54. **flask-injection-000019.jsonl** - Missing: cve
55. **flask-insecure_design-000014.jsonl** - Missing: cve
56. **flask-integrity_failures-000007.jsonl** - Missing: cve
57. **flask-logging_failures-000008.jsonl** - Missing: cve
58. **flask-security_misconfiguration-000004.jsonl** - Missing: cve
59. **graphql-circular_reference_dos-000006.jsonl** - Missing: cve
60. **graphql-circular_reference_dos-000014.jsonl** - Missing: cve
61. **graphql-csrf-000007.jsonl** - Missing: cve
62. **graphql-csrf-000015.jsonl** - Missing: cve
63. **graphql-error_disclosure-000016.jsonl** - Missing: cve
64. **graphql-graphql_depth_dos-000001.jsonl** - Missing: cve
65. **graphql-graphql_depth_dos-000009.jsonl** - Missing: cve
66. **graphql-graphql_field_authz-000002.jsonl** - Missing: cve
67. **graphql-graphql_field_authz-000010.jsonl** - Missing: cve
68. **graphql-introspection_exposure-000003.jsonl** - Missing: cve
69. **graphql-introspection_exposure-000011.jsonl** - Missing: cve
70. **graphql-mutation_authz-000005.jsonl** - Missing: cve
71. **graphql-mutation_authz-000013.jsonl** - Missing: cve
72. **graphql-n_plus_one-000004.jsonl** - Missing: cve
73. **graphql-n_plus_one-000012.jsonl** - Missing: cve
74. **next_js-cookie_config-000005.jsonl** - Missing: cve
75. **next_js-cookie_config-000011.jsonl** - Missing: cve
76. **next_js-cookie_config-000017.jsonl** - Missing: cve
77. **next_js-deserialization-000006.jsonl** - Missing: cve
78. **next_js-deserialization-000012.jsonl** - Missing: cve
79. **next_js-middleware_only_auth-000003.jsonl** - Missing: cve
80. **next_js-middleware_only_auth-000009.jsonl** - Missing: cve
81. **next_js-middleware_only_auth-000015.jsonl** - Missing: cve
82. **next_js-next_js_server_action_authz-000001.jsonl** - Missing: cve
83. **next_js-next_js_server_action_authz-000007.jsonl** - Missing: cve
84. **next_js-next_js_server_action_authz-000013.jsonl** - Missing: cve
85. **next_js-next_js_token_storage-000002.jsonl** - Missing: cve
86. **next_js-next_js_token_storage-000008.jsonl** - Missing: cve
87. **next_js-next_js_token_storage-000014.jsonl** - Missing: cve
88. **next_js-unsafe_ssr_exposure-000004.jsonl** - Missing: cve
89. **next_js-unsafe_ssr_exposure-000010.jsonl** - Missing: cve
90. **next_js-unsafe_ssr_exposure-000016.jsonl** - Missing: cve
91. **react-dependency_vulnerabilities-000005.jsonl** - Missing: cve
92. **react-dependency_vulnerabilities-000011.jsonl** - Missing: cve
93. **react-dependency_vulnerabilities-000017.jsonl** - Missing: cve
94. **react-insecure_deserialization-000006.jsonl** - Missing: cve
95. **react-insecure_deserialization-000012.jsonl** - Missing: cve
96. **react-insecure_deserialization-000018.jsonl** - Missing: cve
97. **react-token_storage_insecure-000004.jsonl** - Missing: cve
98. **react-token_storage_insecure-000010.jsonl** - Missing: cve
99. **react-token_storage_insecure-000016.jsonl** - Missing: cve
100. **react-xss_dangerously_set_inner_html-000001.jsonl** - Missing: cve
101. **react-xss_dangerously_set_inner_html-000007.jsonl** - Missing: cve
102. **react-xss_dangerously_set_inner_html-000013.jsonl** - Missing: cve
103. **react-xss_dom_based-000002.jsonl** - Missing: cve
104. **react-xss_dom_based-000008.jsonl** - Missing: cve
105. **react-xss_dom_based-000014.jsonl** - Missing: cve
106. **react-xss_markdown_sanitize_bypass-000003.jsonl** - Missing: cve
107. **react-xss_markdown_sanitize_bypass-000009.jsonl** - Missing: cve
108. **react-xss_markdown_sanitize_bypass-000015.jsonl** - Missing: cve
109. **spring_boot-auth_failures-000001.jsonl** - Missing: cve
110. **spring_boot-auth_failures-000002.jsonl** - Missing: cve
111. **spring_boot-auth_failures-000003.jsonl** - Missing: cve
112. **spring_boot-auth_failures-000004.jsonl** - Missing: cve
113. **spring_boot-auth_failures-000005.jsonl** - Missing: cve
114. **spring_boot-auth_failures-000006.jsonl** - Missing: cve
115. **spring_boot-auth_failures-000008.jsonl** - Missing: cve
116. **spring_boot-auth_failures-000015.jsonl** - Missing: cve
117. **sqlalchemy-bulk_operations-000006.jsonl** - Missing: cve
118. **sqlalchemy-bulk_operations-000014.jsonl** - Missing: cve
119. **sqlalchemy-default_relationships-000005.jsonl** - Missing: cve
120. **sqlalchemy-default_relationships-000013.jsonl** - Missing: cve
121. **sqlalchemy-query_builder-000008.jsonl** - Missing: cve
122. **sqlalchemy-query_builder-000016.jsonl** - Missing: cve
123. **sqlalchemy-session_scope-000007.jsonl** - Missing: cve
124. **sqlalchemy-session_scope-000015.jsonl** - Missing: cve
125. **sqlalchemy-sql_injection_order_by-000003.jsonl** - Missing: cve
126. **sqlalchemy-sql_injection_order_by-000011.jsonl** - Missing: cve
127. **sqlalchemy-sql_injection_orm_bypass-000001.jsonl** - Missing: cve
128. **sqlalchemy-sql_injection_orm_bypass-000009.jsonl** - Missing: cve
129. **sqlalchemy-sql_injection_string_concat-000010.jsonl** - Missing: cve
130. **sqlalchemy-where_clause_injection-000012.jsonl** - Missing: cve
131. **vue_js-composition_api_security-000003.jsonl** - Missing: cve
132. **vue_js-composition_api_security-000007.jsonl** - Missing: cve
133. **vue_js-dependency_vulnerabilities-000004.jsonl** - Missing: cve
134. **vue_js-dependency_vulnerabilities-000008.jsonl** - Missing: cve
135. **vue_js-token_storage_insecure-000002.jsonl** - Missing: cve
136. **vue_js-token_storage_insecure-000006.jsonl** - Missing: cve
137. **vue_js-xss_v_html-000001.jsonl** - Missing: cve
138. **vue_js-xss_v_html-000005.jsonl** - Missing: cve

## Detailed Analysis

### Example 1: express_js-auth_failures-000012.jsonl

- **Framework:** javascript
- **Category:** auth_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-287
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 2: express_js-auth_failures-000022.jsonl

- **Framework:** javascript
- **Category:** auth_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-287
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 3: express_js-broken_access_control-000013.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-639
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 4: express_js-broken_access_control-000023.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-285
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 5: express_js-crypto_failures-000005.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-916
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 6: express_js-crypto_failures-000015.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-321
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 7: express_js-crypto_failures-000025.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-759
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 8: express_js-injection-000011.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 9: express_js-injection-000021.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 10: express_js-injection-000031.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 11: express_js-injection-command-000002.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve, grounding_tier
- **Current CVE:** None
- **Current CWE:** CWE-78
- **Current Grounding Tier:** None

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] Grounding Tier (T1/T2/T3)
- [ ] 2-3 primary source references

### Example 12: express_js-injection-ldap-000004.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve, grounding_tier
- **Current CVE:** None
- **Current CWE:** CWE-90
- **Current Grounding Tier:** None

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] Grounding Tier (T1/T2/T3)
- [ ] 2-3 primary source references

### Example 13: express_js-injection-nosql-000003.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve, grounding_tier
- **Current CVE:** None
- **Current CWE:** CWE-943
- **Current Grounding Tier:** None

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] Grounding Tier (T1/T2/T3)
- [ ] 2-3 primary source references

### Example 14: express_js-injection-path_traversal-000005.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve, grounding_tier
- **Current CVE:** None
- **Current CWE:** CWE-22
- **Current Grounding Tier:** None

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] Grounding Tier (T1/T2/T3)
- [ ] 2-3 primary source references

### Example 15: express_js-injection-sql-000001.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve, grounding_tier
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** None

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] Grounding Tier (T1/T2/T3)
- [ ] 2-3 primary source references

### Example 16: express_js-injection-template-000006.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve, grounding_tier
- **Current CVE:** None
- **Current CWE:** CWE-94
- **Current Grounding Tier:** None

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] Grounding Tier (T1/T2/T3)
- [ ] 2-3 primary source references

### Example 17: express_js-insecure_design-000007.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-602
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 18: express_js-insecure_design-000017.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-840
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 19: express_js-insecure_design-000027.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-639
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 20: express_js-integrity_failures-000008.jsonl

- **Framework:** javascript
- **Category:** integrity_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-345
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 21: express_js-integrity_failures-000018.jsonl

- **Framework:** javascript
- **Category:** integrity_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-345
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 22: express_js-integrity_failures-000028.jsonl

- **Framework:** javascript
- **Category:** integrity_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-494
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 23: express_js-logging_failures-000009.jsonl

- **Framework:** javascript
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-778
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 24: express_js-logging_failures-000029.jsonl

- **Framework:** javascript
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-778
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 25: express_js-security_misconfiguration-000004.jsonl

- **Framework:** javascript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-16
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 26: express_js-security_misconfiguration-000014.jsonl

- **Framework:** javascript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-16
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 27: express_js-security_misconfiguration-000024.jsonl

- **Framework:** javascript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-16
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 28: express_js-ssrf-000010.jsonl

- **Framework:** javascript
- **Category:** ssrf
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-918
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 29: express_js-ssrf-000030.jsonl

- **Framework:** javascript
- **Category:** ssrf
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-918
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 30: express_js-vulnerable_components-000006.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 31: express_js-vulnerable_components-000016.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 32: express_js-vulnerable_components-000026.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 33: fastapi-async_authz_race-000006.jsonl

- **Framework:** python
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-362
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 34: fastapi-async_authz_race-000014.jsonl

- **Framework:** python
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-367
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 35: fastapi-async_authz_race-000022.jsonl

- **Framework:** python
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-362
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 36: fastapi-cookie_config-000013.jsonl

- **Framework:** python
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-614
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 37: fastapi-error_handling_disclosure-000007.jsonl

- **Framework:** python
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-209
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 38: fastapi-error_handling_disclosure-000015.jsonl

- **Framework:** python
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-209
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 39: fastapi-error_handling_disclosure-000023.jsonl

- **Framework:** python
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-209
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 40: fastapi-fastapi_depends_abuse-000001.jsonl

- **Framework:** python
- **Category:** broken_authentication
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-287
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 41: fastapi-fastapi_middleware_ordering-000002.jsonl

- **Framework:** python
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-696
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 42: fastapi-fastapi_middleware_ordering-000010.jsonl

- **Framework:** python
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-696
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 43: fastapi-fastapi_middleware_ordering-000018.jsonl

- **Framework:** python
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-696
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 44: fastapi-pydantic_coercion-000003.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-704
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 45: fastapi-pydantic_coercion-000011.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-704
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 46: fastapi-pydantic_coercion-000019.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-704
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 47: fastapi-serialization_deserialization-000016.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 48: flask-auth_failures-000001.jsonl

- **Framework:** python
- **Category:** auth_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-287
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 49: flask-auth_failures-000009.jsonl

- **Framework:** python
- **Category:** auth_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-613
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 50: flask-broken_access_control-000002.jsonl

- **Framework:** python
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-639
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 51: flask-broken_access_control-000010.jsonl

- **Framework:** python
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-639
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 52: flask-broken_access_control-000018.jsonl

- **Framework:** python
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-639
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 53: flask-crypto_failures-000013.jsonl

- **Framework:** python
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-328
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 54: flask-injection-000019.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-90
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 55: flask-insecure_design-000014.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-640
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 56: flask-integrity_failures-000007.jsonl

- **Framework:** python
- **Category:** integrity_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 57: flask-logging_failures-000008.jsonl

- **Framework:** python
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-778
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 58: flask-security_misconfiguration-000004.jsonl

- **Framework:** python
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-215
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 59: graphql-circular_reference_dos-000006.jsonl

- **Framework:** javascript
- **Category:** ssrf
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-918
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 60: graphql-circular_reference_dos-000014.jsonl

- **Framework:** javascript
- **Category:** ssrf
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-918
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 61: graphql-csrf-000007.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-352
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 62: graphql-csrf-000015.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-352
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 63: graphql-error_disclosure-000016.jsonl

- **Framework:** javascript
- **Category:** logging_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-209
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 64: graphql-graphql_depth_dos-000001.jsonl

- **Framework:** javascript
- **Category:** ssrf
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-918
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 65: graphql-graphql_depth_dos-000009.jsonl

- **Framework:** javascript
- **Category:** ssrf
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-400
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 66: graphql-graphql_field_authz-000002.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-863
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 67: graphql-graphql_field_authz-000010.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-863
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 68: graphql-introspection_exposure-000003.jsonl

- **Framework:** javascript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-200
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 69: graphql-introspection_exposure-000011.jsonl

- **Framework:** javascript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-200
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 70: graphql-mutation_authz-000005.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-862
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 71: graphql-mutation_authz-000013.jsonl

- **Framework:** javascript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-862
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 72: graphql-n_plus_one-000004.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-400
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 73: graphql-n_plus_one-000012.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-400
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 74: next_js-cookie_config-000005.jsonl

- **Framework:** typescript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-614
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 75: next_js-cookie_config-000011.jsonl

- **Framework:** typescript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-614
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 76: next_js-cookie_config-000017.jsonl

- **Framework:** typescript
- **Category:** security_misconfiguration
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-614
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 77: next_js-deserialization-000006.jsonl

- **Framework:** typescript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 78: next_js-deserialization-000012.jsonl

- **Framework:** typescript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 79: next_js-middleware_only_auth-000003.jsonl

- **Framework:** typescript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-284
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 80: next_js-middleware_only_auth-000009.jsonl

- **Framework:** typescript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-284
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 81: next_js-middleware_only_auth-000015.jsonl

- **Framework:** typescript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-285
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 82: next_js-next_js_server_action_authz-000001.jsonl

- **Framework:** typescript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-285
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 83: next_js-next_js_server_action_authz-000007.jsonl

- **Framework:** typescript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-285
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 84: next_js-next_js_server_action_authz-000013.jsonl

- **Framework:** typescript
- **Category:** broken_access_control
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-639
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 85: next_js-next_js_token_storage-000002.jsonl

- **Framework:** typescript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-312
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 86: next_js-next_js_token_storage-000008.jsonl

- **Framework:** typescript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 87: next_js-next_js_token_storage-000014.jsonl

- **Framework:** typescript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 88: next_js-unsafe_ssr_exposure-000004.jsonl

- **Framework:** typescript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-200
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 89: next_js-unsafe_ssr_exposure-000010.jsonl

- **Framework:** typescript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-200
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 90: next_js-unsafe_ssr_exposure-000016.jsonl

- **Framework:** typescript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-200
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 91: react-dependency_vulnerabilities-000005.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 92: react-dependency_vulnerabilities-000011.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 93: react-dependency_vulnerabilities-000017.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 94: react-insecure_deserialization-000006.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 95: react-insecure_deserialization-000012.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 96: react-insecure_deserialization-000018.jsonl

- **Framework:** javascript
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-502
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 97: react-token_storage_insecure-000004.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 98: react-token_storage_insecure-000010.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 99: react-token_storage_insecure-000016.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 100: react-xss_dangerously_set_inner_html-000001.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 101: react-xss_dangerously_set_inner_html-000007.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 102: react-xss_dangerously_set_inner_html-000013.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 103: react-xss_dom_based-000002.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 104: react-xss_dom_based-000008.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 105: react-xss_dom_based-000014.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 106: react-xss_markdown_sanitize_bypass-000003.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 107: react-xss_markdown_sanitize_bypass-000009.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 108: react-xss_markdown_sanitize_bypass-000015.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 109: spring_boot-auth_failures-000001.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T1

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 110: spring_boot-auth_failures-000002.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T1

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 111: spring_boot-auth_failures-000003.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T1

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 112: spring_boot-auth_failures-000004.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T1

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 113: spring_boot-auth_failures-000005.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T1

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 114: spring_boot-auth_failures-000006.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T1

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 115: spring_boot-auth_failures-000008.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 116: spring_boot-auth_failures-000015.jsonl

- **Framework:** java
- **Category:** authentication_weakness
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-384
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 117: sqlalchemy-bulk_operations-000006.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-915
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 118: sqlalchemy-bulk_operations-000014.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-915
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 119: sqlalchemy-default_relationships-000005.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-284
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 120: sqlalchemy-default_relationships-000013.jsonl

- **Framework:** python
- **Category:** insecure_design
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-212
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 121: sqlalchemy-query_builder-000008.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 122: sqlalchemy-query_builder-000016.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 123: sqlalchemy-session_scope-000007.jsonl

- **Framework:** python
- **Category:** broken_authentication
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-613
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 124: sqlalchemy-session_scope-000015.jsonl

- **Framework:** python
- **Category:** broken_authentication
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-613
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 125: sqlalchemy-sql_injection_order_by-000003.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 126: sqlalchemy-sql_injection_order_by-000011.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 127: sqlalchemy-sql_injection_orm_bypass-000001.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 128: sqlalchemy-sql_injection_orm_bypass-000009.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 129: sqlalchemy-sql_injection_string_concat-000010.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 130: sqlalchemy-where_clause_injection-000012.jsonl

- **Framework:** python
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 131: vue_js-composition_api_security-000003.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-89
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 132: vue_js-composition_api_security-000007.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 133: vue_js-dependency_vulnerabilities-000004.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 134: vue_js-dependency_vulnerabilities-000008.jsonl

- **Framework:** javascript
- **Category:** vulnerable_components
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-1104
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 135: vue_js-token_storage_insecure-000002.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 136: vue_js-token_storage_insecure-000006.jsonl

- **Framework:** javascript
- **Category:** cryptographic_failures
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-922
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 137: vue_js-xss_v_html-000001.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

### Example 138: vue_js-xss_v_html-000005.jsonl

- **Framework:** javascript
- **Category:** injection
- **Vulnerability Type:** unknown
- **Missing Fields:** cve
- **Current CVE:** None
- **Current CWE:** CWE-79
- **Current Grounding Tier:** T2

**Needs:**
- [ ] CVE ID (if specific vulnerability exists)
- [ ] 2-3 primary source references

## Research Requirements

Each ungrounded example needs:
- [ ] CVE ID (if specific vulnerability exists)
- [ ] CWE ID (if pattern-based)
- [ ] Grounding Tier (T1 = primary sources)
- [ ] 2-3 primary source references

**Total research effort:** ~2070 minutes (138 examples × 15 min each)
