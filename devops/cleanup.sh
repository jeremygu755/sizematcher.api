#!/bin/bash

# Cleanup script for Size Matcher API Gateway resources
# Use this if you encounter conflicts with existing resources

echo "🧹 Cleaning up existing API Gateway resources..."

# Check if AWS CLI is configured
if ! aws sts get-caller-identity > /dev/null 2>&1; then
    echo "❌ AWS CLI not configured. Please run 'aws configure' first."
    exit 1
fi

# Get the project name from terraform variables or use default
PROJECT_NAME=${1:-"sizematcher"}
REGION=${2:-"us-east-1"}

echo "🔍 Looking for existing resources with prefix: $PROJECT_NAME"

# List and delete API Gateway REST APIs
echo "📋 Checking for existing API Gateway REST APIs..."
APIS=$(aws apigateway get-rest-apis --region $REGION --query "items[?contains(name, '$PROJECT_NAME')].id" --output text)

if [ ! -z "$APIS" ]; then
    echo "🗑️  Found existing APIs: $APIS"
    for API_ID in $APIS; do
        echo "   Deleting API: $API_ID"
        aws apigateway delete-rest-api --rest-api-id $API_ID --region $REGION
    done
else
    echo "✅ No existing API Gateway REST APIs found"
fi

# List and delete API Keys
echo "🔑 Checking for existing API Keys..."
API_KEYS=$(aws apigateway get-api-keys --region $REGION --query "items[?contains(name, '$PROJECT_NAME')].id" --output text)

if [ ! -z "$API_KEYS" ]; then
    echo "🗑️  Found existing API Keys: $API_KEYS"
    for KEY_ID in $API_KEYS; do
        echo "   Deleting API Key: $KEY_ID"
        aws apigateway delete-api-key --api-key $KEY_ID --region $REGION
    done
else
    echo "✅ No existing API Keys found"
fi

# List and delete Usage Plans
echo "📊 Checking for existing Usage Plans..."
USAGE_PLANS=$(aws apigateway get-usage-plans --region $REGION --query "items[?contains(name, '$PROJECT_NAME')].id" --output text)

if [ ! -z "$USAGE_PLANS" ]; then
    echo "🗑️  Found existing Usage Plans: $USAGE_PLANS"
    for PLAN_ID in $USAGE_PLANS; do
        echo "   Deleting Usage Plan: $PLAN_ID"
        aws apigateway delete-usage-plan --usage-plan-id $PLAN_ID --region $REGION
    done
else
    echo "✅ No existing Usage Plans found"
fi

# List and delete Lambda functions
echo "🔧 Checking for existing Lambda functions..."
LAMBDA_FUNCTIONS=$(aws lambda list-functions --region $REGION --query "Functions[?contains(FunctionName, '$PROJECT_NAME')].FunctionName" --output text)

if [ ! -z "$LAMBDA_FUNCTIONS" ]; then
    echo "🗑️  Found existing Lambda functions: $LAMBDA_FUNCTIONS"
    for FUNC_NAME in $LAMBDA_FUNCTIONS; do
        echo "   Deleting Lambda function: $FUNC_NAME"
        aws lambda delete-function --function-name $FUNC_NAME --region $REGION
    done
else
    echo "✅ No existing Lambda functions found"
fi

# List and delete S3 buckets
echo "🪣 Checking for existing S3 buckets..."
S3_BUCKETS=$(aws s3api list-buckets --query "Buckets[?contains(Name, '$PROJECT_NAME')].Name" --output text)

if [ ! -z "$S3_BUCKETS" ]; then
    echo "🗑️  Found existing S3 buckets: $S3_BUCKETS"
    for BUCKET_NAME in $S3_BUCKETS; do
        echo "   Emptying and deleting S3 bucket: $BUCKET_NAME"
        aws s3 rm s3://$BUCKET_NAME --recursive
        aws s3api delete-bucket --bucket $BUCKET_NAME
    done
else
    echo "✅ No existing S3 buckets found"
fi

# List and delete CloudWatch log groups
echo "📝 Checking for existing CloudWatch log groups..."
LOG_GROUPS=$(aws logs describe-log-groups --region $REGION --query "logGroups[?contains(logGroupName, '$PROJECT_NAME')].logGroupName" --output text)

if [ ! -z "$LOG_GROUPS" ]; then
    echo "🗑️  Found existing CloudWatch log groups: $LOG_GROUPS"
    for LOG_GROUP in $LOG_GROUPS; do
        echo "   Deleting log group: $LOG_GROUP"
        aws logs delete-log-group --log-group-name $LOG_GROUP --region $REGION
    done
else
    echo "✅ No existing CloudWatch log groups found"
fi

echo "✅ Cleanup completed!"
echo ""
echo "🚀 You can now run:"
echo "   terraform plan"
echo "   terraform apply"






