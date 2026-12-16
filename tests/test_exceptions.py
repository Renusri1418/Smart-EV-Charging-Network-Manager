
import unittest

from exception.ev_charging_exception import EVChargingException
from exception.station_not_found_exception import StationNotFoundException
from exception.driver_not_found_exception import DriverNotFoundException
from exception.reservation_conflict_exception import ReservationConflictException
from exception.invalid_connector_exception import InvalidConnectorException
from exception.charger_unavailable_exception import ChargerUnavailableException
from exception.insufficient_wallet_balance_exception import InsufficientWalletBalanceException


class TestExceptions(unittest.TestCase):

    def test_base_exception(self):
        with self.assertRaises(EVChargingException):
            raise EVChargingException("Application error")

    def test_station_not_found(self):
        with self.assertRaises(StationNotFoundException):
            raise StationNotFoundException("Station not found")

    def test_driver_not_found(self):
        with self.assertRaises(DriverNotFoundException):
            raise DriverNotFoundException("Driver not found")

    def test_reservation_conflict(self):
        with self.assertRaises(ReservationConflictException):
            raise ReservationConflictException("Reservation overlaps")

    def test_invalid_connector(self):
        with self.assertRaises(InvalidConnectorException):
            raise InvalidConnectorException("Unsupported connector")

    def test_charger_unavailable(self):
        with self.assertRaises(ChargerUnavailableException):
            raise ChargerUnavailableException("Charger under maintenance")

    def test_insufficient_balance(self):
        with self.assertRaises(InsufficientWalletBalanceException):
            raise InsufficientWalletBalanceException("Insufficient wallet balance")


if __name__ == "__main__":
    unittest.main()
