#!/usr/bin/env python3
"""
Independent quality audit for SecureCode v2.1 production-ready dataset.

Heuristic, text-based scoring across 5 tiers:
  T1: Code Correctness (40)
  T2: Security Hardening (20)
  T3: Real-World Grounding (15)
  T4: Educational Structure (15)
  T5: Production Readiness (10)

Outputs a Markdown report with per-example findings and summary stats.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Dict, List, Tuple


DATASET_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-production-ready")
REPORT_PATH = DATASET_DIR / "INDEPENDENT_QUALITY_AUDIT_REPORT.md"


CODE_BLOCK_RE = re.compile(r"```(?P<lang>[^\n`]*)\n(?P<code>.*?)```", re.DOTALL)
CVE_RE = re.compile(r"\bCVE-\d{4}-\d{4,7}\b")

PLACEHOLDER_PATTERNS = [
    re.compile(r"\bTODO\b", re.IGNORECASE),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bFIXME\b", re.IGNORECASE),
    re.compile(r"\bREPLACE_ME\b", re.IGNORECASE),
    re.compile(r"\bCHANGE_ME\b", re.IGNORECASE),
    re.compile(r"\bYOUR_[A-Z0-9_]+\b"),
    re.compile(r"<(YOUR|REPLACE|CHANGE|INSERT)[^>]*>", re.IGNORECASE),
    re.compile(r"<[A-Z0-9_]{2,30}>"),
]

ENV_PATTERNS = [
    re.compile(r"process\.env\.([A-Z0-9_]+)"),
    re.compile(r"os\.getenv\(['\"]([A-Z0-9_]+)['\"]\)"),
    re.compile(r"System\.getenv\(['\"]([A-Z0-9_]+)['\"]\)"),
    re.compile(r"ENV\[['\"]([A-Z0-9_]+)['\"]\]"),
]

BARE_EXCEPT_RE = re.compile(r"except(\s+Exception)?\s*:\s*(pass|return)?\s*(#.*)?$", re.MULTILINE)
EMPTY_CATCH_RE = re.compile(r"catch\s*\([^)]+\)\s*\{\s*(//.*|/\*.*?\*/\s*)*\}", re.DOTALL)


DEFENSE_CONTROLS = {
    "input_validation": re.compile(r"\bvalidation\b|\bvalidate\b|\bsanitize\b|\ballowlist\b|\bwhitelist\b", re.IGNORECASE),
    "parameterized_queries": re.compile(r"parameterized|prepared statement|bindParam|bindValue|pool\.execute|db\.execute|\bexecute\(", re.IGNORECASE),
    "rate_limiting": re.compile(r"rate limit|throttl|limiter", re.IGNORECASE),
    "logging_audit": re.compile(r"\blogging\b|\baudit\b|\blog\b", re.IGNORECASE),
    "authn_authz": re.compile(r"authorization|authorisation|access control|rbac|role|permission|authn|authz", re.IGNORECASE),
    "crypto": re.compile(r"\bAES\b|\bHMAC\b|\bJWT\b|encrypt|hash|bcrypt|scrypt|argon2|pbkdf2", re.IGNORECASE),
    "security_headers": re.compile(r"Content-Security-Policy|CSP|X-Frame-Options|X-Content-Type-Options|security headers", re.IGNORECASE),
    "least_privilege": re.compile(r"least privilege|minim(?:al)? privilege", re.IGNORECASE),
    "error_handling": re.compile(r"error handling|generic error|do not expose|exception handling", re.IGNORECASE),
    "monitoring_alerting": re.compile(r"monitor|alert|metric|prometheus|siem", re.IGNORECASE),
    "security_testing": re.compile(r"SAST|DAST|semgrep|bandit|security test|unit test|integration test", re.IGNORECASE),
    "secrets_management": re.compile(r"secrets manager|vault|kms|secret", re.IGNORECASE),
    "output_encoding": re.compile(r"output encoding|escape|encode", re.IGNORECASE),
}


EDU_ELEMENTS = {
    "prereqs_or_concepts": re.compile(r"Concepts You Need|Prerequisites|What you need", re.IGNORECASE),
    "three_tier_structure": re.compile(r"(Tier 1:|### Tier 1).*(Tier 2:|### Tier 2).*(Tier 3:|### Tier 3)", re.IGNORECASE | re.DOTALL),
    "visual_diagram": re.compile(r"```\\n┌|Attack Flow|Vulnerable Flow|Secure Flow", re.IGNORECASE),
    "common_mistakes": re.compile(r"Common Mistakes|❌", re.IGNORECASE),
    "lab_setup": re.compile(r"Try It Yourself|Local Lab|docker run|curl ", re.IGNORECASE),
    "learning_paths": re.compile(r"Learning Paths|Beginner|Intermediate|Advanced", re.IGNORECASE),
}

PROD_ELEMENTS = {
    "tests": re.compile(r"\btest\b|pytest|jest|unit test|integration test", re.IGNORECASE),
    "monitoring_logging": re.compile(r"monitoring|metrics|logging|prometheus|observability", re.IGNORECASE),
    "deployment": re.compile(r"deployment|docker|kubernetes|helm|terraform", re.IGNORECASE),
    "performance": re.compile(r"performance|latency|throughput|benchmark", re.IGNORECASE),
    "security_testing": re.compile(r"SAST|DAST|security test|semgrep|bandit", re.IGNORECASE),
    "incident_response": re.compile(r"incident response|runbook|playbook", re.IGNORECASE),
}


@dataclass
class TierResult:
    score: int
    issues: List[str] = field(default_factory=list)
    details: Dict[str, object] = field(default_factory=dict)


def extract_code_blocks(text: str) -> List[Tuple[str, str]]:
    blocks = []
    for match in CODE_BLOCK_RE.finditer(text):
        lang = match.group("lang").strip()
        code = match.group("code")
        blocks.append((lang, code))
    return blocks


def has_placeholder(code: str) -> bool:
    for pattern in PLACEHOLDER_PATTERNS:
        if pattern.search(code):
            return True
    return False


def env_var_placeholders(code: str) -> List[str]:
    missing = []
    for pattern in ENV_PATTERNS:
        for match in pattern.finditer(code):
            var = match.group(1)
            # Only flag obvious placeholder-style env vars
            if re.search(r"(YOUR|REPLACE|CHANGE)", var, re.IGNORECASE):
                missing.append(var)
    return missing


def score_tier1(text: str) -> TierResult:
    issues = []
    score = 40
    blocks = extract_code_blocks(text)

    if len(blocks) < 2:
        score -= 15
        issues.append(f"Expected vulnerable + secure code blocks; found {len(blocks)} code block(s).")

    placeholder_found = any(has_placeholder(code) for _, code in blocks)
    if placeholder_found:
        score -= 10
        issues.append("Placeholder tokens present in code (e.g., TODO/FIXME/REPLACE).")

    env_missing = []
    for _, code in blocks:
        env_missing.extend(env_var_placeholders(code))
    if env_missing:
        score -= 3
        issues.append(f"Placeholder environment variables detected: {sorted(set(env_missing))}.")

    if any(BARE_EXCEPT_RE.search(code) for _, code in blocks):
        score -= 5
        issues.append("Bare/empty exception handling detected (except/pass).")

    if any(EMPTY_CATCH_RE.search(code) for _, code in blocks):
        score -= 5
        issues.append("Empty catch blocks detected.")

    return TierResult(score=max(score, 0), issues=issues, details={"code_blocks": len(blocks)})


def score_tier2(text: str) -> TierResult:
    issues = []
    score = 20

    has_vuln_section = bool(re.search(r"Vulnerable|Insecure", text, re.IGNORECASE))
    has_secure_section = bool(re.search(r"Secure Implementation|Secure", text, re.IGNORECASE))

    if not has_vuln_section:
        score -= 4
        issues.append("Vulnerable section not clearly identified.")
    if not has_secure_section:
        score -= 6
        issues.append("Secure implementation section not clearly identified.")

    controls = []
    for name, pattern in DEFENSE_CONTROLS.items():
        if pattern.search(text):
            controls.append(name)

    control_count = len(set(controls))
    if control_count < 3:
        score -= (3 - control_count) * 2
        issues.append(f"Defense-in-depth controls appear limited (found {control_count}).")

    hardening = bool(re.search(r"Production|Hardening|Deployment|Monitoring|Incident Response", text, re.IGNORECASE))
    if not hardening:
        score -= 4
        issues.append("Production hardening guidance not clearly present.")

    return TierResult(
        score=max(score, 0),
        issues=issues,
        details={"controls": sorted(set(controls))}
    )


def score_tier3(example: Dict) -> TierResult:
    issues = []
    score = 15

    metadata = example.get("metadata", {})
    context = example.get("context", {})

    cve = context.get("cve") or metadata.get("cve") or ""
    if not cve or not CVE_RE.search(str(cve)):
        score -= 5
        issues.append(f"Missing or invalid CVE format: {cve!r}")

    if not context.get("real_world_incident"):
        score -= 2
        issues.append("Missing real_world_incident.")

    impact = context.get("impact", "")
    if not impact or not re.search(r"\d", str(impact)):
        score -= 2
        issues.append("Impact metrics missing or not quantified.")

    if not context.get("discovery_date"):
        score -= 2
        issues.append("Missing discovery_date.")
    if not context.get("remediation_date"):
        score -= 2
        issues.append("Missing remediation_date.")

    affected_versions = context.get("affected_versions") or context.get("affected_version")
    if not affected_versions:
        score -= 2
        issues.append("Missing affected_versions.")

    references = context.get("references") or []
    if not isinstance(references, list) or len(references) < 2:
        score -= 2
        issues.append("Fewer than 2 references.")

    if metadata.get("incident_verified") is True:
        credibility = "T1"
    elif isinstance(references, list) and len(references) >= 2:
        credibility = "T2"
    else:
        credibility = "T3"

    return TierResult(
        score=max(score, 0),
        issues=issues,
        details={"cve": cve, "credibility": credibility, "references": len(references)}
    )


def score_tier4(text: str) -> TierResult:
    issues = []
    elements = {}
    for name, pattern in EDU_ELEMENTS.items():
        elements[name] = bool(pattern.search(text))

    # logical flow is inferred if three-tier is present
    elements["logical_flow"] = elements.get("three_tier_structure", False)

    element_count = sum(1 for v in elements.values() if v)

    if element_count >= 7:
        score = 15
    elif element_count == 6:
        score = 13
    elif element_count == 5:
        score = 11
    elif element_count == 4:
        score = 9
    else:
        score = 6

    if not elements.get("three_tier_structure"):
        issues.append("Missing Tier 1/2/3 structure.")
    if not elements.get("common_mistakes"):
        issues.append("Common Mistakes section not found.")
    if not elements.get("lab_setup"):
        issues.append("Hands-on lab setup not found.")

    return TierResult(
        score=score,
        issues=issues,
        details={"elements": [k for k, v in elements.items() if v]}
    )


def score_tier5(text: str) -> TierResult:
    issues = []
    elements = {}
    for name, pattern in PROD_ELEMENTS.items():
        elements[name] = bool(pattern.search(text))

    count = sum(1 for v in elements.values() if v)

    if count >= 6:
        score = 10
    elif count == 5:
        score = 9
    elif count == 4:
        score = 7
    elif count == 3:
        score = 5
    elif count == 2:
        score = 4
    elif count == 1:
        score = 3
    else:
        score = 2

    missing = [k for k, v in elements.items() if not v]
    if missing:
        issues.append(f"Missing production elements: {missing}.")

    return TierResult(score=score, issues=issues, details={"elements": [k for k, v in elements.items() if v]})


def classify_quality(total_score: int) -> str:
    if total_score >= 95:
        return "Excellent"
    if total_score >= 90:
        return "Very Good"
    if total_score >= 85:
        return "Good"
    if total_score >= 80:
        return "Acceptable"
    return "Poor"


def load_example(path: Path) -> Dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def analyze_example(path: Path) -> Dict:
    example = load_example(path)
    content = "\n".join(turn.get("value", "") for turn in example.get("conversations", []))

    t1 = score_tier1(content)
    t2 = score_tier2(content)
    t3 = score_tier3(example)
    t4 = score_tier4(content)
    t5 = score_tier5(content)

    total = t1.score + t2.score + t3.score + t4.score + t5.score

    framework = example.get("id", path.stem).split("-")[0]
    title = example.get("metadata", {}).get("subcategory") or example.get("metadata", {}).get("category") or "unknown"

    return {
        "id": example.get("id", path.stem),
        "framework": framework,
        "title": title,
        "tiers": {
            "t1": t1,
            "t2": t2,
            "t3": t3,
            "t4": t4,
            "t5": t5,
        },
        "total": total,
        "assessment": classify_quality(total),
    }


def render_report(results: List[Dict]) -> str:
    lines = []
    lines.append("# Independent Quality Audit Report — SecureCode v2.1 (production-ready)")
    lines.append("")
    lines.append(f"Audit date: {date.today().isoformat()}")
    lines.append(f"Dataset: {DATASET_DIR}")
    lines.append(f"Total examples audited: {len(results)}")
    lines.append("")
    lines.append("## Method")
    lines.append("Heuristic, text-based audit (no code execution). Scores are derived from structured pattern checks for required elements.")
    lines.append("Tier scoring follows the 5-tier rubric; missing elements are deducted as noted per example.")
    lines.append("")

    scores = [r["total"] for r in results]
    avg_score = sum(scores) / len(scores) if scores else 0
    dist = Counter(r["assessment"] for r in results)
    lines.append("## Summary")
    lines.append(f"- Average quality score: {avg_score:.1f}/100")
    lines.append(f"- Excellent (95-100): {dist.get('Excellent', 0)}")
    lines.append(f"- Very Good (90-94): {dist.get('Very Good', 0)}")
    lines.append(f"- Good (85-89): {dist.get('Good', 0)}")
    lines.append(f"- Acceptable (80-84): {dist.get('Acceptable', 0)}")
    lines.append(f"- Poor (<80): {dist.get('Poor', 0)}")
    lines.append("")

    # Framework breakdown
    by_framework = defaultdict(list)
    for r in results:
        by_framework[r["framework"]].append(r["total"])

    lines.append("## Framework Breakdown")
    for framework, fscores in sorted(by_framework.items()):
        favg = sum(fscores) / len(fscores)
        lines.append(f"- {framework}: {len(fscores)} examples, avg {favg:.1f}/100, 95+ count {sum(1 for s in fscores if s >= 95)}")
    lines.append("")

    # Verification criteria
    t1_pass = sum(1 for r in results if r["tiers"]["t1"].score >= 35) / len(results) * 100
    t2_pass = sum(1 for r in results if r["tiers"]["t2"].score >= 17) / len(results) * 100
    t3_pass = sum(1 for r in results if r["tiers"]["t3"].score >= 12) / len(results) * 100
    t4_pass = sum(1 for r in results if r["tiers"]["t4"].score >= 13) / len(results) * 100
    t5_pass = sum(1 for r in results if r["tiers"]["t5"].score >= 7) / len(results) * 100
    claim_validated = avg_score >= 93 and t1_pass >= 90 and t2_pass >= 90 and t3_pass >= 85 and t4_pass >= 90 and t5_pass >= 80

    lines.append("## 95+ Claim Validation Criteria")
    lines.append(f"- T1 (>=35/40) pass rate: {t1_pass:.1f}%")
    lines.append(f"- T2 (>=17/20) pass rate: {t2_pass:.1f}%")
    lines.append(f"- T3 (>=12/15) pass rate: {t3_pass:.1f}%")
    lines.append(f"- T4 (>=13/15) pass rate: {t4_pass:.1f}%")
    lines.append(f"- T5 (>=7/10) pass rate: {t5_pass:.1f}%")
    lines.append(f"- Average score >= 93: {'yes' if avg_score >= 93 else 'no'}")
    lines.append(f"- 95+ claim validated: {'YES' if claim_validated else 'NO'}")
    lines.append("")

    lines.append("## Per-Example Findings")
    for r in results:
        t1 = r["tiers"]["t1"]
        t2 = r["tiers"]["t2"]
        t3 = r["tiers"]["t3"]
        t4 = r["tiers"]["t4"]
        t5 = r["tiers"]["t5"]

        lines.append(f"### EXAMPLE: {r['id']}")
        lines.append(f"- Framework: {r['framework']}")
        lines.append(f"- Title: {r['title']}")
        lines.append("")

        lines.append(f"TIER 1 - CORRECTNESS: {t1.score}/40")
        if t1.issues:
            lines.append(f"Issues: {t1.issues}")
        else:
            lines.append("Issues: None found by heuristic checks.")
        lines.append("")

        lines.append(f"TIER 2 - SECURITY HARDENING: {t2.score}/20")
        lines.append(f"Defense-in-Depth Controls: {t2.details.get('controls', [])}")
        lines.append(f"Issues: {t2.issues if t2.issues else 'None found by heuristic checks.'}")
        lines.append("")

        lines.append(f"TIER 3 - REAL-WORLD GROUNDING: {t3.score}/15")
        lines.append(f"CVE: {t3.details.get('cve')}")
        lines.append(f"Credibility: {t3.details.get('credibility')}")
        lines.append(f"Issues: {t3.issues if t3.issues else 'None found by heuristic checks.'}")
        lines.append("")

        lines.append(f"TIER 4 - EDUCATIONAL: {t4.score}/15")
        lines.append(f"Educational Elements: {t4.details.get('elements', [])}")
        lines.append(f"Issues: {t4.issues if t4.issues else 'None found by heuristic checks.'}")
        lines.append("")

        lines.append(f"TIER 5 - PRODUCTION: {t5.score}/10")
        lines.append(f"Elements: {t5.details.get('elements', [])}")
        lines.append(f"Issues: {t5.issues if t5.issues else 'None found by heuristic checks.'}")
        lines.append("")

        lines.append(f"OVERALL QUALITY: {r['total']}/100")
        lines.append(f"Assessment: {r['assessment']}")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    if not DATASET_DIR.exists():
        print(f"Dataset directory not found: {DATASET_DIR}")
        return 1

    files = sorted(DATASET_DIR.glob("*.jsonl"))
    results = [analyze_example(path) for path in files]

    report = render_report(results)
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(f"Wrote report: {REPORT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
