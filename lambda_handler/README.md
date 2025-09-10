# Lambda Handler for Size Matcher API

This directory contains the AWS Lambda functions that handle API Gateway requests for the Size Matcher API.

## Structure

```
lambda_handler/
├── lambda_handler.py          # Main Lambda handler (entry point)
├── requirements.txt           # Python dependencies
├── README.md                 # This file
└── handlers/                 # Individual endpoint handlers
    ├── __init__.py           # Handlers package
    ├── get_profile.py        # GET /api/user/profile
    └── update_profile.py     # POST /api/user/profile
```

## Main Handler

The `lambda_handler.py` file is the main entry point that:
- Routes incoming API Gateway requests to appropriate handlers
- Validates authorization headers
- Provides standardized response formatting
- Handles CORS headers

## Individual Handlers

### GET Profile Handler (`handlers/get_profile.py`)
- Handles GET requests to `/api/user/profile`
- Validates user authentication
- Retrieves user profile from database
- Returns profile data or appropriate error responses

### Update Profile Handler (`handlers/update_profile.py`)
- Handles POST requests to `/api/user/profile`
- Validates user authentication and request data
- Creates new profiles or updates existing ones
- Performs data validation (email format, fit preferences, etc.)
- Returns appropriate status codes (201 for creation, 200 for updates)

## Features

- **Authentication**: Bearer token validation (placeholder for JWT implementation)
- **Data Validation**: Comprehensive validation for profile data
- **Error Handling**: Proper HTTP status codes and error messages
- **CORS Support**: Pre-configured CORS headers
- **Logging**: Structured logging for debugging and monitoring
- **Modular Design**: Easy to add new endpoints

## Deployment

### Prerequisites
- AWS CLI configured
- Python 3.9+ runtime
- Required IAM permissions for Lambda and API Gateway

### Steps
1. Install dependencies:
   ```bash
   pip install -r requirements.txt -t .
   ```

2. Create deployment package:
   ```bash
   zip -r lambda_deployment.zip . -x "*.pyc" "__pycache__/*" "*.git*"
   ```

3. Deploy to AWS Lambda:
   ```bash
   aws lambda update-function-code \
     --function-name your-lambda-function-name \
     --zip-file fileb://lambda_deployment.zip
   ```

## Environment Variables

Configure these environment variables in your Lambda function:

- `DATABASE_TABLE_NAME`: DynamoDB table name (if using DynamoDB)
- `JWT_SECRET`: Secret key for JWT token validation
- `LOG_LEVEL`: Logging level (INFO, DEBUG, ERROR)

## TODO

- [ ] Implement proper JWT token validation
- [ ] Add DynamoDB integration for data persistence
- [ ] Add unit tests
- [ ] Implement rate limiting
- [ ] Add request/response validation middleware
- [ ] Add monitoring and alerting
