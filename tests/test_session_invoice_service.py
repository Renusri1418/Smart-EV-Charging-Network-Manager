
import unittest
from datetime import datetime, timedelta
from decimal import Decimal

from dao.charging_session_service_impl import ChargingSessionServiceImpl
from dao.invoice_service_impl import InvoiceServiceImpl

from entity.reservation import Reservation
from dao.reservation_service_impl import ReservationServiceImpl

from exception.ev_charging_exception import EVChargingException
from exception.insufficient_wallet_balance_exception import InsufficientWalletBalanceException
from util.db_connection import DBConnection


class TestSessionInvoiceService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.session_service = ChargingSessionServiceImpl()
        cls.invoice_service = InvoiceServiceImpl()
        cls.reservation_service = ReservationServiceImpl()

    def test_get_existing_session(self):
        session = self.session_service.get_session(1)
        self.assertEqual(session.session_id, 1)

    def test_get_all_sessions(self):
        sessions = self.session_service.get_all_sessions()
        self.assertGreaterEqual(len(sessions), 15)

    def test_get_existing_invoice(self):
        invoice = self.invoice_service.get_invoice(1)
        self.assertEqual(invoice.invoice_id, 1)

    def test_get_all_invoices(self):
        invoices = self.invoice_service.get_all_invoices()
        self.assertGreaterEqual(len(invoices), 15)

    def test_generate_and_pay_invoice(self):
        start = datetime.now() + timedelta(days=100)
        end = start + timedelta(hours=1)

        reservation = Reservation(
            driver_id=1,
            vehicle_id=1,
            charger_id=1,
            start_time=start,
            end_time=end
        )

        reservation_id = self.reservation_service.create_reservation(
            reservation
        )

        session_id = None

        try:
            session_id = self.session_service.start_session(reservation_id)
            self.session_service.end_session(session_id, Decimal("2"))

            invoice_id = self.invoice_service.generate_invoice(session_id)

            invoice = self.invoice_service.get_invoice(invoice_id)
            self.assertEqual(invoice.amount, Decimal("36.00"))
            self.assertEqual(invoice.payment_status, "Pending")

            self.assertTrue(self.invoice_service.pay_invoice(invoice_id))

            paid_invoice = self.invoice_service.get_invoice(invoice_id)
            self.assertEqual(paid_invoice.payment_status, "Paid")

        finally:
            connection = DBConnection.get_connection()
            try:
                cursor = connection.cursor()
                cursor.execute(
                    "DELETE FROM Invoice WHERE SessionID = ?",
                    session_id
                ) if session_id else None

                if session_id:
                    cursor.execute(
                        "DELETE FROM ChargingSession WHERE SessionID = ?",
                        session_id
                    )

                cursor.execute(
                    "DELETE FROM Reservation WHERE ReservationID = ?",
                    reservation_id
                )
                connection.commit()
            finally:
                connection.close()

    def test_insufficient_wallet_balance(self):
        start = datetime.now() + timedelta(days=110)
        end = start + timedelta(hours=1)

        reservation = Reservation(
            driver_id=1,
            vehicle_id=1,
            charger_id=1,
            start_time=start,
            end_time=end
        )

        reservation_id = self.reservation_service.create_reservation(
            reservation
        )

        session_id = None

        try:
            session_id = self.session_service.start_session(reservation_id)
            self.session_service.end_session(session_id, Decimal("10000"))

            invoice_id = self.invoice_service.generate_invoice(session_id)

            with self.assertRaises(InsufficientWalletBalanceException):
                self.invoice_service.pay_invoice(invoice_id)

            invoice = self.invoice_service.get_invoice(invoice_id)
            self.assertEqual(invoice.payment_status, "Pending")

        finally:
            connection = DBConnection.get_connection()
            try:
                cursor = connection.cursor()

                if session_id:
                    cursor.execute(
                        "DELETE FROM Invoice WHERE SessionID = ?",
                        session_id
                    )
                    cursor.execute(
                        "DELETE FROM ChargingSession WHERE SessionID = ?",
                        session_id
                    )

                cursor.execute(
                    "DELETE FROM Reservation WHERE ReservationID = ?",
                    reservation_id
                )
                connection.commit()
            finally:
                connection.close()


if __name__ == "__main__":
    unittest.main()
