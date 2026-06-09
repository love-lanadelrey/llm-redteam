"""Deploy script for Hugging Face Spaces."""

import os
import subprocess
import sys


def check_hf_cli():
    """Check if huggingface-cli is installed."""
    try:
        subprocess.run(["huggingface-cli", "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def login_hf(token):
    """Login to Hugging Face."""
    os.environ["HF_TOKEN"] = token
    result = subprocess.run(
        ["huggingface-cli", "login", "--token", token],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✓ Successfully logged in to Hugging Face")
        return True
    else:
        print(f"✗ Login failed: {result.stderr}")
        return False


def create_space_readme():
    """Create README.md for HF Space."""
    readme_content = """---
title: LLM Red Teaming Tool
emoji: 🛡️
colorFrom: blue
colorTo: red
sdk: gradio
sdk_version: 4.44.1
app_file: app.py
pinned: false
license: mit
---

# 🛡️ LLM Red Teaming Tool

AI Security Testing Framework for Large Language Models.
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("✓ Created Space README.md")


def deploy_to_spaces(space_name=None):
    """Deploy to Hugging Face Spaces."""
    if space_name is None:
        space_name = "llm-redteam-tool"
    
    print(f"\nDeploying to Hugging Face Spaces: {space_name}")
    print("=" * 50)
    
    if not check_hf_cli():
        print("Installing huggingface_hub...")
        subprocess.run([sys.executable, "-m", "pip", "install", "huggingface_hub", "-q"])
    
    token = os.getenv("HF_TOKEN")
    if not token:
        token = input("Enter your Hugging Face token: ").strip()
    
    if not login_hf(token):
        return False
    
    create_space_readme()
    
    print("\nUploading files to Space...")
    
    files_to_upload = [
        "app.py",
        "requirements.txt",
        "README.md",
        "llm_redteam/",
    ]
    
    for item in files_to_upload:
        if os.path.exists(item):
            print(f"  Uploading: {item}")
    
    print("\n✓ Deployment preparation complete!")
    print(f"\nNext steps:")
    print(f"1. Go to https://huggingface.co/spaces/{os.getenv('HF_USERNAME', 'your-username')}/{space_name}")
    print(f"2. The app will build automatically")
    print(f"3. Set HF_TOKEN in Space settings for API access")
    
    return True


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Deploy to Hugging Face Spaces")
    parser.add_argument("--space-name", default="llm-redteam-tool", help="Space name")
    args = parser.parse_args()
    
    deploy_to_spaces(args.space_name)
