from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ..application.use_cases import (
    ListCarsUseCase, CreateCarUseCase, AssembleCarUseCase)
from ..infrastructure.repositories import (
    DjangoCarRepository, DjangoAssembledCarRepository)
from ..domain.entities import Car, Engine, Transmission
from .serializers import CarInputSerializer, CarOutputSerializer


class CarListCreateView(APIView):
    def get(self, request):
        use_case = ListCarsUseCase(DjangoCarRepository())
        cars = use_case.execute(
            body_type=request.query_params.get("body_type"),
            search=request.query_params.get("search"))
        return Response([CarOutputSerializer(c.__dict__).data for c in cars])

    def post(self, request):
        s = CarInputSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        car = Car(
            id=None,
            model=s.validated_data["model"],
            body_type=s.validated_data["body_type"],
            seats=s.validated_data["seats"],
            engine=Engine(id=s.validated_data["engine_id"], volume=0,
                          power=0, fuel_type=""),
            transmission=Transmission(id=s.validated_data["transmission_id"],
                                      ttype="", gears=0),
        )
        created = CreateCarUseCase(DjangoCarRepository()).execute(car)
        return Response(CarOutputSerializer(created.__dict__).data,
                        status=status.HTTP_201_CREATED)


class AssembleCarView(APIView):
    def post(self, request):
        uc = AssembleCarUseCase(DjangoCarRepository(),
                                DjangoAssembledCarRepository())
        assembled = uc.execute(request.data["car_id"],
                               request.data["assembly_type"])
        return Response({"id": assembled.id, "info": assembled.get_info()},
                        status=status.HTTP_201_CREATED)