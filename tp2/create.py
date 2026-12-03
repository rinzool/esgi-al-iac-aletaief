from helpers import bucket_exists, lambda_exists, upload_source_code
from settings import (
    BUCKET_NAME,
    ENVIRONMENT,
    FUNCTION_NAME,
    HANDLER,
    OBJECT_KEY,
    REGION,
    ROLE_ARN,
    RUNTIME,
    SOURCE_FILE,
    TAGS,
    TIMEOUT,
    lambda_client,
    s3,
)

print(f"Creation des ressources dans {REGION}")

# Creation du bucket uniquement s'il n'existe pas deja
if not bucket_exists(BUCKET_NAME):
    s3.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": REGION},
    )
    print(f"Bucket {BUCKET_NAME} cree dans {REGION}")
else:
    print(f"Bucket {BUCKET_NAME} deja existant")

# Ajout des tags
s3.put_bucket_tagging(
    Bucket=BUCKET_NAME,
    Tagging={
        "TagSet": [{"Key": key, "Value": value} for key, value in TAGS.items()]
    },
)
print(f"Tags appliques sur le bucket {BUCKET_NAME}")

# Upload du code source de la lambda sur le bucket
upload_source_code()
print(f"Fichier {SOURCE_FILE} zippe et uploade sous la cle {OBJECT_KEY}")

# Creation de la lambda uniquement si elle n'existe pas deja
if not lambda_exists(FUNCTION_NAME):
    lambda_client.create_function(
        FunctionName=FUNCTION_NAME,
        Role=ROLE_ARN,
        Handler=HANDLER,
        Runtime=RUNTIME,
        Timeout=TIMEOUT,
        Environment=ENVIRONMENT,
        Code={"S3Bucket": BUCKET_NAME, "S3Key": OBJECT_KEY},
        Tags=TAGS,
    )
    # Attente que la lambda soit active (State = Active) avant toute modification
    lambda_client.get_waiter("function_active_v2").wait(FunctionName=FUNCTION_NAME)
    print(f"Lambda {FUNCTION_NAME} creee dans {REGION}")
else:
    print(f"Lambda {FUNCTION_NAME} deja existante")