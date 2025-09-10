import json
import logging
import re
from typing import Dict, Any, List
from utils.dynamodb import save_user_profile

logger = logging.getLogger()

def update_profile_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Handle profile creation and updates.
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
        
        # Validate authorization
        if not validate_authorization(event):
            return create_response(401, {
                'error': 'Unauthorized',
                'message': 'Invalid or missing authorization'
            })
        
        # Validate required fields
        user_id = body.get('user_id')
        if not user_id:
            return create_response(400, {
                'error': 'Bad Request',
                'message': 'user_id is required in request body'
            })
        
        # Validate profile data
        validation_errors = validate_profile_data(body)
        if validation_errors:
            return create_response(400, {
                'error': 'Validation Error',
                'message': 'Profile data validation failed',
                'errors': validation_errors
            })
        
        # Prepare profile data
        profile_data = {
            'user_id': user_id,
            'username': body.get('username')
        }
        
        # Add password if provided (store as raw password)
        if 'password' in body:
            profile_data['password'] = body['password']
        
        # Save to database
        saved_profile = save_user_profile(user_id, profile_data)
        
        if saved_profile:
            return create_response(200, {
                'message': 'Profile created successfully',
                'user_id': saved_profile.get('user_id'),
                'username': saved_profile.get('username')
            })
        else:
            return create_response(500, {
                'error': 'Internal Server Error',
                'message': 'Failed to save profile'
            })
        
    except Exception as e:
        logger.error(f"Error in update_profile_handler: {str(e)}")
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
    headers = event.get('headers', {})
    authorization = headers.get('Authorization') or headers.get('authorization')
    token = authorization.replace('Bearer ', '')
    
    # In real implementation, decode JWT and extract user_id
    return f"user_{hash(token) % 10000}"

def validate_profile_data(data: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Validate profile data against required fields and constraints.
    
    Args:
        data: Profile data to validate
        
    Returns:
        List of validation errors
    """
    errors = []
    
    # Username validation
    if not data.get('username'):
        errors.append({
            'field': 'username',
            'message': 'Username is required'
        })
    elif not is_valid_username(data['username']):
        errors.append({
            'field': 'username',
            'message': 'Username must be 3-20 characters, alphanumeric and underscores only'
        })
    
    # Password validation - simplified, just require minimum length
    if not data.get('password'):
        errors.append({
            'field': 'password',
            'message': 'Password is required'
        })
    elif len(data['password']) < 3:
        errors.append({
            'field': 'password',
            'message': 'Password must be at least 3 characters'
        })
    
    # User ID validation
    user_id = data.get('user_id')
    if user_id is not None:
        if not isinstance(user_id, str) or not (user_id.startswith('u_') or user_id.startswith('user_')):
            errors.append({
                'field': 'user_id',
                'message': 'User ID format is invalid'
            })
    
    return errors

def is_valid_username(username: str) -> bool:
    """
    Username validation.
    
    Args:
        username: Username string to validate
        
    Returns:
        True if username is valid, False otherwise
    """
    if not username or len(username) < 3 or len(username) > 20:
        return False
    
    # Allow alphanumeric and underscores only
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return False
    
    return True

def get_user_profile(user_id: str) -> Dict[str, Any]:
    """
    Retrieve user profile from database.
    
    Args:
        user_id: User ID
        
    Returns:
        User profile data or None if not found
    """
    try:
        # TODO: Replace with actual database call (DynamoDB, RDS, etc.)
        # For demo purposes, return mock data
        if user_id:
            return {
                'user_id': 'u_12345',
                'username': 'ivy_user'
            }
        return None
        
    except Exception as e:
        logger.error(f"Error retrieving user profile: {str(e)}")
        return None

def save_user_profile_wrapper(user_id: str, profile_data: Dict[str, Any], is_update: bool) -> Dict[str, Any]:
    """
    Save user profile to database.
    
    Args:
        user_id: User ID
        profile_data: Profile data to save
        is_update: True if updating existing profile, False if creating new
        
    Returns:
        Saved profile data or None if failed
    """
    try:
        # Store password as raw password (no hashing)
        # Use real DynamoDB call
        return save_user_profile(user_id, profile_data)
        
    except Exception as e:
        logger.error(f"Error saving user profile: {str(e)}")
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


