# Size Matcher API

## Base URL
`https://zlzrnyrx20.execute-api.us-east-1.amazonaws.com/dev`

## Authentication
The API currently uses API Key authentication for all endpoints:
- **API Key**: Required for all endpoints in the `x-api-key` header

## Current Endpoints

### Authentication

#### POST /api/auth/login
Authenticate user with username and password.

**Headers**
- `x-api-key`: API key for authentication
- `Content-Type`: application/json

**Request Body**
```json
{
  "username": "ggvrum",
  "password": "test123"
}
```

**Required Fields**
- `username`: User's username
- `password`: User's password

**Response**
**Success (200 OK)**
```json
{
  "message": "Login successful",
  "user": {
    "user_id": "u_1756093666955_7fp94p0cn",
    "username": "ggvrum"
  }
}
```

**Error (401 Unauthorized)**
```json
{
  "error": "Authentication Failed",
  "message": "Invalid username or password"
}
```

**Error (400 Bad Request)**
```json
{
  "error": "Bad Request",
  "message": "username and password are required"
}
```

### User Profile Management

#### GET /api/user/profile
Retrieve user profile information.

**Headers**
- `x-api-key`: API key for authentication
- `Authorization`: Bearer token (optional, for user identification)

**Query Parameters**
- `user_id` (optional): Specific user ID to retrieve

**Response**
**Success (200 OK)**
```json
{
  "user_id": "u_12345",
  "username": "johndoe"
}
```

**Error (401 Unauthorized)**
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing access token"
}
```

**Error (404 Not Found)**
```json
{
  "error": "Not Found",
  "message": "User profile not found"
}
```

#### POST /api/user/profile
Create or update user profile information.

**Headers**
- `x-api-key`: API key for authentication
- `Content-Type`: application/json
- `Authorization`: Bearer token (optional)

**Request Body**
```json
{
  "user_id": "u_12345",
  "username": "johndoe",
  "password": "SecurePass123!"
}
```

**Required Fields**
- `user_id`: User identifier (must start with 'u_' or 'user_')
- `username`: Unique username (3-20 characters, alphanumeric and underscores only)
- `password`: Secure password (minimum 8 characters, must include uppercase, lowercase, number, and special character)

**Note**: Passwords are securely hashed using bcrypt before storage and are never returned in responses.

**Response**
**Success (200 OK) - Update**
```json
{
  "user_id": "u_12345",
  "username": "johndoe"
}
```

**Success (201 Created) - New Profile**
```json
{
  "user_id": "u_12345",
  "username": "johndoe"
}
```

**Error (400 Bad Request)**
```json
{
  "error": "Bad Request",
  "message": "user_id is required in request body"
}
```

**Error (422 Validation Error)**
```json
{
  "error": "Validation Error",
  "message": "Invalid data provided",
  "details": [
    {
      "field": "username",
      "message": "Username is required and must be 3-20 characters"
    },
    {
      "field": "password",
      "message": "Password must be at least 8 characters with uppercase, lowercase, number, and special character"
    }
  ]
}
```

### User Build Information

#### GET /api/user/build
Retrieve user build information.

**Headers**
- `x-api-key`: API key for authentication
- `Authorization`: Bearer token (optional)

**Response**
**Success (200 OK)**
```json
{
  "user_id": "u_12345",
  "build": {
    "description": "Athletic build with broad shoulders",
    "height": 175,
    "weight": 70
  }
}
```

#### POST /api/user/build
Create or update user build information.

**Headers**
- `x-api-key`: API key for authentication
- `Content-Type`: application/json
- `Authorization`: Bearer token (optional)

**Request Body**
```json
{
  "user_id": "u_12345",
  "build": {
    "description": "Athletic build with broad shoulders",
    "height": 175,
    "weight": 70
  }
}
```

### User Validation

#### GET /api/user/check
Check if a username exists in the system. Useful for frontend validation during registration.

**Headers**
- `x-api-key`: API key for authentication
- `Authorization`: Bearer token (optional)

**Query Parameters**
- `username` (required): Username to check for existence

**Response**
**Success (200 OK) - Username Available**
```json
{
  "username": "newuser123",
  "exists": false,
  "available": true,
  "user": null
}
```

**Success (200 OK) - Username Taken**
```json
{
  "username": "ggvrum",
  "exists": true,
  "available": false,
  "user": {
    "user_id": "u_1756093666955_7fp94p0cn",
    "username": "ggvrum"
  }
}
```

**Error (400 Bad Request)**
```json
{
  "error": "Bad Request",
  "message": "username parameter is required"
}
```

**Error (401 Unauthorized)**
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing authorization token"
}
```

### User Fit History

#### GET /api/user/fithistory
Retrieve user fit history and preferences.

**Headers**
- `x-api-key`: API key for authentication
- `Authorization`: Bearer token (optional)

**Response**
**Success (200 OK)**
```json
{
  "user_id": "u_12345",
  "default_fit_preference": "fitted",
  "purchases": [
    {
      "product_id": "p_001",
      "clothing_type": "t-shirt",
      "brand": "Nike",
      "fit_preference": "slim"
    },
    {
      "product_id": "p_002",
      "clothing_type": "jeans",
      "brand": "Levi's",
      "fit_preference": "regular"
    }
  ]
}
```

#### POST /api/user/fithistory
Create or update user fit history.

**Headers**
- `x-api-key`: API key for authentication
- `Content-Type`: application/json
- `Authorization`: Bearer token (optional)

**Request Body**
```json
{
  "user_id": "u_12345",
  "default_fit_preference": "fitted",
  "purchases": [
    {
      "product_id": "p_001",
      "clothing_type": "t-shirt",
      "brand": "Nike",
      "fit_preference": "slim"
    },
    {
      "product_id": "p_002",
      "clothing_type": "jeans",
      "brand": "Levi's",
      "fit_preference": "regular"
    }
  ]
}
```

**Field Descriptions**
- `default_fit_preference`: User's default fit preference (used when individual purchases don't specify one)
- `purchases`: Array of purchase objects, each with:
  - `product_id`: Unique product identifier
  - `clothing_type`: Type of clothing item
  - `brand`: Brand name
  - `fit_preference`: Specific fit preference for this purchase (optional, defaults to `default_fit_preference`)

**Note**: Each purchase can have its own `fit_preference` (e.g., "slim", "regular", "loose", "fitted"). If not specified, it will use the `default_fit_preference`.

## Error Responses

All endpoints return standardized error responses:

**500 Internal Server Error**
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

**404 Not Found**
```json
{
  "error": "Not Found",
  "message": "Endpoint {method} {path} not found"
}
```

## CORS Headers

All responses include the following CORS headers:
- `Access-Control-Allow-Origin: *`
- `Access-Control-Allow-Headers: Content-Type,Authorization`
- `Access-Control-Allow-Methods: GET,POST,PUT,DELETE,OPTIONS`

## TODO

The following features are planned but not yet implemented:
- [ ] User authentication (login/register) endpoints
- [x] Password management (implemented in profile endpoint)
- [ ] JWT token validation
- [ ] User session management
- [ ] Password reset functionality
- [ ] Email verification
- [ ] Rate limiting per user
- [ ] Account lockout protection
