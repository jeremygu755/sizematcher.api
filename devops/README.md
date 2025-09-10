# Size Matcher API - Terraform Deployment

This directory contains Terraform configurations to deploy the Size Matcher API Lambda function with API Gateway.

## Prerequisites

- [Terraform](https://www.terraform.io/downloads.html) >= 1.0
- [AWS CLI](https://aws.amazon.com/cli/) configured with appropriate credentials
- AWS account with permissions for:
  - Lambda
  - API Gateway
  - IAM
  - CloudWatch Logs

## File Structure

```
devops/
├── main.tf                 # Main entry point (minimal)
├── providers.tf            # Terraform and AWS provider configuration
├── variables.tf            # Variable definitions
├── outputs.tf              # Output values
├── iam.tf                  # IAM roles and policies
├── s3.tf                   # S3 bucket for Lambda deployments
├── lambda.tf               # Lambda function and related resources
├── apigw.tf                # API Gateway configuration
├── terraform.tfvars.example # Example configuration
├── README.md               # This file
└── .gitignore             # Git ignore rules
```

## Quick Start

1. **Configure AWS credentials**:
   ```bash
   aws configure
   ```

2. **Initialize Terraform**:
   ```bash
   terraform init
   ```

3. **Review the plan**:
   ```bash
   terraform plan
   ```

4. **Deploy the infrastructure**:
   ```bash
   terraform apply
   ```

5. **Get the API endpoints and key**:
   ```bash
   terraform output api_gateway_endpoints
   terraform output api_key
   ```

## Configuration

### Variables

Copy the example variables file and customize as needed:

```bash
cp terraform.tfvars.example terraform.tfvars
```

Key variables you can customize:

- `aws_region`: AWS region for deployment (default: us-east-1)
- `project_name`: Project name used for resource naming (default: sizematcher)
- `environment`: Environment name (default: dev)
- `lambda_function_name`: Lambda function name (default: sizematcher-api-handler)
- `lambda_timeout`: Function timeout in seconds (default: 30)
- `lambda_memory_size`: Function memory in MB (default: 256)
- `api_rate_limit`: Daily API rate limit (default: 10000)
- `api_rate_limit_per_second`: Per-second rate limit (default: 100)
- `api_burst_limit`: Burst limit for API calls (default: 200)

### Environment-Specific Deployments

For different environments, you can use different variable files:

```bash
# Development
terraform apply -var-file="dev.tfvars"

# Staging
terraform apply -var-file="staging.tfvars"

# Production
terraform apply -var-file="prod.tfvars"
```

## Infrastructure Components

### Lambda Function
- **Runtime**: Python 3.9
- **Handler**: `lambda_handler.lambda_handler`
- **Timeout**: 30 seconds
- **Memory**: 256 MB
- **Logging**: CloudWatch Logs with 14-day retention

### API Gateway
- **Type**: REST API
- **Authentication**: API Key required for all endpoints
- **Rate Limiting**: Configurable daily and per-second limits
- **Endpoints**:
  - `GET /api/user/profile` - Retrieve user profile
  - `POST /api/user/profile` - Create/update user profile
- **Integration**: Lambda proxy integration

### S3
- Secure bucket for Lambda deployment packages
- Server-side encryption enabled
- Versioning enabled for deployment history
- Public access blocked for security

### IAM
- Lambda execution role with basic permissions
- CloudWatch Logs permissions
- S3 access permissions for deployment packages
- API Gateway invocation permissions

## Testing the API

After deployment, you can test the endpoints:

### Get User Profile
```bash
curl -X GET \
  https://your-api-gateway-url/dev/api/user/profile \
  -H "x-api-key: your-api-key" \
  -H "Authorization: Bearer your-token"
```

### Update User Profile
```bash
curl -X POST \
  https://your-api-gateway-url/dev/api/user/profile \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-api-key" \
  -H "Authorization: Bearer your-token" \
  -d '{
    "email": "user@example.com",
    "height": 175,
    "weight": 70,
    "build": "athletic",
    "description": "Medium build with broad shoulders",
    "fitPreference": "regular"
  }'
```

## Monitoring

### CloudWatch Logs
View Lambda function logs:
```bash
aws logs tail /aws/lambda/sizematcher-api-handler --follow
```

### API Gateway Metrics
Monitor API usage in the AWS Console under API Gateway > Your API > Stages > dev

### API Key Management
- View and manage API keys in the AWS Console under API Gateway > API Keys
- Monitor usage plans under API Gateway > Usage Plans
- Track rate limiting and quotas in CloudWatch metrics

## Updating the Lambda Function

To update the Lambda function code:

1. Make changes to your Lambda code
2. Run `terraform apply` - Terraform will detect changes and update the function

## Cleanup

To destroy all resources:
```bash
terraform destroy
```

**Warning**: This will permanently delete all resources including the Lambda function, API Gateway, and logs.

## Troubleshooting

### Common Issues

1. **Permission Denied**: Ensure your AWS credentials have the necessary permissions
2. **Lambda Timeout**: Increase `lambda_timeout` if your function takes longer to execute
3. **Memory Issues**: Increase `lambda_memory_size` if your function needs more memory
4. **API Gateway 500 Errors**: Check CloudWatch logs for Lambda function errors

### Useful Commands

```bash
# View Terraform state
terraform show

# List all resources
terraform state list

# Refresh state
terraform refresh

# Validate configuration
terraform validate
```
