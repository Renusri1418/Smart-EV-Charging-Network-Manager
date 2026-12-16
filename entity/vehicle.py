
class Vehicle:

    def __init__(self, vehicle_id=None, driver_id=None,
                 registration_number="", vehicle_model="",
                 connector_type_ids=None):

        self._vehicle_id = vehicle_id
        self._driver_id = driver_id
        self._registration_number = registration_number
        self._vehicle_model = vehicle_model
        self._connector_type_ids = connector_type_ids or []

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def driver_id(self):
        return self._driver_id

    @property
    def registration_number(self):
        return self._registration_number

    @registration_number.setter
    def registration_number(self, value):
        self._registration_number = value

    @property
    def vehicle_model(self):
        return self._vehicle_model

    @vehicle_model.setter
    def vehicle_model(self, value):
        self._vehicle_model = value

    @property
    def connector_type_ids(self):
        return self._connector_type_ids

    @connector_type_ids.setter
    def connector_type_ids(self, value):
        self._connector_type_ids = value
