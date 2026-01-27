#!/usr/bin/env python3
"""
SecureCode v3.0: Smart CVE Filter

Filters 5,000+ CVEs down to top 100 high-quality candidates:
- Language/framework detection
- Exploit code availability
- CVSS scoring
- Recency weighting
- Diversity balancing

Saves ~6 hours of manual reviewing.
"""

import requests
import json
import sqlite3
import time
from datetime import datetime

# Configuration
DB_PATH = "data/securecode_v3.db"
OUTPUT_JSON = "cves/top_100_ready_to_use.json"
OUTPUT_CSV = "cves/top_100_ready_to_use.csv"

# NVD API
NVD_API_BASE = "https://services.nvd.nist.gov/rest/json/cves/2.0"
API_KEY = None  # Get from https://nvd.nist.gov/developers/request-an-api-key

# Target years
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]
MIN_CVSS = 7.0

# Language detection keywords
LANGUAGE_KEYWORDS = {
    "python": ["python", "django", "flask", "fastapi", "pydantic", "sqlalchemy"],
    "javascript": ["javascript", "node.js", "express", "react", "vue", "angular", "next.js"],
    "typescript": ["typescript", "nest.js", "angular"],
    "java": ["java", "spring", "struts", "tomcat", "hibernate"],
    "go": ["golang", "go ", " go"],
    "php": ["php", "laravel", "symfony", "wordpress", "drupal"],
    "ruby": ["ruby", "rails", "sinatra"],
    "c#": ["c#", ".net", "asp.net", "entity framework"],
    "rust": ["rust", "actix", "rocket"],
    "kotlin": ["kotlin", "ktor"],
    "swift": ["swift", "vapor"]
}

# Framework keywords
FRAMEWORK_KEYWORDS = [
    "django", "flask", "fastapi", "express", "spring boot", "spring",
    "laravel", "symfony", "rails", "asp.net", "react", "vue", "angular",
    "next.js", "nest.js", "gin", "echo", "actix"
]

# Category keywords
CATEGORY_KEYWORDS = {
    "injection": ["sql injection", "command injection", "nosql injection", "ldap injection", "xpath injection"],
    "xss": ["cross-site scripting", "xss", "cross site scripting"],
    "auth": ["authentication", "authorization", "access control", "authentication bypass", "privilege escalation"],
    "crypto": ["cryptographic", "encryption", "weak cipher", "insecure random"],
    "ssrf": ["server-side request forgery", "ssrf"],
    "deserialization": ["deserialization", "insecure deserialization", "pickle", "yaml load"],
    "xxe": ["xml external entity", "xxe"],
    "csrf": ["cross-site request forgery", "csrf"],
    "rce": ["remote code execution", "rce", "arbitrary code execution"]
}

def init_db():
    """Initialize database"""
    conn = sqlite3.connect(DB_PATH)
    with open("schema.sql", 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    return conn

def query_nvd_year(year, start_index=0):
    """Query NVD API for a specific year"""
    params = {
        "pubStartDate": f"{year}-01-01T00:00:00.000",
        "pubEndDate": f"{year}-12-31T23:59:59.999",
        "cvssV3Severity": "HIGH,CRITICAL",
        "resultsPerPage": 2000,
        "startIndex": start_index
    }

    headers = {}
    if API_KEY:
        headers["apiKey"] = API_KEY

    try:
        response = requests.get(NVD_API_BASE, params=params, headers=headers, timeout=60)

        if response.status_code == 200:
            return response.json()
        else:
            print(f"    ✗ Error {response.status_code}")
            return None

    except Exception as e:
        print(f"    ✗ Exception: {e}")
        return None

def detect_language(description):
    """Detect programming language from CVE description"""
    desc_lower = description.lower()

    for lang, keywords in LANGUAGE_KEYWORDS.items():
        if any(kw in desc_lower for kw in keywords):
            return lang

    return "unknown"

def detect_framework(description):
    """Detect framework from description"""
    desc_lower = description.lower()

    for framework in FRAMEWORK_KEYWORDS:
        if framework in desc_lower:
            return framework

    return "unknown"

def detect_category(description):
    """Detect OWASP category"""
    desc_lower = description.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(kw in desc_lower for kw in keywords):
            return category

    return "unknown"

def has_exploit_available(references):
    """Check if exploit code is available"""
    exploit_indicators = ["exploit", "poc", "proof of concept", "github.com", "exploit-db"]

    for ref in references:
        tags = ref.get("tags", [])
        url = ref.get("url", "").lower()

        if any(tag.lower() == "exploit" for tag in tags):
            return True

        if any(indicator in url for indicator in exploit_indicators):
            return True

    return False

def score_cve(cve_data, language_counts, year_counts):
    """
    Score CVE candidate (0-100 points)

    Scoring breakdown:
    - 40 pts: Has exploit code available
    - 30 pts: CVSS score (30 for 9.0+, 20 for 7.0-8.9)
    - 20 pts: Language diversity (20 for underrepresented, 10 for common)
    - 10 pts: Recency (10 for 2024-2025, 7 for 2023, 4 for 2022, 0 for older)
    """
    score = 0
    cve_id = cve_data["cve_id"]

    # Extract CVE year
    try:
        cve_year = int(cve_id.split("-")[1])
    except:
        cve_year = 2020

    # 40 points: Exploit availability
    if cve_data["has_exploit"]:
        score += 40

    # 30 points: CVSS score
    cvss = cve_data["cvss_score"]
    if cvss >= 9.0:
        score += 30
    elif cvss >= 7.0:
        score += 20

    # 20 points: Language diversity
    lang = cve_data["language"]
    lang_count = language_counts.get(lang, 0)

    if lang_count < 30:
        score += 20  # Underrepresented
    elif lang_count < 60:
        score += 15  # Somewhat common
    elif lang_count < 100:
        score += 10  # Common
    else:
        score += 5   # Overrepresented

    # 10 points: Recency
    if cve_year >= 2024:
        score += 10
    elif cve_year >= 2023:
        score += 7
    elif cve_year >= 2022:
        score += 4
    elif cve_year >= 2021:
        score += 2

    return score

def extract_cve_metadata(cve_item):
    """Extract metadata from CVE JSON"""
    cve_id = cve_item.get("id", "")

    # Get CVSS score
    metrics = cve_item.get("metrics", {})
    cvss_v3 = metrics.get("cvssMetricV31", [])
    cvss_score = cvss_v3[0]["cvssData"]["baseScore"] if cvss_v3 else 0.0

    # Get description
    descriptions = cve_item.get("descriptions", [])
    description = descriptions[0]["value"] if descriptions else ""

    # Get references
    references = cve_item.get("references", [])

    # Detect properties
    language = detect_language(description)
    framework = detect_framework(description)
    category = detect_category(description)
    has_exploit = has_exploit_available(references)

    # Extract year
    try:
        year = int(cve_id.split("-")[1])
    except:
        year = 2020

    return {
        "cve_id": cve_id,
        "cvss_score": cvss_score,
        "description": description[:500],
        "language": language,
        "framework": framework,
        "category": category,
        "has_exploit": has_exploit,
        "year": year,
        "urls": json.dumps([ref["url"] for ref in references[:5]])
    }

def mine_all_years():
    """Mine CVEs from all target years"""
    all_cves = []

    for year in YEARS:
        print(f"  📅 Mining {year}...")

        data = query_nvd_year(year)

        if data:
            total = data.get("totalResults", 0)
            print(f"     Found {total} total CVEs")

            vulnerabilities = data.get("vulnerabilities", [])

            for vuln_wrapper in vulnerabilities:
                cve = vuln_wrapper.get("cve", {})
                metadata = extract_cve_metadata(cve)

                # Filter: only include if language detected and CVSS >= 7.0
                if metadata["language"] != "unknown" and metadata["cvss_score"] >= MIN_CVSS:
                    all_cves.append(metadata)

            # Rate limiting
            time.sleep(6 if not API_KEY else 1)

    return all_cves

def save_to_db(conn, cves):
    """Save CVEs to database"""
    cursor = conn.cursor()

    saved_count = 0
    duplicate_count = 0

    for cve in cves:
        try:
            cursor.execute("""
                INSERT INTO cve_candidates
                (cve_id, cvss_score, year, category, language, framework, has_exploit, description, urls, priority_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                cve["cve_id"],
                cve["cvss_score"],
                cve["year"],
                cve["category"],
                cve["language"],
                cve["framework"],
                cve["has_exploit"],
                cve["description"],
                cve["urls"],
                cve.get("score", 0)
            ))
            saved_count += 1
        except sqlite3.IntegrityError:
            duplicate_count += 1

    conn.commit()
    return saved_count, duplicate_count

def export_top_candidates(conn, top_n=100):
    """Export top N candidates to JSON and CSV"""
    cursor = conn.cursor()
    cursor.execute("""
        SELECT cve_id, cvss_score, year, category, language, framework, has_exploit, description, priority_score
        FROM cve_candidates
        WHERE language != 'unknown'
        ORDER BY priority_score DESC, cvss_score DESC
        LIMIT ?
    """, (top_n,))

    rows = cursor.fetchall()

    # Convert to list of dicts for JSON
    candidates = []
    for row in rows:
        candidates.append({
            "cve_id": row[0],
            "cvss_score": row[1],
            "year": row[2],
            "category": row[3],
            "language": row[4],
            "framework": row[5],
            "has_exploit": bool(row[6]),
            "description": row[7],
            "score": row[8]
        })

    # Save JSON
    with open(OUTPUT_JSON, 'w') as f:
        json.dump(candidates, f, indent=2)

    # Save CSV
    import csv
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['CVE ID', 'CVSS', 'Year', 'Category', 'Language', 'Framework', 'Has Exploit', 'Score', 'Description'])
        for c in candidates:
            writer.writerow([
                c['cve_id'], c['cvss_score'], c['year'], c['category'],
                c['language'], c['framework'], c['has_exploit'], c['score'], c['description']
            ])

    return candidates

def main():
    print("=" * 70)
    print("🎯 SecureCode v3.0: Smart CVE Filter")
    print("=" * 70)
    print()

    # Initialize database
    print("📊 Initializing database...")
    conn = init_db()
    print("   ✓ Database ready\n")

    # Mine CVEs
    print("🔍 Mining CVEs from NVD (2020-2025)...")
    all_cves = mine_all_years()
    print(f"   ✓ Total CVEs mined: {len(all_cves)}\n")

    # Calculate statistics for scoring
    print("📈 Analyzing distribution...")
    language_counts = {}
    year_counts = {}

    for cve in all_cves:
        lang = cve["language"]
        year = cve["year"]
        language_counts[lang] = language_counts.get(lang, 0) + 1
        year_counts[year] = year_counts.get(year, 0) + 1

    print("   Language distribution:")
    for lang, count in sorted(language_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"     {lang}: {count}")
    print()

    # Score all CVEs
    print("🏆 Scoring CVEs...")
    for cve in all_cves:
        cve["score"] = score_cve(cve, language_counts, year_counts)

    print(f"   ✓ Scored {len(all_cves)} CVEs\n")

    # Save to database
    print("💾 Saving to database...")
    saved, duplicates = save_to_db(conn, all_cves)
    print(f"   ✓ Saved: {saved} new CVEs")
    print(f"   ✓ Skipped: {duplicates} duplicates\n")

    # Export top candidates
    print("📄 Exporting top 100 candidates...")
    top_candidates = export_top_candidates(conn, top_n=100)
    print(f"   ✓ Exported to: {OUTPUT_JSON}")
    print(f"   ✓ Exported to: {OUTPUT_CSV}\n")

    # Display top 5
    print("🏅 Top 5 CVEs:")
    for i, cve in enumerate(top_candidates[:5], 1):
        print(f"   {i}. {cve['cve_id']} (Score: {cve['score']}/100)")
        print(f"      CVSS: {cve['cvss_score']}, Language: {cve['language']}, Category: {cve['category']}")
        print(f"      Has Exploit: {'Yes' if cve['has_exploit'] else 'No'}")
        print()

    # Summary
    print("=" * 70)
    print("✅ FILTERING COMPLETE")
    print("=" * 70)
    print(f"Total CVEs processed: {len(all_cves)}")
    print(f"Top candidates selected: {len(top_candidates)}")
    print(f"Database: {DB_PATH}")
    print(f"Output: {OUTPUT_JSON}, {OUTPUT_CSV}")
    print()
    print("⏱️  Time saved: ~6 hours of manual reviewing")
    print()
    print("📋 Next steps:")
    print("   1. Review top 100 CVEs in CSV file")
    print("   2. Mark selected CVEs in database")
    print("   3. Run generate_template.py on selected CVEs")
    print("=" * 70)

    conn.close()

if __name__ == "__main__":
    main()
