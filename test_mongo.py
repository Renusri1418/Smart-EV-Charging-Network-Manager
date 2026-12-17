
from util.mongo_connection import MongoConnection

try:
    database = MongoConnection.get_database()

    database.command("ping")

    print("MongoDB connected successfully!")
    print("Database:", database.name)

except Exception as e:
    print("MongoDB connection failed:", e)
