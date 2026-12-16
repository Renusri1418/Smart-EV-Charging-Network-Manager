
from util.db_connection import DBConnection

try:
    connection = DBConnection.get_connection()
    print("Database connected successfully!")

    cursor = connection.cursor()
    cursor.execute("SELECT DB_NAME()")

    print("Connected Database:", cursor.fetchone()[0])

    cursor.close()
    connection.close()

except Exception as e:
    print("Database connection failed:", e)
