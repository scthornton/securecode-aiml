#!/bin/bash
# SecureCode v2.1 Generation Harness - Quick Start Script

set -e

echo "=================================================="
echo "SecureCode v2.1 Generation Harness - Quick Start"
echo "=================================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found. Please install Python 3.9+"
    exit 1
fi

# Check dependencies
echo "Checking dependencies..."
python3 -c "import anthropic" 2>/dev/null || {
    echo "Installing anthropic SDK..."
    pip install anthropic
}

python3 -c "import openai" 2>/dev/null || {
    echo "Installing openai SDK..."
    pip install openai
}

echo "✓ Dependencies OK"
echo ""

# Check API keys
echo "Checking API keys..."
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "ERROR: ANTHROPIC_API_KEY not set"
    echo "Add to ~/.zshrc: export ANTHROPIC_API_KEY=\"your-key\""
    exit 1
fi

if [ -z "$OPENAI_API_KEY" ]; then
    echo "ERROR: OPENAI_API_KEY not set"
    echo "Add to ~/.zshrc: export OPENAI_API_KEY=\"your-key\""
    exit 1
fi

echo "✓ API keys configured"
echo ""

# Create directories
mkdir -p ./outputs/v2-1-examples
mkdir -p ./prompts

echo "Directories created:"
echo "  - ./outputs/v2-1-examples/"
echo "  - ./prompts/"
echo ""

# Estimate costs
echo "Estimating costs..."
python3 scripts/estimate_cost.py
echo ""

# Option to run test
read -p "Run test generation? (1 FastAPI example) [y/n] " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Generating test example..."
    python3 scripts/generate.py \
        --frameworks fastapi \
        --limit-per-framework 1 \
        --output-dir ./outputs/test-example

    echo ""
    echo "Test example generated successfully!"
    echo "Location: ./outputs/test-example/"
    echo ""

    # Validate test example
    echo "Validating test example..."
    python3 scripts/validate.py --input-dir ./outputs/test-example
fi

echo ""
echo "=================================================="
echo "Setup Complete! Ready to generate."
echo "=================================================="
echo ""
echo "Next steps:"
echo "1. Review the generated example (if you ran the test)"
echo "2. When ready to generate full dataset:"
echo "   python3 scripts/generate.py"
echo ""
echo "For detailed instructions, see README.md"
echo ""
