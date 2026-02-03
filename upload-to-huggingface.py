#!/usr/bin/env python3
"""
Upload SecureCode v3.0 dataset to HuggingFace
"""

import os
import json
from pathlib import Path
from huggingface_hub import HfApi, login
from huggingface_hub import CommitOperationAdd, create_repo

def upload_securecode_dataset():
    """Upload SecureCode v3.0 to HuggingFace"""

    # Initialize API
    api = HfApi()
    repo_id = "scthornton/securecode3"

    print("=" * 70)
    print("SecureCode v3.0 - HuggingFace Dataset Upload")
    print("=" * 70)
    print()

    # Check authentication
    try:
        user_info = api.whoami()
        print(f"✓ Authenticated as: {user_info['name']}")
    except Exception as e:
        print(f"⚠ Not authenticated. Please run: huggingface-cli login")
        print(f"Error: {e}")
        return False

    print()

    # Create repository if needed
    try:
        print(f"Checking repository: {repo_id}")
        api.repo_info(repo_id=repo_id, repo_type="dataset")
        print(f"✓ Repository exists: {repo_id}")
    except Exception:
        print(f"Creating new dataset repository: {repo_id}")
        try:
            create_repo(
                repo_id=repo_id,
                repo_type="dataset",
                private=False,
                space_sdk=None
            )
            print(f"✓ Created: {repo_id}")
        except Exception as e:
            print(f"✗ Failed to create repo: {e}")
            return False

    print()

    # Prepare files to upload
    examples_dir = Path("completed-examples")
    if not examples_dir.exists():
        print(f"✗ Directory not found: {examples_dir}")
        return False

    jsonl_files = list(examples_dir.glob("*.jsonl"))
    print(f"Found {len(jsonl_files)} example files to upload")
    print()

    if not jsonl_files:
        print("✗ No .jsonl files found in completed-examples/")
        return False

    # Prepare commit operations
    operations = []

    # Add dataset card (README)
    modelcard_path = Path("MODELCARD.md")
    if modelcard_path.exists():
        with open(modelcard_path, "r") as f:
            readme_content = f.read()
        operations.append(
            CommitOperationAdd(
                path_in_repo="README.md",
                path_or_fileobj=modelcard_path
            )
        )
        print(f"✓ Added README.md (from MODELCARD.md)")

    # Add dataset files
    for jsonl_file in sorted(jsonl_files):
        operations.append(
            CommitOperationAdd(
                path_in_repo=f"data/{jsonl_file.name}",
                path_or_fileobj=jsonl_file
            )
        )

    print(f"✓ Prepared {len(operations)} files for upload")
    print()

    # Upload
    print("Uploading to HuggingFace...")
    try:
        commit_info = api.create_commit(
            repo_id=repo_id,
            repo_type="dataset",
            operations=operations,
            commit_message="Add SecureCode v3.0 dataset (200 examples across 10 OWASP LLM categories)"
        )
        print(f"✓ Upload complete!")
        print(f"  Repository: https://huggingface.co/datasets/{repo_id}")
        print(f"  Commit: {commit_info.commit_url}")
        print()
        return True
    except Exception as e:
        print(f"✗ Upload failed: {e}")
        return False

if __name__ == "__main__":
    success = upload_securecode_dataset()
    exit(0 if success else 1)
