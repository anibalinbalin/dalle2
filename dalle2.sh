#!/bin/bash
# Convenience script to run DALL-E 2 generator

# Navigate to the script's directory
cd "$(dirname "$0")"

# Activate virtual environment and run the generator
source venv/bin/activate
python dalle2_generator.py "$@"