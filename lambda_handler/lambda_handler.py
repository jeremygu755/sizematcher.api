import json
import logging
import os
import sys
from typing import Dict, Any

# Add handlers and utils directories to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'handlers'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'utils'))

from handlers.get_profile import get_profile_handler
from handlers.update_profile import update_profile_handler
from handlers.get_build import get_build_handler
from handlers.update_build import update_build_handler
from handlers.get_fithistory import get_fithistory_handler
from handlers.update_fithistory import update_fithistory_handler
from handlers.auth_login import auth_login_handler
from handlers.check_user import check_user_handler

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Main Lambda handler that routes API Gateway requests to appropriate handlers.
    
    Args:
        event: API Gateway event
        context: Lambda context
        
    Returns:
        API Gateway response
    """
    try:
        # Extract request details
        http_method = event.get('httpMethod', '')
        resource = event.get('resource', '')
        path = event.get('path', '')
        
        logger.info(f"Received request: {http_method} {path}")
        
        # Route to appropriate handler based on method and path
        if http_method == 'GET' and '/api/user/profile' in path:
            return get_profile_handler(event, context)
        elif http_method == 'POST' and '/api/user/profile' in path:
            return update_profile_handler(event, context)
        elif http_method == 'GET' and '/api/user/build' in path:
            return get_build_handler(event, context)
        elif http_method == 'POST' and '/api/user/build' in path:
            return update_build_handler(event, context)
        elif http_method == 'GET' and '/api/user/fithistory' in path:
            return get_fithistory_handler(event, context)
        elif http_method == 'POST' and '/api/user/fithistory' in path:
            return update_fithistory_handler(event, context)
        elif http_method == 'POST' and '/api/auth/login' in path:
            return auth_login_handler(event, context)
        elif http_method == 'GET' and '/api/user/check' in path:
            return check_user_handler(event, context)
        else:
            return create_response(404, {
                'error': 'Not Found',
                'message': f'Endpoint {http_method} {path} not found'
            })
            
    except Exception as e:
        logger.error(f"Error in lambda_handler: {str(e)}")
        return create_response(500, {
            'error': 'Internal Server Error',
            'message': 'An unexpected error occurred'
        })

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
