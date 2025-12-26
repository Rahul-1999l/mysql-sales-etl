import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="etl_user",
    password="etl_pass123",
    database="sales_dw"
)
cursor = conn.cursor()

# stg_sales has product_name, not product_id.
# We'll use product_name as the business id for now.
sql = """
INSERT INTO dim_product (product_id, product_name, category)
SELECT DISTINCT
  product_name AS product_id,
  product_name AS product_name,
  NULL AS category
FROM sales_staging.stg_sales
WHERE product_name IS NOT NULL
ON DUPLICATE KEY UPDATE
  product_name = VALUES(product_name),
  category = VALUES(category);
"""

cursor.execute(sql)
conn.commit()

print("dim_product loaded successfully")

cursor.close()
conn.close()
