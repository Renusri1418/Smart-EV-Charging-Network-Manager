
from dao.i_charger_service import IChargerService
from util.db_connection import DBConnection
from entity.charger import Charger
from exception.ev_charging_exception import EVChargingException


class ChargerServiceImpl(IChargerService):

    def add_charger(self, charger: Charger):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO Charger
                (StationID, ConnectorTypeID, PowerRating, Status, TariffPerKWh)
                OUTPUT INSERTED.ChargerID
                VALUES (?, ?, ?, ?, ?)
            """, charger.station_id, charger.connector_type_id,
                 charger.power_rating, charger.status,
                 charger.tariff_per_kwh)

            charger_id = cursor.fetchone()[0]
            connection.commit()
            return charger_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def update_charger(self, charger: Charger):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE Charger
                SET StationID = ?, ConnectorTypeID = ?,
                    PowerRating = ?, Status = ?, TariffPerKWh = ?
                WHERE ChargerID = ?
            """, charger.station_id, charger.connector_type_id,
                 charger.power_rating, charger.status,
                 charger.tariff_per_kwh, charger.charger_id)

            if cursor.rowcount == 0:
                raise EVChargingException("Charger not found")

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def delete_charger(self, charger_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM Charger WHERE ChargerID = ?",
                charger_id
            )

            if cursor.rowcount == 0:
                raise EVChargingException("Charger not found")

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_charger(self, charger_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT ChargerID, StationID, ConnectorTypeID,
                       PowerRating, Status, TariffPerKWh
                FROM Charger
                WHERE ChargerID = ?
            """, charger_id)

            row = cursor.fetchone()

            if row is None:
                raise EVChargingException("Charger not found")

            return Charger(*row)

        finally:
            connection.close()

    def get_all_chargers(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT ChargerID, StationID, ConnectorTypeID,
                       PowerRating, Status, TariffPerKWh
                FROM Charger
                ORDER BY ChargerID
            """)

            return [Charger(*row) for row in cursor.fetchall()]

        finally:
            connection.close()

    def search_chargers(self, city: str, connector_type: str):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT c.ChargerID, c.StationID, c.ConnectorTypeID,
                       c.PowerRating, c.Status, c.TariffPerKWh
                FROM Charger c
                JOIN Station s ON c.StationID = s.StationID
                JOIN ConnectorType ct
                    ON c.ConnectorTypeID = ct.ConnectorTypeID
                WHERE s.City = ? AND ct.ConnectorName = ?
                  AND c.Status = 'Available'
                ORDER BY c.ChargerID
            """, city, connector_type)

            return [Charger(*row) for row in cursor.fetchall()]

        finally:
            connection.close()
