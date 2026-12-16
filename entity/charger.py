
from decimal import Decimal


class Charger:

    def __init__(self, charger_id=None, station_id=None,
                 connector_type_id=None, power_rating=Decimal("0"),
                 status="Available", tariff_per_kwh=Decimal("0")):

        self._charger_id = charger_id
        self._station_id = station_id
        self._connector_type_id = connector_type_id
        self._power_rating = Decimal(str(power_rating))
        self._status = status
        self._tariff_per_kwh = Decimal(str(tariff_per_kwh))

    @property
    def charger_id(self):
        return self._charger_id

    @property
    def station_id(self):
        return self._station_id

    @property
    def connector_type_id(self):
        return self._connector_type_id

    @property
    def power_rating(self):
        return self._power_rating

    @power_rating.setter
    def power_rating(self, value):
        self._power_rating = Decimal(str(value))

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value

    @property
    def tariff_per_kwh(self):
        return self._tariff_per_kwh

    @tariff_per_kwh.setter
    def tariff_per_kwh(self, value):
        self._tariff_per_kwh = Decimal(str(value))
