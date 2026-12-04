# Lambda de l'exercice 1, deployee a partir de l'archive app.zip
resource "aws_lambda_function" "lambda" {
  function_name = "EsgiAlM2ALetaiefTp3Exo1"
  role          = aws_iam_role.lambda_role.arn
  handler       = "app.handler"
  runtime       = "python3.13"

  # Archive zip construite en Q4
  filename         = "app.zip"
  source_code_hash = filebase64sha256("app.zip") # expliqué en reponses.md

  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = "ALetaief"
  }
}