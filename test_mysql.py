import pymysql

conn = pymysql.connect(
    host = 'localhost',
    user = 'root',
    password = '',
    database = 'fastapi_lab'
)

cursor = conn.cursor()
cursor.execute("select * from todos;")
print(cursor.fetchall())
conn.close()