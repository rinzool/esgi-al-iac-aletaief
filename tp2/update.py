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
    TIMEOUT,
    lambda_client,
)

print(f"Mise a jour des ressources dans {REGION}")

# Mise a jour de la lambda uniquement si elle existe
if lambda_exists(FUNCTION_NAME):
    lambda_client.update_function_configuration(
        FunctionName=FUNCTION_NAME,
        Role=ROLE_ARN,
        Handler=HANDLER,
        Runtime=RUNTIME,
        Timeout=TIMEOUT,
        Environment=ENVIRONMENT,
    )
    # Attente de la fin de la mise a jour de la configuration avant de modifier le code
    lambda_client.get_waiter("function_updated").wait(FunctionName=FUNCTION_NAME)
    print(f"Lambda {FUNCTION_NAME} mise a jour dans {REGION} (runtime {RUNTIME}, timeout {TIMEOUT}s)")

    # Mise a jour du code source uniquement si le bucket qui doit le recevoir existe
    if bucket_exists(BUCKET_NAME):
        upload_source_code()
        print(f"Fichier {SOURCE_FILE} zippe et uploade sous la cle {OBJECT_KEY}")
        lambda_client.update_function_code(
            FunctionName=FUNCTION_NAME,
            S3Bucket=BUCKET_NAME,
            S3Key=OBJECT_KEY,
        )
        # Attente de la fin de la mise a jour du code
        lambda_client.get_waiter("function_updated").wait(FunctionName=FUNCTION_NAME)
        print(f"Code source de la lambda {FUNCTION_NAME} mis a jour")
    else:
        print(f"Bucket {BUCKET_NAME} inexistant, code source non mis a jour (lancer create.py)")
else:
    print(f"Lambda {FUNCTION_NAME} inexistante dans {REGION}, rien a mettre a jour")