from botocore.exceptions import ClientError

from settings import lambda_client, s3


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
    # get_function renvoie l'erreur ResourceNotFoundException si la lambda n'existe pas
    try:
        lambda_client.get_function(FunctionName=function_name)
        return True
    except ClientError as error:
        if error.response["Error"]["Code"] == "ResourceNotFoundException":
            return False
        raise