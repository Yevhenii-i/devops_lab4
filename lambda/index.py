import json
import boto3

s3 = boto3.client("s3")

def handler(event, context):
    bucket = "berezin-lab4-api-test"
    key = "data.txt"

    obj = s3.get_object(Bucket=bucket, Key=key)
    content = obj["Body"].read().decode("utf-8")

    return {
        "statusCode": 200,
        "body": json.dumps({"message": content})
    }
