
from datetime import datetime, timezone
from util.mongo_connection import MongoConnection


class ActivityLogger:

    @staticmethod
    def log_activity(operation, record_id, actor, details=None):
        database = MongoConnection.get_database()

        log_entry = {
            "operation": operation,
            "record_id": str(record_id),
            "actor": actor,
            "timestamp": datetime.now(timezone.utc),
            "details": details or {}
        }

        database["activity_logs"].insert_one(log_entry)
        return True

    @staticmethod
    def get_logs_by_record(record_id):
        database = MongoConnection.get_database()

        return list(database["activity_logs"].find({
            "record_id": str(record_id)
        }))

    @staticmethod
    def get_logs_by_date(start_date, end_date):
        database = MongoConnection.get_database()

        return list(database["activity_logs"].find({
            "timestamp": {
                "$gte": start_date,
                "$lte": end_date
            }
        }).sort("timestamp", -1))

    @staticmethod
    def get_operation_counts():
        database = MongoConnection.get_database()

        pipeline = [
            {
                "$group": {
                    "_id": "$operation",
                    "total": {"$sum": 1}
                }
            },
            {"$sort": {"total": -1}}
        ]

        return list(database["activity_logs"].aggregate(pipeline))
