
from abc import ABC, abstractmethod
from entity.reservation import Reservation


class IReservationService(ABC):

    @abstractmethod
    def create_reservation(self, reservation: Reservation):
        pass

    @abstractmethod
    def cancel_reservation(self, reservation_id: int):
        pass

    @abstractmethod
    def get_reservation(self, reservation_id: int):
        pass

    @abstractmethod
    def get_all_reservations(self):
        pass
