resource "aws_iam_role" "lambda_role" {
  name = "EsgiAlM2LambdaALetaiefTp3Exo1"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      },
    ]
  })

  tags = {
    school    = "esgi"
    promotion = "al-m2"
    user      = "ALetaief"
  }
}