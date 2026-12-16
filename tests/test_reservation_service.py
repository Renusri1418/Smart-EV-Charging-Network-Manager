
import unittest
from datetime import datetime, timedelta

from dao.reservation_service_impl import ReservationServiceImpl
from entity.reservation import Reservation

from exception.reservation_conflict_exception import ReservationConflictException
from exception.invalid_connector_exception import InvalidConnectorException
from exception.charger_unavailable_exception import ChargerUnavailableException


class TestReservationService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = ReservationServiceImpl()

    def test_get_all_reservations(self):
        reservations = self.service.get_all_reservations()
        self.assertGreaterEqual(len(reservations), 15)

    def test_get_existing_reservation(self):
        reservation = self.service.get_reservation(1)
        self.assertEqual(reservation.reservation_id, 1)

    def test_create_and_cancel_reservation(self):
        start = datetime.now() + timedelta(days=30)
        end = start + timedelta(hours=1)

        reservation = Reservation(
            driver_id=1,
            vehicle_id=1,
            charger_id=1,
            start_time=start,
            end_time=end,
            status="Requested"
        )

        reservation_id = self.service.create_reservation(reservation)

        self.assertIsNotNone(reservation_id)
        self.assertTrue(
            self.service.cancel_reservation(reservation_id)
        )

    def test_overlapping_reservation(self):
        start = datetime.now() + timedelta(days=40)
        end = start + timedelta(hours=2)

        first = Reservation(
            driver_id=1, vehicle_id=1, charger_id=1,
            start_time=start, end_time=end
        )

        reservation_id = self.service.create_reservation(first)

        try:
            overlapping = Reservation(
                driver_id=1, vehicle_id=1, charger_id=1,
                start_time=start + timedelta(minutes=30),
                end_time=end + timedelta(minutes=30)
            )

            with self.assertRaises(ReservationConflictException):
                self.service.create_reservation(overlapping)

        finally:
            self.service.cancel_reservation(reservation_id)

    def test_invalid_connector(self):
        start = datetime.now() + timedelta(days=50)
        end = start + timedelta(hours=1)

        reservation = Reservation(
            driver_id=5,
            vehicle_id=5,
            charger_id=1,
            start_time=start,
            end_time=end
        )

        with self.assertRaises(InvalidConnectorException):
            self.service.create_reservation(reservation)

    def test_charger_unavailable(self):
        start = datetime.now() + timedelta(days=60)
        end = start + timedelta(hours=1)

        from util.db_connection import DBConnection

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()
            cursor.execute("""
                UPDATE Charger
                SET Status = 'Maintenance'
                WHERE ChargerID = 1
            """)
            connection.commit()

        finally:
            connection.close()

        try:
            reservation = Reservation(
                driver_id=1,
                vehicle_id=1,
                charger_id=1,
                start_time=start,
                end_time=end
            )

            with self.assertRaises(ChargerUnavailableException):
                self.service.create_reservation(reservation)

        finally:
            connection = DBConnection.get_connection()
            try:
                cursor = connection.cursor()
                cursor.execute("""
                    UPDATE Charger
                    SET Status = 'Available'
                    WHERE ChargerID = 1
                """)
                connection.commit()
            finally:
                connection.close()


if __name__ == "__main__":
    unittest.main()
