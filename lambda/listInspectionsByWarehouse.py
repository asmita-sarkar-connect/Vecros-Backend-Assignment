import json
import boto3

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("VecrosInspectionTable")

def lambda_handler(event, context):
    try:
        warehouse_id = event["pathParameters"]["warehouseId"]

        response = table.query(
            KeyConditionExpression="PK = :pk AND begins_with(SK, :sk)",
            ExpressionAttributeValues={
                ":pk": f"WAREHOUSE#{warehouse_id}",
                ":sk": "INSPECTION#"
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
