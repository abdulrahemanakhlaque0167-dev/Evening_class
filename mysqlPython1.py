'''
import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah"
)
# print(conn)
mycursor=conn.cursor()
# mycursor.execute("CREATE DATABASE company")
mycursor.execute("DROP DATABASE company")
mycursor.execute("SHOW DATABASES")

for x in mycursor:
    print(x)
'''

import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah"
)
#print(conn)
mycursor=conn.cursor()
#mycursor.execute("DROP DATABASE company")
mycursor.execute("SHOW DATABASES")

for x in mycursor:
    print(x)