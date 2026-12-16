
from dao.i_station_service import IStationService
from util.db_connection import DBConnection
from exception.station_not_found_exception import StationNotFoundException
from entity.station import Station


class StationServiceImpl(IStationService):

    def add_station(self, station: Station):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO Station
                (StationName, City, Address, Status)
                OUTPUT INSERTED.StationID
                VALUES (?, ?, ?, ?)
            """, station.station_name, station.city,
                 station.address, station.status)

            station_id = cursor.fetchone()[0]
            connection.commit()

            return station_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def update_station(self, station: Station):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE Station
                SET StationName = ?, City = ?, Address = ?, Status = ?
                WHERE StationID = ?
            """, station.station_name, station.city,
                 station.address, station.status, station.station_id)

            if cursor.rowcount == 0:
                raise StationNotFoundException("Station not found")

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def delete_station(self, station_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM Station WHERE StationID = ?",
                station_id
            )

            if cursor.rowcount == 0:
                raise StationNotFoundException("Station not found")

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_station(self, station_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT StationID, StationName, City, Address, Status
                FROM Station
                WHERE StationID = ?
            """, station_id)

            row = cursor.fetchone()

            if row is None:
                raise StationNotFoundException("Station not found")

            return Station(
                row[0], row[1], row[2], row[3], row[4]
            )

        finally:
            connection.close()

    def get_all_stations(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT StationID, StationName, City, Address, Status
                FROM Station
                ORDER BY StationID
            """)

            rows = cursor.fetchall()

            return [
                Station(row[0], row[1], row[2], row[3], row[4])
                for row in rows
            ]

        finally:
            connection.close()
