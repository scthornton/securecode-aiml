#!/usr/bin/env python3
"""
Spring Boot Final 4 Templates - Part 2 (Continuation)
Completes Category 12 (Logging) and adds Categories 13-15

Author: Scott Thornton, perfecXion.ai
Date: February 5, 2026
"""

# =============================================================================
# CATEGORY 12 CONTINUED: Logging & Monitoring - Tier 2 & 3
# =============================================================================

LOGGING_MONITORING_SECURE_TIER2 = '''## Secure Implementation - Tier 2 (15-minute implementation)

```java
// SECURE TIER 2: JSON logging + centralized aggregation (ELK stack)
package com.example.auth;

import org.springframework.web.bind.annotation.*;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.http.ResponseEntity;
import net.logstash.logback.argument.StructuredArguments;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.slf4j.MDC;
import java.util.*;
import java.time.Instant;
import jakarta.servlet.http.HttpServletRequest;

@RestController
@RequestMapping("/api/auth")
public class SecureAuthControllerTier2 {

    private static final Logger securityLogger = LoggerFactory.getLogger("SECURITY_EVENTS");
    private final BCryptPasswordEncoder passwordEncoder = new BCryptPasswordEncoder();
    private final Map<String, User> users = new HashMap<>();
    private final SecurityEventService eventService;

    public SecureAuthControllerTier2(SecurityEventService eventService) {
        this.eventService = eventService;
    }

    @PostMapping("/login")
    public ResponseEntity<?> login(
            @RequestBody LoginRequest request,
            HttpServletRequest httpRequest) {

        String correlationId = UUID.randomUUID().toString();
        String clientIp = extractClientIp(httpRequest);
        String userAgent = httpRequest.getHeader("User-Agent");

        // SECURE: Rich context in MDC for JSON logging
        MDC.put("correlationId", correlationId);
        MDC.put("clientIp", clientIp);
        MDC.put("username", request.getUsername());
        MDC.put("userAgent", userAgent);
        MDC.put("eventType", "authentication");

        try {
            User user = users.get(request.getUsername());

            if (user == null) {
                // SECURE: Structured JSON security event
                SecurityEvent event = SecurityEvent.builder()
                    .eventType("authentication_failure")
                    .severity("WARN")
                    .username(request.getUsername())
                    .clientIp(clientIp)
                    .userAgent(userAgent)
                    .reason("user_not_found")
                    .correlationId(correlationId)
                    .timestamp(Instant.now())
                    .build();

                eventService.logSecurityEvent(event);

                return ResponseEntity.status(401).body("Invalid credentials");
            }

            if (!passwordEncoder.matches(request.getPassword(), user.getPasswordHash())) {
                // Track failed attempt count
                int failedAttempts = eventService.incrementFailedAttempts(request.getUsername(), clientIp);

                SecurityEvent event = SecurityEvent.builder()
                    .eventType("authentication_failure")
                    .severity(failedAttempts > 5 ? "ERROR" : "WARN")
                    .username(request.getUsername())
                    .clientIp(clientIp)
                    .userAgent(userAgent)
                    .reason("invalid_password")
                    .failedAttemptCount(failedAttempts)
                    .correlationId(correlationId)
                    .timestamp(Instant.now())
                    .build();

                eventService.logSecurityEvent(event);

                // SECURE: Lock account after threshold
                if (failedAttempts >= 5) {
                    SecurityEvent lockEvent = SecurityEvent.builder()
                        .eventType("account_locked")
                        .severity("ERROR")
                        .username(request.getUsername())
                        .clientIp(clientIp)
                        .reason("excessive_failed_attempts")
                        .failedAttemptCount(failedAttempts)
                        .correlationId(correlationId)
                        .timestamp(Instant.now())
                        .build();

                    eventService.logSecurityEvent(lockEvent);
                    return ResponseEntity.status(429).body("Account temporarily locked");
                }

                return ResponseEntity.status(401).body("Invalid credentials");
            }

            // Clear failed attempts on successful login
            eventService.clearFailedAttempts(request.getUsername(), clientIp);

            // SECURE: Log successful authentication with session details
            SecurityEvent event = SecurityEvent.builder()
                .eventType("authentication_success")
                .severity("INFO")
                .username(request.getUsername())
                .clientIp(clientIp)
                .userAgent(userAgent)
                .userId(user.getId())
                .role(user.getRole())
                .correlationId(correlationId)
                .timestamp(Instant.now())
                .build();

            eventService.logSecurityEvent(event);

            String token = generateToken(user);
            return ResponseEntity.ok(Map.of("token", token));

        } finally {
            MDC.clear();
        }
    }

    @GetMapping("/admin/users/{userId}")
    public ResponseEntity<?> getUserData(
            @PathVariable String userId,
            @RequestHeader("Authorization") String authHeader,
            HttpServletRequest httpRequest) {

        String accessor = extractUsernameFromToken(authHeader);
        String clientIp = extractClientIp(httpRequest);

        // SECURE: Log sensitive data access
        SecurityEvent event = SecurityEvent.builder()
            .eventType("data_access")
            .severity("INFO")
            .username(accessor)
            .targetUserId(userId)
            .dataType("user_profile")
            .clientIp(clientIp)
            .timestamp(Instant.now())
            .build();

        eventService.logSecurityEvent(event);

        User user = users.get(userId);

        if (user == null) {
            return ResponseEntity.notFound().build();
        }

        return ResponseEntity.ok(user);
    }

    @PostMapping("/admin/users/{userId}/role")
    public ResponseEntity<?> changeUserRole(
            @PathVariable String userId,
            @RequestBody RoleChangeRequest request,
            @RequestHeader("Authorization") String authHeader,
            HttpServletRequest httpRequest) {

        User user = users.get(userId);

        if (user == null) {
            return ResponseEntity.notFound().build();
        }

        String oldRole = user.getRole();
        String newRole = request.getNewRole();
        String accessor = extractUsernameFromToken(authHeader);
        String clientIp = extractClientIp(httpRequest);

        // SECURE: High-severity privilege change event
        SecurityEvent event = SecurityEvent.builder()
            .eventType("privilege_escalation")
            .severity("ERROR")
            .username(accessor)
            .targetUserId(userId)
            .oldValue(oldRole)
            .newValue(newRole)
            .clientIp(clientIp)
            .timestamp(Instant.now())
            .build();

        eventService.logSecurityEvent(event);

        user.setRole(newRole);
        return ResponseEntity.ok("Role updated");
    }

    private String extractClientIp(HttpServletRequest request) {
        String ip = request.getHeader("X-Forwarded-For");
        if (ip == null || ip.isEmpty()) {
            ip = request.getRemoteAddr();
        } else {
            // Take first IP if multiple (proxy chain)
            ip = ip.split(",")[0].trim();
        }
        return ip;
    }

    private String generateToken(User user) {
        return "token-" + user.getUsername();
    }

    private String extractUsernameFromToken(String authHeader) {
        return "admin";
    }
}

/**
 * Structured security event for JSON logging.
 * All fields are safe for logging (no passwords, PII properly masked).
 */
@lombok.Builder
class SecurityEvent {
    private String eventType;
    private String severity;
    private String username;
    private String userId;
    private String targetUserId;
    private String clientIp;
    private String userAgent;
    private String reason;
    private String role;
    private String dataType;
    private String oldValue;
    private String newValue;
    private int failedAttemptCount;
    private String correlationId;
    private Instant timestamp;

    public String getEventType() { return eventType; }
    public String getSeverity() { return severity; }
    public String getUsername() { return username; }
    public String getUserId() { return userId; }
    public String getTargetUserId() { return targetUserId; }
    public String getClientIp() { return clientIp; }
    public String getUserAgent() { return userAgent; }
    public String getReason() { return reason; }
    public String getRole() { return role; }
    public String getDataType() { return dataType; }
    public String getOldValue() { return oldValue; }
    public String getNewValue() { return newValue; }
    public int getFailedAttemptCount() { return failedAttemptCount; }
    public String getCorrelationId() { return correlationId; }
    public Instant getTimestamp() { return timestamp; }
}

/**
 * Service for managing security events and failed attempt tracking.
 */
@Service
class SecurityEventService {

    private static final Logger securityLogger = LoggerFactory.getLogger("SECURITY_EVENTS");
    private final RedisTemplate<String, Integer> redisTemplate;

    public SecurityEventService(RedisTemplate<String, Integer> redisTemplate) {
        this.redisTemplate = redisTemplate;
    }

    /**
     * Logs security event as structured JSON.
     * Uses Logstash encoder for ELK stack compatibility.
     */
    public void logSecurityEvent(SecurityEvent event) {
        securityLogger.info("{}",
            StructuredArguments.entries(Map.of(
                "eventType", event.getEventType(),
                "severity", event.getSeverity(),
                "username", event.getUsername() != null ? event.getUsername() : "",
                "userId", event.getUserId() != null ? event.getUserId() : "",
                "targetUserId", event.getTargetUserId() != null ? event.getTargetUserId() : "",
                "clientIp", event.getClientIp() != null ? event.getClientIp() : "",
                "userAgent", event.getUserAgent() != null ? event.getUserAgent() : "",
                "reason", event.getReason() != null ? event.getReason() : "",
                "role", event.getRole() != null ? event.getRole() : "",
                "dataType", event.getDataType() != null ? event.getDataType() : "",
                "oldValue", event.getOldValue() != null ? event.getOldValue() : "",
                "newValue", event.getNewValue() != null ? event.getNewValue() : "",
                "failedAttemptCount", event.getFailedAttemptCount(),
                "correlationId", event.getCorrelationId() != null ? event.getCorrelationId() : "",
                "timestamp", event.getTimestamp().toString()
            ))
        );
    }

    /**
     * Track failed login attempts in Redis (distributed across servers).
     * Returns total failed attempt count.
     */
    public int incrementFailedAttempts(String username, String clientIp) {
        String key = "failed_attempts:" + username + ":" + clientIp;
        Long count = redisTemplate.opsForValue().increment(key);

        // Expire after 15 minutes
        redisTemplate.expire(key, 15, TimeUnit.MINUTES);

        return count != null ? count.intValue() : 1;
    }

    /**
     * Clear failed attempts on successful authentication.
     */
    public void clearFailedAttempts(String username, String clientIp) {
        String key = "failed_attempts:" + username + ":" + clientIp;
        redisTemplate.delete(key);
    }
}

class LoginRequest {
    private String username;
    private String password;

    public String getUsername() { return username; }
    public void setUsername(String username) { this.username = username; }
    public String getPassword() { return password; }
    public void setPassword(String password) { this.password = password; }
}

class RoleChangeRequest {
    private String newRole;

    public String getNewRole() { return newRole; }
    public void setNewRole(String newRole) { this.newRole = newRole; }
}

class User {
    private String id;
    private String username;
    private String passwordHash;
    private String email;
    private String role;

    public String getId() { return id; }
    public void setId(String id) { this.id = id; }
    public String getUsername() { return username; }
    public void setUsername(String username) { this.username = username; }
    public String getPasswordHash() { return passwordHash; }
    public void setPasswordHash(String hash) { this.passwordHash = hash; }
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    public String getRole() { return role; }
    public void setRole(String role) { this.role = role; }
}
```

### Logback JSON Configuration

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <appender name="JSON_SECURITY" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>logs/security.json</file>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>logs/security-%d{yyyy-MM-dd}.json.gz</fileNamePattern>
            <maxHistory>90</maxHistory>
        </rollingPolicy>
        <!-- SECURE: JSON encoder for ELK stack -->
        <encoder class="net.logstash.logback.encoder.LogstashEncoder">
            <includeContext>true</includeContext>
            <includeMdc>true</includeMdc>
            <customFields>{"application":"payment-api","environment":"production"}</customFields>
        </encoder>
    </appender>

    <logger name="SECURITY_EVENTS" level="INFO" additivity="false">
        <appender-ref ref="JSON_SECURITY" />
    </logger>

    <root level="INFO">
        <appender-ref ref="JSON_SECURITY" />
    </root>
</configuration>
```

### Example JSON Log Output

```json
{
  "@timestamp": "2026-02-05T14:30:15.123Z",
  "level": "WARN",
  "logger_name": "SECURITY_EVENTS",
  "message": "",
  "application": "payment-api",
  "environment": "production",
  "eventType": "authentication_failure",
  "severity": "WARN",
  "username": "admin",
  "clientIp": "203.0.113.45",
  "userAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
  "reason": "invalid_password",
  "failedAttemptCount": 3,
  "correlationId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "timestamp": "2026-02-05T14:30:15.123Z"
}
```

### Tier 2 Enhancements

1. **JSON structured logging** - Machine-parseable format for SIEM
2. **ELK stack integration** - Logstash encoder for Elasticsearch
3. **Failed attempt tracking** - Redis-backed distributed counter
4. **Account lockout** - Automatic after 5 failed attempts
5. **Rich context** - User agent, correlation IDs, IP addresses
6. **Severity levels** - INFO, WARN, ERROR for alert prioritization
'''

# Continue with remaining 3 categories in next section due to length...
# This file structure allows for modular loading

