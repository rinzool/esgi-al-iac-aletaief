import io
import os
import zipfile

from botocore.exceptions import ClientError

from settings import BUCKET_NAME, OBJECT_KEY, SOURCE_FILE, lambda_client, s3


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


def upload_source_code():
    # Creation du zip en memoire a partir du code source unique, puis depot sur S3
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.write(SOURCE_FILE, arcname=os.path.basename(SOURCE_FILE))
    s3.put_object(Bucket=BUCKET_NAME, Key=OBJECT_KEY, Body=buffer.getvalue())