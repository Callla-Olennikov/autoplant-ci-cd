from ..domain.entities import Car, Engine, Transmission, AssembledCar
from ..domain.repositories import CarRepository, AssembledCarRepository
from ..models import Car as CarModel, AssembledCar as AssembledCarModel


def _to_domain_car(m: CarModel) -> Car:
    return Car(
        id=m.id,
        model=m.model,
        body_type=m.body_type,
        seats=m.seats,
        engine=Engine(id=m.engine.id, volume=m.engine.volume,
                      power=m.engine.power, fuel_type=m.engine.fuel_type),
        transmission=Transmission(id=m.transmission.id, ttype=m.transmission.ttype,
                                  gears=m.transmission.gears),
    )


class DjangoCarRepository(CarRepository):
    def list(self, body_type=None, search=None):
        qs = CarModel.objects.select_related("engine", "transmission")
        if body_type:
            qs = qs.filter(body_type=body_type)
        if search:
            qs = qs.filter(model__icontains=search)
        return [_to_domain_car(m) for m in qs]

    def get(self, car_id: int) -> Car:
        m = CarModel.objects.select_related("engine", "transmission").get(id=car_id)
        return _to_domain_car(m)

    def create(self, car: Car) -> Car:
        m = CarModel.objects.create(
            model=car.model, body_type=car.body_type, seats=car.seats,
            engine_id=car.engine.id, transmission_id=car.transmission.id)
        return _to_domain_car(m)


class DjangoAssembledCarRepository(AssembledCarRepository):
    def list(self, assembly_type=None):
        qs = AssembledCarModel.objects.select_related(
            "car__engine", "car__transmission")
        if assembly_type:
            qs = qs.filter(assembly_type=assembly_type)
        return [AssembledCar(id=m.id, car=_to_domain_car(m.car),
                             assembly_type=m.assembly_type) for m in qs]

    def get(self, assembled_id: int) -> AssembledCar:
        m = AssembledCarModel.objects.select_related(
            "car__engine", "car__transmission").get(id=assembled_id)
        return AssembledCar(id=m.id, car=_to_domain_car(m.car),
                            assembly_type=m.assembly_type)

    def create(self, assembled: AssembledCar) -> AssembledCar:
        m = AssembledCarModel.objects.create(
            car_id=assembled.car.id, assembly_type=assembled.assembly_type)
        return AssembledCar(id=m.id, car=assembled.car,
                            assembly_type=m.assembly_type)