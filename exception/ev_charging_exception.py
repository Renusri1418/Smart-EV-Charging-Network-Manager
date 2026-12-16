
class EVChargingException(Exception):
    def __init__(self, message="EV Charging application error"):
        super().__init__(message)
