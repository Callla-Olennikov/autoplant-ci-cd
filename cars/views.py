from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Engine, Transmission, Car, AssembledCar
from .serializers import (EngineSerializer, TransmissionSerializer,
                          CarSerializer, AssembledCarSerializer)


class EngineViewSet(viewsets.ModelViewSet):
    queryset = Engine.objects.all()
    serializer_class = EngineSerializer


class TransmissionViewSet(viewsets.ModelViewSet):
    queryset = Transmission.objects.all()
    serializer_class = TransmissionSerializer


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["body_type", "seats"]   # фильтрация
    search_fields = ["model"]                    # поиск по модели
    ordering_fields = ["seats", "model"]         # сортировка


class AssembledCarViewSet(viewsets.ModelViewSet):
    queryset = AssembledCar.objects.all()
    serializer_class = AssembledCarSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["assembly_type"]         # фильтрация по сборке
    search_fields = ["car__model"]
    ordering_fields = ["assembled_at"]