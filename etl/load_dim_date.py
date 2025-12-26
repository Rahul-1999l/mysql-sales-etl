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
INSERT INTO sales_dw.dim_date (date_key, full_date, year, month, day)
SELECT DISTINCT
  DATE_FORMAT(order_date, '%Y%m%d') AS date_key,
  DATE(order_date) AS full_date,
  YEAR(order_date) AS year,
  MONTH(order_date) AS month,
  DAY(order_date) AS day
FROM sales_staging.stg_sales
WHERE order_date IS NOT NULL
ON DUPLICATE KEY UPDATE
  year = VALUES(year),
  month = VALUES(month),
  day = VALUES(day);
"""

cursor.execute(sql)
conn.commit()

print("dim_date loaded successfully")

cursor.close()
conn.close()
