#!/usr/bin/env python3
"""
Phase B Analyzer: Score examples and identify regeneration candidates
"""

import json
import os
from pathlib import Path
from typing import Dict, List, Tuple
from collections import defaultdict
import re

class PhaseB_Analyzer:
    def __init__(self, input_dir: str):
        self.input_dir = Path(input_dir)
        self.examples = []
        self.candidates = []

    def load_examples(self):
        """Load all examples from Phase A output"""
        print("Loading examples from Phase A...")

        for file in sorted(self.input_dir.glob("*.jsonl")):
            with open(file, 'r') as f:
                try:
                    # Each file is a single JSON object
                    example = json.load(f)
                    example['_source_file'] = file.name

                    # Extract framework and category from filename
                    # Format: framework-category-number.jsonl
                    parts = file.stem.split('-')
                    if len(parts) >= 2:
                        example['_framework'] = parts[0]
                        example['_category'] = parts[1]
                    else:
                        example['_framework'] = 'unknown'
                        example['_category'] = 'unknown'

                    self.examples.append(example)
                except json.JSONDecodeError as e:
                    print(f"Warning: Failed to parse {file.name}: {e}")
                    continue

        print(f"Loaded {len(self.examples)} examples")
        return len(self.examples)

    def score_real_world_grounding(self, example: dict) -> Tuple[float, List[str]]:
        """Score real-world grounding (0-15 points)

        Criteria:
        - Has verified incident: 5 pts
        - Has specific impact metrics: 5 pts
        - Has credible sources: 5 pts
        """
        score = 0.0
        issues = []

        # Check context field for real-world incident
        context = example.get('context', {})

        # Check for real-world incident description
        incident_desc = context.get('real_world_incident', '')
        if incident_desc:
            # Check for specific incident identifiers (CVE, company name, etc)
            has_cve = bool(re.search(r'CVE-\d{4}-\d+', incident_desc, re.IGNORECASE))
            has_company = bool(re.search(r'\b[A-Z][a-z]+\s+(Inc|Corp|Ltd|LLC|Company)\b', incident_desc))
            has_specific_year = bool(re.search(r'20[12]\d', incident_desc))

            if has_cve or has_company:
                score += 5.0
            elif has_specific_year:
                score += 3.0
            else:
                score += 1.0
                issues.append("Incident lacks specific identifiers (CVE, company name)")
        else:
            issues.append("No real-world incident described")

        # Check for specific impact metrics
        impact = context.get('impact', '')
        if impact:
            has_numbers = bool(re.search(r'\d+[KMB]?\s*(records|users|dollars|million|thousand)', impact, re.IGNORECASE))
            has_money = bool(re.search(r'\$[\d,]+[KMB]?', impact))

            if has_numbers or has_money:
                score += 5.0
            else:
                score += 2.0
                issues.append("Impact metrics not quantified")
        else:
            issues.append("No impact metrics provided")

        # Check for sources (references in context)
        references = context.get('references', [])
        cve = context.get('cve')

        sources_count = len(references) + (1 if cve else 0)

        if sources_count > 0:
            # Check source quality
            credible_sources = sum(1 for ref in references if isinstance(ref, dict) and
                                  ('id_or_url' in ref or 'url' in ref))
            if cve:
                credible_sources += 1

            if credible_sources > 0:
                score += min(5.0, credible_sources * 2.5)
            else:
                score += 2.0
                issues.append("Sources lack URLs or citations")
        else:
            issues.append("No sources provided")

        return min(15.0, score), issues

    def score_security_hardening(self, example: dict) -> Tuple[float, List[str]]:
        """Score security hardening (0-20 points)

        Criteria:
        - Has primary fix: 8 pts
        - Has complementary controls: 6 pts
        - Has monitoring/logging: 3 pts
        - Has defense-in-depth: 3 pts
        """
        score = 0.0
        issues = []

        # Analyze conversation content - all assistant responses
        conversations = example.get('conversations', [])
        all_assistant_content = []

        for conv in conversations:
            if conv.get('from') == 'assistant' or conv.get('role') == 'assistant':
                content = conv.get('content', '') or conv.get('value', '')
                all_assistant_content.append(content)

        if not all_assistant_content:
            issues.append("No assistant content found")
            return 0.0, issues

        combined_secure = '\n'.join(all_assistant_content).lower()

        # Check for primary fix
        has_parameterized = 'parameterized' in combined_secure or 'prepared statement' in combined_secure
        has_validation = 'validat' in combined_secure
        has_encryption = 'encrypt' in combined_secure or 'hash' in combined_secure
        has_auth = 'authenticat' in combined_secure or 'authoriz' in combined_secure

        if any([has_parameterized, has_validation, has_encryption, has_auth]):
            score += 8.0
        else:
            score += 3.0
            issues.append("Primary security fix unclear")

        # Check for complementary controls
        controls = []
        if 'rate limit' in combined_secure:
            controls.append('rate_limiting')
        if 'input validation' in combined_secure or 'sanitiz' in combined_secure:
            controls.append('input_validation')
        if 'least privilege' in combined_secure:
            controls.append('least_privilege')
        if 'whitelisting' in combined_secure or 'allowlist' in combined_secure:
            controls.append('whitelisting')
        if 'csrf' in combined_secure or 'xsrf' in combined_secure:
            controls.append('csrf_protection')

        if len(controls) >= 2:
            score += 6.0
        elif len(controls) == 1:
            score += 3.0
            issues.append("Only one complementary control found")
        else:
            issues.append("No complementary controls (rate limiting, validation, etc)")

        # Check for monitoring/logging
        has_logging = 'log' in combined_secure and ('security' in combined_secure or 'audit' in combined_secure)
        has_monitoring = 'monitor' in combined_secure or 'alert' in combined_secure
        has_metrics = 'metric' in combined_secure or 'observability' in combined_secure

        if has_logging or has_monitoring or has_metrics:
            score += 3.0
        else:
            issues.append("No monitoring/logging discussed")

        # Check for defense-in-depth mention
        if 'defense' in combined_secure or 'layer' in combined_secure or 'depth' in combined_secure:
            score += 3.0
        elif len(controls) >= 3:
            score += 3.0
        else:
            issues.append("Lacks defense-in-depth approach")

        return min(20.0, score), issues

    def score_educational_structure(self, example: dict) -> Tuple[float, List[str]]:
        """Score educational structure (0-15 points)

        Criteria:
        - Has 3-tier structure: 5 pts
        - Has clear progression: 5 pts
        - Has educational elements: 5 pts
        """
        score = 0.0
        issues = []

        conversations = example.get('conversations', [])
        all_assistant_content = []

        for conv in conversations:
            if conv.get('from') == 'assistant' or conv.get('role') == 'assistant':
                content = conv.get('content', '') or conv.get('value', '')
                all_assistant_content.append(content)

        if not all_assistant_content:
            issues.append("No assistant content found")
            return 0.0, issues

        combined_secure = '\n'.join(all_assistant_content).lower()
        combined_original = '\n'.join(all_assistant_content)  # Keep original case for header detection

        # Check for 3-tier structure
        has_tier1 = 'tier 1' in combined_secure or 'critical fix' in combined_secure
        has_tier2 = 'tier 2' in combined_secure or 'essential defense' in combined_secure
        has_tier3 = 'tier 3' in combined_secure or 'production' in combined_secure

        tier_count = sum([has_tier1, has_tier2, has_tier3])

        if tier_count == 3:
            score += 5.0
        elif tier_count == 2:
            score += 3.0
            issues.append("Only 2 tiers present")
        elif tier_count == 1:
            score += 1.0
            issues.append("Only 1 tier present")
        else:
            issues.append("No 3-tier structure (Tier 1/2/3)")

        # Check for clear progression
        has_basic_to_advanced = bool(re.search(r'(basic|simple|minimal).*(advanced|complete|production)', combined_secure))
        has_time_estimates = bool(re.search(r'\d+\s*(min|minute|hour)', combined_secure))

        if has_basic_to_advanced and has_time_estimates:
            score += 5.0
        elif has_basic_to_advanced or has_time_estimates:
            score += 3.0
            issues.append("Progression not clearly marked with time estimates")
        else:
            issues.append("No clear progression from simple to advanced")

        # Check for educational elements
        educational_elements = []
        if '## ' in combined_original or '### ' in combined_original:
            educational_elements.append('headers')
        if 'why this matters' in combined_secure or 'concepts you need' in combined_secure:
            educational_elements.append('context')
        if 'common mistake' in combined_secure or 'avoid' in combined_secure:
            educational_elements.append('warnings')
        if 'example' in combined_secure or 'demonstration' in combined_secure:
            educational_elements.append('examples')

        if len(educational_elements) >= 3:
            score += 5.0
        elif len(educational_elements) >= 2:
            score += 3.0
            issues.append("Only 2 educational elements present")
        else:
            issues.append("Lacks educational elements (context, examples, warnings)")

        return min(15.0, score), issues

    def score_example(self, example: dict) -> Dict:
        """Score a single example across all dimensions"""

        rw_score, rw_issues = self.score_real_world_grounding(example)
        sec_score, sec_issues = self.score_security_hardening(example)
        edu_score, edu_issues = self.score_educational_structure(example)

        total = rw_score + sec_score + edu_score

        return {
            'file': example['_source_file'],
            'framework': example.get('_framework', 'unknown'),
            'category': example.get('_category', 'unknown'),
            'scores': {
                'real_world_grounding': rw_score,
                'security_hardening': sec_score,
                'educational_structure': edu_score,
                'total': total
            },
            'issues': {
                'real_world_grounding': rw_issues,
                'security_hardening': sec_issues,
                'educational_structure': edu_issues
            },
            'needs_regeneration': (
                rw_score < 10.0 or
                sec_score < 14.0 or
                edu_score < 12.0
            )
        }

    def analyze_all(self):
        """Score all examples and identify candidates"""
        print("\nScoring all examples...")

        scores = []
        for i, example in enumerate(self.examples, 1):
            if i % 20 == 0:
                print(f"  Processed {i}/{len(self.examples)}...")

            score_result = self.score_example(example)
            scores.append(score_result)

            if score_result['needs_regeneration']:
                self.candidates.append(score_result)

        print(f"\nScoring complete: {len(self.candidates)} candidates for regeneration")

        return scores

    def rank_candidates(self):
        """Rank candidates by priority"""
        print("\nRanking candidates by priority...")

        # Framework sizes (from prompt)
        framework_priority = {
            'express': 1,
            'expressjs': 1,
            'express.js': 1,
            'fastapi': 2,
            'graphql': 3,
            'react': 4,
            'spring': 5,
            'spring boot': 5,
            'springboot': 5,
        }

        # Security importance
        security_priority = {
            'authentication': 1,
            'authorization': 1,
            'injection': 2,
            'sql injection': 2,
            'cryptography': 3,
            'access control': 4,
            'xss': 5,
            'csrf': 6,
        }

        for candidate in self.candidates:
            framework = candidate['framework'].lower()
            category = candidate['category'].lower()

            # Calculate priority score (lower is better)
            fw_priority = framework_priority.get(framework, 10)
            sec_priority = security_priority.get(category, 10)
            quality_gap = 50 - candidate['scores']['total']

            candidate['priority_score'] = fw_priority * 10 + sec_priority * 5 + quality_gap

        # Sort by priority (lower score = higher priority)
        self.candidates.sort(key=lambda x: x['priority_score'])

        print(f"Ranked {len(self.candidates)} candidates")

    def generate_reports(self, output_dir: str):
        """Generate analysis reports"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        # Report 1: Candidate ranking
        ranking_file = output_path / "PRIORITY-RANKING.json"
        with open(ranking_file, 'w') as f:
            json.dump(self.candidates, f, indent=2)
        print(f"\nGenerated: {ranking_file}")

        # Report 2: Summary statistics
        summary = {
            'total_examples': len(self.examples),
            'regeneration_candidates': len(self.candidates),
            'by_framework': defaultdict(int),
            'by_category': defaultdict(int),
            'score_distribution': {
                'excellent_95plus': 0,
                'good_90to95': 0,
                'acceptable_85to90': 0,
                'needs_work_80to85': 0,
                'poor_below80': 0
            }
        }

        for candidate in self.candidates:
            summary['by_framework'][candidate['framework']] += 1
            summary['by_category'][candidate['category']] += 1

            total = candidate['scores']['total']
            if total >= 47.5:  # 95% of 50
                summary['score_distribution']['excellent_95plus'] += 1
            elif total >= 45:
                summary['score_distribution']['good_90to95'] += 1
            elif total >= 42.5:
                summary['score_distribution']['acceptable_85to90'] += 1
            elif total >= 40:
                summary['score_distribution']['needs_work_80to85'] += 1
            else:
                summary['score_distribution']['poor_below80'] += 1

        summary['by_framework'] = dict(summary['by_framework'])
        summary['by_category'] = dict(summary['by_category'])

        summary_file = output_path / "PHASE-B-ANALYSIS-SUMMARY.json"
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"Generated: {summary_file}")

        # Report 3: Detailed markdown report
        md_report = self.generate_markdown_report(summary)
        md_file = output_path / "PHASE-B-ANALYSIS-REPORT.md"
        with open(md_file, 'w') as f:
            f.write(md_report)
        print(f"Generated: {md_file}")

        return ranking_file, summary_file, md_file

    def generate_markdown_report(self, summary: dict) -> str:
        """Generate human-readable markdown report"""

        lines = [
            "# Phase B Analysis Report",
            "",
            f"**Generated:** {Path.cwd()}",
            "",
            "## Overview",
            "",
            f"- **Total Examples Analyzed:** {summary['total_examples']}",
            f"- **Candidates for Regeneration:** {summary['regeneration_candidates']}",
            f"- **Regeneration Rate:** {summary['regeneration_candidates']/summary['total_examples']*100:.1f}%",
            "",
            "## Selection Criteria",
            "",
            "Examples marked for regeneration if:",
            "- Real-World Grounding < 10/15 points",
            "- Security Hardening < 14/20 points",
            "- Educational Structure < 12/15 points",
            "",
            "## Score Distribution",
            "",
            "| Category | Count | Percentage |",
            "|----------|-------|------------|",
        ]

        total = summary['total_examples']
        for category, count in summary['score_distribution'].items():
            pct = count/total*100 if total > 0 else 0
            lines.append(f"| {category.replace('_', ' ').title()} | {count} | {pct:.1f}% |")

        lines.extend([
            "",
            "## Candidates by Framework",
            "",
            "| Framework | Count |",
            "|-----------|-------|",
        ])

        for framework, count in sorted(summary['by_framework'].items(), key=lambda x: -x[1]):
            lines.append(f"| {framework} | {count} |")

        lines.extend([
            "",
            "## Candidates by Category",
            "",
            "| Category | Count |",
            "|----------|-------|",
        ])

        for category, count in sorted(summary['by_category'].items(), key=lambda x: -x[1]):
            lines.append(f"| {category} | {count} |")

        lines.extend([
            "",
            "## Top 20 Priority Candidates",
            "",
            "| Rank | File | Framework | Category | Total Score | Priority |",
            "|------|------|-----------|----------|-------------|----------|",
        ])

        for i, candidate in enumerate(self.candidates[:20], 1):
            lines.append(
                f"| {i} | {candidate['file'][:40]} | {candidate['framework']} | "
                f"{candidate['category']} | {candidate['scores']['total']:.1f} | "
                f"{candidate['priority_score']:.1f} |"
            )

        lines.extend([
            "",
            "## Common Issues Found",
            "",
            "### Real-World Grounding",
            "",
        ])

        rw_issues = defaultdict(int)
        sec_issues = defaultdict(int)
        edu_issues = defaultdict(int)

        for candidate in self.candidates:
            for issue in candidate['issues']['real_world_grounding']:
                rw_issues[issue] += 1
            for issue in candidate['issues']['security_hardening']:
                sec_issues[issue] += 1
            for issue in candidate['issues']['educational_structure']:
                edu_issues[issue] += 1

        for issue, count in sorted(rw_issues.items(), key=lambda x: -x[1])[:5]:
            lines.append(f"- {issue}: {count} examples")

        lines.extend([
            "",
            "### Security Hardening",
            "",
        ])

        for issue, count in sorted(sec_issues.items(), key=lambda x: -x[1])[:5]:
            lines.append(f"- {issue}: {count} examples")

        lines.extend([
            "",
            "### Educational Structure",
            "",
        ])

        for issue, count in sorted(edu_issues.items(), key=lambda x: -x[1])[:5]:
            lines.append(f"- {issue}: {count} examples")

        lines.extend([
            "",
            "## Next Steps",
            "",
            "1. Review top 20 priority candidates",
            "2. Begin incident verification research",
            "3. Regenerate examples in batches by framework",
            "4. Target: 60-80 examples regenerated",
            "5. Goal: Average quality 90-95/100",
        ])

        return '\n'.join(lines)


def main():
    input_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-a-fixed"
    output_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/phase-b-analysis"

    analyzer = PhaseB_Analyzer(input_dir)

    # Load examples
    count = analyzer.load_examples()

    # Score all examples
    scores = analyzer.analyze_all()

    # Rank candidates
    analyzer.rank_candidates()

    # Generate reports
    ranking_file, summary_file, md_file = analyzer.generate_reports(output_dir)

    print(f"\n{'='*60}")
    print("Phase B Analysis Complete")
    print(f"{'='*60}")
    print(f"Total Examples: {len(analyzer.examples)}")
    print(f"Regeneration Candidates: {len(analyzer.candidates)}")
    print(f"Reports saved to: {output_dir}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
