
import unittest

from dao.driver_service_impl import DriverServiceImpl
from dao.vehicle_service_impl import VehicleServiceImpl
from entity.driver import Driver
from entity.vehicle import Vehicle
from exception.driver_not_found_exception import DriverNotFoundException


class TestDriverVehicleService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver_service = DriverServiceImpl()
        cls.vehicle_service = VehicleServiceImpl()

    def test_get_all_drivers(self):
        self.assertGreaterEqual(
            len(self.driver_service.get_all_drivers()), 5
        )

    def test_get_existing_driver(self):
        driver = self.driver_service.get_driver(1)
        self.assertEqual(driver.driver_id, 1)

    def test_get_missing_driver(self):
        with self.assertRaises(DriverNotFoundException):
            self.driver_service.get_driver(99999)

    def test_add_and_update_driver(self):
        driver = Driver(
            driver_name="Test Driver",
            email="test.driver.ev@example.com",
            phone="9876500000",
            wallet_balance=1000
        )

        driver_id = self.driver_service.add_driver(driver)

        try:
            driver = self.driver_service.get_driver(driver_id)
            driver.driver_name = "Updated Test Driver"
            self.assertTrue(
                self.driver_service.update_driver(driver)
            )
        finally:
            from util.db_connection import DBConnection
            connection = DBConnection.get_connection()
            try:
                cursor = connection.cursor()
                cursor.execute(
                    "DELETE FROM Driver WHERE DriverID = ?",
                    driver_id
                )
                connection.commit()
            finally:
                connection.close()

    def test_get_all_vehicles(self):
        self.assertGreaterEqual(
            len(self.vehicle_service.get_all_vehicles()), 5
        )

    def test_get_existing_vehicle(self):
        vehicle = self.vehicle_service.get_vehicle(1)
        self.assertEqual(vehicle.vehicle_id, 1)

    def test_vehicle_connector_compatibility(self):
        vehicle = self.vehicle_service.get_vehicle(1)
        self.assertIn(1, vehicle.connector_type_ids)


if __name__ == "__main__":
    unittest.main()
