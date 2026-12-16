
from decimal import Decimal


class Driver:

    def __init__(self, driver_id=None, driver_name="",
                 email="", phone="", wallet_balance=Decimal("0")):

        self._driver_id = driver_id
        self._driver_name = driver_name
        self._email = email
        self._phone = phone
        self._wallet_balance = Decimal(str(wallet_balance))

    @property
    def driver_id(self):
        return self._driver_id

    @property
    def driver_name(self):
        return self._driver_name

    @driver_name.setter
    def driver_name(self, value):
        self._driver_name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        self._email = value

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        self._phone = value

    @property
    def wallet_balance(self):
        return self._wallet_balance

    @wallet_balance.setter
    def wallet_balance(self, value):
        self._wallet_balance = Decimal(str(value))
