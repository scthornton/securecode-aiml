#!/usr/bin/env python3
"""
Consolidate SecureCode v3.0 dataset from multiple sources.

Combines:
1. Pilot examples (20 validated examples)
2. Upgraded v2.0 examples (1,216 examples)
3. RAG-mined skeletons (52 examples)

Outputs:
- final-dataset/ - Individual JSONL files (one example each)
- consolidated-v3.0.jsonl - All examples in single file

Usage:
    python consolidate_v3_dataset.py
"""

import json
import shutil
from pathlib import Path
from collections import Counter
from datetime import datetime


class DatasetConsolidator:
    """Consolidate SecureCode v3.0 from multiple sources."""

    def __init__(self):
        self.pilot_dir = Path("pilot-examples")
        self.upgraded_dir = Path("v3-upgraded")
        self.rag_mined_dir = Path("rag-mined-examples")
        self.output_dir = Path("final-dataset")
        self.consolidated_file = Path("consolidated-v3.0.jsonl")

        self.stats = {
            'pilot': 0,
            'upgraded': 0,
            'rag_mined': 0,
            'total': 0,
            'tiers': Counter(),
            'categories': Counter(),
            'languages': Counter()
        }

        self.seen_ids = set()

    def load_jsonl_file(self, file_path: Path) -> list:
        """Load examples from JSON or JSONL file."""
        examples = []

        try:
            with open(file_path, 'r') as f:
                content = f.read().strip()

            # Try to load as single JSON object first (pilot examples)
            try:
                example = json.loads(content)
                examples.append(example)
                return examples
            except json.JSONDecodeError:
                pass

            # Try to load as JSONL (multiple objects, one per line)
            for line in content.split('\n'):
                line = line.strip()
                if line:
                    try:
                        example = json.loads(line)
                        examples.append(example)
                    except json.JSONDecodeError:
                        # Silently skip invalid lines
                        pass

        except Exception as e:
            print(f"  Error reading {file_path}: {e}")

        return examples

    def ensure_unique_id(self, example: dict, source: str) -> dict:
        """Ensure example has unique ID, generate new one if needed."""
        original_id = example.get('id', '')

        # If ID already seen, generate new one
        if original_id in self.seen_ids or not original_id:
            # Generate unique ID based on source and timestamp
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
            new_id = f"{source}-{timestamp}"
            example['id'] = new_id
            example['metadata']['id_regenerated'] = True
            example['metadata']['original_id'] = original_id
        else:
            self.seen_ids.add(original_id)

        return example

    def collect_stats(self, example: dict):
        """Collect statistics from example."""
        metadata = example.get('metadata', {})

        tier = metadata.get('grounding_tier', 'unknown')
        self.stats['tiers'][tier] += 1

        owasp = metadata.get('owasp_llm_2025', 'unknown')
        category = owasp.split(':')[0] if ':' in owasp else owasp
        self.stats['categories'][category] += 1

        lang = metadata.get('lang', 'unknown')
        self.stats['languages'][lang] += 1

    def process_pilot_examples(self):
        """Process pilot examples (individual JSONL files)."""
        print(f"\n1. Processing pilot examples...")

        if not self.pilot_dir.exists():
            print(f"  ⚠️  Pilot directory not found: {self.pilot_dir}")
            return

        pilot_files = list(self.pilot_dir.glob("*.jsonl"))
        print(f"  Found {len(pilot_files)} pilot files")

        for pilot_file in pilot_files:
            examples = self.load_jsonl_file(pilot_file)

            for example in examples:
                example = self.ensure_unique_id(example, 'pilot')
                example['metadata']['source_dataset'] = 'pilot'

                # Write to output
                output_file = self.output_dir / f"{example['id']}.jsonl"
                with open(output_file, 'w') as f:
                    json.dump(example, f, indent=2)

                self.collect_stats(example)
                self.stats['pilot'] += 1

        print(f"  ✓ Processed {self.stats['pilot']} pilot examples")

    def process_upgraded_v2(self):
        """Process upgraded v2.0 examples (JSONL batch files)."""
        print(f"\n2. Processing upgraded v2.0 examples...")

        if not self.upgraded_dir.exists():
            print(f"  ⚠️  Upgraded directory not found: {self.upgraded_dir}")
            return

        upgraded_files = list(self.upgraded_dir.glob("*.jsonl"))
        print(f"  Found {len(upgraded_files)} batch files")

        for batch_file in upgraded_files:
            examples = self.load_jsonl_file(batch_file)

            for example in examples:
                example = self.ensure_unique_id(example, 'v2-upgraded')
                example['metadata']['source_dataset'] = 'v2-upgraded'

                # Write to output
                output_file = self.output_dir / f"{example['id']}.jsonl"
                with open(output_file, 'w') as f:
                    json.dump(example, f, indent=2)

                self.collect_stats(example)
                self.stats['upgraded'] += 1

        print(f"  ✓ Processed {self.stats['upgraded']} upgraded examples")

    def process_rag_mined(self):
        """Process RAG-mined skeleton examples."""
        print(f"\n3. Processing RAG-mined examples...")

        if not self.rag_mined_dir.exists():
            print(f"  ⚠️  RAG-mined directory not found: {self.rag_mined_dir}")
            return

        rag_files = list(self.rag_mined_dir.glob("*.jsonl"))
        print(f"  Found {len(rag_files)} RAG-mined files")

        for rag_file in rag_files:
            examples = self.load_jsonl_file(rag_file)

            for example in examples:
                example = self.ensure_unique_id(example, 'rag-mined')
                example['metadata']['source_dataset'] = 'rag-mined'
                example['metadata']['requires_completion'] = True  # Mark as skeleton

                # Write to output
                output_file = self.output_dir / f"{example['id']}.jsonl"
                with open(output_file, 'w') as f:
                    json.dump(example, f, indent=2)

                self.collect_stats(example)
                self.stats['rag_mined'] += 1

        print(f"  ✓ Processed {self.stats['rag_mined']} RAG-mined examples")

    def create_consolidated_file(self):
        """Create single consolidated JSONL file."""
        print(f"\n4. Creating consolidated file...")

        all_examples = []

        for example_file in sorted(self.output_dir.glob("*.jsonl")):
            with open(example_file, 'r') as f:
                example = json.load(f)
                all_examples.append(example)

        # Write consolidated file
        with open(self.consolidated_file, 'w') as f:
            for example in all_examples:
                f.write(json.dumps(example) + '\n')

        self.stats['total'] = len(all_examples)
        print(f"  ✓ Created {self.consolidated_file} ({self.stats['total']} examples)")

    def print_statistics(self):
        """Print consolidation statistics."""
        print(f"\n{'='*70}")
        print(f"Consolidation Complete")
        print(f"{'='*70}\n")

        print(f"Source Breakdown:")
        print(f"  Pilot examples:        {self.stats['pilot']:4d}")
        print(f"  Upgraded v2.0:         {self.stats['upgraded']:4d}")
        print(f"  RAG-mined skeletons:   {self.stats['rag_mined']:4d}")
        print(f"  {'─'*40}")
        print(f"  Total:                 {self.stats['total']:4d}")

        print(f"\nGrounding Tier Distribution:")
        for tier in ['T1', 'T2', 'T3', 'T4']:
            count = self.stats['tiers'][tier]
            pct = (count / self.stats['total'] * 100) if self.stats['total'] > 0 else 0
            status = "✅" if tier in ['T1', 'T2', 'T3'] else "⚠️ "
            print(f"  {status} {tier}: {count:4d} ({pct:5.1f}%)")

        # Calculate quality metrics
        t1_t3_count = sum(self.stats['tiers'][t] for t in ['T1', 'T2', 'T3'])
        t1_t3_pct = (t1_t3_count / self.stats['total'] * 100) if self.stats['total'] > 0 else 0
        quality_status = "✅" if t1_t3_pct >= 90 else "⚠️ "
        print(f"\n  {quality_status} T1-T3 Quality: {t1_t3_pct:.1f}% (target: ≥90%)")

        print(f"\nOWASP LLM 2025 Coverage:")
        for category in sorted(self.stats['categories'].keys()):
            count = self.stats['categories'][category]
            pct = (count / self.stats['total'] * 100) if self.stats['total'] > 0 else 0
            print(f"  {category:10s} {count:4d} ({pct:5.1f}%)")

        print(f"\nLanguage Distribution:")
        for lang, count in sorted(self.stats['languages'].items(), key=lambda x: x[1], reverse=True):
            pct = (count / self.stats['total'] * 100) if self.stats['total'] > 0 else 0
            print(f"  {lang:15s} {count:4d} ({pct:5.1f}%)")

        print(f"\nOutput:")
        print(f"  Individual files: {self.output_dir}/")
        print(f"  Consolidated:     {self.consolidated_file}")


def main():
    print(f"\n{'='*70}")
    print(f"SecureCode v3.0 Dataset Consolidation")
    print(f"{'='*70}")

    consolidator = DatasetConsolidator()

    # Create output directory
    consolidator.output_dir.mkdir(exist_ok=True, parents=True)

    # Process all sources
    consolidator.process_pilot_examples()
    consolidator.process_upgraded_v2()
    consolidator.process_rag_mined()

    # Create consolidated file
    consolidator.create_consolidated_file()

    # Print statistics
    consolidator.print_statistics()

    print(f"\n{'='*70}")
    print(f"✓ Consolidation complete!")
    print(f"{'='*70}\n")


if __name__ == '__main__':
    main()
