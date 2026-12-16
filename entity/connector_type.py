
class ConnectorType:

    def __init__(self, connector_type_id=None, connector_name=""):
        self._connector_type_id = connector_type_id
        self._connector_name = connector_name

    @property
    def connector_type_id(self):
        return self._connector_type_id

    @property
    def connector_name(self):
        return self._connector_name

    @connector_name.setter
    def connector_name(self, value):
        self._connector_name = value
