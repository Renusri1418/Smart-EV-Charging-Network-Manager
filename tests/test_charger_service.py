
import unittest
from decimal import Decimal

from dao.charger_service_impl import ChargerServiceImpl
from entity.charger import Charger


class TestChargerService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = ChargerServiceImpl()

    def test_get_all_chargers(self):
        chargers = self.service.get_all_chargers()
        self.assertGreaterEqual(len(chargers), 10)

    def test_get_existing_charger(self):
        charger = self.service.get_charger(1)
        self.assertEqual(charger.charger_id, 1)

    def test_get_nonexistent_charger(self):
        with self.assertRaises(Exception):
            self.service.get_charger(99999)

    def test_add_and_delete_charger(self):
        charger = Charger(
            station_id=1,
            connector_type_id=1,
            power_rating=Decimal("50"),
            status="Available",
            tariff_per_kwh=Decimal("16")
        )

        charger_id = self.service.add_charger(charger)
        self.assertIsNotNone(charger_id)

        self.assertTrue(self.service.delete_charger(charger_id))

    def test_search_chargers(self):
        chargers = self.service.search_chargers("Bengaluru", "CCS2")
        self.assertGreaterEqual(len(chargers), 1)


if __name__ == "__main__":
    unittest.main()
