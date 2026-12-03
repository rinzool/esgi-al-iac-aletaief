from helpers import lambda_exists, upload_source_code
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
    print(f"Lambda {FUNCTION_NAME} mise a jour dans {REGION} (runtime {RUNTIME}, timeout {TIMEOUT}s)")

    # Attente de la fin de la mise a jour de la configuration avant de modifier le code
    lambda_client.get_waiter("function_updated").wait(FunctionName=FUNCTION_NAME)

    # Mise a jour du code source a partir du fichier unique
    upload_source_code()
    print(f"Fichier {SOURCE_FILE} zippe et uploade sous la cle {OBJECT_KEY}")
    lambda_client.update_function_code(
        FunctionName=FUNCTION_NAME,
        S3Bucket=BUCKET_NAME,
        S3Key=OBJECT_KEY,
    )
    print(f"Code source de la lambda {FUNCTION_NAME} mis a jour")
else:
    print(f"Lambda {FUNCTION_NAME} inexistante dans {REGION}, rien a mettre a jour")