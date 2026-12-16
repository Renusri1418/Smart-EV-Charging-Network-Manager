
from abc import ABC, abstractmethod
from entity.driver import Driver


class IDriverService(ABC):

    @abstractmethod
    def add_driver(self, driver: Driver):
        pass

    @abstractmethod
    def update_driver(self, driver: Driver):
        pass

    @abstractmethod
    def get_driver(self, driver_id: int):
        pass

    @abstractmethod
    def get_all_drivers(self):
        pass

    @abstractmethod
    def update_wallet(self, driver_id: int, amount):
        pass
