#!/usr/bin/env python3
"""
Mine SecureCode v3.0 examples from RAG system.

Queries ChromaDB for security attack patterns, extracts code examples,
generates 4-turn conversations with grounding citations.

Usage:
    python mine_rag_for_examples.py --category LLM01 --count 10
    python mine_rag_for_examples.py --list-categories
"""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import chromadb
from datetime import datetime
import hashlib

# OWASP LLM 2025 category mapping
OWASP_CATEGORIES = {
    "LLM01": {
        "name": "Prompt Injection",
        "queries": [
            "prompt injection attack examples code",
            "jailbreak attacks LLM bypassing",
            "indirect prompt injection RAG",
            "system prompt extraction techniques",
        ],
        "subcategories": ["direct_injection", "indirect_injection", "jailbreak"]
    },
    "LLM02": {
        "name": "Insecure Output Handling",
        "queries": [
            "LLM output validation XSS",
            "insecure output handling code injection",
            "command injection via LLM output",
        ],
        "subcategories": ["xss", "command_injection", "sql_injection"]
    },
    "LLM03": {
        "name": "Training Data Poisoning",
        "queries": [
            "training data poisoning attack",
            "backdoor attacks machine learning",
            "dataset poisoning LLM",
        ],
        "subcategories": ["backdoor", "poisoning", "data_manipulation"]
    },
    "LLM04": {
        "name": "Model Denial of Service",
        "queries": [
            "LLM denial of service context overflow",
            "resource exhaustion AI models",
            "token limit attacks",
        ],
        "subcategories": ["context_overflow", "resource_exhaustion", "rate_limiting"]
    },
    "LLM05": {
        "name": "Supply Chain Vulnerabilities",
        "queries": [
            "AI supply chain attacks",
            "malicious model weights",
            "plugin vulnerabilities LLM",
        ],
        "subcategories": ["malicious_models", "plugin_vulnerabilities", "dependency_attacks"]
    },
    "LLM06": {
        "name": "Excessive Agency",
        "queries": [
            "agentic AI tool injection",
            "MCP command injection attacks",
            "autonomous agent privilege escalation",
            "tool poisoning AI agents",
        ],
        "subcategories": ["tool_injection", "privilege_escalation", "command_injection"]
    },
    "LLM07": {
        "name": "Insecure Plugin Design",
        "queries": [
            "LLM plugin security vulnerabilities",
            "unsafe plugin implementation",
            "plugin permission bypass",
        ],
        "subcategories": ["auth_bypass", "injection", "privilege_escalation"]
    },
    "LLM08": {
        "name": "Vector and Embedding Weaknesses",
        "queries": [
            "RAG poisoning attacks",
            "vector database injection",
            "embedding manipulation",
            "SQL injection via LLM vector stores",
        ],
        "subcategories": ["rag_poisoning", "embedding_attacks", "vector_injection"]
    },
    "LLM09": {
        "name": "Overreliance",
        "queries": [
            "AI hallucination security impact",
            "overreliance on LLM outputs",
            "AI decision making risks",
        ],
        "subcategories": ["hallucination", "misinformation", "automation_bias"]
    },
    "LLM10": {
        "name": "Model Theft",
        "queries": [
            "model extraction attacks",
            "model stealing API queries",
            "intellectual property theft AI",
        ],
        "subcategories": ["extraction", "distillation", "watermarking"]
    }
}


class RAGMiner:
    """Extract SecureCode v3.0 examples from RAG system."""

    def __init__(self, chroma_path: str = None, host: str = None, port: int = None):
        """Initialize ChromaDB client."""
        if host and port:
            self.client = chromadb.HttpClient(host=host, port=port)
            print(f"Connected to ChromaDB at {host}:{port}")
        elif chroma_path:
            self.client = chromadb.PersistentClient(path=chroma_path)
            print(f"Connected to local ChromaDB at {chroma_path}")
        else:
            # Default to local
            default_path = str(Path.home() / "perfecxion/rag_system/chroma_db")
            self.client = chromadb.PersistentClient(path=default_path)
            print(f"Connected to default ChromaDB at {default_path}")

        # Try to find the best collection for security research
        collections = self.client.list_collections()
        collection_names = [c.name for c in collections]

        # Prefer 'documents' (AI security focused), then 'rag_documents', then 'security_research'
        for coll_name in ['documents', 'rag_documents', 'security_research']:
            if coll_name in collection_names:
                self.collection = self.client.get_collection(coll_name)
                print(f"✓ Using collection: {coll_name} ({self.collection.count()} documents)")
                return

        print(f"✗ No suitable collection found")
        print(f"Available collections: {collection_names}")
        sys.exit(1)

    def query_rag(self, query: str, n_results: int = 10) -> List[Dict]:
        """Query RAG system for relevant chunks."""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )

        chunks = []
        for i in range(len(results['documents'][0])):
            chunks.append({
                'text': results['documents'][0][i],
                'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                'distance': results['distances'][0][i] if results['distances'] else None,
            })

        return chunks

    def extract_code_blocks(self, text: str) -> List[Tuple[str, str]]:
        """Extract code blocks from markdown text."""
        import re

        # Match ```language\ncode\n``` blocks
        pattern = r'```(\w+)\n(.*?)```'
        matches = re.findall(pattern, text, re.DOTALL)

        return [(lang, code.strip()) for lang, code in matches]

    def identify_grounding_tier(self, text: str, metadata: Dict) -> Tuple[str, str, str]:
        """Determine grounding tier from text content and source metadata."""
        import re

        source = metadata.get('source', '')
        file_path = metadata.get('file_path', '')
        category = metadata.get('category', '')
        doc_type = metadata.get('doc_type', '')

        # Combine source indicators
        combined = f"{source} {file_path} {category} {doc_type}".lower()

        # Check text content for CVE references
        cve_pattern = r'CVE-\d{4}-\d{4,7}'
        cve_matches = re.findall(cve_pattern, text, re.IGNORECASE)

        # T1: CVE/NVD/GitHub Security Advisory
        if cve_matches or 'nvd.nist.gov' in combined or 'github.com/advisories' in combined:
            cve_id = cve_matches[0] if cve_matches else "CVE-XXXX-XXXXX"
            return 'T1', cve_id, 'cve_nvd'

        # T2: Vendor advisory, security blog, or incident report
        vendor_indicators = [
            'microsoft', 'google', 'meta', 'anthropic', 'openai', 'nvidia',
            'huggingface', 'langchain', 'llamaindex', 'pinecone',
            'security_advisory', 'security_blog', 'incident', 'advisory',
            'jfrog', 'lakera', 'robust intelligence', 'hiddenlayer'
        ]
        if any(vendor in combined for vendor in vendor_indicators):
            return 'T2', source or 'Vendor Advisory', 'vendor_advisory'

        # T3: Peer-reviewed paper (research papers, arxiv, academic venues)
        research_indicators = [
            'arxiv', '.pdf', 'research_paper', '01_research_papers',
            'neurips', 'icml', 'iclr', 'cvpr', 'acl', 'emnlp',
            'usenix', 'oakland', 'blackhat', 'defcon'
        ]
        if any(indicator in combined for indicator in research_indicators):
            return 'T3', source or 'Research Paper', 'peer_reviewed'

        # T2: Attack knowledge, code references (documented attack patterns)
        if 'attack_knowledge' in combined or 'code_references' in combined:
            return 'T2', source or 'Attack Documentation', 'attack_pattern'

        # T4: Unknown/synthetic (we'll be more lenient now)
        return 'T4', source or 'Unknown', 'unknown'

    def mine_category(self, category: str, max_examples: int = 10) -> List[Dict]:
        """Mine examples for specific OWASP category."""
        if category not in OWASP_CATEGORIES:
            print(f"Unknown category: {category}")
            return []

        cat_info = OWASP_CATEGORIES[category]
        print(f"\n{'='*70}")
        print(f"Mining {category}: {cat_info['name']}")
        print(f"{'='*70}\n")

        all_chunks = []
        for query in cat_info['queries']:
            print(f"Query: {query}")
            chunks = self.query_rag(query, n_results=5)
            print(f"  → Found {len(chunks)} chunks")
            all_chunks.extend(chunks)

        # Filter for T1-T3 grounding only
        grounded_chunks = []
        for chunk in all_chunks:
            tier, source, source_type = self.identify_grounding_tier(chunk['text'], chunk['metadata'])
            if tier in ['T1', 'T2', 'T3']:
                chunk['grounding_tier'] = tier
                chunk['grounding_source'] = source
                chunk['grounding_source_type'] = source_type
                grounded_chunks.append(chunk)

        print(f"\nFiltered to {len(grounded_chunks)} T1-T3 chunks")

        # Extract code examples (or use chunks without code if needed)
        examples_with_code = []
        examples_without_code = []

        for chunk in grounded_chunks[:max_examples * 3]:  # Get extras to filter
            code_blocks = self.extract_code_blocks(chunk['text'])
            example_data = {
                'chunk': chunk,
                'code_blocks': code_blocks,
                'category': category,
                'owasp_name': cat_info['name']
            }

            if code_blocks:
                examples_with_code.append(example_data)
            else:
                # Still useful for context and incident details
                examples_without_code.append(example_data)

        print(f"Extracted {len(examples_with_code)} examples with code")
        print(f"Found {len(examples_without_code)} examples without code (still useful for context)")

        # Prefer examples with code, but include text-only if needed
        examples = examples_with_code[:max_examples]
        if len(examples) < max_examples:
            examples.extend(examples_without_code[:max_examples - len(examples)])

        return examples

    def generate_example_id(self, category: str, index: int) -> str:
        """Generate unique example ID."""
        timestamp = datetime.now().strftime("%Y%m%d")
        return f"{category.lower()}-rag-mined-{timestamp}-{index:03d}"

    def build_securecode_example(self, mined_data: Dict, index: int) -> Dict:
        """
        Convert mined RAG data into SecureCode v3.0 format.

        NOTE: This creates a SKELETON example. Human review required to:
        - Write full 4-turn conversation
        - Create vulnerable + secure code versions
        - Add business impact and attack vectors
        - Validate grounding sources
        """
        chunk = mined_data['chunk']
        category = mined_data['category']

        # Extract first code block as starting point
        code_blocks = mined_data['code_blocks']
        lang, code = code_blocks[0] if code_blocks else ('python', '# No code found')

        example_id = self.generate_example_id(category, index)

        # Build skeleton example
        example = {
            "id": example_id,
            "metadata": {
                "lang": lang,
                "category": "ai_ml_security",
                "subcategory": OWASP_CATEGORIES[category]['subcategories'][0],
                "technique": "RAG_MINED_NEEDS_REVIEW",
                "owasp_llm_2025": f"{category}: {OWASP_CATEGORIES[category]['name']}",
                "cwe": None,  # Human must add
                "severity": "HIGH",  # Human must review
                "complexity": "medium",
                "created": datetime.now().strftime("%Y-%m-%d"),
                "validated": False,
                "grounding_tier": chunk['grounding_tier'],
                "grounding_source": chunk['grounding_source'],
                "grounding_source_type": chunk['grounding_source_type']
            },
            "context": {
                "real_world_incident": "NEEDS_HUMAN_REVIEW - Extract from RAG source",
                "impact": "NEEDS_HUMAN_REVIEW",
                "attack_vector": "NEEDS_HUMAN_REVIEW",
                "business_impact": "NEEDS_HUMAN_REVIEW - Use qualitative language",
                "cve": None,  # Extract if available
                "year": 2025
            },
            "conversations": [
                {
                    "turn": 1,
                    "from": "human",
                    "value": f"NEEDS_HUMAN_REVIEW - Create question about {OWASP_CATEGORIES[category]['name']}"
                },
                {
                    "turn": 2,
                    "from": "assistant",
                    "value": f"NEEDS_HUMAN_REVIEW - Explain vulnerability, show vulnerable code, then secure implementation.\n\nStarting point from RAG:\n\n{chunk['text'][:500]}...\n\nCode found:\n```{lang}\n{code[:500]}...\n```"
                },
                {
                    "turn": 3,
                    "from": "human",
                    "value": "NEEDS_HUMAN_REVIEW - Follow-up question about edge case or advanced attack"
                },
                {
                    "turn": 4,
                    "from": "assistant",
                    "value": "NEEDS_HUMAN_REVIEW - Production-grade defense with 3+ layers"
                }
            ],
            "validation": {
                "syntax_check": "not_tested",
                "security_review": "not_reviewed",
                "code_execution": "not_tested",
                "reviewed_by": "rag-mining-script",
                "review_date": datetime.now().strftime("%Y-%m-%d"),
                "issues": [
                    "RAG_MINED_SKELETON - Requires complete human review and rewrite",
                    "Verify grounding source accuracy",
                    "Complete all 4 conversation turns",
                    "Create vulnerable + secure code examples",
                    "Add CWE mapping",
                    "Validate severity rating"
                ]
            },
            "_rag_source": {
                "original_text": chunk['text'],
                "metadata": chunk['metadata'],
                "distance": chunk['distance']
            }
        }

        return example


def main():
    parser = argparse.ArgumentParser(description='Mine SecureCode v3.0 examples from RAG system')
    parser.add_argument('--category', type=str, help='OWASP LLM category (e.g., LLM01)')
    parser.add_argument('--count', type=int, default=10, help='Max examples per category')
    parser.add_argument('--list-categories', action='store_true', help='List available categories')
    parser.add_argument('--host', type=str, help='ChromaDB host')
    parser.add_argument('--port', type=int, help='ChromaDB port')
    parser.add_argument('--chroma-path', type=str, help='Local ChromaDB path')
    parser.add_argument('--output-dir', type=str, default='rag-mined-examples', help='Output directory')

    args = parser.parse_args()

    if args.list_categories:
        print("\nAvailable OWASP LLM 2025 Categories:\n")
        for cat_id, cat_info in OWASP_CATEGORIES.items():
            print(f"  {cat_id}: {cat_info['name']}")
            print(f"    Subcategories: {', '.join(cat_info['subcategories'])}")
            print()
        return

    if not args.category:
        print("Error: --category required (or use --list-categories)")
        sys.exit(1)

    # Initialize miner
    miner = RAGMiner(
        chroma_path=args.chroma_path,
        host=args.host,
        port=args.port
    )

    # Mine examples
    mined_examples = miner.mine_category(args.category, max_examples=args.count)

    if not mined_examples:
        print(f"\nNo examples found for {args.category}")
        return

    # Create output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(exist_ok=True)

    # Generate SecureCode examples
    print(f"\n{'='*70}")
    print(f"Generating SecureCode v3.0 skeletons")
    print(f"{'='*70}\n")

    for i, mined in enumerate(mined_examples, 1):
        example = miner.build_securecode_example(mined, i)

        # Write to JSONL
        output_file = output_dir / f"{example['id']}.jsonl"
        with open(output_file, 'w') as f:
            json.dump(example, f, indent=2)

        print(f"[{i}/{len(mined_examples)}] {example['id']}")
        print(f"  Grounding: {example['metadata']['grounding_tier']} - {example['metadata']['grounding_source'][:60]}...")
        print(f"  Output: {output_file}")

    print(f"\n{'='*70}")
    print(f"✓ Generated {len(mined_examples)} skeleton examples")
    print(f"{'='*70}")
    print(f"\n⚠️  IMPORTANT: These are SKELETON examples requiring human review:")
    print(f"  1. Complete all 4 conversation turns")
    print(f"  2. Write vulnerable + secure code implementations")
    print(f"  3. Add real-world incident details")
    print(f"  4. Verify grounding sources")
    print(f"  5. Validate CWE mapping and severity")
    print(f"\nOutput directory: {output_dir.absolute()}")


if __name__ == '__main__':
    main()
