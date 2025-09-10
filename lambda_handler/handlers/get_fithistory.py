import json
import logging
from typing import Dict, Any
from utils.dynamodb import get_user_fithistory as get_user_fithistory_db

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def get_fithistory_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Lambda handler for GET /api/user/fithistory endpoint.
    
    Args:
        event: API Gateway event
        context: Lambda context
        
    Returns:
        API Gateway response
    """
    try:
        # Extract user ID from query parameters first, then path parameters
        user_id = None
        if event.get('queryStringParameters') and event['queryStringParameters'].get('user_id'):
            user_id = event['queryStringParameters']['user_id']
        elif event.get('pathParameters') and event['pathParameters'].get('user_id'):
            user_id = event['pathParameters']['user_id']
        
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
        
        # Get user fit history data
        fithistory_data = get_user_fithistory_db(user_id)
        
        if fithistory_data is None:
            return {
                'statusCode': 404,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'error': 'Not Found',
                    'message': 'Fit history not found'
                })
            }
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(fithistory_data)
        }
        
    except Exception as e:
        logger.error(f"Error in get_fithistory_handler: {str(e)}")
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
