
from dao.i_vehicle_service import IVehicleService
from util.db_connection import DBConnection
from entity.vehicle import Vehicle
from exception.ev_charging_exception import EVChargingException


class VehicleServiceImpl(IVehicleService):

    def add_vehicle(self, vehicle: Vehicle):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO Vehicle
                (DriverID, RegistrationNumber, VehicleModel)
                OUTPUT INSERTED.VehicleID
                VALUES (?, ?, ?)
            """, vehicle.driver_id, vehicle.registration_number,
                 vehicle.vehicle_model)

            vehicle_id = cursor.fetchone()[0]
            connection.commit()
            return vehicle_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def update_vehicle(self, vehicle: Vehicle):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE Vehicle
                SET DriverID = ?, RegistrationNumber = ?, VehicleModel = ?
                WHERE VehicleID = ?
            """, vehicle.driver_id, vehicle.registration_number,
                 vehicle.vehicle_model, vehicle.vehicle_id)

            if cursor.rowcount == 0:
                raise EVChargingException("Vehicle not found")

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def delete_vehicle(self, vehicle_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM VehicleConnectorType WHERE VehicleID = ?",
                vehicle_id
            )

            cursor.execute(
                "DELETE FROM Vehicle WHERE VehicleID = ?",
                vehicle_id
            )

            if cursor.rowcount == 0:
                raise EVChargingException("Vehicle not found")

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_vehicle(self, vehicle_id: int):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT VehicleID, DriverID, RegistrationNumber, VehicleModel
                FROM Vehicle
                WHERE VehicleID = ?
            """, vehicle_id)

            row = cursor.fetchone()

            if row is None:
                raise EVChargingException("Vehicle not found")

            cursor.execute("""
                SELECT ConnectorTypeID
                FROM VehicleConnectorType
                WHERE VehicleID = ?
            """, vehicle_id)

            connector_ids = [item[0] for item in cursor.fetchall()]

            return Vehicle(*row, connector_type_ids=connector_ids)

        finally:
            connection.close()

    def get_all_vehicles(self):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT VehicleID, DriverID, RegistrationNumber, VehicleModel
                FROM Vehicle
                ORDER BY VehicleID
            """)

            rows = cursor.fetchall()
            vehicles = []

            for row in rows:
                cursor.execute("""
                    SELECT ConnectorTypeID
                    FROM VehicleConnectorType
                    WHERE VehicleID = ?
                """, row[0])

                connector_ids = [item[0] for item in cursor.fetchall()]
                vehicles.append(
                    Vehicle(*row, connector_type_ids=connector_ids)
                )

            return vehicles

        finally:
            connection.close()

    def set_vehicle_connectors(self, vehicle_id: int, connector_type_ids: list[int]):
        connection = DBConnection.get_connection()

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT VehicleID FROM Vehicle WHERE VehicleID = ?",
                vehicle_id
            )

            if cursor.fetchone() is None:
                raise EVChargingException("Vehicle not found")

            cursor.execute(
                "DELETE FROM VehicleConnectorType WHERE VehicleID = ?",
                vehicle_id
            )

            for connector_id in set(connector_type_ids):
                cursor.execute("""
                    INSERT INTO VehicleConnectorType
                    (VehicleID, ConnectorTypeID)
                    VALUES (?, ?)
                """, vehicle_id, connector_id)

            connection.commit()
            return True

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()
