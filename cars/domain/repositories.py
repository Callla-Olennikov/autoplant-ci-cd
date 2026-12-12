from abc import ABC, abstractmethod
from .entities import Car, AssembledCar, Engine, Transmission


class CarRepository(ABC):
    @abstractmethod
    def list(self, body_type=None, search=None) -> list[Car]: ...
    @abstractmethod
    def get(self, car_id: int) -> Car: ...
    @abstractmethod
    def create(self, car: Car) -> Car: ...


class AssembledCarRepository(ABC):
    @abstractmethod
    def list(self, assembly_type=None) -> list[AssembledCar]: ...
    @abstractmethod
    def get(self, assembled_id: int) -> AssembledCar: ...
    @abstractmethod
    def create(self, assembled: AssembledCar) -> AssembledCar: ...