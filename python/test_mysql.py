import mysql.connector

print("Testing connection")

try:
    print("Connecting...")
    print("HOST = localhost")
    print("USER = root")
    print("DATABASE = eapcet2025")

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="goutham@23",
        database="eapcet2025",
        connection_timeout=5
    )

    print("CONNECTED SUCCESSFULLY")
    

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM colleges")

    result = cursor.fetchone()

    print("Rows:", result)

    connection.close()

except Exception as e:
    print("ERROR:")
    print(e)