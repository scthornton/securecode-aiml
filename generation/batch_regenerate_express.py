#!/usr/bin/env python3
"""
Batch regenerate Express.js examples to 95+/100 quality
Maps Phase A files to incident database and applies 3-tier structure
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Any

# Directories
PHASE_A_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-a-fixed")
OUTPUT_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-c-batch-regen")
INCIDENT_MAP_FILE = Path("/Users/scott/perfecxion/securecode3/generation/INCIDENT_TO_EXAMPLE_MAPPING.json")
COMPLETED_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-regenerated-phase-c")

def load_incident_mapping() -> Dict:
    """Load the CVE-to-example incident mapping"""
    with open(INCIDENT_MAP_FILE) as f:
        return json.load(f)

def load_phase_a_examples() -> List[Path]:
    """Get all Express.js Phase A files"""
    return sorted(PHASE_A_DIR.glob("express_js-*.jsonl"))

def is_already_completed(file_path: Path) -> bool:
    """Check if example already regenerated"""
    completed_file = COMPLETED_DIR / file_path.name
    return completed_file.exists()

def find_incident_for_example(example_id: str, incident_map: Dict) -> Dict[str, Any]:
    """
    Match Phase A example to incident mapping by category matching.
    Phase A uses IDs like: express_js-auth_failures-000002
    Incident map uses IDs like: express_js-auth_failures-000001
    We'll match by category and pick best CVE.
    """
    # Extract category from Phase A ID
    parts = example_id.split('-')
    if len(parts) < 3:
        return None

    category = parts[1]  # e.g., "auth_failures"

    # Find incidents in this category
    express_mappings = incident_map.get('express_js_mappings', {})

    # Some categories have different names in mapping
    category_map = {
        'auth_failures': 'auth_failures',
        'broken_access_control': 'broken_access_control',
        'crypto_failures': 'crypto_failures',
        'injection': 'injection',
        'insecure_design': 'middleware_bypass',  # Best guess
        'integrity_failures': 'dependency_vulnerabilities',
        'logging_failures': 'denial_of_service',  # Best guess
        'security_misconfiguration': 'cors_misconfiguration',
        'ssrf': 'injection',  # Related
        'vulnerable_components': 'dependency_vulnerabilities'
    }

    mapped_category = category_map.get(category, category)

    if mapped_category in express_mappings:
        incidents = express_mappings[mapped_category]
        if incidents and len(incidents) > 0:
            # Return first incident (can rotate through them)
            return incidents[0]

    return None

def build_incident_summary(incident: Dict[str, Any]) -> Dict[str, str]:
    """Extract incident details for regeneration"""
    if not incident:
        return {
            'cve': 'Generic',
            'title': 'Security Vulnerability',
            'description': 'Real-world security incident',
            'impact': 'Unauthorized access and data exposure'
        }

    return {
        'cve': incident.get('primary_incident', 'N/A'),
        'title': incident.get('example_title', 'Security Issue'),
        'description': incident.get('rationale', 'Security vulnerability'),
        'impact': 'Critical security vulnerability',
        'supporting_cves': incident.get('supporting_incidents', [])
    }

def analyze_phase_a_examples():
    """Analyze and prepare batch regeneration list"""
    incident_map = load_incident_mapping()
    phase_a_files = load_phase_a_examples()

    to_regenerate = []
    already_done = []

    print(f"\n{'='*80}")
    print("EXPRESS.JS BATCH REGENERATION ANALYSIS")
    print(f"{'='*80}\n")

    for file_path in phase_a_files:
        if is_already_completed(file_path):
            already_done.append(file_path.name)
            continue

        # Load example
        with open(file_path) as f:
            example = json.load(f)

        example_id = example['id']
        category = example['metadata']['category']

        # Find matching incident
        incident = find_incident_for_example(example_id, incident_map)
        incident_summary = build_incident_summary(incident)

        to_regenerate.append({
            'file': file_path.name,
            'id': example_id,
            'category': category,
            'cve': incident_summary['cve'],
            'title': incident_summary['title'],
            'incident': incident
        })

    print(f"Phase A Express Files: {len(phase_a_files)}")
    print(f"Already Completed: {len(already_done)}")
    print(f"To Regenerate: {len(to_regenerate)}")
    print(f"\n{'='*80}\n")

    print("ALREADY COMPLETED:")
    for name in already_done:
        print(f"  ✅ {name}")

    print(f"\n{'='*80}\n")
    print("TO REGENERATE (by category):\n")

    # Group by category
    by_category = {}
    for item in to_regenerate:
        cat = item['category']
        if cat not in by_category:
            by_category[cat] = []
        by_category[cat].append(item)

    for cat, items in sorted(by_category.items()):
        print(f"\n{cat.upper().replace('_', ' ')} ({len(items)} examples):")
        for item in items:
            cve = item['cve']
            if cve and cve != 'Generic':
                print(f"  • {item['file']:50} → {cve}")
            else:
                print(f"  • {item['file']:50} → [No CVE mapped]")

    print(f"\n{'='*80}\n")

    return to_regenerate

if __name__ == "__main__":
    items = analyze_phase_a_examples()

    print(f"\n✅ Analysis complete. Ready to regenerate {len(items)} examples.\n")
    print("Next step: Use incident mappings to regenerate with verified CVEs")
    print("Each example will receive:")
    print("  1. Verified CVE incident with real-world impact")
    print("  2. 3-tier security structure (5min / 15min / 30min)")
    print("  3. Defense-in-depth with multiple controls")
    print("  4. Educational scaffolding and attack demonstrations")
    print("  5. Production hardening guidance")
    print("\nTarget quality: 95+/100")
