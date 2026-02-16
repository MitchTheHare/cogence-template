import unittest
import json
from handler import lambda_handler, process_statement


class TestLambdaHandler(unittest.TestCase):

    def test_health_endpoint(self):
        """Test health check endpoint."""
        event = {"path": "/health", "httpMethod": "GET"}
        response = lambda_handler(event, None)

        self.assertEqual(response["statusCode"], 200)
        body = json.loads(response["body"])
        self.assertEqual(body["status"], "healthy")

    def test_process_endpoint(self):
        """Test statement processing endpoint."""
        event = {
            "path": "/process",
            "httpMethod": "POST",
            "body": json.dumps({"id": "123", "content": "test statement"}),
        }
        response = lambda_handler(event, None)

        self.assertEqual(response["statusCode"], 200)
        body = json.loads(response["body"])
        self.assertEqual(body["id"], "123")
        self.assertEqual(body["processedContent"], "TEST STATEMENT")

    def test_process_statement(self):
        """Test statement processing logic."""
        result = process_statement("test-id", "hello world")

        self.assertEqual(result["id"], "test-id")
        self.assertEqual(result["originalContent"], "hello world")
        self.assertEqual(result["processedContent"], "HELLO WORLD")
        self.assertEqual(result["status"], "processed")

    def test_not_found(self):
        """Test 404 response for unknown endpoints."""
        event = {"path": "/unknown", "httpMethod": "GET"}
        response = lambda_handler(event, None)

        self.assertEqual(response["statusCode"], 404)


if __name__ == "__main__":
    unittest.main()
