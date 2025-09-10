import json
import logging
import re
from typing import Dict, Any, List
from utils.dynamodb import get_user_build as get_user_build_db, save_user_build as save_user_build_db

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def is_valid_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_build_data(data: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Validate build data against required fields and constraints.
    
    Args:
        data: Build data to validate
        
    Returns:
        List of validation errors
    """
    errors = []
    
    # User ID validation
    user_id = data.get('user_id')
    if user_id is not None:
        if not isinstance(user_id, str) or not (user_id.startswith('u_') or user_id.startswith('user_')):
            errors.append({
                'field': 'user_id',
                'message': 'User ID format is invalid'
            })
    
    # Build validation
    build = data.get('build')
    if build is not None:
        if not isinstance(build, dict):
            errors.append({
                'field': 'build',
                'message': 'Build must be an object'
            })
        else:
            # Height validation
            height = build.get('height')
            if height is not None:
                if not isinstance(height, (int, float)) or height <= 0:
                    errors.append({
                        'field': 'build.height',
                        'message': 'Height must be a positive number'
                    })
            
            # Weight validation
            weight = build.get('weight')
            if weight is not None:
                if not isinstance(weight, (int, float)) or weight <= 0:
                    errors.append({
                        'field': 'build.weight',
                        'message': 'Weight must be a positive number'
                    })
    
    return errors

def save_user_build(user_id: str, build_data: Dict[str, Any], is_update: bool) -> Dict[str, Any]:
    """
    Save user build data to database.
    
    Args:
        user_id: User ID
        build_data: Build data to save
        is_update: True if updating existing build, False if creating new
        
    Returns:
        Saved build data or None if failed
    """
    try:
        # TODO: Replace with actual database call (DynamoDB, RDS, etc.)
        # For demo purposes, return mock data
        
        # Merge with existing data if updating
        if is_update:
            existing_build = get_user_build(user_id) or {}
            build_data = {**existing_build, **build_data}
        
        # Create complete build object
        build = {
            'user_id': build_data.get('user_id', 'u_12345'),
            'build': build_data.get('build', {
                'description': 'Athletic build with broad shoulders',
                'height': 175,
                'weight': 70
            })
        }
        
        # TODO: Save to database here
        logger.info(f"Build data {'updated' if is_update else 'created'} for user {user_id}")
        
        return build
        
    except Exception as e:
        logger.error(f"Error saving user build: {str(e)}")
        return None

def update_build_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Lambda handler for POST /api/user/build endpoint.
    
    Args:
        event: API Gateway event
        context: Lambda context
        
    Returns:
        API Gateway response
    """
    try:
        # Extract user ID from request body first, then path/query parameters
        user_id = None
        try:
            body = json.loads(event.get('body', '{}'))
            user_id = body.get('user_id')
        except:
            pass
            
        if not user_id:
            if event.get('pathParameters') and event['pathParameters'].get('user_id'):
                user_id = event['pathParameters']['user_id']
            elif event.get('queryStringParameters') and event['queryStringParameters'].get('user_id'):
                user_id = event['queryStringParameters']['user_id']
        
        # Validate authorization (API key or Bearer token)
        headers = event.get('headers', {})
        api_key = headers.get('x-api-key') or headers.get('X-API-Key')
        auth_header = headers.get('Authorization', '')
        
        if not api_key and not auth_header.startswith('Bearer '):
            return {
                'statusCode': 401,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Unauthorized',
                    'message': 'Invalid or missing authorization token'
                })
            }
        
        # Parse request body
        try:
            body = json.loads(event.get('body', '{}'))
        except json.JSONDecodeError:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Bad Request',
                    'message': 'Invalid JSON in request body'
                })
            }
        
        # Validate build data
        validation_errors = validate_build_data(body)
        if validation_errors:
            return {
                'statusCode': 422,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Validation Error',
                    'message': 'Invalid data provided',
                    'details': validation_errors
                })
            }
        
        # Check if user already exists
        existing_build = get_user_build_db(user_id)
        is_update = existing_build is not None
        
        # Save build data
        saved_build = save_user_build_db(user_id, body)
        
        if saved_build is None:
            return {
                'statusCode': 500,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Internal Server Error',
                    'message': 'Failed to save build data'
                })
            }
        
        return {
            'statusCode': 200 if is_update else 201,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(saved_build)
        }
        
    except Exception as e:
        logger.error(f"Error in update_build_handler: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'error': 'Internal Server Error',
                'message': 'An unexpected error occurred'
            })
        }
