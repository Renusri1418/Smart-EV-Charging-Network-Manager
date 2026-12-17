
from decimal import Decimal
from dao.activity_logger import ActivityLogger
from dao.i_driver_service import IDriverService
from util.db_connection import DBConnection
from entity.driver import Driver
from exception.driver_not_found_exception import DriverNotFoundException
from exception.ev_charging_exception import EVChargingException


class DriverServiceImpl(IDriverService):

    def add_driver(self, driver: Driver):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO Driver
                (DriverName, Email, Phone, WalletBalance)
                OUTPUT INSERTED.DriverID
                VALUES (?, ?, ?, ?)
            """, driver.driver_name, driver.email,
                 driver.phone, driver.wallet_balance)

            driver_id = cursor.fetchone()[0]
            connection.commit()
            ActivityLogger.log_activity(
                "ADD_DRIVER",
                driver_id,
                "System"
            )
            return driver_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def update_driver(self, driver: Driver):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE Driver
                SET DriverName = ?, Email = ?, Phone = ?
                WHERE DriverID = ?
            """, driver.driver_name, driver.email,
                 driver.phone, driver.driver_id)

            if cursor.rowcount == 0:
                raise DriverNotFoundException("Driver not found")

            connection.commit()
            ActivityLogger.log_activity(
                "UPDATE_DRIVER",
                driver.driver_id,
                "System"
            )
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_driver(self, driver_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT DriverID, DriverName, Email, Phone, WalletBalance
                FROM Driver
                WHERE DriverID = ?
            """, driver_id)

            row = cursor.fetchone()

            if row is None:
                raise DriverNotFoundException("Driver not found")

            ActivityLogger.log_activity(
                "VIEW_DRIVER",
                driver_id,
                "System"
            )

            return Driver(*row)

        finally:
            connection.close()

    def get_all_drivers(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT DriverID, DriverName, Email, Phone, WalletBalance
                FROM Driver
                ORDER BY DriverID
            """)

            rows = cursor.fetchall()

            ActivityLogger.log_activity(
                "VIEW_ALL_DRIVERS",
                "ALL",
                "System",
                {"count": len(rows)}
            )

            return [Driver(*row) for row in rows]

        finally:
            connection.close()

    def update_wallet(self, driver_id: int, amount):
        amount = Decimal(str(amount))

        if amount <= 0:
            raise EVChargingException("Wallet amount must be positive")

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE Driver
                SET WalletBalance = WalletBalance + ?
                WHERE DriverID = ?
            """, amount, driver_id)

            if cursor.rowcount == 0:
                raise DriverNotFoundException("Driver not found")

            connection.commit()
            ActivityLogger.log_activity(
                "UPDATE_WALLET",
                driver_id,
                "System",
                {"amount_added": str(amount)}
            )
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
