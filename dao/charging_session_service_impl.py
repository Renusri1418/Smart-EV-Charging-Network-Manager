
from decimal import Decimal
from dao.activity_logger import ActivityLogger
from dao.i_charging_session_service import IChargingSessionService
from util.db_connection import DBConnection
from entity.charging_session import ChargingSession
from exception.ev_charging_exception import EVChargingException


class ChargingSessionServiceImpl(IChargingSessionService):

    def start_session(self, reservation_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT ChargerID, Status
                FROM Reservation
                WHERE ReservationID = ?
            """, reservation_id)

            reservation = cursor.fetchone()

            if reservation is None:
                raise EVChargingException("Reservation not found")

            if reservation[1] not in ("Requested", "Confirmed"):
                raise EVChargingException(
                    "Reservation cannot start a charging session"
                )

            cursor.execute("""
                INSERT INTO ChargingSession
                (ReservationID, ActualStartTime, EnergyDelivered)
                OUTPUT INSERTED.SessionID
                VALUES (?, SYSDATETIME(), 0)
            """, reservation_id)

            session_id = cursor.fetchone()[0]

            cursor.execute("""
                UPDATE Reservation
                SET Status = 'Confirmed'
                WHERE ReservationID = ?
            """, reservation_id)

            cursor.execute("""
                UPDATE Charger
                SET Status = 'Occupied'
                WHERE ChargerID = ?
            """, reservation[0])

            connection.commit()
            ActivityLogger.log_activity(
                "START_CHARGING_SESSION",
                session_id,
                "System",
                {"reservation_id": reservation_id}
            )
            return session_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def end_session(self, session_id: int, energy_delivered):
        energy_delivered = Decimal(str(energy_delivered))

        if energy_delivered <= 0:
            raise EVChargingException(
                "Energy delivered must be greater than zero"
            )

        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT cs.ReservationID, r.ChargerID, cs.ActualEndTime
                FROM ChargingSession cs
                JOIN Reservation r
                    ON cs.ReservationID = r.ReservationID
                WHERE cs.SessionID = ?
            """, session_id)

            session = cursor.fetchone()

            if session is None:
                raise EVChargingException("Charging session not found")

            if session[2] is not None:
                raise EVChargingException(
                    "Charging session has already ended"
                )

            cursor.execute("""
                UPDATE ChargingSession
                SET ActualEndTime = SYSDATETIME(),
                    EnergyDelivered = ?
                WHERE SessionID = ?
            """, energy_delivered, session_id)

            cursor.execute("""
                UPDATE Reservation
                SET Status = 'Completed'
                WHERE ReservationID = ?
            """, session[0])

            cursor.execute("""
                UPDATE Charger
                SET Status = 'Available'
                WHERE ChargerID = ?
            """, session[1])

            connection.commit()
            ActivityLogger.log_activity(
                "END_CHARGING_SESSION",
                session_id,
                "System",
                {"energy_delivered": str(energy_delivered)}
            )
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_session(self, session_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT SessionID, ReservationID,
                       ActualStartTime, ActualEndTime, EnergyDelivered
                FROM ChargingSession
                WHERE SessionID = ?
            """, session_id)

            row = cursor.fetchone()

            if row is None:
                raise EVChargingException("Charging session not found")

            ActivityLogger.log_activity(
                "VIEW_CHARGING_SESSION",
                session_id,
                "System"
            )

            return ChargingSession(*row)

        finally:
            connection.close()

    def get_all_sessions(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT SessionID, ReservationID,
                       ActualStartTime, ActualEndTime, EnergyDelivered
                FROM ChargingSession
                ORDER BY SessionID
            """)

            rows = cursor.fetchall()

            ActivityLogger.log_activity(
                "VIEW_ALL_CHARGING_SESSIONS",
                "ALL",
                "System",
                {"count": len(rows)}
            )

            return [ChargingSession(*row) for row in rows]

        finally:
            connection.close()
