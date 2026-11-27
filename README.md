# aws-serverless-ecommerce-pipeline
Event-driven Serverless E-commerce Order Processing &amp; Real-Time Analytics Pipeline on aws
Serverless E-Commerce Order Processing & Real-Time Analytics Pipeline (AWS)

An end-to-end, event-driven serverless backend built on AWS that handles order ingestion, asynchronous payment confirmation, email notifications, fault-tolerant retries, and SQL-based data lake analytics.

## Architecture

```text
Client (POST /orders)
   |
   v
[Amazon API Gateway (HTTP API)]
   |
   v
[AWS Lambda: CreateOrderFunction] ---> [Amazon DynamoDB: EcommerceOrders (PENDING)]
   |
   v
[Amazon EventBridge (OrderPlaced Event)]
   |
   +---> [Amazon SQS: PaymentQueue] ---> (Failed 3x) ---> [Amazon SQS: PaymentDLQ]
            |
            v
     [AWS Lambda: PaymentWorkerFunction]
            |
            +---> Updates DynamoDB Status to CONFIRMED
            +---> Publishes Email Notification via [Amazon SNS]
            +---> Archives JSON Record to [Amazon S3 Data Lake] ---> [Amazon Athena SQL Analytics]
```

## AWS Services Used
- **Amazon API Gateway (HTTP API):** Exposes `POST /orders` REST endpoint.
- **AWS Lambda (Python 3.12):** Serverless compute for order ingestion (`CreateOrderFunction`) and asynchronous processing (`PaymentWorkerFunction`).
- **Amazon DynamoDB:** Low-latency NoSQL store tracking order lifecycle (`PENDING` -> `CONFIRMED`).
- **Amazon EventBridge:** Decouples services via custom `OrderPlaced` domain events.
- **Amazon SQS & Dead Letter Queue (DLQ):** Buffers events for asynchronous workers and isolates failed messages after 3 retries.
- **Amazon SNS:** Delivers automated email notifications upon order confirmation.
- **Amazon S3 & Amazon Athena:** Stores processed order JSON documents in a data lake and runs serverless SQL analytics.

## Repository Structure
```text
├── README.md
├── lambda/
│ ├── create_order.py
│ └── payment_worker.py
└── sql/
    └── athena_analytics.sql
```

## Testing the API
Send a sample order using `curl` or PowerShell:

```bash
curl -X POST https://<YOUR_API_ID>.execute-api.<REGION>.amazonaws.com/orders \
  -H "Content-Type: application/json" \
  -d '{"customerName": "Rahul", "productName": "Wireless Mouse", "amount": 1200}'
```

## Key Architectural Highlights
- **Decoupled & Scalable:** Traffic spikes are absorbed by SQS without overwhelming downstream consumers.
- **Idempotent Processing:** Uses deterministic `orderID` keys in DynamoDB and S3 to safely handle at-least-once SQS delivery.
- **Zero Idle Cost:** Built 100% on pay-per-use serverless primitives within AWS Free Tier limits
