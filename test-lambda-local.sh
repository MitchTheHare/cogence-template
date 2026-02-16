#!/bin/bash
set -e

echo "Testing Python Lambda function locally..."

# Install dependencies if needed
if [ -f Lambda/requirements.txt ] && [ -s Lambda/requirements.txt ]; then
    echo "Installing dependencies..."
    cd Lambda
    pip install -r requirements.txt -t .
    cd ..
fi

# Start local API
echo "Starting local API Gateway..."
echo "API will be available at: http://127.0.0.1:3000"
echo ""
echo "Test endpoints:"
echo "  Health: curl http://127.0.0.1:3000/health"
echo "  Process: curl -X POST http://127.0.0.1:3000/process -H 'Content-Type: application/json' -d '{\"id\":\"123\",\"content\":\"test statement\"}'"
echo ""

sam local start-api --template template.yaml
