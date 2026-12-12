from django.contrib import admin
from .models import Engine, Transmission, Car, AssembledCar

admin.site.register(Engine)
admin.site.register(Transmission)
admin.site.register(Car)
admin.site.register(AssembledCar)