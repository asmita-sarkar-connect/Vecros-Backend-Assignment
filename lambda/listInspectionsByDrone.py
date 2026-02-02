import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("VecrosInspectionTable")

def lambda_handler(event, context):
    try:
        drone_id = event["pathParameters"]["droneId"]

        response = table.query(
            IndexName="drone-index",
            KeyConditionExpression="droneId = :d",
            ExpressionAttributeValues={
                ":d": drone_id
            }
        )

        return {
            "statusCode": 200,
            "body": json.dumps(response.get("Items", []))
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "message": "Internal server error",
                "error": str(e)
            })
        }
