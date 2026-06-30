import boto3
import os
from config import (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_REGION, S3_BUCKET_NAME)

s3 = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION
)


def upload_image(local_path, s3_key):
    s3.upload_file(
        Filename=local_path,
        Bucket=S3_BUCKET_NAME,
        Key=s3_key
    )

    return s3_key

def download_file(s3_key, local_path):
    os.makedirs(os.path.dirname(local_path), exist_ok=True)

    s3.download_file(
        S3_BUCKET_NAME,
        s3_key,
        local_path
    )

    return local_path