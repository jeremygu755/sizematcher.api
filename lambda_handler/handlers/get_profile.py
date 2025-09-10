import json
import logging
import boto3
from typing import Dict, Any
from botocore.exceptions import ClientError
from utils.dynamodb import get_user_profile as get_user_profile_db

logger = logging.getLogger()

def get_profile_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Handler for GET /api/user/profile endpoint.
    
    Args:
        event: API Gateway event
        context: Lambda context
        
    Returns:
        API Gateway response with user profile data
    """
    try:
        # Validate authorization
        if not validate_authorization(event):
            return create_response(401, {
                'error': 'Unauthorized',
                'message': 'Invalid or missing access token'
            })
        
        # Extract user ID from query parameters first, then from token
        user_id = None
        if event.get('queryStringParameters') and event['queryStringParameters'].get('user_id'):
            user_id = event['queryStringParameters']['user_id']
        else:
            # Extract user ID from token (in real implementation, decode JWT)
            user_id = extract_user_id_from_token(event)
        
        # Get profile from database
        profile = get_user_profile(user_id)
        
        if not profile:
            return create_response(404, {
                'error': 'Not Found',
                'message': 'User profile not found'
            })
        
        return create_response(200, profile)
        
    except Exception as e:
        logger.error(f"Error in get_profile_handler: {str(e)}")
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

def extract_user_id_from_token(event: Dict[str, Any]) -> str:
    """
    Extract user ID from the authorization token.
    
    Args:
        event: API Gateway event
        
    Returns:
        User ID string
    """
    # TODO: Implement proper JWT token decoding
    # For now, return a mock user ID
    headers = event.get('headers', {})
    authorization = headers.get('Authorization') or headers.get('authorization')
    
    if not authorization:
        # Return a default user ID if no authorization header
        return "u_default_user"
    
    if authorization.startswith('Bearer '):
        token = authorization.replace('Bearer ', '')
    else:
        token = authorization
    
    # In real implementation, decode JWT and extract user_id
    # For demo purposes, use token as user_id
    return f"user_{hash(token) % 10000}"

def get_user_profile(user_id: str) -> Dict[str, Any]:
    """
    Retrieve user profile from database.
    
    Args:
        user_id: User ID
        
    Returns:
        User profile data or None if not found
    """
    try:
        # Use real DynamoDB call
        return get_user_profile_db(user_id)
        
    except Exception as e:
        logger.error(f"Error retrieving user profile: {str(e)}")
        return None

def get_user_build(user_id: str) -> Dict[str, Any]:
    """
    Retrieve user build information from database.
    
    Args:
        user_id: User ID
        
    Returns:
        User build data or None if not found
    """
    try:
        # TODO: Replace with actual database call (DynamoDB, RDS, etc.)
        # For demo purposes, return mock data
        if user_id:
            return {
                'user_id': 'u_12345',
                'build': {
                    'description': 'Athletic build with broad shoulders',
                    'height': 175,
                    'weight': 70
                }
            }
        return None
        
    except Exception as e:
        logger.error(f"Error retrieving user build: {str(e)}")
        return None

def get_user_fithistory(user_id: str) -> Dict[str, Any]:
    """
    Retrieve user fit history from database.
    
    Args:
        user_id: User ID
        
    Returns:
        User fit history data or None if not found
    """
    try:
        # TODO: Replace with actual database call (DynamoDB, RDS, etc.)
        # For demo purposes, return mock data
        if user_id:
            return {
                'user_id': 'u_12345',
                'fit_preference': 'fitted',
                'purchases': [
                    {
                        'product_id': 'p_001',
                        'clothing_type': 't-shirt',
                        'brand': 'Nike'
                    }
                ]
            }
        return None
        
    except Exception as e:
        logger.error(f"Error retrieving user fit history: {str(e)}")
        return None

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
