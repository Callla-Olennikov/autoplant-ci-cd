from dataclasses import dataclass


@dataclass
class Engine:
    id: int | None
    volume: float
    power: int
    fuel_type: str


@dataclass
class Transmission:
    id: int | None
    ttype: str
    gears: int


@dataclass
class Car:
    id: int | None
    model: str
    body_type: str
    seats: int
    engine: Engine
    transmission: Transmission

    def specs(self) -> str:
        return (f"{self.model} | {self.body_type} | "
                f"{self.engine.power}hp | {self.transmission.ttype} | мест: {self.seats}")


@dataclass
class AssembledCar:
    id: int | None
    car: Car
    assembly_type: str

    def get_info(self) -> str:
        return f"[{self.assembly_type.upper()}] {self.car.model}"

    def get_detailed_state(self) -> str:
        # Бизнес-правило из ЛР1: детальное состояние только для ручной сборки
        if self.assembly_type != "manual":
            raise ValueError("Детальное состояние доступно только для ручной сборки")
        return self.car.specs()