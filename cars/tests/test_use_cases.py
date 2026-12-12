from django.test import SimpleTestCase
from cars.application.use_cases import AssembleCarUseCase
from cars.domain.entities import Car, Engine, Transmission


class FakeCarRepo:
    def get(self, car_id):
        return Car(car_id, "Passat", "wagon", 5,
                   Engine(1, 2.0, 150, "diesel"), Transmission(1, "manual", 6))


class FakeAssembledRepo:
    def create(self, a):
        a.id = 42
        return a


class UseCasesTestCase(SimpleTestCase):
    def test_assemble_car(self):
        uc = AssembleCarUseCase(FakeCarRepo(), FakeAssembledRepo())
        result = uc.execute(1, "manual")
        self.assertEqual(result.id, 42)
        self.assertEqual(result.assembly_type, "manual")