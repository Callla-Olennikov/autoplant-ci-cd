from ..domain.entities import Car, AssembledCar
from ..domain.repositories import CarRepository, AssembledCarRepository


class ListCarsUseCase:
    def __init__(self, repo: CarRepository):
        self.repo = repo

    def execute(self, body_type=None, search=None):
        return self.repo.list(body_type=body_type, search=search)


class CreateCarUseCase:
    def __init__(self, repo: CarRepository):
        self.repo = repo

    def execute(self, car: Car) -> Car:
        return self.repo.create(car)


class AssembleCarUseCase:
    def __init__(self, car_repo: CarRepository,
                 assembled_repo: AssembledCarRepository):
        self.car_repo = car_repo
        self.assembled_repo = assembled_repo

    def execute(self, car_id: int, assembly_type: str) -> AssembledCar:
        car = self.car_repo.get(car_id)
        assembled = AssembledCar(id=None, car=car, assembly_type=assembly_type)
        return self.assembled_repo.create(assembled)


class GetDetailedStateUseCase:
    def __init__(self, assembled_repo: AssembledCarRepository):
        self.assembled_repo = assembled_repo

    def execute(self, assembled_id: int) -> str:
        assembled = self.assembled_repo.get(assembled_id)
        return assembled.get_detailed_state()