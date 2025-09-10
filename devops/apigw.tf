# API Gateway REST API
resource "aws_api_gateway_rest_api" "api" {
  name        = "${var.project_name}-api"
  description = "Size Matcher API Gateway"
  
  # Enable execution logging
  endpoint_configuration {
    types = ["REGIONAL"]
  }
}

# API Gateway Resource for /api
resource "aws_api_gateway_resource" "api" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_rest_api.api.root_resource_id
  path_part   = "api"
}

# API Gateway Resource for /api/user
resource "aws_api_gateway_resource" "user" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.api.id
  path_part   = "user"
}

# API Gateway Resource for /api/user/profile
resource "aws_api_gateway_resource" "profile" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.user.id
  path_part   = "profile"
}

# API Gateway Resource for /api/user/build
resource "aws_api_gateway_resource" "build" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.user.id
  path_part   = "build"
}

# API Gateway Resource for /api/user/fithistory
resource "aws_api_gateway_resource" "fithistory" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.user.id
  path_part   = "fithistory"
}

# API Gateway Resource for /api/user/check
resource "aws_api_gateway_resource" "check" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.user.id
  path_part   = "check"
}

# API Gateway Resource for /api/auth
resource "aws_api_gateway_resource" "auth" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.api.id
  path_part   = "auth"
}

# API Gateway Resource for /api/auth/login (using existing resource)
resource "aws_api_gateway_resource" "auth_login" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  parent_id   = aws_api_gateway_resource.auth.id
  path_part   = "login"
}

# API Gateway API Key
resource "aws_api_gateway_api_key" "api_key" {
  name        = "${var.project_name}-api-key"
  description = "API Key for Size Matcher API"
  enabled     = true
}

# API Gateway Usage Plan
resource "aws_api_gateway_usage_plan" "usage_plan" {
  name         = "${var.project_name}-usage-plan"
  description  = "Usage plan for Size Matcher API"

  api_stages {
    api_id = aws_api_gateway_rest_api.api.id
    stage  = aws_api_gateway_stage.stage.stage_name
  }

  quota_settings {
    limit  = var.api_rate_limit
    period = "DAY"
  }

  throttle_settings {
    rate_limit  = var.api_rate_limit_per_second
    burst_limit = var.api_burst_limit
  }

  depends_on = [
    aws_api_gateway_stage.stage
  ]
}

# Associate API Key with Usage Plan
resource "aws_api_gateway_usage_plan_key" "usage_plan_key" {
  key_id        = aws_api_gateway_api_key.api_key.id
  key_type      = "API_KEY"
  usage_plan_id = aws_api_gateway_usage_plan.usage_plan.id

  depends_on = [
    aws_api_gateway_usage_plan.usage_plan
  ]
}

# API Gateway Method for GET /api/user/profile
resource "aws_api_gateway_method" "get_profile" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.profile.id
  http_method   = "GET"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for POST /api/user/profile
resource "aws_api_gateway_method" "post_profile" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.profile.id
  http_method   = "POST"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for GET /api/user/build
resource "aws_api_gateway_method" "get_build" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.build.id
  http_method   = "GET"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for POST /api/user/build
resource "aws_api_gateway_method" "post_build" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.build.id
  http_method   = "POST"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for GET /api/user/fithistory
resource "aws_api_gateway_method" "get_fithistory" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.fithistory.id
  http_method   = "GET"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for POST /api/user/fithistory
resource "aws_api_gateway_method" "post_fithistory" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.fithistory.id
  http_method   = "POST"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for GET /api/user/check
resource "aws_api_gateway_method" "get_check" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.check.id
  http_method   = "GET"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Method for POST /api/auth/login (using existing method)
resource "aws_api_gateway_method" "post_auth_login" {
  rest_api_id   = aws_api_gateway_rest_api.api.id
  resource_id   = aws_api_gateway_resource.auth_login.id
  http_method   = "POST"
  authorization = "NONE"
  api_key_required = true
}

# API Gateway Integration for GET /api/user/profile
resource "aws_api_gateway_integration" "get_profile" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.profile.id
  http_method = aws_api_gateway_method.get_profile.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for POST /api/user/profile
resource "aws_api_gateway_integration" "post_profile" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.profile.id
  http_method = aws_api_gateway_method.post_profile.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for GET /api/user/build
resource "aws_api_gateway_integration" "get_build" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.build.id
  http_method = aws_api_gateway_method.get_build.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for POST /api/user/build
resource "aws_api_gateway_integration" "post_build" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.build.id
  http_method = aws_api_gateway_method.post_build.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for GET /api/user/fithistory
resource "aws_api_gateway_integration" "get_fithistory" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.fithistory.id
  http_method = aws_api_gateway_method.get_fithistory.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for POST /api/user/fithistory
resource "aws_api_gateway_integration" "post_fithistory" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.fithistory.id
  http_method = aws_api_gateway_method.post_fithistory.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for GET /api/user/check
resource "aws_api_gateway_integration" "get_check" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.check.id
  http_method = aws_api_gateway_method.get_check.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# API Gateway Integration for POST /api/auth/login (using existing integration)
resource "aws_api_gateway_integration" "post_auth_login" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  resource_id = aws_api_gateway_resource.auth_login.id
  http_method = aws_api_gateway_method.post_auth_login.http_method

  integration_http_method = "POST"
  type                   = "AWS_PROXY"
  uri                    = aws_lambda_function.api_handler.invoke_arn
}

# Lambda permissions for API Gateway
resource "aws_lambda_permission" "api_gateway_get_profile" {
  statement_id  = "AllowExecutionFromAPIGatewayGETProfile"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/GET/api/user/profile"
}

resource "aws_lambda_permission" "api_gateway_post_profile" {
  statement_id  = "AllowExecutionFromAPIGatewayPOSTProfile"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/POST/api/user/profile"
}

resource "aws_lambda_permission" "api_gateway_get_build" {
  statement_id  = "AllowExecutionFromAPIGatewayGETBuild"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/GET/api/user/build"
}

resource "aws_lambda_permission" "api_gateway_post_build" {
  statement_id  = "AllowExecutionFromAPIGatewayPOSTBuild"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/POST/api/user/build"
}

resource "aws_lambda_permission" "api_gateway_get_fithistory" {
  statement_id  = "AllowExecutionFromAPIGatewayGETFitHistory"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/GET/api/user/fithistory"
}

resource "aws_lambda_permission" "api_gateway_post_fithistory" {
  statement_id  = "AllowExecutionFromAPIGatewayPOSTFitHistory"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/POST/api/user/fithistory"
}

resource "aws_lambda_permission" "api_gateway_get_check" {
  statement_id  = "AllowExecutionFromAPIGatewayGETCheck"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/GET/api/user/check"
}

resource "aws_lambda_permission" "api_gateway_post_auth_login" {
  statement_id  = "AllowExecutionFromAPIGatewayPOSTAuthLogin"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.api_handler.function_name
  principal     = "apigateway.amazonaws.com"
  source_arn    = "${aws_api_gateway_rest_api.api.execution_arn}/*/POST/api/auth/login"
}

# API Gateway Deployment
resource "aws_api_gateway_deployment" "deployment" {
  depends_on = [
    aws_api_gateway_integration.get_profile,
    aws_api_gateway_integration.post_profile,
    aws_api_gateway_integration.get_build,
    aws_api_gateway_integration.post_build,
    aws_api_gateway_integration.get_fithistory,
    aws_api_gateway_integration.post_fithistory,
    aws_api_gateway_integration.get_check,
    aws_api_gateway_integration.post_auth_login,
  ]

  rest_api_id = aws_api_gateway_rest_api.api.id

  # Force new deployment when there are changes
  triggers = {
    redeployment = sha1(jsonencode([
      aws_api_gateway_integration.get_profile,
      aws_api_gateway_integration.post_profile,
      aws_api_gateway_integration.get_build,
      aws_api_gateway_integration.post_build,
      aws_api_gateway_integration.get_fithistory,
      aws_api_gateway_integration.post_fithistory,
      aws_api_gateway_integration.get_check,
      aws_api_gateway_integration.post_auth_login,
    ]))
  }

  lifecycle {
    create_before_destroy = true
  }
}

# CloudWatch Log Group for API Gateway
resource "aws_cloudwatch_log_group" "api_gateway_logs" {
  name              = "/aws/apigateway/${var.project_name}-${var.environment}"
  retention_in_days = 7
}

# API Gateway Method Settings for detailed logging
resource "aws_api_gateway_method_settings" "all" {
  rest_api_id = aws_api_gateway_rest_api.api.id
  stage_name  = aws_api_gateway_stage.stage.stage_name
  method_path = "*/*"

  settings {
    # Enable detailed logging
    logging_level = "INFO"
    data_trace_enabled = true
    metrics_enabled = true
  }

  depends_on = [
    aws_api_gateway_stage.stage
  ]
}

# API Gateway Stage
resource "aws_api_gateway_stage" "stage" {
  deployment_id = aws_api_gateway_deployment.deployment.id
  rest_api_id   = aws_api_gateway_rest_api.api.id
  stage_name    = var.environment

  # Enable access logging
  access_log_settings {
    destination_arn = aws_cloudwatch_log_group.api_gateway_logs.arn
    format = jsonencode({
      requestId      = "$context.requestId"
      ip             = "$context.identity.sourceIp"
      caller         = "$context.identity.userAgent"
      user           = "$context.identity.user"
      requestTime    = "$context.requestTime"
      httpMethod     = "$context.httpMethod"
      resourcePath   = "$context.resourcePath"
      status         = "$context.status"
      protocol       = "$context.protocol"
      responseLength = "$context.responseLength"
      integrationLatency = "$context.integrationLatency"
      responseLatency    = "$context.responseLatency"
    })
  }

  # Enable execution logging
  xray_tracing_enabled = true

  depends_on = [
    aws_api_gateway_deployment.deployment
  ]

  lifecycle {
    create_before_destroy = true
  }
}
