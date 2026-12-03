import boto3
from botocore.exceptions import ClientError

REGION = "eu-west-3"
PROFILE = "esgi"
USERNAME = "ALetaief"
BUCKET_NAME = f"esgi-paris-al-m2-iac-{USERNAME.lower()}-tp2"
SOURCE_FILE = "source_code/source_code_paris.zip"
OBJECT_KEY = "source_code_paris.zip"
FUNCTION_NAME = f"EsgiAlM2{USERNAME}Tp2Paris"
ROLE_ARN = f"arn:aws:iam::815270442346:role/EsgiAlM2Lambda{USERNAME}Paris"
HANDLER = "lambda_function.lambda_handler"
RUNTIME = "python3.13"
TAGS = {"school": "esgi", "promotion": "al-m2", "user": USERNAME}

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
lambda_client = session.client("lambda")


def bucket_exists(bucket_name):
    # head_bucket renvoie une erreur 404 si le bucket n'existe pas
    try:
        s3.head_bucket(Bucket=bucket_name)
        return True
    except ClientError as error:
        if error.response["Error"]["Code"] == "404":
            return False
        raise


def lambda_exists(function_name):
    try:
        lambda_client.get_function(FunctionName=function_name)
        return True
    except ClientError as error:
        if error.response["Error"]["Code"] == "ResourceNotFoundException":
            return False
        raise


# Creation du bucket uniquement s'il n'existe pas deja
if not bucket_exists(BUCKET_NAME):
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": REGION},
    )

# Ajout des tags
s3.put_bucket_tagging(
    Bucket=BUCKET_NAME,
    Tagging={
        "TagSet": [
            {"Key": "school", "Value": "esgi"},
            {"Key": "promotion", "Value": "al-m2"},
            {"Key": "user", "Value": USERNAME},
        ]
    },
)

# Upload du code source de la lambda sur le bucket
s3.upload_file(SOURCE_FILE, BUCKET_NAME, OBJECT_KEY)

# Creation de la lambda uniquement si elle n'existe pas deja
if not lambda_exists(FUNCTION_NAME):
    lambda_client.create_function(
        FunctionName=FUNCTION_NAME,
        Role=ROLE_ARN,
        Handler=HANDLER,
        Runtime=RUNTIME,
        Code={"S3Bucket": BUCKET_NAME, "S3Key": OBJECT_KEY},
        Tags=TAGS,
    )