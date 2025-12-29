resource "aws_lambda_function" "api_lambda" {
  function_name = "serverless-api"
  filename      = "../lambda/lambda.zip"
  handler       = "handler.handler"
  runtime       = "python3.11"
  role          = aws_iam_role.lambda_exec.arn
  timeout       = 10

  source_code_hash = filebase64sha256("../lambda/lambda.zip")

  environment {
    variables = {
      TABLE_NAME = aws_dynamodb_table.items.name
      STAGE      = "dev"
    }
  }

}
