
import unittest
from decimal import Decimal

from entity.station import Station
from entity.connector_type import ConnectorType
from entity.charger import Charger
from entity.driver import Driver
from entity.vehicle import Vehicle
from entity.reservation import Reservation
from entity.charging_session import ChargingSession
from entity.invoice import Invoice


class TestEntities(unittest.TestCase):

    def test_station(self):
        station = Station(1, "GreenCharge", "Chennai")
        self.assertEqual(station.city, "Chennai")

    def test_connector_type(self):
        connector = ConnectorType(1, "CCS2")
        self.assertEqual(connector.connector_name, "CCS2")

    def test_charger(self):
        charger = Charger(1, 1, 1, 60, "Available", 18)
        self.assertEqual(charger.power_rating, Decimal("60"))

    def test_driver(self):
        driver = Driver(1, "Arun", "arun@example.com",
                        "9876543210", 5000)
        self.assertEqual(driver.wallet_balance, Decimal("5000"))

    def test_vehicle(self):
        vehicle = Vehicle(1, 1, "TN01EV1001", "Tata Nexon EV")
        self.assertEqual(vehicle.vehicle_model, "Tata Nexon EV")

    def test_reservation(self):
        reservation = Reservation(1, 1, 1, 1)
        self.assertEqual(reservation.status, "Requested")

    def test_charging_session(self):
        session = ChargingSession(1, 1, energy_delivered=25)
        self.assertEqual(session.energy_delivered, Decimal("25"))

    def test_invoice(self):
        invoice = Invoice(1, 1, 450)
        self.assertEqual(invoice.amount, Decimal("450"))


if __name__ == "__main__":
    unittest.main()
