import json
import logging
from typing import Dict, Any
from utils.dynamodb import find_user_by_username

logger = logging.getLogger()

def auth_login_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Login handler - authenticate user with username and password against DynamoDB.
    """
    try:
        # Parse request body
        try:
            body = json.loads(event.get('body', '{}'))
        except json.JSONDecodeError:
            return create_response(400, {
                'error': 'Bad Request',
                'message': 'Invalid JSON in request body'
            })
        
        # Extract credentials
        username = body.get('username')
        password = body.get('password')
        
        logger.info(f"Login attempt for username: {username}")
        
        if not username or not password:
            return create_response(400, {
                'error': 'Bad Request',
                'message': 'username and password are required'
            })
        
        # Look up user in DynamoDB
        user = find_user_by_username(username)
        
        if not user:
            logger.warning(f"User not found: {username}")
            return create_response(401, {
                'error': 'Authentication Failed',
                'message': 'Invalid username or password'
            })
        
        logger.info(f"User found: {user.get('username')}, user_id: {user.get('user_id')}")
        
        # Verify password against stored password
        stored_password = user.get('password')
        if not stored_password:
            logger.warning(f"No password found for user: {username}")
            return create_response(401, {
                'error': 'Authentication Failed',
                'message': 'Invalid username or password'
            })
        
        logger.info(f"Stored password: {stored_password}")
        
        # Compare password directly
        if password == stored_password:
            logger.info(f"Password match successful for user: {username}")
            return create_response(200, {
                'message': 'Login successful',
                'user': {
                    'user_id': user.get('user_id'),
                    'username': user.get('username')
                }
            })
        else:
            logger.warning(f"Password mismatch for user: {username}")
            return create_response(401, {
                'error': 'Authentication Failed',
                'message': 'Invalid username or password'
            })
        
    except Exception as e:
        logger.error(f"Error in auth_login_handler: {str(e)}")
        return create_response(500, {
            'error': 'Internal Server Error',
            'message': 'An unexpected error occurred'
        })


def create_response(status_code: int, body: Dict[str, Any]) -> Dict[str, Any]:
    """
    Create a standardized API Gateway response.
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
