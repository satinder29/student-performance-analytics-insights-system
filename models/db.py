import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root@6000",
        database="student_analytics"
    )
    return connection