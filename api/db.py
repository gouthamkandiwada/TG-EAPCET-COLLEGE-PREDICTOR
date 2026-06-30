import pymysql

def get_connection():

    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="goutham@23",
        database="eapcet2025"
    )

    return connection