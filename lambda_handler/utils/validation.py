import re
from typing import Dict, List

def validate_email(email: str) -> bool:
    """
    Validate email format using regex pattern.
    
    Args:
        email: Email address to validate
        
    Returns:
        bool: True if email is valid, False otherwise
    """
    if not email:
        return False
    
    # RFC 5322 compliant email regex pattern
    pattern = r'^[a-zA-Z0-9.!#$%&\'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$'
    
    return bool(re.match(pattern, email))

def validate_password(password: str) -> Dict[str, any]:
    """
    Validate password strength requirements.
    
    Args:
        password: Password to validate
        
    Returns:
        dict: Contains 'valid' boolean and 'errors' list
    """
    errors = []
    
    # Check minimum length
    if len(password) < 8:
        errors.append({
            'field': 'password',
            'message': 'Password must be at least 8 characters long'
        })
    
    # Check for uppercase letter
    if not re.search(r'[A-Z]', password):
        errors.append({
            'field': 'password',
            'message': 'Password must contain at least one uppercase letter'
        })
    
    # Check for lowercase letter
    if not re.search(r'[a-z]', password):
        errors.append({
            'field': 'password',
            'message': 'Password must contain at least one lowercase letter'
        })
    
    # Check for number
    if not re.search(r'\d', password):
        errors.append({
            'field': 'password',
            'message': 'Password must contain at least one number'
        })
    
    # Check for special character
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        errors.append({
            'field': 'password',
            'message': 'Password must contain at least one special character (!@#$%^&*(),.?":{}|<>)'
        })
    
    # Check for common weak passwords (optional)
    weak_passwords = [
        'password', '123456', '123456789', 'qwerty', 'abc123',
        'password123', 'admin', 'letmein', 'welcome', 'monkey'
    ]
    
    if password.lower() in weak_passwords:
        errors.append({
            'field': 'password',
            'message': 'Password is too common, please choose a stronger password'
        })
    
    return {
        'valid': len(errors) == 0,
        'errors': errors
    }

def validate_user_id(user_id: str) -> bool:
    """
    Validate user ID format.
    
    Args:
        user_id: User ID to validate
        
    Returns:
        bool: True if user ID is valid, False otherwise
    """
    if not user_id:
        return False
    
    # User ID should start with 'u_' followed by alphanumeric characters
    pattern = r'^u_[a-zA-Z0-9]{12}$'
    return bool(re.match(pattern, user_id))

def validate_session_id(session_id: str) -> bool:
    """
    Validate session ID format.
    
    Args:
        session_id: Session ID to validate
        
    Returns:
        bool: True if session ID is valid, False otherwise
    """
    if not session_id:
        return False
    
    # Session ID should start with 'sess_' followed by alphanumeric characters
    pattern = r'^sess_[a-zA-Z0-9]{12}$'
    return bool(re.match(pattern, session_id))

def sanitize_input(input_string: str) -> str:
    """
    Sanitize user input to prevent injection attacks.
    
    Args:
        input_string: String to sanitize
        
    Returns:
        str: Sanitized string
    """
    if not input_string:
        return ""
    
    # Remove null bytes and control characters
    sanitized = re.sub(r'[\x00-\x1f\x7f]', '', input_string)
    
    # Trim whitespace
    sanitized = sanitized.strip()
    
    return sanitized

def validate_verification_token(token: str) -> bool:
    """
    Validate verification token format.
    
    Args:
        token: Verification token to validate
        
    Returns:
        bool: True if token is valid, False otherwise
    """
    if not token:
        return False
    
    # UUID format validation
    pattern = r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$'
    return bool(re.match(pattern, token.lower()))

def validate_reset_token(token: str) -> bool:
    """
    Validate password reset token format.
    
    Args:
        token: Reset token to validate
        
    Returns:
        bool: True if token is valid, False otherwise
    """
    if not token:
        return False
    
    # JWT token format validation (basic check)
    pattern = r'^[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]*$'
    return bool(re.match(pattern, token))
