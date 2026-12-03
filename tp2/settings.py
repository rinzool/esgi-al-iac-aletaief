import json
import os
import sys

import boto3

# Lecture du fichier de configuration passe en argument (ex : config/paris.json)
with open(sys.argv[1], encoding="utf-8") as config_file:
    config = json.load(config_file)

# Lecture du fichier de configuration commun a toutes les regions
with open("config/common.json", encoding="utf-8") as common_file:
    common = json.load(common_file)

# Elements propres a la region (issus du fichier de configuration)
REGION = config["region"]
LOCATION = config["location"]
SOURCE_FILE = config["source_file"]

# Elements communs a toutes les regions (issus du fichier de configuration commun)
PROFILE = common["profile"]
USERNAME = common["username"]
ACCOUNT_ID = common["account_id"]
HANDLER = common["handler"]
RUNTIME = common["runtime"]
TIMEOUT = common["timeout"]
TAGS = {**common["tags"], "user": USERNAME}

# Noms des ressources
BUCKET_NAME = f"esgi-{LOCATION.lower()}-al-m2-iac-{USERNAME.lower()}-tp2"
OBJECT_KEY = os.path.basename(SOURCE_FILE)
FUNCTION_NAME = f"EsgiAlM2{USERNAME}Tp2{LOCATION}"
ROLE_ARN = f"arn:aws:iam::{ACCOUNT_ID}:role/EsgiAlM2Lambda{USERNAME}{LOCATION}"

# Session et clients AWS partages par tous les scripts
session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")
lambda_client = session.client("lambda")