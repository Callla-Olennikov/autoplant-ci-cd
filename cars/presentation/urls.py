from django.urls import path
from .views import CarListCreateView, AssembleCarView

urlpatterns = [
    path("cars/", CarListCreateView.as_view()),
    path("assemble/", AssembleCarView.as_view()),
]