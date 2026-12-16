
from abc import ABC, abstractmethod
from entity.charging_session import ChargingSession


class IChargingSessionService(ABC):

    @abstractmethod
    def start_session(self, reservation_id: int):
        pass

    @abstractmethod
    def end_session(self, session_id: int, energy_delivered):
        pass

    @abstractmethod
    def get_session(self, session_id: int):
        pass

    @abstractmethod
    def get_all_sessions(self):
        pass
