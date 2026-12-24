import mysql.connector

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="sales_management"
)
mycursor=conn.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS sales_management")
mycursor.execute("USE sales_management")

q = '''
CREATE TABLE IF NOT EXISTS sales (
    id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(255),
    customer_name VARCHAR(255),
    quantity INT,
    price DECIMAL(10, 2)
)
'''

# mycursor.execute(q)


# print("Database and table created successfully.")
# conn.close()