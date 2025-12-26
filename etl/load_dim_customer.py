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
INSERT INTO dim_customer (customer_id, full_name, email, phone, city, state, country)
SELECT DISTINCT
  customer_id, full_name, email, phone, city, state, country
FROM sales_staging.stg_customers
ON DUPLICATE KEY UPDATE
  full_name = VALUES(full_name),
  email = VALUES(email),
  phone = VALUES(phone),
  city = VALUES(city),
  state = VALUES(state),
  country = VALUES(country);
"""

cursor.execute(sql)
conn.commit()

print("dim_customer loaded successfully")

cursor.close()
conn.close()
