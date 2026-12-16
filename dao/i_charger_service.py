
from abc import ABC, abstractmethod
from entity.charger import Charger


class IChargerService(ABC):

    @abstractmethod
    def add_charger(self, charger: Charger):
        pass

    @abstractmethod
    def update_charger(self, charger: Charger):
        pass

    @abstractmethod
    def delete_charger(self, charger_id: int):
        pass

    @abstractmethod
    def get_charger(self, charger_id: int):
        pass

    @abstractmethod
    def get_all_chargers(self):
        pass

    @abstractmethod
    def search_chargers(self, city: str, connector_type: str):
        pass
