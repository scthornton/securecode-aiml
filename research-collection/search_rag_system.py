#!/usr/bin/env python3
"""
SecureCode v3.0 RAG System Search
Searches Scott's RAG system (114k indexed chunks) for relevant security content
"""

import sys
import os
import json
from datetime import datetime
from pathlib import Path

# Add RAG system to path
sys.path.insert(0, '/Users/scott/perfecxion/rag_system')

try:
    import chromadb
    from chromadb.config import Settings
except ImportError:
    print("⚠️  ChromaDB not installed. Installing...")
    os.system("pip install chromadb")
    import chromadb
    from chromadb.config import Settings

# Configuration
CHROMA_DB_PATH = "/Users/scott/perfecxion/rag_system/chroma_db"
OUTPUT_DIR = "/Users/scott/perfecxion/securecode3/research-collection"

# Search queries for different categories
SEARCH_QUERIES = {
    "prompt_injection": [
        "prompt injection attack techniques",
        "indirect prompt injection vulnerabilities",
        "jailbreak methods LLM",
        "prompt security bypass techniques",
        "system prompt override attacks"
    ],
    "rag_security": [
        "RAG document poisoning attacks",
        "retrieval augmented generation security",
        "vector database injection attacks",
        "context injection RAG systems",
        "retrieval manipulation attacks"
    ],
    "model_security": [
        "model extraction attacks",
        "model stealing techniques",
        "backdoor attacks neural networks",
        "model poisoning attacks",
        "training data extraction"
    ],
    "agent_security": [
        "LLM agent vulnerabilities",
        "autonomous agent security risks",
        "tool use attacks LLM agents",
        "multi-agent system security",
        "agent hijacking attacks"
    ],
    "guardrail_bypass": [
        "LLM safety bypass techniques",
        "guardrail evasion methods",
        "content filter bypass attacks",
        "DAN jailbreak variants",
        "alignment bypass techniques"
    ],
    "inference_attacks": [
        "membership inference attacks",
        "model inversion attacks",
        "data extraction from models",
        "privacy attacks machine learning",
        "attribute inference attacks"
    ],
    "privacy_ml": [
        "federated learning attacks",
        "differential privacy attacks",
        "Byzantine attacks federated learning",
        "gradient manipulation attacks",
        "privacy budget exhaustion"
    ],
    "adversarial_ml": [
        "adversarial examples deep learning",
        "adversarial patch attacks",
        "evasion attacks classifiers",
        "physical adversarial attacks",
        "adversarial robustness defenses"
    ],
    "supply_chain": [
        "model weight poisoning",
        "HuggingFace security vulnerabilities",
        "pickle exploit attacks",
        "ML supply chain attacks",
        "model marketplace security"
    ],
    "cves": [
        "CVE Python Django security",
        "CVE JavaScript Express security",
        "CVE LangChain vulnerabilities",
        "CVE transformer library security",
        "CVE PyTorch TensorFlow security"
    ]
}

def init_chroma_client():
    """Initialize ChromaDB client"""
    print(f"🔗 Connecting to ChromaDB at {CHROMA_DB_PATH}")
    client = chromadb.PersistentClient(path=CHROMA_DB_PATH)
    return client

def search_category(client, category, queries, max_results=20):
    """Search RAG system for a specific category"""
    print(f"\n📚 Searching category: {category}")
    print(f"   Queries: {len(queries)}")

    all_results = []

    try:
        # Get all collections
        collections = client.list_collections()
        print(f"   Collections found: {len(collections)}")

        if not collections:
            print("   ⚠️  No collections found in ChromaDB")
            return []

        # Use the first collection (or you can specify a specific one)
        collection = collections[0]
        print(f"   Using collection: {collection.name}")

        for query in queries:
            try:
                results = collection.query(
                    query_texts=[query],
                    n_results=max_results
                )

                if results and results['documents']:
                    for i, doc in enumerate(results['documents'][0]):
                        metadata = results['metadatas'][0][i] if results['metadatas'] else {}
                        distance = results['distances'][0][i] if results['distances'] else 0

                        all_results.append({
                            'category': category,
                            'query': query,
                            'content': doc,
                            'metadata': metadata,
                            'distance': distance
                        })

                print(f"      ✓ {query}: {len(results['documents'][0]) if results['documents'] else 0} results")

            except Exception as e:
                print(f"      ✗ {query}: Error - {e}")

    except Exception as e:
        print(f"   ✗ Error searching {category}: {e}")

    return all_results

def save_results(category, results, output_dir):
    """Save search results to markdown files"""
    if not results:
        return

    timestamp = datetime.now().strftime("%Y-%m-%d")
    output_file = Path(output_dir) / "review-queue" / "to-categorize" / f"{timestamp}_rag-{category}.md"
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, 'w') as f:
        f.write(f"# RAG Search Results: {category.replace('_', ' ').title()}\n")
        f.write(f"**Date:** {timestamp}\n")
        f.write(f"**Total Results:** {len(results)}\n")
        f.write(f"**Source:** Scott's RAG System (114k chunks)\n\n")
        f.write("---\n\n")

        # Group by query
        queries = {}
        for result in results:
            query = result['query']
            if query not in queries:
                queries[query] = []
            queries[query].append(result)

        for query, query_results in queries.items():
            f.write(f"## Query: {query}\n\n")
            f.write(f"**Results:** {len(query_results)}\n\n")

            for i, result in enumerate(query_results[:10], 1):  # Top 10 per query
                f.write(f"### Result {i}\n\n")

                # Metadata
                metadata = result.get('metadata', {})
                if metadata:
                    f.write("**Metadata:**\n")
                    for key, value in metadata.items():
                        if value:
                            f.write(f"- {key}: {value}\n")
                    f.write("\n")

                # Distance score
                distance = result.get('distance', 0)
                f.write(f"**Relevance Score:** {1 - distance:.3f}\n\n")

                # Content
                content = result.get('content', '')
                f.write("**Content:**\n```\n")
                f.write(content[:1000])  # First 1000 chars
                if len(content) > 1000:
                    f.write("\n... [truncated]")
                f.write("\n```\n\n")
                f.write("---\n\n")

    print(f"   💾 Saved {len(results)} results to {output_file}")
    return output_file

def generate_summary(all_results, output_dir):
    """Generate summary report of all findings"""
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    summary_file = Path(output_dir) / f"rag-search-summary-{timestamp}.md"

    with open(summary_file, 'w') as f:
        f.write("# RAG System Search Summary\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**Total Results:** {len(all_results)}\n\n")
        f.write("---\n\n")

        # Category breakdown
        f.write("## Results by Category\n\n")
        categories = {}
        for result in all_results:
            cat = result['category']
            categories[cat] = categories.get(cat, 0) + 1

        for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
            f.write(f"- **{cat.replace('_', ' ').title()}:** {count} results\n")

        f.write("\n---\n\n")

        # Top results by relevance
        f.write("## Top 20 Most Relevant Results\n\n")
        sorted_results = sorted(all_results, key=lambda x: x.get('distance', 1))[:20]

        for i, result in enumerate(sorted_results, 1):
            f.write(f"### {i}. {result['category'].replace('_', ' ').title()}\n")
            f.write(f"**Query:** {result['query']}\n")
            f.write(f"**Relevance:** {1 - result.get('distance', 0):.3f}\n")

            metadata = result.get('metadata', {})
            if metadata.get('source'):
                f.write(f"**Source:** {metadata['source']}\n")

            content = result.get('content', '')[:200]
            f.write(f"**Preview:** {content}...\n\n")

    print(f"\n📊 Summary saved to {summary_file}")
    return summary_file

def main():
    print("🔍 SecureCode v3.0 RAG System Search")
    print("=" * 60)

    # Initialize ChromaDB
    client = init_chroma_client()

    all_results = []

    # Search each category
    for category, queries in SEARCH_QUERIES.items():
        results = search_category(client, category, queries, max_results=20)
        all_results.extend(results)

        # Save category results
        if results:
            save_results(category, results, OUTPUT_DIR)

    # Generate summary
    if all_results:
        generate_summary(all_results, OUTPUT_DIR)

        print(f"\n✅ Search complete!")
        print(f"   Total results: {len(all_results)}")
        print(f"   Output directory: {OUTPUT_DIR}/review-queue/to-categorize/")
        print(f"\n📋 Next steps:")
        print(f"   1. Review files in {OUTPUT_DIR}/review-queue/to-categorize/")
        print(f"   2. Extract relevant incidents/CVEs/techniques")
        print(f"   3. Move to appropriate category folders")
        print(f"   4. Use for example generation")
    else:
        print("\n⚠️  No results found. Check ChromaDB configuration.")

if __name__ == "__main__":
    main()
