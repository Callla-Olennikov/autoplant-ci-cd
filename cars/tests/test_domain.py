from django.test import TestCase
from cars.domain.entities import Car, Engine, Transmission, AssembledCar


class DomainTestCase(TestCase):
    def test_detailed_state_only_for_manual(self):
        car = Car(1, "Passat", "wagon", 5,
                  Engine(1, 2.0, 150, "diesel"), Transmission(1, "manual", 6))
        manual = AssembledCar(1, car, "manual")
        self.assertIn("Passat", manual.get_detailed_state())

    def test_detailed_state_raises_for_auto(self):
        car = Car(1, "Camry", "sedan", 5,
                  Engine(1, 2.5, 200, "petrol"), Transmission(1, "automatic", 8))
        auto = AssembledCar(1, car, "auto")
        with self.assertRaises(ValueError):
            auto.get_detailed_state()