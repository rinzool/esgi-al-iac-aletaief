from datetime import datetime
import json

import boto3

# à verifier demain : FunctionName et payload peuvent ils partir en configs par region aussi comme les autres ? et dans ce cas la on optimise encore en obtenant un seule code source pour les deux ? (pour moi c faisable mets peut etre c volu que ça reste ici )
def lambda_handler(event, context):
    client = boto3.client("lambda")

    response = client.invoke(
        FunctionName="EsgiAlM2UsersFrankfurt", Payload=json.dumps({"uid": "uid42"})
    )
    content = json.loads(response["Payload"].read().decode())

    year = content["birthyear"]
    return {"age": datetime.now().year - year}
