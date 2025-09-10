import boto3
import logging
from typing import Dict, Any, Optional, List
from botocore.exceptions import ClientError
from decimal import Decimal
from boto3.dynamodb.conditions import Key

# Configure logging
logger = logging.getLogger()

# Initialize DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('sizematcher')

def convert_decimals(obj):
    """
    Convert Decimal objects to regular numbers for JSON serialization.
    
    Args:
        obj: Object that may contain Decimal values
        
    Returns:
        Object with Decimal values converted to numbers
    """
    if isinstance(obj, Decimal):
        return float(obj)
    elif isinstance(obj, dict):
        return {key: convert_decimals(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_decimals(item) for item in obj]
    else:
        return obj

def convert_floats_to_decimals(obj):
    """
    Convert float values to Decimal types for DynamoDB storage.
    
    Args:
        obj: Object that may contain float values
        
    Returns:
        Object with float values converted to Decimal
    """
    if isinstance(obj, float):
        return Decimal(str(obj))
    elif isinstance(obj, dict):
        return {key: convert_floats_to_decimals(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_floats_to_decimals(item) for item in obj]
    else:
        return obj

# Profile Functions

def get_user_profile(user_id: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve user profile from DynamoDB.
    
    Args:
        user_id: User ID
        
    Returns:
        User profile data or None if not found
    """
    try:
        response = table.get_item(
            Key={
                'pk': f'USER#{user_id}',
                'sk': 'PROFILE#basic'
            }
        )
        
        item = response.get('Item')
        if item:
            return {
                'user_id': item.get('user_id'),
                'username': item.get('username')
            }
        return None
        
    except ClientError as e:
        logger.error(f"Error getting user profile: {e}")
        return None

def save_user_profile(user_id: str, profile_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Save user profile to DynamoDB.
    
    Args:
        user_id: User ID
        profile_data: Profile data to save
        
    Returns:
        Saved profile data or None if failed
    """
    try:
        item = {
            'pk': f'USER#{user_id}',
            'sk': 'PROFILE#basic',
            'user_id': user_id,
            'username': profile_data.get('username')
        }
        
        # Store password as raw password
        if 'password' in profile_data:
            item['password'] = profile_data['password']
        
        table.put_item(Item=item)
        
        return {
            'user_id': user_id,
            'username': profile_data.get('username')
        }
        
    except ClientError as e:
        logger.error(f"Error saving user profile: {e}")
        return None

def get_user_build(user_id: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve user build information from DynamoDB.
    
    Args:
        user_id: User ID
        
    Returns:
        User build data or None if not found
    """
    try:
        response = table.get_item(
            Key={
                'pk': f'USER#{user_id}',
                'sk': 'BUILD#data'
            }
        )
        
        if 'Item' in response:
            item = response['Item']
            # Convert Decimal objects to regular numbers
            item = convert_decimals(item)
            return {
                'user_id': user_id,
                'build': {
                    'description': item.get('description'),
                    'height': item.get('height'),
                    'weight': item.get('weight')
                }
            }
        return None
        
    except ClientError as e:
        logger.error(f"Error retrieving user build: {str(e)}")
        return None

def save_user_build(user_id: str, build_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Save user build data to DynamoDB.
    
    Args:
        user_id: User ID
        build_data: Build data to save
        
    Returns:
        Saved build data or None if failed
    """
    try:
        # Extract user_id from build_data if not provided
        if not user_id and 'user_id' in build_data:
            user_id = build_data.get('user_id')
        
        build = build_data.get('build', {})
        item = {
            'pk': f'USER#{user_id}',
            'sk': 'BUILD#data',
            'user_id': user_id,  # ADDED: Include user_id in saved item
            'description': build.get('description'),
            'height': convert_floats_to_decimals(build.get('height')),
            'weight': convert_floats_to_decimals(build.get('weight'))
        }
        
        table.put_item(Item=item)
        
        return {
            'user_id': user_id,
            'build': {
                'description': build.get('description'),
                'height': build.get('height'),
                'weight': build.get('weight')
            }
        }
        
    except ClientError as e:
        logger.error(f"Error saving user build: {str(e)}")
        return None

def get_user_fithistory(user_id: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve user fit history from DynamoDB.
    
    Args:
        user_id: User ID
        
    Returns:
        User fit history data or None if not found
    """
    try:
        response = table.get_item(
            Key={
                'pk': f'USER#{user_id}',
                'sk': 'FIT#history'
            }
        )
        
        if 'Item' in response:
            item = response['Item']
            # Convert Decimal objects to regular numbers
            item = convert_decimals(item)
            return {
                'user_id': user_id,
                'default_fit_preference': item.get('default_fit_preference'),
                'purchases': item.get('purchases', [])
            }
        return None
        
    except ClientError as e:
        logger.error(f"Error retrieving user fit history: {str(e)}")
        return None

def save_user_fithistory(user_id: str, fithistory_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Save user fit history data to DynamoDB.
    
    Args:
        user_id: User ID
        fithistory_data: Fit history data to save
        
    Returns:
        Saved fit history data or None if failed
    """
    try:
        # Extract user_id from fithistory_data if not provided
        if not user_id and 'user_id' in fithistory_data:
            user_id = fithistory_data.get('user_id')
        
        # Process purchases to ensure each has a fit_preference
        purchases = fithistory_data.get('purchases', [])
        processed_purchases = []
        
        for purchase in purchases:
            # If purchase doesn't have fit_preference, use default or "Regular"
            if 'fit_preference' not in purchase:
                purchase['fit_preference'] = fithistory_data.get('default_fit_preference', 'Regular')
            processed_purchases.append(purchase)
        
        item = {
            'pk': f'USER#{user_id}',
            'sk': 'FIT#history',
            'user_id': user_id,
            'default_fit_preference': fithistory_data.get('default_fit_preference'),
            'purchases': processed_purchases
        }
        
        table.put_item(Item=item)
        
        return {
            'user_id': user_id,
            'default_fit_preference': fithistory_data.get('default_fit_preference'),
            'purchases': processed_purchases
        }
        
    except ClientError as e:
        logger.error(f"Error saving user fit history: {str(e)}")
        return None

def find_user_by_username(username: str) -> Optional[Dict[str, Any]]:
    """
    Find user by username in DynamoDB using scan operation.
    
    Args:
        username: Username to search for
        
    Returns:
        User data if found, None otherwise
    """
    try:
        logger.info(f"Searching for user with username: {username}")
        
        # Scan for user with matching username
        response = table.scan(
            FilterExpression=Key('sk').eq('PROFILE#basic') & Key('username').eq(username)
        )
        
        items = response.get('Items', [])
        logger.info(f"Found {len(items)} items in scan")
        
        if items:
            user = items[0]
            logger.info(f"User found: {user}")
            return user
        return None
        
    except ClientError as e:
        logger.error(f"Error finding user by username: {str(e)}")
        return None

def user_exists_by_id(user_id: str) -> bool:
    """
    Check if a user exists by user_id.
    
    Args:
        user_id: User ID to check
        
    Returns:
        True if user exists, False otherwise
    """
    try:
        response = table.get_item(
            Key={
                'pk': f'USER#{user_id}',
                'sk': 'PROFILE#basic'
            }
        )
        return 'Item' in response
    except ClientError as e:
        logger.error(f"Error checking if user exists: {e}")
        return False

def user_exists_by_username(username: str) -> bool:
    """
    Check if a user exists by username.
    
    Args:
        username: Username to check
        
    Returns:
        True if user exists, False otherwise
    """
    user = find_user_by_username(username)
    return user is not None
