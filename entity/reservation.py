
class Reservation:

    def __init__(self, reservation_id=None, driver_id=None,
                 vehicle_id=None, charger_id=None,
                 start_time=None, end_time=None,
                 status="Requested"):

        self._reservation_id = reservation_id
        self._driver_id = driver_id
        self._vehicle_id = vehicle_id
        self._charger_id = charger_id
        self._start_time = start_time
        self._end_time = end_time
        self._status = status

    @property
    def reservation_id(self):
        return self._reservation_id

    @property
    def driver_id(self):
        return self._driver_id

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def charger_id(self):
        return self._charger_id

    @property
    def start_time(self):
        return self._start_time

    @start_time.setter
    def start_time(self, value):
        self._start_time = value

    @property
    def end_time(self):
        return self._end_time

    @end_time.setter
    def end_time(self, value):
        self._end_time = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        self._status = value
