from rest_framework import serializers
from .models import Engine, Transmission, Car, AssembledCar


class EngineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Engine
        fields = "__all__"


class TransmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transmission
        fields = "__all__"


class CarSerializer(serializers.ModelSerializer):
    engine = EngineSerializer(read_only=True)
    transmission = TransmissionSerializer(read_only=True)
    engine_id = serializers.PrimaryKeyRelatedField(
        queryset=Engine.objects.all(), source="engine", write_only=True)
    transmission_id = serializers.PrimaryKeyRelatedField(
        queryset=Transmission.objects.all(), source="transmission", write_only=True)

    class Meta:
        model = Car
        fields = ["id", "model", "body_type", "seats",
                  "engine", "transmission", "engine_id", "transmission_id"]


class AssembledCarSerializer(serializers.ModelSerializer):
    car = CarSerializer(read_only=True)
    car_id = serializers.PrimaryKeyRelatedField(
        queryset=Car.objects.all(), source="car", write_only=True)

    class Meta:
        model = AssembledCar
        fields = ["id", "car", "car_id", "assembly_type", "assembled_at"]