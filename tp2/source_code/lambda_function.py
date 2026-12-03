from datetime import datetime
import json
import os

import boto3


def lambda_handler(event, context):
    client = boto3.client("lambda")

    # Le nom de la lambda Users de la region est fourni par variable d'environnement eet l'user id est lu dans l'evenement d'entree
    response = client.invoke(
        FunctionName=os.environ["USERS_FUNCTION_NAME"],
        Payload=json.dumps({"uid": event["uid"]}),
    )
    content = json.loads(response["Payload"].read().decode())

    year = content["birthyear"]
    return {"age": datetime.now().year - year}