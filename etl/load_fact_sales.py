import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="etl_user",
    password="etl_pass123",
    database="sales_dw"
)
cursor = conn.cursor()

sql = """
INSERT INTO fact_sales (
    order_id,
    date_key,
    customer_key,
    product_name,
    quantity,
    unit_price,
    total_amount
)
SELECT
    s.order_id,
    d.date_key,
    c.customer_key,
    s.product_name,
    s.quantity,
    s.unit_price,
    (s.quantity * s.unit_price) AS total_amount
FROM sales_staging.stg_sales s
JOIN sales_dw.dim_date d
  ON d.full_date = DATE(s.order_date)
JOIN sales_dw.dim_customer c
  ON c.customer_id = s.customer_id
WHERE s.order_id IS NOT NULL
ON DUPLICATE KEY UPDATE
    date_key = VALUES(date_key),
    customer_key = VALUES(customer_key),
    product_name = VALUES(product_name),
    quantity = VALUES(quantity),
    unit_price = VALUES(unit_price),
    total_amount = VALUES(total_amount);
"""

cursor.execute(sql)
conn.commit()

print("fact_sales loaded successfully")

cursor.close()
conn.close()
