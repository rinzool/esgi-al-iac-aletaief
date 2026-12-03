from helpers import bucket_exists, lambda_exists
from settings import BUCKET_NAME, FUNCTION_NAME, REGION, lambda_client, s3

print(f"Suppression des ressources dans {REGION}")

# Suppression de la lambda uniquement si elle existe
if lambda_exists(FUNCTION_NAME):
    lambda_client.delete_function(FunctionName=FUNCTION_NAME)
    print(f"Lambda {FUNCTION_NAME} supprimee dans {REGION}")
else:
    print(f"Lambda {FUNCTION_NAME} inexistante dans {REGION}, rien a supprimer")

# Suppression du bucket uniquement s'il existe
if bucket_exists(BUCKET_NAME):
    # Un bucket doit etre vide pour etre supprime : suppression de tous ses objets
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=BUCKET_NAME):
        objects = [{"Key": obj["Key"]} for obj in page.get("Contents", [])]
        if objects:
            s3.delete_objects(Bucket=BUCKET_NAME, Delete={"Objects": objects})
            print(f"{len(objects)} objet(s) supprime(s) du bucket {BUCKET_NAME}")

    s3.delete_bucket(Bucket=BUCKET_NAME)
    print(f"Bucket {BUCKET_NAME} supprime dans {REGION}")
else:
    print(f"Bucket {BUCKET_NAME} inexistant dans {REGION}, rien a supprimer")