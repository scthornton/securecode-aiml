#!/usr/bin/env python3
"""
Phase B Regenerator: Enhance examples with verified incidents, 3-tier structure, and defense-in-depth
"""

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime

class PhaseB_Regenerator:
    def __init__(self, input_dir: str, output_dir: str):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Track incident verification results
        self.incident_verifications = []

    def load_example(self, filename: str) -> dict:
        """Load a single example from Phase A output"""
        file_path = self.input_dir / filename
        with open(file_path, 'r') as f:
            return json.load(f)

    def verify_incident(self, example: dict) -> Dict:
        """
        Verify and enhance real-world incident information

        This is a MANUAL RESEARCH process - this function provides structure
        for recording findings. Actual research must be done by searching:
        - CVE Database (nvd.nist.gov)
        - HackerOne, Bugcrowd
        - Security advisories
        - Academic papers
        """
        context = example.get('context', {})

        incident_record = {
            'example_id': example.get('id'),
            'original_incident': context.get('real_world_incident', ''),
            'original_impact': context.get('impact', ''),
            'original_references': context.get('references', []),
            'original_cve': context.get('cve'),

            # Fields to be filled during research
            'verified_incident': {
                'description': context.get('real_world_incident', ''),  # Enhance with specifics
                'company_name': None,  # Add if found
                'cve_id': context.get('cve'),  # Add CVE if found
                'year': context.get('year'),
                'impact_metrics': {
                    'quantified': context.get('impact', ''),
                    'source': 'Original description',  # Update with actual source
                },
                'verified': False,  # Mark True after research
            },
            'sources': context.get('references', []),
            'research_notes': [],
            'credibility_tier': context.get('grounding_tier', 'T2'),
        }

        return incident_record

    def restructure_secure_implementation(self, original_content: str, framework: str, category: str) -> str:
        """
        Restructure secure implementation into 3-tier format

        Input: Original Turn 3/4 content (secure implementation)
        Output: Restructured with Tier 1/2/3 format
        """

        # Extract code blocks from original
        code_blocks = re.findall(r'```[\w]*\n(.*?)\n```', original_content, re.DOTALL)

        if not code_blocks:
            # No code blocks found, return original
            return original_content

        # Build 3-tier structure
        restructured = []

        restructured.append("## Secure Implementation\n")

        # Tier 1: Critical Fix (5 min)
        restructured.append("### Tier 1: Critical Fix (5 min)\n")
        restructured.append(
            "The primary vulnerability fix addresses the core security issue. "
            "This minimal change prevents the attack while maintaining functionality.\n"
        )

        # Use first code block as Tier 1 (simplified version)
        if len(code_blocks) > 0:
            restructured.append("```" + framework.lower() + "\n")
            restructured.append(code_blocks[0])
            restructured.append("\n```\n")

        restructured.append(
            "\n**What this fixes:** Prevents the primary attack vector by implementing "
            "the essential security control.\n"
        )

        # Tier 2: Essential Defenses (15 min)
        restructured.append("\n### Tier 2: Essential Defenses (15 min)\n")
        restructured.append(
            "Add complementary security controls for defense-in-depth. "
            "These additional layers protect against bypass attempts and related attacks.\n"
        )

        # Add defense-in-depth details based on category
        tier2_defenses = self.generate_tier2_defenses(framework, category)
        restructured.append(tier2_defenses)

        # Tier 3: Production Hardening (30 min)
        restructured.append("\n### Tier 3: Production Hardening (30 min)\n")
        restructured.append(
            "Production-grade implementation includes monitoring, testing, and operational safeguards.\n"
        )

        tier3_content = self.generate_tier3_production(framework, category)
        restructured.append(tier3_content)

        # Complete Example
        restructured.append("\n### Complete Tier 1-3 Example\n")
        restructured.append(
            "Here's the full implementation combining all three tiers:\n\n"
        )

        # Use last code block as complete example (or first if only one)
        if len(code_blocks) > 0:
            restructured.append("```" + framework.lower() + "\n")
            restructured.append(code_blocks[-1])
            restructured.append("\n```\n")

        return ''.join(restructured)

    def generate_tier2_defenses(self, framework: str, category: str) -> str:
        """Generate Tier 2 defense recommendations based on category"""

        defenses = {
            'auth_failures': [
                "**Rate Limiting:** Implement exponential backoff on failed auth attempts",
                "**Token Expiration:** Use short-lived tokens (5-15 min) with refresh mechanism",
                "**Session Invalidation:** Support immediate revocation on logout/compromise",
            ],
            'injection': [
                "**Input Validation:** Whitelist allowed characters and patterns",
                "**Least Privilege:** Use database user with minimal necessary permissions",
                "**Query Logging:** Log all queries for security monitoring and forensics",
            ],
            'crypto_failures': [
                "**Key Rotation:** Implement automated key rotation schedule",
                "**Authenticated Encryption:** Use AEAD modes (GCM, ChaCha20-Poly1305)",
                "**Certificate Validation:** Enforce certificate pinning where applicable",
            ],
            'xss_dangerously_set_inner_html': [
                "**Content Security Policy:** Implement strict CSP headers",
                "**Sanitization Library:** Use DOMPurify or similar trusted library",
                "**Output Encoding:** Context-specific encoding for all user data",
            ],
            'broken_access_control': [
                "**Authorization Checks:** Verify access on every request, not just at entry points",
                "**Deny by Default:** Require explicit permission grants",
                "**Audit Logging:** Log all access decisions for security review",
            ],
        }

        # Get defenses for this category, or use generic
        category_defenses = defenses.get(category, [
            "**Input Validation:** Validate all inputs at trust boundaries",
            "**Error Handling:** Return generic errors, log details server-side",
            "**Security Testing:** Add automated security tests to CI/CD pipeline",
        ])

        output = []
        for defense in category_defenses:
            output.append(f"{defense}\n\n")

        return ''.join(output)

    def generate_tier3_production(self, framework: str, category: str) -> str:
        """Generate Tier 3 production hardening recommendations"""

        content = []

        content.append("**Monitoring and Alerting:**\n")
        content.append("- Track security-relevant events (auth failures, validation errors, anomalies)\n")
        content.append("- Alert on suspicious patterns (threshold breaches, unusual access)\n")
        content.append("- Integrate with SIEM for centralized security monitoring\n\n")

        content.append("**Testing and Validation:**\n")
        content.append("- Add security-specific unit tests verifying attack prevention\n")
        content.append("- Include negative test cases (malicious inputs should fail safely)\n")
        content.append("- Run SAST tools in CI/CD to catch similar issues\n\n")

        content.append("**Deployment Considerations:**\n")
        content.append("- Review security configurations in deployment pipeline\n")
        content.append("- Use secrets management (Vault, AWS Secrets Manager) for credentials\n")
        content.append("- Enable security headers and framework protections\n\n")

        content.append("**Incident Response:**\n")
        content.append("- Document incident response plan for this attack type\n")
        content.append("- Establish runbooks for detection and remediation\n")
        content.append("- Conduct tabletop exercises to practice response\n\n")

        return ''.join(content)

    def enhance_vulnerable_implementation(self, original_content: str) -> str:
        """
        Enhance vulnerable implementation with clearer explanation

        Input: Original Turn 2 content (vulnerable code)
        Output: Enhanced with better structure
        """

        # Structure: Real-World Incident -> Vulnerable Code -> Attack Demo -> Impact

        if "## Real-World Incident" not in original_content:
            # Already has structure, minimal enhancement
            return original_content

        # Content is already structured from Phase A, return as-is
        # (In practice, you would enhance explanations here)
        return original_content

    def regenerate_example(self, filename: str, incident_verification: Optional[Dict] = None) -> Tuple[dict, Dict]:
        """
        Regenerate a single example with enhancements

        Returns: (enhanced_example, metadata)
        """

        # Load original
        example = self.load_example(filename)

        # Extract framework and category
        parts = filename.replace('.jsonl', '').split('-')
        framework = parts[0] if len(parts) > 0 else 'unknown'
        category = parts[1] if len(parts) > 1 else 'unknown'

        # Verify incident (if not provided, create structure for manual research)
        if incident_verification is None:
            incident_verification = self.verify_incident(example)

        # Track verification
        self.incident_verifications.append(incident_verification)

        # Enhance conversations
        conversations = example.get('conversations', [])
        enhanced_conversations = []

        for i, conv in enumerate(conversations):
            turn = conv.get('turn', i + 1)
            from_role = conv.get('from', 'assistant')
            content = conv.get('value', conv.get('content', ''))

            # Turn 1: Keep human question as-is
            if turn == 1 and from_role == 'human':
                enhanced_conversations.append(conv)

            # Turn 2: Enhance vulnerable implementation
            elif turn == 2 and from_role == 'assistant':
                enhanced_content = self.enhance_vulnerable_implementation(content)
                conv_copy = conv.copy()
                if 'value' in conv_copy:
                    conv_copy['value'] = enhanced_content
                else:
                    conv_copy['content'] = enhanced_content
                enhanced_conversations.append(conv_copy)

            # Turn 3: Keep human question as-is
            elif turn == 3 and from_role == 'human':
                enhanced_conversations.append(conv)

            # Turn 4: Restructure with 3-tier format
            elif turn == 4 and from_role == 'assistant':
                # Restructure into Tier 1/2/3 format
                enhanced_content = self.restructure_secure_implementation(content, framework, category)
                conv_copy = conv.copy()
                if 'value' in conv_copy:
                    conv_copy['value'] = enhanced_content
                else:
                    conv_copy['content'] = enhanced_content
                enhanced_conversations.append(conv_copy)

            else:
                # Keep other turns as-is
                enhanced_conversations.append(conv)

        # Update example with enhanced content
        enhanced_example = example.copy()
        enhanced_example['conversations'] = enhanced_conversations

        # Update context with verified incident (if verified)
        if incident_verification and incident_verification.get('verified_incident', {}).get('verified'):
            enhanced_example['context'] = enhanced_example.get('context', {}).copy()
            verified = incident_verification['verified_incident']

            if verified.get('description'):
                enhanced_example['context']['real_world_incident'] = verified['description']
            if verified.get('impact_metrics', {}).get('quantified'):
                enhanced_example['context']['impact'] = verified['impact_metrics']['quantified']
            if verified.get('cve_id'):
                enhanced_example['context']['cve'] = verified['cve_id']
            if verified.get('year'):
                enhanced_example['context']['year'] = verified['year']

        # Update metadata
        enhanced_example['metadata'] = enhanced_example.get('metadata', {}).copy()
        enhanced_example['metadata']['validation_status'] = 'phase_b_regenerated'
        enhanced_example['metadata']['phase_b_enhancements'] = [
            '3-tier_structure_added',
            'defense_in_depth_explicit',
            'production_hardening_added'
        ]
        if incident_verification and incident_verification.get('verified_incident', {}).get('verified'):
            enhanced_example['metadata']['phase_b_enhancements'].append('incident_verified')

        # Create regeneration metadata
        regen_metadata = {
            'filename': filename,
            'framework': framework,
            'category': category,
            'regeneration_date': datetime.now().isoformat(),
            'incident_verified': incident_verification.get('verified_incident', {}).get('verified', False),
            'enhancements_applied': enhanced_example['metadata']['phase_b_enhancements']
        }

        return enhanced_example, regen_metadata

    def save_example(self, example: dict, framework: str, filename: str):
        """Save regenerated example to output directory"""

        # Create framework subdirectory
        framework_dir = self.output_dir / framework
        framework_dir.mkdir(parents=True, exist_ok=True)

        # Save example
        output_file = framework_dir / filename
        with open(output_file, 'w') as f:
            json.dump(example, f, indent=2)

        return output_file

    def save_incident_verifications(self):
        """Save all incident verification records"""

        output_file = self.output_dir / "PHASE-B-INCIDENT-VERIFICATION-REPORT.json"
        with open(output_file, 'w') as f:
            json.dump(self.incident_verifications, f, indent=2)

        return output_file

    def regenerate_batch(self, filenames: List[str], batch_name: str = "batch"):
        """Regenerate a batch of examples"""

        print(f"\n{'='*60}")
        print(f"Phase B Regeneration: {batch_name}")
        print(f"{'='*60}")
        print(f"Examples to regenerate: {len(filenames)}\n")

        results = []

        for i, filename in enumerate(filenames, 1):
            print(f"[{i}/{len(filenames)}] Regenerating: {filename}")

            try:
                # Regenerate example
                enhanced_example, metadata = self.regenerate_example(filename)

                # Save to output
                framework = metadata['framework']
                output_file = self.save_example(enhanced_example, framework, filename)

                metadata['output_file'] = str(output_file)
                metadata['status'] = 'success'
                results.append(metadata)

                print(f"   ✓ Saved to: {output_file}")

            except Exception as e:
                print(f"   ✗ Error: {e}")
                results.append({
                    'filename': filename,
                    'status': 'error',
                    'error': str(e)
                })

        # Save incident verifications
        incident_file = self.save_incident_verifications()
        print(f"\n✓ Incident verifications saved to: {incident_file}")

        # Save batch results
        results_file = self.output_dir / f"{batch_name}-results.json"
        with open(results_file, 'w') as f:
            json.dump(results, f, indent=2)

        print(f"✓ Batch results saved to: {results_file}")

        # Summary
        success_count = sum(1 for r in results if r.get('status') == 'success')
        print(f"\n{'='*60}")
        print(f"Batch Complete: {success_count}/{len(filenames)} successful")
        print(f"{'='*60}\n")

        return results


def main():
    """Main execution: Regenerate Phase B priority examples"""

    input_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-a-fixed"
    output_dir = "/Users/scott/perfecxion/securecode3/generation/outputs/v2-1-phase-b-regenerated"

    regenerator = PhaseB_Regenerator(input_dir, output_dir)

    # Load priority ranking
    ranking_file = "/Users/scott/perfecxion/securecode3/generation/outputs/phase-b-analysis/PRIORITY-RANKING.json"
    with open(ranking_file, 'r') as f:
        candidates = json.load(f)

    # Group by framework for batch processing
    by_framework = {}
    for candidate in candidates:
        fw = candidate['framework']
        if fw not in by_framework:
            by_framework[fw] = []
        by_framework[fw].append(candidate['file'])

    # Print batch plan
    print("\n" + "="*60)
    print("Phase B Regeneration Plan")
    print("="*60)
    print("\nBatches by framework:")
    for fw, files in sorted(by_framework.items(), key=lambda x: -len(x[1])):
        print(f"  {fw}: {len(files)} examples")
    print("="*60)

    # Regenerate top 70 examples (or specify batch)
    import sys
    if len(sys.argv) > 1:
        # Batch mode: regenerate specific framework
        framework = sys.argv[1]
        if framework in by_framework:
            filenames = by_framework[framework]
            regenerator.regenerate_batch(filenames, f"batch-{framework}")
        else:
            print(f"Error: Framework '{framework}' not found")
            print(f"Available frameworks: {', '.join(by_framework.keys())}")
    else:
        # Interactive mode: show options
        print("\nUsage:")
        print(f"  python {sys.argv[0]} <framework>")
        print(f"\nAvailable frameworks:")
        for fw in sorted(by_framework.keys()):
            print(f"  - {fw} ({len(by_framework[fw])} examples)")
        print(f"\nExample: python {sys.argv[0]} fastapi")


if __name__ == "__main__":
    main()
