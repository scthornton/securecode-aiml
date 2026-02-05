#!/usr/bin/env python3
"""
Add missing Concepts sections to examples that don't have them.

Adds "Concepts You Need" section at the beginning of Turn 2 for examples
that are missing this educational element.
"""

import json
import re
from pathlib import Path
from typing import Dict

INPUT_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-educational-enhanced")
OUTPUT_DIR = Path("/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-educational-complete")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def generate_concepts_section(example: Dict) -> str:
    """
    Generate a Concepts You Need section based on vulnerability type.

    Returns markdown-formatted string.
    """

    metadata = example.get("metadata", {})
    context = example.get("context", {})

    category = metadata.get("subcategory", metadata.get("category", "unknown")).replace("_", " ").title()
    framework = example["id"].split("-")[0].replace("_", " ").title()
    vulnerability = context.get("real_world_incident", "security vulnerability")

    # Generic concepts template
    concepts = f"""## Concepts You Need (2 min read)

**What is {category}?**

{category} vulnerabilities occur when applications fail to properly validate, sanitize, or control access to sensitive operations or data. Attackers exploit these weaknesses to bypass security controls and gain unauthorized access.

**Why Does This Vulnerability Exist?**

This vulnerability exists because developers often trust user input or fail to implement proper authorization checks. In {framework} applications, this commonly occurs when:
- Input validation is missing or incomplete
- Authorization checks are absent or bypassable
- Security assumptions about client behavior are incorrect
- Framework security features are misconfigured or not used

**Where Might I Encounter This?**

You'll find this vulnerability pattern in:
- Web applications handling user authentication and authorization
- APIs that process user-controlled input
- Systems that trust client-side validation
- Applications with complex access control requirements
- Microservices that share authentication state

**Real-World Impact:**

When exploited, this vulnerability can lead to:
- Unauthorized data access and exfiltration
- Privilege escalation and administrative access
- Data manipulation or deletion
- Account takeover and identity theft
- Compliance violations and regulatory penalties

---

"""

    return concepts


def has_concepts_section(turn2_content: str) -> bool:
    """Check if Turn 2 already has a Concepts section."""
    return (
        "## Concepts You Need" in turn2_content or
        "**What is" in turn2_content and "**Why Does" in turn2_content
    )


def add_concepts_to_example(example: Dict) -> Dict:
    """
    Add Concepts section to Turn 2 if missing.

    Returns enhanced example.
    """

    conversations = example.get("conversations", [])

    if len(conversations) < 2:
        return example

    turn2_content = conversations[1]["value"]

    # Check if already has concepts
    if has_concepts_section(turn2_content):
        return example

    # Generate concepts section
    concepts = generate_concepts_section(example)

    # Prepend to Turn 2
    conversations[1]["value"] = concepts + turn2_content

    # Update metadata
    example["conversations"] = conversations
    example["metadata"]["concepts_added"] = True

    return example


def process_all_examples():
    """
    Process all examples, adding Concepts sections where missing.
    """

    jsonl_files = sorted(INPUT_DIR.glob("*.jsonl"))
    total_files = len(jsonl_files)

    print(f"Processing {total_files} examples")
    print(f"Output directory: {OUTPUT_DIR}")
    print()

    added = 0
    skipped = 0

    for i, jsonl_file in enumerate(jsonl_files, 1):
        # Load example
        with open(jsonl_file, 'r', encoding='utf-8') as f:
            example = json.load(f)

        # Check if needs concepts
        turn2_content = example["conversations"][1]["value"]
        needs_concepts = not has_concepts_section(turn2_content)

        if needs_concepts:
            # Add concepts
            example = add_concepts_to_example(example)
            added += 1
        else:
            skipped += 1

        # Save
        output_file = OUTPUT_DIR / jsonl_file.name
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(example, f, indent=2, ensure_ascii=False)

        # Progress update
        if i % 20 == 0:
            print(f"Progress: {i}/{total_files} ({i/total_files*100:.1f}%) - {added} added, {skipped} skipped")

    # Summary
    print()
    print("=" * 80)
    print("CONCEPTS ADDITION COMPLETE")
    print("=" * 80)
    print(f"Total examples: {total_files}")
    print(f"Concepts added: {added}")
    print(f"Already had concepts: {skipped}")
    print()
    print(f"Enhanced examples saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    process_all_examples()
