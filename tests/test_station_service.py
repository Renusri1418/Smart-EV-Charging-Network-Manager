
import unittest

from dao.station_service_impl import StationServiceImpl
from entity.station import Station
from exception.station_not_found_exception import StationNotFoundException


class TestStationService(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.service = StationServiceImpl()

    def test_get_all_stations(self):
        stations = self.service.get_all_stations()
        self.assertGreaterEqual(len(stations), 5)

    def test_get_existing_station(self):
        station = self.service.get_station(1)
        self.assertEqual(station.station_id, 1)

    def test_get_nonexistent_station(self):
        with self.assertRaises(StationNotFoundException):
            self.service.get_station(99999)

    def test_add_station(self):
        station = Station(
            station_name="Test Station",
            city="Chennai",
            address="Test Address",
            status="Active"
        )

        station_id = self.service.add_station(station)

        self.assertIsNotNone(station_id)

        self.service.delete_station(station_id)

    def test_update_station(self):
        station = self.service.get_station(1)
        station.city = "Chennai Updated"

        self.assertTrue(self.service.update_station(station))

        station.city = "Bengaluru"
        self.service.update_station(station)


if __name__ == "__main__":
    unittest.main()
