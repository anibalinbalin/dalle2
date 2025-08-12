#!/bin/bash

echo "=== DALL-E 2 Generator Setup ==="
echo

# Check Python version
python_version=$(python3 --version 2>&1 | grep -oE '[0-9]+\.[0-9]+')
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "Error: Python 3.8+ required. Current version: $python_version"
    exit 1
fi

echo "✓ Python version OK: $python_version"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Check for API key
if [ -z "$OPENAI_API_KEY" ]; then
    echo
    echo "⚠️  Warning: OPENAI_API_KEY not found in environment"
    echo "Please set it using one of these methods:"
    echo "  1. Export: export OPENAI_API_KEY='your-key-here'"
    echo "  2. Create .env file with: OPENAI_API_KEY=your-key-here"
    echo
fi

# Create output directory
mkdir -p generated_images
echo "✓ Output directory created: generated_images/"

echo
echo "=== Setup Complete! ==="
echo
echo "To use the generator:"
echo "  1. Activate venv: source venv/bin/activate"
echo "  2. Set your OpenAI API key (see warning above if not set)"
echo "  3. Run: python dalle2_generator.py 'your prompt here'"
echo
echo "Or try the examples:"
echo "  python example_usage.py"
echo
echo "For help:"
echo "  python dalle2_generator.py --help"