import boto3

REGION = "eu-west-3"
PROFILE = "esgi"
USERNAME = "ALetaief"
BUCKET_NAME = f"esgi-paris-al-m2-iac-{USERNAME.lower()}-tp2"

session = boto3.Session(profile_name=PROFILE, region_name=REGION)
s3 = session.client("s3")

# Creation du bucket
s3.create_bucket(
    Bucket=BUCKET_NAME,
    CreateBucketConfiguration={"LocationConstraint": REGION},
)

# Ajout des tags
s3.put_bucket_tagging(
    Bucket=BUCKET_NAME,
    Tagging={
        "TagSet": [
            {"Key": "school", "Value": "esgi"},
            {"Key": "promotion", "Value": "al-m2"},
            {"Key": "user", "Value": USERNAME},
        ]
    },
)