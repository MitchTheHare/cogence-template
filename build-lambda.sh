#!/bin/bash
set -e

echo "Building Python Lambda function..."

# Navigate to Lambda directory
cd Lambda

# Install dependencies if requirements.txt exists and has packages
if [ -s requirements.txt ]; then
    echo "Installing Python dependencies..."
    pip install -r requirements.txt -t .
else
    echo "No dependencies to install"
fi

echo "Build complete! Lambda code ready at: Lambda/"
