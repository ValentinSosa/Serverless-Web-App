import json
import os
import boto3
import uuid

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])

HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type",
}

def handler(event, context):
    print("EVENT:", json.dumps(event))

    method = event.get("requestContext", {}).get("http", {}).get("method")

    # =====================
    # GET /
    # =====================
    if method == "GET":
        response = table.scan()
        return {
            "statusCode": 200,
            "headers": HEADERS,
            "body": json.dumps(response.get("Items", []))
        }

    # =====================
    # POST /
    # =====================
    if method == "POST":
        if not event.get("body"):
            return {
                "statusCode": 400,
                "headers": HEADERS,
                "body": json.dumps({"message": "Body requerido"})
            }

        body = json.loads(event["body"])

        if "content" not in body:
            return {
                "statusCode": 400,
                "headers": HEADERS,
                "body": json.dumps({"message": "Campo 'content' requerido"})
            }

        item = {
            "id": str(uuid.uuid4()),
            "content": body["content"]
        }

        table.put_item(Item=item)

        return {
            "statusCode": 201,
            "headers": HEADERS,
            "body": json.dumps(item)
        }

    # =====================
    # METHOD NOT ALLOWED
    # =====================
    return {
        "statusCode": 405,
        "headers": HEADERS,
        "body": json.dumps({"message": "Method Not Allowed"})
    }
