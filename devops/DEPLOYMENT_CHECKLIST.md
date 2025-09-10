# Deployment Checklist - Size Matcher API

## ✅ Pre-Deployment Verification

### 1. Terraform Configuration Files
- [x] `main.tf` - Main entry point
- [x] `providers.tf` - AWS provider configuration
- [x] `variables.tf` - Variable definitions
- [x] `outputs.tf` - Output values
- [x] `iam.tf` - IAM roles and policies
- [x] `s3.tf` - S3 bucket for Lambda deployments
- [x] `lambda.tf` - Lambda function configuration
- [x] `apigw.tf` - API Gateway with API key authentication
- [x] `terraform.tfvars.example` - Example configuration
- [x] `.gitignore` - Git ignore rules
- [x] `README.md` - Documentation

### 2. Lambda Function Files
- [x] `lambda_handler/lambda_handler.py` - Main Lambda handler
- [x] `lambda_handler/handlers/get_profile.py` - GET profile handler
- [x] `lambda_handler/handlers/update_profile.py` - POST profile handler
- [x] `lambda_handler/requirements.txt` - Python dependencies
- [x] `lambda_handler/README.md` - Lambda documentation

### 3. Terraform Validation
- [x] Terraform installed (v1.5.7)
- [x] Providers initialized (AWS v5.100.0, Archive v2.7.1)
- [x] Configuration validated successfully
- [x] No syntax errors in Terraform files

### 4. Infrastructure Components Ready
- [x] **IAM**: Lambda execution role with S3 access
- [x] **S3**: Secure bucket with encryption and versioning
- [x] **Lambda**: Function with Python 3.9 runtime
- [x] **API Gateway**: REST API with API key authentication
- [x] **CloudWatch**: Logging with 14-day retention
- [x] **Rate Limiting**: Configurable usage plans

## ⚠️ Pre-Deployment Requirements

### AWS Configuration Required
- [ ] AWS CLI installed and configured
- [ ] AWS credentials with appropriate permissions:
  - Lambda (create, update, delete)
  - API Gateway (create, update, delete)
  - IAM (create roles and policies)
  - S3 (create bucket and objects)
  - CloudWatch (create log groups)

### Environment Variables
- [ ] Copy `terraform.tfvars.example` to `terraform.tfvars`
- [ ] Customize variables as needed:
  - `aws_region` (default: us-east-1)
  - `project_name` (default: sizematcher)
  - `environment` (default: dev)
  - `lambda_function_name` (default: sizematcher-api-handler)

## 🚀 Deployment Steps

### 1. Configure AWS
```bash
aws configure
# Enter your AWS Access Key ID
# Enter your AWS Secret Access Key
# Enter your default region (e.g., us-east-1)
# Enter your output format (json)
```

### 2. Customize Configuration (Optional)
```bash
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars with your preferred values
```

### 3. Deploy Infrastructure
```bash
# Review what will be created
terraform plan

# Deploy the infrastructure
terraform apply

# Confirm deployment by typing 'yes'
```

### 4. Get API Information
```bash
# Get API endpoints
terraform output api_gateway_endpoints

# Get API key (required for authentication)
terraform output api_key
```

## 📋 Post-Deployment Verification

### 1. Test API Endpoints
```bash
# Test GET endpoint
curl -X GET \
  https://your-api-gateway-url/dev/api/user/profile \
  -H "x-api-key: your-api-key" \
  -H "Authorization: Bearer test-token"

# Test POST endpoint
curl -X POST \
  https://your-api-gateway-url/dev/api/user/profile \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-api-key" \
  -H "Authorization: Bearer test-token" \
  -d '{
    "email": "user@example.com",
    "height": 175,
    "weight": 70,
    "build": "athletic",
    "description": "Medium build with broad shoulders",
    "fitPreference": "regular"
  }'
```

### 2. Verify AWS Resources
- [ ] Lambda function created and accessible
- [ ] API Gateway endpoints responding
- [ ] S3 bucket created with deployment package
- [ ] CloudWatch logs being generated
- [ ] IAM roles and policies properly configured

## 🔧 Troubleshooting

### Common Issues
1. **AWS Credentials**: Ensure AWS CLI is properly configured
2. **Permissions**: Verify AWS user has required permissions
3. **Region**: Ensure all resources are in the same region
4. **API Key**: Remember to include `x-api-key` header in requests
5. **Stage Already Exists**: If you get "Stage already exists" error:
   ```bash
   # Run the cleanup script to remove existing resources
   ./cleanup.sh
   
   # Then try deploying again
   terraform plan
   terraform apply
   ```

### Useful Commands
```bash
# Check AWS identity
aws sts get-caller-identity

# View Terraform state
terraform show

# List all resources
terraform state list

# Destroy infrastructure (if needed)
terraform destroy
```

## 📊 Expected Resources

After successful deployment, you should have:
- 1 Lambda function
- 1 API Gateway REST API
- 1 S3 bucket with deployment package
- 1 CloudWatch log group
- 3 IAM resources (role, policies, attachments)
- 1 API key with usage plan
- 1 API Gateway stage and deployment

## ✅ Ready for Deployment

**Status**: ✅ READY

All Terraform files are validated and ready for deployment. The only remaining step is to configure AWS credentials and run `terraform apply`.
