
from abc import ABC, abstractmethod
from entity.vehicle import Vehicle


class IVehicleService(ABC):

    @abstractmethod
    def add_vehicle(self, vehicle: Vehicle):
        pass

    @abstractmethod
    def update_vehicle(self, vehicle: Vehicle):
        pass

    @abstractmethod
    def delete_vehicle(self, vehicle_id: int):
        pass

    @abstractmethod
    def get_vehicle(self, vehicle_id: int):
        pass

    @abstractmethod
    def get_all_vehicles(self):
        pass

    @abstractmethod
    def set_vehicle_connectors(self, vehicle_id: int, connector_type_ids: list[int]):
        pass
