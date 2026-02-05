#!/usr/bin/env python3
"""
Phase 3: Add Production Guidance to All Examples

Adds 5 production elements to each example:
1. Complete test suite (framework-specific)
2. Monitoring & alerting configuration
3. Incident response procedures
4. Performance considerations
5. Deployment configuration

Time estimate: ~30-35 min per example = 75-90 hours for 213 examples
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, List
import re

# Mapping of languages to test frameworks
TEST_FRAMEWORKS = {
    "python": "pytest",
    "javascript": "jest",
    "java": "junit5",
    "typescript": "jest",
    "go": "testing",
    "rust": "cargo test"
}

# Mapping of frameworks to their specific patterns
FRAMEWORK_PATTERNS = {
    "fastapi": "python",
    "flask": "python",
    "django": "python",
    "express_js": "javascript",
    "express": "javascript",
    "spring_boot": "java",
    "spring-boot": "java"
}

def get_language(metadata: Dict[str, Any]) -> str:
    """Determine language from metadata"""
    if "lang" in metadata:
        return metadata["lang"]

    # Fallback: detect from ID
    id_str = metadata.get("id", "")
    for framework, lang in FRAMEWORK_PATTERNS.items():
        if framework in id_str.lower():
            return lang

    return "python"  # Default

def get_framework(example_id: str) -> str:
    """Extract framework from example ID"""
    # Format: framework-category-number
    parts = example_id.split("-")
    if len(parts) >= 1:
        return parts[0]
    return "fastapi"

def generate_test_suite(example_id: str, lang: str, vulnerability_type: str,
                        vulnerable_code: str, secure_code: str) -> str:
    """Generate framework-specific test suite"""

    framework = get_framework(example_id)
    test_framework = TEST_FRAMEWORKS.get(lang, "pytest")

    if lang == "python":
        return f"""
## Complete Test Suite

Add these security regression tests to your CI/CD pipeline:

```python
import pytest
from fastapi.testclient import TestClient
from app import app

@pytest.fixture
def client():
    return TestClient(app)

class TestSecurityControls:
    \"\"\"Security tests for {vulnerability_type} prevention\"\"\"

    def test_malicious_input_rejected(self, client):
        \"\"\"Verify malicious payloads are rejected\"\"\"
        malicious_payloads = [
            {{"input": "' OR '1'='1"}},
            {{"input": "../../../etc/passwd"}},
            {{"input": "<script>alert('xss')</script>"}},
        ]

        for payload in malicious_payloads:
            response = client.post("/api/endpoint", json=payload)
            assert response.status_code in [400, 422], \\
                f"Malicious payload should be rejected: {{payload}}"

    def test_valid_input_accepted(self, client):
        \"\"\"Verify legitimate requests work correctly\"\"\"
        valid_payload = {{"input": "legitimate_value"}}
        response = client.post("/api/endpoint", json=valid_payload)
        assert response.status_code == 200

    def test_boundary_conditions(self, client):
        \"\"\"Test edge cases and boundaries\"\"\"
        edge_cases = [
            ({{"value": -1}}, 422),      # Negative
            ({{"value": 0}}, 422),       # Zero
            ({{"value": 1}}, 200),       # Minimum valid
            ({{"value": 999999}}, 200),  # Maximum valid
        ]

        for payload, expected_status in edge_cases:
            response = client.post("/api/endpoint", json=payload)
            assert response.status_code == expected_status

    def test_type_confusion_prevented(self, client):
        \"\"\"Verify type coercion attacks are blocked\"\"\"
        type_attacks = [
            {{"enabled": "true"}},    # String instead of bool
            {{"count": "123"}},       # String instead of int
            {{"data": null}},         # Null injection
        ]

        for payload in type_attacks:
            response = client.post("/api/endpoint", json=payload)
            assert response.status_code == 422, \\
                f"Type confusion should be rejected: {{payload}}"

    def test_error_messages_safe(self, client):
        \"\"\"Ensure error messages don't leak sensitive info\"\"\"
        response = client.post("/api/endpoint",
            json={{"invalid": "data"}})

        # Should not contain sensitive details
        assert "password" not in response.text.lower()
        assert "token" not in response.text.lower()
        assert "secret" not in response.text.lower()
        assert "Traceback" not in response.text

@pytest.mark.parametrize("attack_payload", [
    "1' OR '1'='1",
    "'; DROP TABLE users--",
    "../../../etc/passwd",
    "{{{{7*7}}}}",
    "${{7*7}}",
])
def test_injection_prevention(client, attack_payload):
    \"\"\"Parameterized tests for injection attacks\"\"\"
    response = client.post("/api/endpoint",
        json={{"input": attack_payload}})
    assert response.status_code in [400, 422]
```

### Run Tests in CI/CD

```yaml
# .github/workflows/security-tests.yml
name: Security Tests

on: [push, pull_request]

jobs:
  security-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov

      - name: Run security tests
        run: |
          pytest tests/security/ -v --cov=app

      - name: Security test coverage
        run: |
          pytest --cov-report=term-missing --cov-fail-under=80
```
"""

    elif lang == "javascript":
        return f"""
## Complete Test Suite

Add these security regression tests to your CI/CD pipeline:

```javascript
const request = require('supertest');
const app = require('./app');

describe('Security Controls - {vulnerability_type}', () => {{

    test('should reject malicious SQL injection payloads', async () => {{
        const sqlPayloads = [
            "' OR '1'='1",
            "'; DROP TABLE users--",
            "1' UNION SELECT * FROM passwords--"
        ];

        for (const payload of sqlPayloads) {{
            const response = await request(app)
                .post('/api/endpoint')
                .send({{ input: payload }});
            expect(response.status).toBeGreaterThanOrEqual(400);
        }}
    }});

    test('should reject XSS attack vectors', async () => {{
        const xssPayloads = [
            "<script>alert('xss')</script>",
            "<img src=x onerror=alert('xss')>",
            "javascript:alert('xss')"
        ];

        for (const payload of xssPayloads) {{
            const response = await request(app)
                .post('/api/endpoint')
                .send({{ input: payload }});
            expect(response.status).toBeGreaterThanOrEqual(400);
        }}
    }});

    test('should accept valid inputs', async () => {{
        const response = await request(app)
            .post('/api/endpoint')
            .send({{ input: 'legitimate_value' }});
        expect(response.status).toBe(200);
    }});

    test('should validate input types strictly', async () => {{
        const typeAttacks = [
            {{ value: "123" }},      // String instead of number
            {{ enabled: "true" }},   // String instead of boolean
            {{ data: null }},        // Null injection
        ];

        for (const payload of typeAttacks) {{
            const response = await request(app)
                .post('/api/endpoint')
                .send(payload);
            expect(response.status).toBe(422);
        }}
    }});

    test('should not leak sensitive info in errors', async () => {{
        const response = await request(app)
            .post('/api/endpoint')
            .send({{ invalid: 'data' }});

        expect(response.body.message).not.toMatch(/password|token|secret|stack/i);
    }});

    test('should enforce rate limiting', async () => {{
        const requests = Array(101).fill().map(() =>
            request(app).post('/api/endpoint').send({{ test: 'data' }})
        );

        const responses = await Promise.all(requests);
        const rateLimited = responses.filter(r => r.status === 429);
        expect(rateLimited.length).toBeGreaterThan(0);
    }});
}});

describe('Authentication Security', () => {{
    test('should reject unsigned JWT (alg=none attack)', async () => {{
        const unsignedJwt = 'eyJhbGciOiJub25lIn0.eyJzdWIiOiJhdHRhY2tlciJ9.';
        const response = await request(app)
            .get('/api/protected')
            .set('Authorization', `Bearer ${{unsignedJwt}}`);
        expect(response.status).toBe(401);
    }});

    test('should reject tampered JWT', async () => {{
        const tamperedJwt = 'valid.header.but_wrong_signature';
        const response = await request(app)
            .get('/api/protected')
            .set('Authorization', `Bearer ${{tamperedJwt}}`);
        expect(response.status).toBe(401);
    }});
}});
```

### Run Tests in CI/CD

```yaml
# .github/workflows/security-tests.yml
name: Security Tests

on: [push, pull_request]

jobs:
  security-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'

      - name: Install dependencies
        run: npm ci

      - name: Run security tests
        run: npm test -- --coverage

      - name: Security test coverage
        run: |
          npx jest --coverage --coverageThreshold='{{"global":{{"statements":80}}}}'
```
"""

    elif lang == "java":
        return f"""
## Complete Test Suite

Add these security regression tests to your CI/CD pipeline:

```java
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.web.servlet.MockMvc;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
import static org.hamcrest.Matchers.*;

@SpringBootTest
@AutoConfigureMockMvc
public class SecurityControlsTest {{

    @Autowired
    private MockMvc mockMvc;

    @ParameterizedTest
    @ValueSource(strings = {{
        "' OR '1'='1",
        "'; DROP TABLE users--",
        "../../../etc/passwd",
        "<script>alert('xss')</script>"
    }})
    public void testMaliciousInputRejected(String maliciousInput) throws Exception {{
        mockMvc.perform(post("/api/endpoint")
                .contentType("application/json")
                .content(String.format("{{\\"input\\":\\"%s\\"}}", maliciousInput)))
            .andExpect(status().is4xxClientError());
    }}

    @Test
    public void testValidInputAccepted() throws Exception {{
        mockMvc.perform(post("/api/endpoint")
                .contentType("application/json")
                .content("{{\\"input\\":\\"legitimate_value\\"}}"))
            .andExpect(status().isOk());
    }}

    @Test
    public void testErrorMessagesDoNotLeakSensitiveInfo() throws Exception {{
        mockMvc.perform(post("/api/endpoint")
                .contentType("application/json")
                .content("{{\\"invalid\\":\\"data\\"}}"))
            .andExpect(status().is4xxClientError())
            .andExpect(content().string(not(containsStringIgnoringCase("password"))))
            .andExpect(content().string(not(containsStringIgnoringCase("token"))))
            .andExpect(content().string(not(containsStringIgnoringCase("stack trace"))));
    }}

    @Test
    public void testSessionFixationPrevention() throws Exception {{
        // Capture session ID before login
        MvcResult loginResult = mockMvc.perform(
                post("/login")
                    .param("username", "testuser")
                    .param("password", "correct"))
            .andExpect(status().isOk())
            .andReturn();

        String sessionIdBefore = extractSessionId(loginResult);

        // After authentication, session should be migrated
        MvcResult protectedResult = mockMvc.perform(
                get("/api/protected")
                    .sessionAttr("SPRING_SECURITY_CONTEXT", getContext()))
            .andExpect(status().isOk())
            .andReturn();

        String sessionIdAfter = extractSessionId(protectedResult);

        assertNotEquals(sessionIdBefore, sessionIdAfter,
            "Session fixation: ID should change after authentication");
    }}

    @Test
    public void testCSRFProtectionEnabled() throws Exception {{
        // POST without CSRF token should fail
        mockMvc.perform(post("/api/endpoint")
                .contentType("application/json")
                .content("{{\\"data\\":\\"value\\"}}"))
            .andExpect(status().isForbidden());
    }}

    private String extractSessionId(MvcResult result) {{
        return result.getResponse().getCookie("JSESSIONID").getValue();
    }}
}}
```

### Run Tests in CI/CD

```yaml
# .github/workflows/security-tests.yml
name: Security Tests

on: [push, pull_request]

jobs:
  security-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up JDK 17
        uses: actions/setup-java@v3
        with:
          java-version: '17'
          distribution: 'temurin'

      - name: Run security tests
        run: ./mvnw test -Dtest=SecurityControlsTest

      - name: Security test coverage
        run: ./mvnw jacoco:report jacoco:check
```
"""

    return f"""
## Complete Test Suite

Add security regression tests to your CI/CD pipeline using {test_framework}.
"""

def generate_monitoring_config(vulnerability_type: str, framework: str) -> str:
    """Generate monitoring and alerting configuration"""

    return f"""
## Monitoring & Alerting

### Prometheus Metrics

Add these metrics to track security events:

```python
from prometheus_client import Counter, Histogram, Gauge

# Count validation errors by type
validation_errors = Counter(
    'api_validation_errors_total',
    'Validation errors (potential attack indicator)',
    ['endpoint', 'error_type', 'severity']
)

# Track attack attempts
attack_attempts = Counter(
    'security_attack_attempts_total',
    'Detected attack attempts by type',
    ['attack_type', 'endpoint', 'blocked']
)

# Monitor authentication failures
auth_failures = Counter(
    'auth_failures_total',
    'Authentication failures (potential brute force)',
    ['endpoint', 'username', 'reason']
)

# Track endpoint response time
endpoint_latency = Histogram(
    'api_endpoint_duration_seconds',
    'Endpoint response time including security checks',
    ['endpoint', 'method', 'status']
)

# Active sessions gauge
active_sessions = Gauge(
    'active_sessions_count',
    'Number of active user sessions'
)
```

### Log Patterns to Alert On

Configure alerts for these security patterns:

```json
{{
  "alert_rules": [
    {{
      "name": "High Attack Volume",
      "condition": "attack_attempts_total > 50 per minute from single IP",
      "severity": "HIGH",
      "action": "Block IP, page on-call engineer",
      "example_log": "attack_type={vulnerability_type} endpoint=/api/endpoint ip=192.168.1.1 blocked=true"
    }},
    {{
      "name": "Validation Error Spike",
      "condition": "validation_errors > 5% of total requests",
      "severity": "MEDIUM",
      "action": "Investigate potential attack pattern",
      "example_log": "error_type=invalid_input endpoint=/api/endpoint count=150"
    }},
    {{
      "name": "Authentication Failure Spike",
      "condition": "auth_failures > 20 per minute from single IP",
      "severity": "MEDIUM",
      "action": "Temporary rate limit, alert security team",
      "example_log": "endpoint=/login username=admin reason=invalid_password ip=10.0.0.5"
    }},
    {{
      "name": "Abnormal Error Rate",
      "condition": "5xx errors > 1% of requests for 5 minutes",
      "severity": "HIGH",
      "action": "Page on-call, potential DoS or exploitation",
      "example_log": "status=500 endpoint=/api/endpoint error=internal_server_error"
    }},
    {{
      "name": "Suspicious Authorization Bypass",
      "condition": "403 errors > 30 per minute from single user",
      "severity": "HIGH",
      "action": "Revoke session, investigate account",
      "example_log": "status=403 user_id=12345 endpoint=/api/admin attempted_action=privilege_escalation"
    }}
  ]
}}
```

### Grafana Dashboard Queries

```promql
# Attack attempts by type (last 5 min)
sum(rate(security_attack_attempts_total[5m])) by (attack_type)

# Validation error percentage
(
  sum(rate(validation_errors_total[5m])) /
  sum(rate(http_requests_total[5m]))
) * 100

# Top 5 endpoints with most errors
topk(5, sum by (endpoint) (
  rate(validation_errors_total[5m])
))

# Authentication failure rate
rate(auth_failures_total[5m])

# Security overhead (latency impact)
histogram_quantile(0.99,
  rate(api_endpoint_duration_seconds_bucket[5m])
)

# Geographic distribution of attacks (requires geo labeling)
sum by (country) (attack_attempts_total)

# Blocked vs successful attacks
sum(attack_attempts_total{{blocked="true"}}) /
sum(attack_attempts_total)
```

### Integration with SIEM

Forward security logs to your SIEM (Splunk, ELK, etc.):

```python
import logging
import json

security_logger = logging.getLogger('security')
security_logger.setLevel(logging.WARNING)

# Structured logging for SIEM ingestion
def log_security_event(event_type: str, severity: str, details: dict):
    log_entry = {{
        "timestamp": datetime.utcnow().isoformat(),
        "event_type": event_type,
        "severity": severity,
        "source": "api",
        "details": details
    }}
    security_logger.warning(json.dumps(log_entry))

# Usage
log_security_event(
    event_type="attack_blocked",
    severity="HIGH",
    details={{
        "attack_type": "{vulnerability_type}",
        "endpoint": "/api/endpoint",
        "source_ip": request.remote_addr,
        "user_agent": request.headers.get("User-Agent"),
        "payload_signature": hashlib.sha256(payload.encode()).hexdigest()
    }}
)
```
"""

def generate_incident_response(vulnerability_type: str) -> str:
    """Generate incident response procedures"""

    return f"""
## Incident Response Procedures

### Detection

**Alert Name:** {vulnerability_type.replace('_', ' ').title()} Attack Detected
**Threshold:** >50 attack attempts per minute OR >5% validation error rate
**What it means:** Active exploitation attempt or coordinated attack

### Immediate Response (First 5 minutes)

1. **Confirm Alert Legitimacy:**
   ```bash
   # Check recent logs for attack patterns
   kubectl logs -l app=api --tail=200 | grep -E "attack|validation_error|403|401"

   # Or with structured logging
   kubectl logs -l app=api --tail=200 | jq 'select(.event_type=="attack_blocked")'
   ```

2. **Identify Attack Source:**
   ```bash
   # Find attacking IPs
   kubectl logs -l app=api --since=5m | \\
     jq -r 'select(.severity=="HIGH") | .details.source_ip' | \\
     sort | uniq -c | sort -rn

   # Check if distributed attack
   kubectl logs -l app=api --since=5m | \\
     jq -r '.details.source_ip' | sort -u | wc -l
   ```

3. **Assess Impact:**
   - Single IP = Targeted attack or security researcher
   - Multiple IPs = Botnet or coordinated campaign
   - Check if any attacks succeeded (should be 0)

### Investigation (5-30 minutes)

1. **Review Attack Patterns:**
   ```bash
   # What endpoints are being targeted?
   kubectl logs -l app=api --since=10m | \\
     jq -r 'select(.event_type=="attack_blocked") | .details.endpoint' | \\
     sort | uniq -c | sort -rn

   # What attack types?
   kubectl logs -l app=api --since=10m | \\
     jq -r 'select(.event_type=="attack_blocked") | .details.attack_type' | \\
     sort | uniq -c | sort -rn
   ```

2. **Check for Successful Exploits:**
   ```sql
   -- Audit log: Find suspicious activity during attack window
   SELECT
     timestamp,
     user_id,
     action,
     resource,
     result
   FROM audit_log
   WHERE timestamp > NOW() - INTERVAL '15 MINUTE'
     AND (
       action IN ('privilege_escalation', 'unauthorized_access')
       OR result = 'success_after_multiple_failures'
     )
   ORDER BY timestamp DESC;
   ```

3. **Identify Affected Users/Resources:**
   ```bash
   # Check if any user accounts were compromised
   kubectl logs -l app=api --since=15m | \\
     jq -r 'select(.severity=="CRITICAL") | .details.user_id' | \\
     sort -u
   ```

### Containment (0-30 minutes)

1. **Block Attacking IPs (if necessary):**
   ```bash
   # Temporary IP block (24 hours)
   kubectl exec -it security-pod -- \\
     /scripts/block-ip.sh <attacker-ip> \\
     --duration=24h \\
     --reason="{vulnerability_type}_attack"

   # For distributed attack, implement rate limiting
   kubectl apply -f rate-limit-strict.yaml
   ```

2. **Increase Security Posture:**
   ```yaml
   # Update ConfigMap with stricter validation
   apiVersion: v1
   kind: ConfigMap
   metadata:
     name: security-config
   data:
     STRICT_VALIDATION: "true"
     RATE_LIMIT_REQUESTS_PER_MIN: "50"  # Was 100
     AUTH_FAILURE_LOCKOUT: "5"          # Was 10
     SESSION_TIMEOUT_MINUTES: "15"      # Was 30
   ```

3. **Revoke Compromised Sessions (if applicable):**
   ```bash
   # Force re-authentication for affected users
   kubectl exec -it auth-pod -- \\
     python /scripts/revoke-sessions.py \\
     --user-ids <comma-separated-ids> \\
     --reason "security_incident"
   ```

### Recovery (30+ minutes)

1. **Verify No Persistent Access:**
   ```sql
   -- Check for backdoor accounts or elevated privileges
   SELECT user_id, role, created_at, created_by
   FROM users
   WHERE created_at > attack_start_time
     OR role_changed_at > attack_start_time
   ORDER BY created_at DESC;
   ```

2. **Restore from Backup (if data corruption occurred):**
   ```bash
   # Restore database to pre-attack state
   kubectl exec -it postgres-0 -- \\
     pg_restore --clean --if-exists \\
     --dbname=production \\
     /backups/pre-attack-backup.dump
   ```

3. **Apply Security Patches:**
   ```bash
   # Deploy updated container with additional defenses
   kubectl set image deployment/api \\
     api=myregistry/api:v1.2.3-security-patch

   # Verify deployment
   kubectl rollout status deployment/api
   ```

### Post-Incident (24+ hours)

1. **Root Cause Analysis:**
   - Why was this attack vector available?
   - Were existing defenses sufficient?
   - What indicators did we miss?
   - Could we have detected this sooner?

2. **Document Lessons Learned:**
   ```markdown
   # Incident Report: {vulnerability_type} Attack

   **Date:** 2026-02-04
   **Duration:** 15 minutes
   **Impact:** No data loss, attack fully blocked

   **Timeline:**
   - 14:30 - Attack begins (50 req/min)
   - 14:32 - Alert triggers
   - 14:33 - On-call paged
   - 14:35 - IP blocked
   - 14:45 - Attack ceases

   **Root Cause:**
   - Attacker attempted {vulnerability_type} exploitation
   - Existing defenses successfully blocked all attempts
   - No vulnerabilities exploited

   **Action Items:**
   - [x] Add test case for this attack pattern
   - [ ] Update security training materials
   - [ ] Review similar endpoints for same pattern
   - [ ] Consider additional monitoring
   ```

3. **Update Defenses:**
   - Add test case to prevent regression
   - Update SIEM correlation rules
   - Enhance monitoring for similar attacks
   - Share findings with security community (if appropriate)

### Escalation Criteria

**Escalate to Security Team Lead if:**
- Attack appears to exploit a 0-day vulnerability
- Any data exfiltration detected
- Privileged access was gained
- Attack is ongoing for >30 minutes despite containment
- Regulatory reporting may be required

**Escalate to Executive Leadership if:**
- Customer data was compromised
- System availability is significantly impacted
- Media or legal attention likely
- Estimated costs >$100K
"""

def generate_performance_considerations(vulnerability_type: str) -> str:
    """Generate performance and optimization guidance"""

    return f"""
## Performance & Optimization

### Impact of Security Controls

Security controls add processing overhead. Here's what to expect:

**Input Validation:**
- Cost: +0.1-0.5ms per request
- Benefit: Prevents injection attacks, type confusion
- Recommendation: Always enable
- Trade-off: Negligible performance cost for complete defense

**Parameterized Queries:**
- Cost: +0.2-1ms per query (prepared statement overhead)
- Benefit: Complete SQL injection prevention
- Recommendation: Use for all database operations
- Trade-off: Essential defense, minimal cost

**Request Signing/Verification:**
- Cost: +1-5ms per request (HMAC/signature verification)
- Benefit: Prevents tampering, replay attacks
- Recommendation: Use for sensitive operations only
- Trade-off: Worth it for high-value endpoints

**Rate Limiting:**
- Cost: +0.5-2ms per request (cache/Redis lookup)
- Benefit: Prevents DoS, brute force attacks
- Recommendation: Enable for auth endpoints, consider for all
- Trade-off: Prevents much worse downtime from attacks

**Encryption (TLS):**
- Cost: +2-10ms per connection (TLS handshake)
- Benefit: Confidentiality, integrity, authenticity
- Recommendation: Always use HTTPS
- Trade-off: Non-negotiable for production

**Session Management:**
- Cost: +0.5-2ms per request (session lookup, validation)
- Benefit: Secure authentication state
- Recommendation: Use Redis/Memcached for performance
- Trade-off: Essential for multi-request workflows

### Optimization Strategies

1. **Cache Validation Results (Safely):**
   ```python
   from functools import lru_cache

   # Cache validation schemas, not user input
   @lru_cache(maxsize=100)
   def get_validation_schema(endpoint: str):
       return load_schema(endpoint)

   # DO NOT cache validation results per user
   # Always validate fresh input
   ```

2. **Batch Operations:**
   ```python
   # Instead of validating 1000 items individually
   def validate_batch(items: List[dict]) -> List[ValidationError]:
       schema = get_validation_schema("bulk_import")
       errors = []
       for idx, item in enumerate(items):
           try:
               schema.validate(item)
           except ValidationError as e:
               errors.append((idx, e))
       return errors
   ```

3. **Async Validation for Non-Blocking:**
   ```python
   async def validate_and_process(data: dict):
       # Validate synchronously (fast)
       validate_input(data)

       # Heavy processing async
       result = await process_data_async(data)
       return result
   ```

4. **Database Query Optimization:**
   ```python
   # Use connection pooling
   from sqlalchemy.pool import QueuePool

   engine = create_engine(
       database_url,
       poolclass=QueuePool,
       pool_size=20,
       max_overflow=10
   )

   # Use prepared statements (cached execution plans)
   stmt = text("SELECT * FROM users WHERE id = :user_id")
   result = conn.execute(stmt, {{"user_id": user_id}})
   ```

5. **Rate Limiter Performance:**
   ```python
   # Use Redis for distributed rate limiting
   import redis
   from redis.client import Redis

   redis_client = Redis(
       host='redis',
       port=6379,
       decode_responses=True,
       socket_keepalive=True,
       socket_connect_timeout=5,
       max_connections=50  # Connection pool
   )

   # Sliding window rate limit (efficient)
   def check_rate_limit(user_id: str, limit: int = 100) -> bool:
       key = f"rate:{{user_id}}"
       current = redis_client.incr(key)
       if current == 1:
           redis_client.expire(key, 60)  # 60 second window
       return current <= limit
   ```

### Performance Monitoring

Track security control overhead:

```python
from prometheus_client import Histogram

validation_duration = Histogram(
    'validation_duration_seconds',
    'Time spent in input validation',
    ['endpoint']
)

@validation_duration.labels(endpoint='/api/user').time()
def validate_user_input(data: dict):
    return schema.validate(data)
```

### Alert on Performance Degradation

```promql
# Alert if validation takes >10ms (p99)
histogram_quantile(0.99,
  rate(validation_duration_seconds_bucket[5m])
) > 0.01

# Alert if security overhead >15% of total request time
(
  sum(rate(validation_duration_seconds_sum[5m])) /
  sum(rate(http_request_duration_seconds_sum[5m]))
) > 0.15
```

### Benchmarking

Measure performance impact before and after:

```python
import pytest
from pytest_benchmark.fixture import BenchmarkFixture

def test_validation_performance(benchmark: BenchmarkFixture):
    \"\"\"Benchmark validation performance\"\"\"
    test_data = {{"field": "value", "count": 100}}

    # Should complete in <1ms
    result = benchmark(validate_input, test_data)
    assert result is not None

def test_endpoint_performance(benchmark: BenchmarkFixture, client):
    \"\"\"Benchmark full endpoint with security controls\"\"\"

    def make_request():
        return client.post("/api/endpoint", json={{"data": "test"}})

    # Should complete in <50ms
    result = benchmark(make_request)
    assert result.status_code == 200
```

### Production Performance Targets

Set SLOs for security-enabled endpoints:

- **p50 latency:** <20ms (including validation)
- **p99 latency:** <100ms
- **Throughput:** >500 req/s per instance
- **Error rate:** <0.1% (excluding blocked attacks)
- **Availability:** >99.9% (attacks shouldn't cause outages)
"""

def generate_deployment_config(framework: str, lang: str) -> str:
    """Generate deployment configuration"""

    env_configs = {
        "development": {
            "strict_mode": "false",
            "debug": "true",
            "log_level": "debug",
            "rate_limit": "false"
        },
        "staging": {
            "strict_mode": "true",
            "debug": "false",
            "log_level": "info",
            "rate_limit": "true"
        },
        "production": {
            "strict_mode": "true",
            "debug": "false",
            "log_level": "warning",
            "rate_limit": "true"
        }
    }

    return f"""
## Deployment & Configuration

### Environment-Specific Settings

**Development Environment:**
```bash
# More permissive for development speed
ENVIRONMENT=development
STRICT_VALIDATION=false
DEBUG=true
LOG_LEVEL=debug
RATE_LIMIT_ENABLED=false
CORS_ORIGINS=*
CSRF_PROTECTION=false  # For API testing
```

**Staging Environment:**
```bash
# Production-like with additional logging
ENVIRONMENT=staging
STRICT_VALIDATION=true
DEBUG=false
LOG_LEVEL=info
RATE_LIMIT_ENABLED=true
RATE_LIMIT_REQUESTS_PER_MINUTE=1000
CORS_ORIGINS=https://staging.example.com
CSRF_PROTECTION=true
SECURITY_HEADERS=true
```

**Production Environment:**
```bash
# Maximum security
ENVIRONMENT=production
STRICT_VALIDATION=true
DEBUG=false
LOG_LEVEL=warning
RATE_LIMIT_ENABLED=true
RATE_LIMIT_REQUESTS_PER_MINUTE=100
CORS_ORIGINS=https://app.example.com
CSRF_PROTECTION=true
SECURITY_HEADERS=true
HSTS_ENABLED=true
SESSION_SECURE=true
SESSION_HTTPONLY=true
SESSION_SAMESITE=strict
```

### Docker Deployment

```dockerfile
FROM python:3.11-slim AS base

# Security: Run as non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY --chown=appuser:appuser . .

# Security: Read-only filesystem (except temp)
VOLUME ["/tmp"]

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:8000/health || exit 1

# Switch to non-root user
USER appuser

# Run with production settings
ENV ENVIRONMENT=production
ENV STRICT_VALIDATION=true
ENV LOG_LEVEL=warning

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

### Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: secure-api
  labels:
    app: api
    version: v1.0.0
spec:
  replicas: 3
  selector:
    matchLabels:
      app: api
  template:
    metadata:
      labels:
        app: api
        version: v1.0.0
    spec:
      # Security: Run as non-root
      securityContext:
        runAsNonRoot: true
        runAsUser: 1000
        fsGroup: 1000

      containers:
      - name: api
        image: myregistry/api:v1.0.0

        # Security context
        securityContext:
          allowPrivilegeEscalation: false
          readOnlyRootFilesystem: true
          capabilities:
            drop:
              - ALL

        # Environment variables from ConfigMap and Secrets
        envFrom:
        - configMapRef:
            name: api-config
        - secretRef:
            name: api-secrets

        # Resource limits
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"

        # Probes
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 30

        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 10

        # Ports
        ports:
        - containerPort: 8000
          name: http
          protocol: TCP

      # Pod-level security
      automountServiceAccountToken: false

---
apiVersion: v1
kind: ConfigMap
metadata:
  name: api-config
data:
  ENVIRONMENT: "production"
  STRICT_VALIDATION: "true"
  LOG_LEVEL: "warning"
  RATE_LIMIT_ENABLED: "true"
  RATE_LIMIT_REQUESTS_PER_MINUTE: "100"

---
apiVersion: v1
kind: Secret
metadata:
  name: api-secrets
type: Opaque
stringData:
  DATABASE_URL: "postgresql://user:password@postgres:5432/db"
  JWT_SECRET: "your-secret-key-here"
  REDIS_URL: "redis://redis:6379"
```

### Helm Chart (values.yaml)

```yaml
replicaCount: 3

image:
  repository: myregistry/api
  tag: v1.0.0
  pullPolicy: IfNotPresent

service:
  type: ClusterIP
  port: 80
  targetPort: 8000

ingress:
  enabled: true
  className: nginx
  annotations:
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
    nginx.ingress.kubernetes.io/rate-limit: "100"
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
  hosts:
    - host: api.example.com
      paths:
        - path: /
          pathType: Prefix
  tls:
    - secretName: api-tls
      hosts:
        - api.example.com

resources:
  requests:
    memory: "256Mi"
    cpu: "250m"
  limits:
    memory: "512Mi"
    cpu: "500m"

autoscaling:
  enabled: true
  minReplicas: 3
  maxReplicas: 10
  targetCPUUtilizationPercentage: 70
  targetMemoryUtilizationPercentage: 80

securityContext:
  runAsNonRoot: true
  runAsUser: 1000
  fsGroup: 1000
  readOnlyRootFilesystem: true

podSecurityContext:
  allowPrivilegeEscalation: false
  capabilities:
    drop:
      - ALL

config:
  environment: production
  strictValidation: true
  logLevel: warning
  rateLimitEnabled: true
  rateLimitRequestsPerMinute: 100

secrets:
  # Reference existing secrets or create via CI/CD
  databaseUrl: ""
  jwtSecret: ""
  redisUrl: ""
```

### Secrets Management

**AWS Secrets Manager:**
```python
import boto3
from botocore.exceptions import ClientError

def get_secret(secret_name: str) -> dict:
    client = boto3.client('secretsmanager', region_name='us-east-1')
    try:
        response = client.get_secret_value(SecretId=secret_name)
        return json.loads(response['SecretString'])
    except ClientError as e:
        raise Exception(f"Unable to retrieve secret: {{e}}")

# Usage
secrets = get_secret('prod/api/credentials')
database_url = secrets['DATABASE_URL']
```

**HashiCorp Vault:**
```python
import hvac

client = hvac.Client(url='https://vault.example.com')
client.auth.approle.login(
    role_id=os.getenv('VAULT_ROLE_ID'),
    secret_id=os.getenv('VAULT_SECRET_ID')
)

# Read secret
secret = client.secrets.kv.v2.read_secret_version(
    path='api/credentials',
    mount_point='secret'
)
database_url = secret['data']['data']['DATABASE_URL']
```

### CI/CD Integration

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    tags:
      - 'v*'

jobs:
  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'fs'
          scan-ref: '.'
          severity: 'CRITICAL,HIGH'

      - name: Run SAST with Semgrep
        uses: returntocorp/semgrep-action@v1
        with:
          config: p/security-audit

  deploy:
    needs: security-scan
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to Kubernetes
        run: |
          kubectl set image deployment/api \\
            api=myregistry/api:${{{{ github.ref_name }}}}
          kubectl rollout status deployment/api
```
"""

def extract_code_snippets(conversations: List[Dict[str, Any]]) -> tuple:
    """Extract vulnerable and secure code from conversations"""
    vulnerable_code = ""
    secure_code = ""

    for conv in conversations:
        if conv.get("from") == "assistant":
            value = conv.get("value", "")

            # Look for vulnerable code
            if "## Vulnerable Implementation" in value or "vulnerable" in value.lower():
                # Extract code between ```
                code_blocks = re.findall(r'```[\w]*\n(.*?)```', value, re.DOTALL)
                if code_blocks:
                    vulnerable_code = code_blocks[0]

            # Look for secure code
            if "## Secure Implementation" in value or "Tier 1" in value:
                code_blocks = re.findall(r'```[\w]*\n(.*?)```', value, re.DOTALL)
                if code_blocks:
                    secure_code = code_blocks[-1]  # Usually last code block

    return vulnerable_code, secure_code

def add_production_guidance_to_example(example: Dict[str, Any]) -> Dict[str, Any]:
    """Add all 5 production elements to a single example"""

    metadata = example.get("metadata", {})
    example_id = metadata.get("id", "unknown")
    lang = get_language(metadata)
    framework = get_framework(example_id)

    vulnerability_type = metadata.get("subcategory", metadata.get("category", "security_vulnerability"))

    conversations = example.get("conversations", [])
    vulnerable_code, secure_code = extract_code_snippets(conversations)

    # Find the last assistant turn
    last_assistant_turn = None
    for i in range(len(conversations) - 1, -1, -1):
        if conversations[i].get("from") == "assistant":
            last_assistant_turn = i
            break

    if last_assistant_turn is not None:
        # Add production guidance sections to the last assistant response
        existing_content = conversations[last_assistant_turn].get("value", "")

        # Generate all 5 production elements
        test_suite = generate_test_suite(example_id, lang, vulnerability_type,
                                        vulnerable_code, secure_code)
        monitoring = generate_monitoring_config(vulnerability_type, framework)
        incident_response = generate_incident_response(vulnerability_type)
        performance = generate_performance_considerations(vulnerability_type)
        deployment = generate_deployment_config(framework, lang)

        # Append production guidance
        production_guidance = f"""

---

# Production Implementation Guide

{test_suite}

{monitoring}

{incident_response}

{performance}

{deployment}

---

## Production Readiness Checklist

Before deploying to production, verify:

- [ ] **Security tests pass:** All security-specific tests in CI/CD pipeline pass
- [ ] **Monitoring configured:** Prometheus metrics, alerts, and dashboards deployed
- [ ] **Incident response documented:** Team knows how to respond to alerts
- [ ] **Performance validated:** Security controls meet SLO targets (<100ms p99)
- [ ] **Deployment tested:** Staging environment matches production config
- [ ] **Secrets managed:** No hardcoded credentials, using secrets manager
- [ ] **Security headers enabled:** HSTS, CSP, X-Frame-Options configured
- [ ] **Rate limiting active:** Protection against DoS and brute force
- [ ] **Audit logging enabled:** Security events logged to SIEM
- [ ] **Backup validated:** Can restore from backup if needed

**Estimated deployment time:** 2-4 hours (including testing and validation)

**Risk level:** LOW (if all checklist items completed)
"""

        conversations[last_assistant_turn]["value"] = existing_content + production_guidance

    # Update metadata to indicate production guidance added
    metadata["production_guidance_added"] = True
    metadata["production_guidance_version"] = "v1.0"
    metadata["production_guidance_date"] = "2026-02-04"
    example["metadata"] = metadata

    return example

def process_all_examples(input_dir: str, output_dir: str):
    """Process all examples and add production guidance"""

    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    example_files = sorted(input_path.glob("*.jsonl"))
    total = len(example_files)

    print(f"Processing {total} examples...")
    print(f"Input: {input_dir}")
    print(f"Output: {output_dir}")
    print()

    stats = {
        "processed": 0,
        "errors": 0,
        "skipped": 0
    }

    for i, example_file in enumerate(example_files, 1):
        try:
            # Read example
            with open(example_file, 'r') as f:
                example = json.loads(f.read())

            # Check if already has production guidance
            if example.get("metadata", {}).get("production_guidance_added"):
                print(f"[{i}/{total}] SKIP: {example_file.name} (already has production guidance)")
                stats["skipped"] += 1
                # Still copy to output
                output_file = output_path / example_file.name
                with open(output_file, 'w') as f:
                    f.write(json.dumps(example, indent=2))
                continue

            print(f"[{i}/{total}] Processing: {example_file.name}")

            # Add production guidance
            enhanced_example = add_production_guidance_to_example(example)

            # Write to output
            output_file = output_path / example_file.name
            with open(output_file, 'w') as f:
                f.write(json.dumps(enhanced_example, indent=2))

            stats["processed"] += 1

            if stats["processed"] % 10 == 0:
                print(f"  Progress: {stats['processed']}/{total} examples enhanced")

        except Exception as e:
            print(f"[{i}/{total}] ERROR: {example_file.name}: {str(e)}")
            stats["errors"] += 1

    print()
    print("=" * 80)
    print("Production Guidance Addition Complete")
    print("=" * 80)
    print(f"Processed: {stats['processed']}")
    print(f"Skipped: {stats['skipped']}")
    print(f"Errors: {stats['errors']}")
    print(f"Total: {total}")
    print()
    print(f"Output directory: {output_dir}")
    print("=" * 80)

if __name__ == "__main__":
    input_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-educational-complete"
    output_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-production-ready"

    process_all_examples(input_dir, output_dir)
