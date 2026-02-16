#!/bin/bash
set -e

# Configuration
ENVIRONMENT=${1:-dev}
AWS_REGION=${2:-us-east-1}
STACK_NAME="statement-processing-${ENVIRONMENT}"

echo "Deploying Python Lambda function to AWS..."
echo "Environment: $ENVIRONMENT"
echo "Region: $AWS_REGION"
echo "Stack: $STACK_NAME"

# Build the Lambda function
echo "Step 1: Building Python Lambda function..."
./build-lambda.sh

# Validate SAM template
echo "Step 2: Validating SAM template..."
sam validate --template template.yaml

# Deploy using SAM
echo "Step 3: Deploying to AWS..."
sam deploy \
  --template-file template.yaml \
  --stack-name $STACK_NAME \
  --capabilities CAPABILITY_IAM \
  --region $AWS_REGION \
  --parameter-overrides Environment=$ENVIRONMENT \
  --no-fail-on-empty-changeset \
  --resolve-s3

echo "Deployment complete!"
echo "To view the API endpoint, run:"
echo "  aws cloudformation describe-stacks --stack-name $STACK_NAME --query 'Stacks[0].Outputs' --region $AWS_REGION"
