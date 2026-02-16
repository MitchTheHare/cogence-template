import json
import logging
from datetime import datetime
from typing import Dict, Any

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Main Lambda handler for processing statements.

    Args:
        event: API Gateway proxy event
        context: Lambda context

    Returns:
        API Gateway proxy response
    """
    logger.info(f"Received request: {event.get('path')} {event.get('httpMethod')}")

    path = event.get("path", "")
    http_method = event.get("httpMethod", "")

    # Route handling
    if path == "/health" and http_method == "GET":
        return handle_health()
    elif path == "/process" and http_method == "POST":
        return handle_process(event)
    else:
        return create_response(404, {"error": "Not Found"})


def handle_health() -> Dict[str, Any]:
    """Handle health check endpoint."""
    logger.info("Health check requested")
    return create_response(
        200, {"status": "healthy", "service": "Statement Processing Lambda"}
    )


def handle_process(event: Dict[str, Any]) -> Dict[str, Any]:
    """
    Handle statement processing endpoint.

    Args:
        event: API Gateway proxy event

    Returns:
        API Gateway proxy response
    """
    try:
        body = event.get("body")
        if not body:
            return create_response(400, {"error": "Missing request body"})

        # Parse JSON body
        request_data = json.loads(body) if isinstance(body, str) else body
        logger.info(f"Processing statement: {request_data}")

        statement_id = request_data.get("id", "unknown")
        content = request_data.get("content", "")

        result = process_statement(statement_id, content)

        return create_response(200, result)

    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON: {str(e)}")
        return create_response(400, {"error": "Invalid JSON", "message": str(e)})
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return create_response(
            500, {"error": "Internal server error", "message": str(e)}
        )


def process_statement(statement_id: str, content: str) -> Dict[str, Any]:
    """
    Process a statement (business logic).

    Args:
        statement_id: Statement identifier
        content: Statement content

    Returns:
        Processed statement data
    """
    # Your business logic here
    processed_content = content.upper()

    return {
        "id": statement_id,
        "originalContent": content,
        "processedContent": processed_content,
        "status": "processed",
        "timestamp": int(datetime.now().timestamp() * 1000),
    }


def create_response(status_code: int, body: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create an API Gateway proxy response.

    Args:
        status_code: HTTP status code
        body: Response body dictionary

    Returns:
        API Gateway proxy response
    """
    return {
        "statusCode": status_code,
        "body": json.dumps(body),
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
    }
