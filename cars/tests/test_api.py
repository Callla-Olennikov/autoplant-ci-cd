from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from cars.models import Engine, Transmission, Car, AssembledCar


class CarAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        User = get_user_model()
        self.user = User.objects.create_user(
            username="testuser", password="testpass123")

        self.engine = Engine.objects.create(volume=2.0, power=150, fuel_type="diesel")
        self.trans = Transmission.objects.create(ttype="manual", gears=6)
        self.car = Car.objects.create(
            model="Passat", body_type="wagon", seats=5,
            engine=self.engine, transmission=self.trans)

    def test_list_cars(self):
        """GET /api/cars/ — список автомобилей."""
        resp = self.client.get("/api/cars/")
        self.assertEqual(resp.status_code, 200)
        # В новом API может не быть пагинации в ответе — проверяем, что это список или dict с results
        data = resp.data if isinstance(resp.data, list) else resp.data.get("results", [])
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["model"], "Passat")

    def test_filter_by_body_type(self):
        """GET /api/cars/?body_type=wagon — фильтрация."""
        resp = self.client.get("/api/cars/?body_type=wagon")
        self.assertEqual(resp.status_code, 200)
        data = resp.data if isinstance(resp.data, list) else resp.data.get("results", [])
        self.assertEqual(len(data), 1)

    def test_create_assembled_car_requires_auth(self):
        """POST /api/assemble/ без логина — 403."""
        resp = self.client.post("/api/assemble/", {
            "car_id": self.car.id, "assembly_type": "manual"})
        self.assertEqual(resp.status_code, 403)

    def test_create_assembled_car_with_auth(self):
        """POST /api/assemble/ с логином — 201."""
        self.client.force_authenticate(user=self.user)
        resp = self.client.post("/api/assemble/", {
            "car_id": self.car.id, "assembly_type": "manual"})
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(AssembledCar.objects.count(), 1)