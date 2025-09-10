import json
import logging
from typing import Dict, Any
from utils.dynamodb import find_user_by_username, user_exists_by_username

logger = logging.getLogger()

def check_user_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Handler for GET /api/user/check endpoint.
    Check if a user exists by username - used by frontend for validation.
    
    Args:
        event: API Gateway event
        context: Lambda context
        
    Returns:
        API Gateway response with user existence status
    """
    try:
        # Validate authorization
        if not validate_authorization(event):
            return create_response(401, {
                'error': 'Unauthorized',
                'message': 'Invalid or missing authorization token'
            })
        
        # Extract username from query parameters
        query_params = event.get('queryStringParameters', {})
        username = query_params.get('username')
        
        if not username:
            return create_response(400, {
                'error': 'Bad Request',
                'message': 'username parameter is required'
            })
        
        # Check if user exists
        exists = user_exists_by_username(username)
        
        # Get additional user info if user exists
        user_info = None
        if exists:
            user_data = find_user_by_username(username)
            user_info = {
                'user_id': user_data.get('user_id'),
                'username': user_data.get('username')
            }
        
        return create_response(200, {
            'username': username,
            'exists': exists,
            'available': not exists,  # Frontend-friendly: true if username is available
            'user': user_info  # Only included if user exists
        })
        
    except Exception as e:
        logger.error(f"Error in check_user_handler: {str(e)}")
        return create_response(500, {
            'error': 'Internal Server Error',
            'message': 'An unexpected error occurred'
        })

def validate_authorization(event: Dict[str, Any]) -> bool:
    """
    Validate the API key or Authorization header.
    
    Args:
        event: API Gateway event
        
    Returns:
        True if authorization is valid, False otherwise
    """
    headers = event.get('headers', {})
    
    # Check for API key first
    api_key = headers.get('x-api-key') or headers.get('X-API-Key')
    if api_key:
        # TODO: Validate API key against allowed keys
        return len(api_key) > 0
    
    # Fallback to Bearer token
    authorization = headers.get('Authorization') or headers.get('authorization')
    if authorization and authorization.startswith('Bearer '):
        # TODO: Implement proper JWT token validation
        token = authorization.replace('Bearer ', '')
        return len(token) > 0
    
    return False

def create_response(status_code: int, body: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create a standardized API Gateway response.
    
    Args:
        status_code: HTTP status code
        body: Response body
        
    Returns:
        API Gateway response format
    """
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type,Authorization',
            'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS'
        },
        'body': json.dumps(body)
    }



