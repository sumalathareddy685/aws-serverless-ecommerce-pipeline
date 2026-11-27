CREATE EXTERNAL TABLE IF NOT EXISTS ecommerce_orders (
  orderID string,
  customerName string,
  productName string,
  amount string,
  status string,
  createdAt string,
  processedAt string
)
ROW FORMAT SERDE 'org.openx.data.jsonserde.JsonSerDe'
LOCATION 's3://ecommerce-orders-analytics-649322821327/orders/';

