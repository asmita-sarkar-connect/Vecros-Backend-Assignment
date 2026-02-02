import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("VecrosInspectionTable")

def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))

        warehouse_id = body.get("warehouseId")
        drone_id = body.get("droneId")

        if not warehouse_id or not drone_id:
            return {
                "statusCode": 400,
                "body": json.dumps({
                    "message": "warehouseId and droneId are required"
                })
            }

        inspection_id = str(uuid.uuid4())
        created_at = datetime.utcnow().isoformat()

        item = {
            "PK": f"WAREHOUSE#{warehouse_id}",
            "SK": f"INSPECTION#{inspection_id}",
            "warehouseId": warehouse_id,
            "droneId": drone_id,
            "inspectionId": inspection_id,
            "createdAt": created_at
        }

        table.put_item(Item=item)

        return {
            "statusCode": 201,
            "body": json.dumps(item)
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "message": "Internal server error",
                "error": str(e)
            })
        }
