
import boto3
from datetime import datetime, timezone


BUCKET_NAME = "rev-2478-cashcow-daniel"
BASE_URL ="https://rev-2478-cashcow-daniel.s3.us-east-2.amazonaws.com"


def s3_upload(file):
    s3 = boto3.client("s3")

    key = f"files/{str(datetime.now(timezone.utc).timestamp())}-{file.filename}"

    s3.upload_fileobj(
        file.file,
        BUCKET_NAME,
        key,
        ExtraArgs={
            "ContentType": file.content_type or "application/octet-stream"
        },
    )

    return f"{BASE_URL}/{key}"
