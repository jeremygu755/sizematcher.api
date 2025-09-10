output "api_gateway_url" {
  description = "URL of the API Gateway"
  value       = "${aws_api_gateway_stage.stage.invoke_url}"
}

output "api_gateway_endpoints" {
  description = "Available API endpoints"
  value = {
    get_profile  = "${aws_api_gateway_stage.stage.invoke_url}/api/user/profile"
    post_profile = "${aws_api_gateway_stage.stage.invoke_url}/api/user/profile"
    get_build    = "${aws_api_gateway_stage.stage.invoke_url}/api/user/build"
    post_build   = "${aws_api_gateway_stage.stage.invoke_url}/api/user/build"
    get_fithistory = "${aws_api_gateway_stage.stage.invoke_url}/api/user/fithistory"
    post_fithistory = "${aws_api_gateway_stage.stage.invoke_url}/api/user/fithistory"
    get_check    = "${aws_api_gateway_stage.stage.invoke_url}/api/user/check"
    post_login   = "${aws_api_gateway_stage.stage.invoke_url}/api/auth/login"
  }
}

output "lambda_function_name" {
  description = "Name of the Lambda function"
  value       = aws_lambda_function.api_handler.function_name
}

output "lambda_function_arn" {
  description = "ARN of the Lambda function"
  value       = aws_lambda_function.api_handler.arn
}

output "api_gateway_id" {
  description = "ID of the API Gateway"
  value       = aws_api_gateway_rest_api.api.id
}

output "cloudwatch_log_group" {
  description = "CloudWatch log group name"
  value       = aws_cloudwatch_log_group.lambda_logs.name
}



output "api_key" {
  description = "API Key for accessing the API"
  value       = aws_api_gateway_api_key.api_key.value
  sensitive   = true
}

output "usage_plan_id" {
  description = "ID of the API Gateway usage plan"
  value       = aws_api_gateway_usage_plan.usage_plan.id
}

output "api_key_id" {
  description = "ID of the API Gateway API key"
  value       = aws_api_gateway_api_key.api_key.id
}

output "user_images_bucket_name" {
  description = "Name of the S3 bucket for user images"
  value       = aws_s3_bucket.user_images.bucket
}

output "user_images_bucket_arn" {
  description = "ARN of the S3 bucket for user images"
  value       = aws_s3_bucket.user_images.arn
}
