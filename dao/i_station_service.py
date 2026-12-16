
from abc import ABC, abstractmethod
from entity.station import Station


class IStationService(ABC):

    @abstractmethod
    def add_station(self, station: Station):
        pass

    @abstractmethod
    def update_station(self, station: Station):
        pass

    @abstractmethod
    def delete_station(self, station_id: int):
        pass

    @abstractmethod
    def get_station(self, station_id: int):
        pass

    @abstractmethod
    def get_all_stations(self):
        pass
