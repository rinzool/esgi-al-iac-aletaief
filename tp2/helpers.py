import io
import json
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


def object_exists(bucket_name, object_key):
    # head_object renvoie une erreur 404 si l'objet (ou le bucket) n'existe pas
    try:
        s3.head_object(Bucket=bucket_name, Key=object_key)
        return True
    except ClientError as error:
        if error.response["Error"]["Code"] in ("404", "NoSuchKey", "NoSuchBucket"):
            return False
        raise


def lambda_works(function_name, uid):
    # Invocation de la lambda avec un user id : elle doit repondre sans erreur avec un age entier
    try:
        response = lambda_client.invoke(
            FunctionName=function_name,
            Payload=json.dumps({"uid": uid}),
        )
    except ClientError:
        return False
    if "FunctionError" in response:
        return False
    content = json.loads(response["Payload"].read().decode())
    return isinstance(content, dict) and isinstance(content.get("age"), int)


def upload_source_code():
    # Creation du zip en memoire a partir du code source unique, puis depot sur S3
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.write(SOURCE_FILE, arcname=os.path.basename(SOURCE_FILE))
    s3.put_object(Bucket=BUCKET_NAME, Key=OBJECT_KEY, Body=buffer.getvalue())