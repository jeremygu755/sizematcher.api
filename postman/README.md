# SizeMatcher API - Postman Collection

This directory contains Postman collection and environment files for testing the SizeMatcher API.

## Files

- `SizeMatcher_API.postman_collection.json` - Collection of all API endpoints
- `SizeMatcher_API.postman_environment.json` - Environment variables
- `README.md` - This file

## Setup Instructions

1. **Import the Collection:**
   - Open Postman
   - Click "Import" 
   - Select `SizeMatcher_API.postman_collection.json`

2. **Import the Environment:**
   - Click "Import" again
   - Select `SizeMatcher_API.postman_environment.json`
   - Select the environment from the dropdown in the top-right

3. **Configure Your API Key:**
   - In the environment variables, set `api_key` to your actual API key
   - You can get your API key by running: `terraform output api_key`

## Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `base_url` | API base URL | `https://zlzrnyrx20.execute-api.us-east-1.amazonaws.com/dev` |
| `api_key` | `YOUR_API_KEY_HERE` | API key for authentication |
| `test_email` | `test@example.com` | Test email for registration/login |
| `test_password` | `password123` | Test password for registration/login |
| `test_name` | `Test User` | Test name for registration |
| `access_token` | (auto-filled) | JWT access token |
| `refresh_token` | (auto-filled) | JWT refresh token |
| `user_id` | (auto-filled) | User ID returned from registration/login |

## Usage

1. **Select the Environment** from the dropdown in Postman
2. **Update the API Key** in environment variables
3. **Run requests** - tokens will be automatically managed by the collection

## Features

- **Automatic Token Management:** Access and refresh tokens are automatically updated
- **Pre-request Scripts:** Automatically set required headers
- **Test Scripts:** Validate responses and extract tokens
- **Environment Variables:** Centralized configuration

## Security Notes

⚠️ **Important:** Never commit your actual API key to version control. The environment file contains placeholders - replace them with your real values locally.
