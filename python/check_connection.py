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

    cur = conn.cursor()

    cur.execute("SELECT DATABASE();")

    result = cur.fetchone()

    print("Connected Database =", result)

    conn.close()

    print("Step 4")

except Exception as e:
    print("ERROR")
    print(type(e))
    print(e)