from dao.activity_logger import ActivityLogger
from dao.i_reservation_service import IReservationService
from util.db_connection import DBConnection
from entity.reservation import Reservation

from exception.ev_charging_exception import EVChargingException
from exception.reservation_conflict_exception import ReservationConflictException
from exception.invalid_connector_exception import InvalidConnectorException
from exception.charger_unavailable_exception import ChargerUnavailableException


class ReservationServiceImpl(IReservationService):

    def create_reservation(self, reservation: Reservation):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SET TRANSACTION ISOLATION LEVEL SERIALIZABLE"
            )

            # Lock the charger while validating and creating reservation.
            cursor.execute("""
                SELECT ConnectorTypeID, Status
                FROM Charger WITH (UPDLOCK, HOLDLOCK)
                WHERE ChargerID = ?
            """, reservation.charger_id)

            charger = cursor.fetchone()

            if charger is None:
                raise EVChargingException("Charger not found")

            charger_connector_id = charger[0]
            charger_status = charger[1]

            # Rule 1: Charger must be available.
            if charger_status.lower() != "available":
                raise ChargerUnavailableException(
                    "Charger is not available for reservation"
                )

            # Rule 2: Vehicle must support the charger connector.
            cursor.execute("""
                SELECT COUNT(*)
                FROM VehicleConnectorType
                WHERE VehicleID = ? AND ConnectorTypeID = ?
            """, reservation.vehicle_id, charger_connector_id)

            if cursor.fetchone()[0] == 0:
                raise InvalidConnectorException(
                    "Vehicle does not support this connector type"
                )

            # Ensure the selected vehicle belongs to the selected driver.
            cursor.execute("""
                SELECT COUNT(*)
                FROM Vehicle
                WHERE VehicleID = ? AND DriverID = ?
            """, reservation.vehicle_id, reservation.driver_id)

            if cursor.fetchone()[0] == 0:
                raise EVChargingException(
                    "Vehicle does not belong to this driver"
                )

            # Ensure the driver exists.
            cursor.execute("""
                SELECT COUNT(*)
                FROM Driver
                WHERE DriverID = ?
            """, reservation.driver_id)

            if cursor.fetchone()[0] == 0:
                raise EVChargingException("Driver not found")

            # Rule 3: No overlapping active reservations.
            cursor.execute("""
                SELECT COUNT(*)
                FROM Reservation WITH (UPDLOCK, HOLDLOCK)
                WHERE ChargerID = ?
                  AND Status <> 'Cancelled'
                  AND StartTime < ?
                  AND EndTime > ?
            """, reservation.charger_id,
                 reservation.end_time,
                 reservation.start_time)

            if cursor.fetchone()[0] > 0:
                raise ReservationConflictException(
                    "Charger already has an overlapping reservation"
                )

            cursor.execute("""
                INSERT INTO Reservation
                (DriverID, VehicleID, ChargerID, StartTime, EndTime, Status)
                OUTPUT INSERTED.ReservationID
                VALUES (?, ?, ?, ?, ?, ?)
            """, reservation.driver_id,
                 reservation.vehicle_id,
                 reservation.charger_id,
                 reservation.start_time,
                 reservation.end_time,
                 reservation.status)

            reservation_id = cursor.fetchone()[0]

            connection.commit()
            ActivityLogger.log_activity(
                "CREATE_RESERVATION",
                reservation_id,
                "System",
                {"driver_id": reservation.driver_id,
                "charger_id": reservation.charger_id}
            )
            return reservation_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def cancel_reservation(self, reservation_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE Reservation
                SET Status = 'Cancelled'
                WHERE ReservationID = ?
                  AND Status <> 'Cancelled'
            """, reservation_id)

            if cursor.rowcount == 0:
                raise EVChargingException(
                    "Reservation not found or already cancelled"
                )

            connection.commit()
            ActivityLogger.log_activity(
                "CANCEL_RESERVATION",
                reservation_id,
                "System"
            )
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_reservation(self, reservation_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT ReservationID, DriverID, VehicleID,
                       ChargerID, StartTime, EndTime, Status
                FROM Reservation
                WHERE ReservationID = ?
            """, reservation_id)

            row = cursor.fetchone()

            if row is None:
                raise EVChargingException("Reservation not found")

            ActivityLogger.log_activity(
                "VIEW_RESERVATION",
                reservation_id,
                "System"
            )

            return Reservation(*row)

        finally:
            connection.close()

    def get_all_reservations(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT ReservationID, DriverID, VehicleID,
                       ChargerID, StartTime, EndTime, Status
                FROM Reservation
                ORDER BY ReservationID
            """)

            rows = cursor.fetchall()

            ActivityLogger.log_activity(
                "VIEW_ALL_RESERVATIONS",
                "ALL",
                "System",
                {"count": len(rows)}
            )

            return [Reservation(*row) for row in rows]

        finally:
            connection.close()
