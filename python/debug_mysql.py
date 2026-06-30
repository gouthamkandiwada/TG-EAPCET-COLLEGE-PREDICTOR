import mysql.connector

print("Step 1")

try:
    print("Step 2")

    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="goutham@23",
        database="eapcet2025",
        connection_timeout=5
    )

    print("Step 3")
    print("Connected Successfully")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM colleges")

    print(cursor.fetchone())

    conn.close()

except Exception as e:
    print("ERROR:")
    print(e)