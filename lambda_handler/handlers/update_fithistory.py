import json
import logging
import re
from typing import Dict, Any, List
from utils.dynamodb import get_user_fithistory as get_user_fithistory_db, save_user_fithistory as save_user_fithistory_db

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def is_valid_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_fithistory_data(data: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Validate fit history data against required fields and constraints.
    
    Args:
        data: Fit history data to validate
        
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
    
    # Fit preference validation
    fit_preference = data.get('fit_preference')
    if fit_preference is not None:
        valid_fits = ['fitted', 'cropped', 'baggy', 'loose', 'regular', 'slim', 'tight']
        if fit_preference not in valid_fits:
            errors.append({
                'field': 'fit_preference',
                'message': f'Fit preference must be one of: {", ".join(valid_fits)}'
            })
    
    # Purchases validation
    purchases = data.get('purchases')
    if purchases is not None:
        if not isinstance(purchases, list):
            errors.append({
                'field': 'purchases',
                'message': 'Purchases must be an array'
            })
        else:
            for i, purchase in enumerate(purchases):
                if not isinstance(purchase, dict):
                    errors.append({
                        'field': f'purchases[{i}]',
                        'message': 'Purchase must be an object'
                    })
                else:
                    if not purchase.get('product_id'):
                        errors.append({
                            'field': f'purchases[{i}].product_id',
                            'message': 'Product ID is required'
                        })
                    if not purchase.get('clothing_type'):
                        errors.append({
                            'field': f'purchases[{i}].clothing_type',
                            'message': 'Clothing type is required'
                        })
                    if not purchase.get('brand'):
                        errors.append({
                            'field': f'purchases[{i}].brand',
                            'message': 'Brand is required'
                        })
    
    return errors

def save_user_fithistory(user_id: str, fithistory_data: Dict[str, Any], is_update: bool) -> Dict[str, Any]:
    """
    Save user fit history data to database.
    
    Args:
        user_id: User ID
        fithistory_data: Fit history data to save
        is_update: True if updating existing fit history, False if creating new
        
    Returns:
        Saved fit history data or None if failed
    """
    try:
        # TODO: Replace with actual database call (DynamoDB, RDS, etc.)
        # For demo purposes, return mock data
        
        # Merge with existing data if updating
        if is_update:
            existing_fithistory = get_user_fithistory(user_id) or {}
            fithistory_data = {**existing_fithistory, **fithistory_data}
        
        # Create complete fit history object
        fithistory = {
            'user_id': fithistory_data.get('user_id', 'u_12345'),
            'fit_preference': fithistory_data.get('fit_preference', 'fitted'),
            'purchases': fithistory_data.get('purchases', [
                {
                    'product_id': 'p_001',
                    'clothing_type': 't-shirt',
                    'brand': 'Nike'
                }
            ])
        }
        
        # TODO: Save to database here
        logger.info(f"Fit history {'updated' if is_update else 'created'} for user {user_id}")
        
        return fithistory
        
    except Exception as e:
        logger.error(f"Error saving user fit history: {str(e)}")
        return None

def update_fithistory_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Lambda handler for POST /api/user/fithistory endpoint.
    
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
        
        # Validate fit history data
        validation_errors = validate_fithistory_data(body)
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
        existing_fithistory = get_user_fithistory_db(user_id)
        is_update = existing_fithistory is not None
        
        # Save fit history data
        saved_fithistory = save_user_fithistory_db(user_id, body)
        
        if saved_fithistory is None:
            return {
                'statusCode': 500,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Internal Server Error',
                    'message': 'Failed to save fit history data'
                })
            }
        
        return {
            'statusCode': 200 if is_update else 201,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(saved_fithistory)
        }
        
    except Exception as e:
        logger.error(f"Error in update_fithistory_handler: {str(e)}")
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
