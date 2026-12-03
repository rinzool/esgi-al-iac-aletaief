from helpers import lambda_exists
from settings import FUNCTION_NAME, HANDLER, REGION, ROLE_ARN, RUNTIME, TIMEOUT, lambda_client

# Mise a jour de la configuration de la lambda uniquement si elle existe
if lambda_exists(FUNCTION_NAME):
    lambda_client.update_function_configuration(
        FunctionName=FUNCTION_NAME,
        Role=ROLE_ARN,
        Handler=HANDLER,
        Runtime=RUNTIME,
        Timeout=TIMEOUT,
    )
    print(f"Lambda {FUNCTION_NAME} mise a jour dans {REGION} (runtime {RUNTIME}, timeout {TIMEOUT}s)")
else:
    print(f"Lambda {FUNCTION_NAME} inexistante dans {REGION}, rien a mettre a jour")