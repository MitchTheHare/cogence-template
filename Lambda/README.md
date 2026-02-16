# Statement Processing Lambda (Python)

Python-based AWS Lambda function for processing statements.

## Project Structure

```
Lambda/
├── handler.py          # Main Lambda handler
├── test_handler.py     # Unit tests
├── requirements.txt    # Python dependencies
└── .gitignore         # Git ignore patterns
```

## Local Development

### Run Tests
```bash
cd Lambda
python -m pytest test_handler.py -v
```

Or using unittest:
```bash
cd Lambda
python -m unittest test_handler.py
```

### Test Locally with SAM
```bash
# From project root
./test-lambda-local.sh
```

Then test endpoints:
```bash
# Health check
curl http://127.0.0.1:3000/health

# Process statement
curl -X POST http://127.0.0.1:3000/process \
  -H 'Content-Type: application/json' \
  -d '{"id":"123","content":"test statement"}'
```

## Deployment

### Build
```bash
./build-lambda.sh
```

### Deploy to AWS
```bash
# Deploy to dev environment
./deploy-lambda.sh dev us-east-1

# Deploy to production
./deploy-lambda.sh prod us-east-1
```

## API Endpoints

- `GET /health` - Health check endpoint
- `POST /process` - Process a statement

### Example Request
```json
{
  "id": "statement-123",
  "content": "Process this statement"
}
```

### Example Response
```json
{
  "id": "statement-123",
  "originalContent": "Process this statement",
  "processedContent": "PROCESS THIS STATEMENT",
  "status": "processed",
  "timestamp": 1708099200000
}
```
