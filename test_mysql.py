import os
import pymysql

conn = pymysql.connect(
    host='localhost',
    user='root',
    password=os.environ.get("DB_PASSWORD", ""),
    database='fastapi_lab'
)

cursor = conn.cursor()
cursor.execute("select * from todos;")
print(cursor.fetchall())
conn.close()
