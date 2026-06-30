import pymysql

print("Testing PyMySQL...")

try:
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="goutham@23",
        database="eapcet2025",
        port=3306
    )

    print("SUCCESS!")

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM colleges")
    print(cursor.fetchone())

    conn.close()

except Exception as e:
    print("ERROR:", e)