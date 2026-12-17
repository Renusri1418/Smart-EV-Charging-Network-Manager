
import unittest
from datetime import datetime, timezone, timedelta

from dao.activity_logger import ActivityLogger
from util.mongo_connection import MongoConnection


class TestActivityLogger(unittest.TestCase):

    def setUp(self):
        self.record_id = "TEST-EV-001"

    def tearDown(self):
        database = MongoConnection.get_database()
        database["activity_logs"].delete_many({
            "record_id": self.record_id
        })

    def test_log_activity(self):
        result = ActivityLogger.log_activity(
            "TEST_CREATE",
            self.record_id,
            "Test User",
            {"message": "Testing activity logger"}
        )
        self.assertTrue(result)

    def test_get_logs_by_record(self):
        ActivityLogger.log_activity(
            "TEST_CREATE",
            self.record_id,
            "Test User"
        )

        logs = ActivityLogger.get_logs_by_record(self.record_id)

        self.assertGreaterEqual(len(logs), 1)
        self.assertEqual(logs[0]["actor"], "Test User")

    def test_get_logs_by_date(self):
        now = datetime.now(timezone.utc)

        ActivityLogger.log_activity(
            "TEST_UPDATE",
            self.record_id,
            "Test User"
        )

        logs = ActivityLogger.get_logs_by_date(
            now - timedelta(minutes=1),
            datetime.now(timezone.utc) + timedelta(minutes=1)
        )

        self.assertGreaterEqual(len(logs), 1)

    def test_operation_counts(self):
        ActivityLogger.log_activity(
            "TEST_CREATE",
            self.record_id,
            "Test User"
        )

        counts = ActivityLogger.get_operation_counts()

        self.assertGreaterEqual(len(counts), 1)


if __name__ == "__main__":
    unittest.main()
