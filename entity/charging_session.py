
from decimal import Decimal


class ChargingSession:

    def __init__(self, session_id=None, reservation_id=None,
                 actual_start_time=None, actual_end_time=None,
                 energy_delivered=Decimal("0")):

        self._session_id = session_id
        self._reservation_id = reservation_id
        self._actual_start_time = actual_start_time
        self._actual_end_time = actual_end_time
        self._energy_delivered = Decimal(str(energy_delivered))

    @property
    def session_id(self):
        return self._session_id

    @property
    def reservation_id(self):
        return self._reservation_id

    @property
    def actual_start_time(self):
        return self._actual_start_time

    @actual_start_time.setter
    def actual_start_time(self, value):
        self._actual_start_time = value

    @property
    def actual_end_time(self):
        return self._actual_end_time

    @actual_end_time.setter
    def actual_end_time(self, value):
        self._actual_end_time = value

    @property
    def energy_delivered(self):
        return self._energy_delivered

    @energy_delivered.setter
    def energy_delivered(self, value):
        self._energy_delivered = Decimal(str(value))
