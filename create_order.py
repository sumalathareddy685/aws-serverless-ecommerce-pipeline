import json
import uuid
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EcommerceOrders')

def lambda_handler(event, context):
    try:
        # API Gateway nundi vache body ni parse cheyadam
        body = json.loads(event.get('body', '{}'))
        
        order_id = str(uuid.uuid4())
        customer_name = body.get('customerName', 'Unknown')
        product_name = body.get('productName', 'Unknown')
        amount = body.get('amount', 0)
        
        item = {
            'orderId': order_id,
            'customerName': customer_name,
            'productName': product_name,
            'amount': str(amount),
            'status': 'PENDING',
            'createdAt': datetime.utcnow().isoformat()
        }
        
        # DynamoDB lo save cheyadam
        table.put_item(Item=item)
        
        return {
            'statusCode': 201,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({
                'message': 'Order successfully placed!',
                'orderId': order_id,
                'status': 'PENDING'
            })
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }

