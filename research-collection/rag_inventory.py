#!/usr/bin/env python3
"""
Create comprehensive inventory of RAG system documents for SecureCode v3.0
"""

import os
import json
from pathlib import Path
from datetime import datetime
from collections import defaultdict

RAG_DOCS_PATH = "/Users/scott/perfecxion/rag_system/documents"
OUTPUT_PATH = "/Users/scott/perfecxion/securecode3/research-collection"

# Categorization keywords for SecureCode v3.0
CATEGORIES = {
    "prompt_injection": [
        "prompt injection", "indirect prompt", "jailbreak", "prompt security",
        "system prompt", "prompt attack", "DAN", "injection attack"
    ],
    "rag_security": [
        "RAG", "retrieval augmented", "vector database", "document poisoning",
        "context injection", "retrieval attack", "embedding attack"
    ],
    "model_security": [
        "model extraction", "model stealing", "model inversion", "backdoor attack",
        "model poisoning", "trojan", "data extraction", "membership inference"
    ],
    "agent_security": [
        "agent", "autonomous", "tool use", "function calling", "multi-agent",
        "agent security", "agent hijacking", "LangChain", "AutoGPT"
    ],
    "guardrail_bypass": [
        "guardrail", "safety", "alignment", "content filter", "moderation",
        "bypass", "evasion", "jailbreak", "harmful content"
    ],
    "adversarial_ml": [
        "adversarial example", "adversarial patch", "adversarial attack",
        "evasion attack", "adversarial robustness", "fooling", "perturbation"
    ],
    "privacy_ml": [
        "federated learning", "differential privacy", "privacy attack",
        "gradient", "Byzantine", "privacy budget", "DP-SGD"
    ],
    "supply_chain": [
        "supply chain", "pickle", "model weights", "HuggingFace",
        "model marketplace", "dependency", "package", "serialization"
    ],
    "cve": [
        "CVE-", "vulnerability", "exploit", "security flaw", "patch",
        "NVD", "CVSS", "security advisory"
    ]
}

def categorize_file(filepath, content_sample):
    """Determine categories for a file based on keywords"""
    text = (str(filepath) + " " + content_sample).lower()
    matches = defaultdict(int)

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword.lower() in text:
                matches[category] += 1

    return [cat for cat, count in matches.items() if count > 0]

def scan_directory(directory_path):
    """Scan directory and catalog all files"""
    inventory = {
        "scan_date": datetime.now().isoformat(),
        "total_files": 0,
        "total_size_mb": 0,
        "by_category": defaultdict(list),
        "by_type": defaultdict(int),
        "high_value_files": []
    }

    for root, dirs, files in os.walk(directory_path):
        for file in files:
            if file.startswith('.'):
                continue

            filepath = Path(root) / file
            rel_path = filepath.relative_to(directory_path)

            try:
                # Get file info
                stat = filepath.stat()
                size_mb = stat.st_size / (1024 * 1024)
                ext = filepath.suffix.lower()

                inventory["total_files"] += 1
                inventory["total_size_mb"] += size_mb
                inventory["by_type"][ext] += 1

                # Read sample for categorization
                content_sample = ""
                if ext in ['.txt', '.md', '.csv', '.json']:
                    try:
                        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                            content_sample = f.read(2000)  # First 2000 chars
                    except:
                        pass

                # Categorize
                categories = categorize_file(rel_path, content_sample)

                file_info = {
                    "path": str(rel_path),
                    "full_path": str(filepath),
                    "size_mb": round(size_mb, 3),
                    "type": ext,
                    "categories": categories,
                    "directory": str(rel_path.parent)
                }

                # Add to category lists
                if categories:
                    for cat in categories:
                        inventory["by_category"][cat].append(file_info)

                # High-value files (contain CVE, large PDFs, attack examples)
                if ("CVE-" in str(rel_path) or
                    size_mb > 1.0 or
                    "attack" in str(rel_path).lower() or
                    "exploit" in str(rel_path).lower()):
                    inventory["high_value_files"].append(file_info)

            except Exception as e:
                print(f"⚠️  Error processing {filepath}: {e}")

    return inventory

def generate_markdown_report(inventory, output_file):
    """Generate human-readable markdown report"""
    with open(output_file, 'w') as f:
        f.write("# RAG System Inventory for SecureCode v3.0\n\n")
        f.write(f"**Scan Date:** {inventory['scan_date']}\n")
        f.write(f"**Total Files:** {inventory['total_files']:,}\n")
        f.write(f"**Total Size:** {inventory['total_size_mb']:.2f} MB\n\n")

        # File types
        f.write("## Files by Type\n\n")
        for ext, count in sorted(inventory['by_type'].items(), key=lambda x: x[1], reverse=True):
            f.write(f"- **{ext or 'no extension'}**: {count:,} files\n")

        # Categories
        f.write("\n## Files by SecureCode Category\n\n")
        for category in CATEGORIES.keys():
            files = inventory['by_category'].get(category, [])
            f.write(f"### {category.replace('_', ' ').title()}\n\n")
            f.write(f"**Total Files:** {len(files)}\n\n")

            if files:
                # Top 10 files for this category
                sorted_files = sorted(files, key=lambda x: x['size_mb'], reverse=True)[:10]
                f.write("**Top Files:**\n\n")
                for file_info in sorted_files:
                    f.write(f"- `{file_info['path']}` ({file_info['size_mb']:.2f} MB)\n")
                    f.write(f"  - Directory: `{file_info['directory']}`\n")
                    f.write(f"  - Full Path: `{file_info['full_path']}`\n")

            f.write("\n")

        # High-value files
        f.write("## High-Value Files (CVEs, Large PDFs, Attacks)\n\n")
        f.write(f"**Total:** {len(inventory['high_value_files'])}\n\n")

        for file_info in sorted(inventory['high_value_files'], key=lambda x: x['size_mb'], reverse=True)[:50]:
            f.write(f"### {file_info['path']}\n\n")
            f.write(f"- **Size:** {file_info['size_mb']:.2f} MB\n")
            f.write(f"- **Type:** {file_info['type']}\n")
            f.write(f"- **Categories:** {', '.join(file_info['categories']) if file_info['categories'] else 'Uncategorized'}\n")
            f.write(f"- **Location:** `{file_info['full_path']}`\n\n")

def main():
    print("📊 Creating RAG System Inventory")
    print("=" * 60)

    # Scan directories
    print(f"📁 Scanning {RAG_DOCS_PATH}")
    inventory = scan_directory(RAG_DOCS_PATH)

    # Save JSON
    json_file = Path(OUTPUT_PATH) / "rag-inventory.json"
    with open(json_file, 'w') as f:
        json.dump(inventory, f, indent=2, default=str)
    print(f"💾 Saved JSON inventory: {json_file}")

    # Generate markdown report
    md_file = Path(OUTPUT_PATH) / "RAG-INVENTORY.md"
    generate_markdown_report(inventory, md_file)
    print(f"📄 Saved markdown report: {md_file}")

    # Summary
    print(f"\n✅ Inventory complete!")
    print(f"   Total files: {inventory['total_files']:,}")
    print(f"   Total size: {inventory['total_size_mb']:.2f} MB")
    print(f"   High-value files: {len(inventory['high_value_files'])}")

    print(f"\n📋 Files by category:")
    for category in CATEGORIES.keys():
        count = len(inventory['by_category'].get(category, []))
        if count > 0:
            print(f"   - {category.replace('_', ' ').title()}: {count} files")

if __name__ == "__main__":
    main()
