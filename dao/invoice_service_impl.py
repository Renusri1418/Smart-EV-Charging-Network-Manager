
from decimal import Decimal
from dao.activity_logger import ActivityLogger
from dao.i_invoice_service import IInvoiceService
from util.db_connection import DBConnection
from entity.invoice import Invoice

from exception.ev_charging_exception import EVChargingException
from exception.insufficient_wallet_balance_exception import InsufficientWalletBalanceException


class InvoiceServiceImpl(IInvoiceService):

    def generate_invoice(self, session_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT cs.EnergyDelivered, r.DriverID,
                       c.TariffPerKWh
                FROM ChargingSession cs
                JOIN Reservation r
                    ON cs.ReservationID = r.ReservationID
                JOIN Charger c
                    ON r.ChargerID = c.ChargerID
                WHERE cs.SessionID = ?
                  AND cs.ActualEndTime IS NOT NULL
            """, session_id)

            row = cursor.fetchone()

            if row is None:
                raise EVChargingException(
                    "Completed charging session not found"
                )

            energy = Decimal(str(row[0]))
            tariff = Decimal(str(row[2]))
            amount = energy * tariff

            cursor.execute("""
                INSERT INTO Invoice
                (SessionID, Amount, PaymentStatus)
                OUTPUT INSERTED.InvoiceID
                VALUES (?, ?, 'Pending')
            """, session_id, amount)

            invoice_id = cursor.fetchone()[0]

            connection.commit()
            ActivityLogger.log_activity(
                "GENERATE_INVOICE",
                invoice_id,
                "System",
                {"session_id": session_id}
            )
            return invoice_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def pay_invoice(self, invoice_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT i.Amount, i.PaymentStatus, r.DriverID
                FROM Invoice i
                JOIN ChargingSession cs
                    ON i.SessionID = cs.SessionID
                JOIN Reservation r
                    ON cs.ReservationID = r.ReservationID
                WHERE i.InvoiceID = ?
            """, invoice_id)

            invoice = cursor.fetchone()

            if invoice is None:
                raise EVChargingException("Invoice not found")

            amount = Decimal(str(invoice[0]))
            payment_status = invoice[1]
            driver_id = invoice[2]

            if payment_status == "Paid":
                raise EVChargingException("Invoice already paid")

            cursor.execute("""
                SELECT WalletBalance
                FROM Driver WITH (UPDLOCK, HOLDLOCK)
                WHERE DriverID = ?
            """, driver_id)

            driver = cursor.fetchone()

            if driver is None:
                raise EVChargingException("Driver not found")

            balance = Decimal(str(driver[0]))

            if balance < amount:
                raise InsufficientWalletBalanceException(
                    "Insufficient wallet balance"
                )

            cursor.execute("""
                UPDATE Driver
                SET WalletBalance = WalletBalance - ?
                WHERE DriverID = ?
            """, amount, driver_id)

            cursor.execute("""
                UPDATE Invoice
                SET PaymentStatus = 'Paid'
                WHERE InvoiceID = ?
            """, invoice_id)

            connection.commit()
            ActivityLogger.log_activity(
                "PAY_INVOICE",
                invoice_id,
                "System",
                {"amount": str(amount),
                "driver_id": driver_id}
            )
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_invoice(self, invoice_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT InvoiceID, SessionID, Amount,
                       InvoiceDate, PaymentStatus
                FROM Invoice
                WHERE InvoiceID = ?
            """, invoice_id)

            row = cursor.fetchone()

            if row is None:
                raise EVChargingException("Invoice not found")

            ActivityLogger.log_activity(
                "VIEW_INVOICE",
                invoice_id,
                "System"
            )

            return Invoice(*row)

        finally:
            connection.close()

    def get_all_invoices(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT InvoiceID, SessionID, Amount,
                       InvoiceDate, PaymentStatus
                FROM Invoice
                ORDER BY InvoiceID
            """)

            rows = cursor.fetchall()

            ActivityLogger.log_activity(
                "VIEW_ALL_INVOICES",
                "ALL",
                "System",
                {"count": len(rows)}
            )

            return [Invoice(*row) for row in rows]

        finally:
            connection.close()
