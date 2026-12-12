from django.db import models


class Engine(models.Model):
    """Двигатель — часть автомобиля."""
    volume = models.FloatField(verbose_name="Объём, л")
    power = models.IntegerField(verbose_name="Мощность, л.с.")
    fuel_type = models.CharField(max_length=20, verbose_name="Топливо")

    def __str__(self):
        return f"{self.volume}L {self.power}hp ({self.fuel_type})"

    class Meta:
        verbose_name = "Двигатель"
        verbose_name_plural = "Двигатели"



class Transmission(models.Model):
    """Трансмиссия — часть автомобиля."""
    TYPE_CHOICES = [
        ("manual", "Механика"),
        ("automatic", "Автомат"),
    ]
    ttype = models.CharField(max_length=20, choices=TYPE_CHOICES,
                             verbose_name="Тип")
    gears = models.IntegerField(verbose_name="Число передач")

    def __str__(self):
        return f"{self.get_ttype_display()}, {self.gears} передач"

    class Meta:
        verbose_name = "Трансмиссия"
        verbose_name_plural = "Трансмиссии"



class Car(models.Model):
    """Автомобиль."""
    BODY_CHOICES = [
        ("sedan", "Седан"),
        ("hatchback", "Хэтчбек"),
        ("wagon", "Универсал"),
    ]
    model = models.CharField(max_length=100, verbose_name="Модель")
    body_type = models.CharField(max_length=20, choices=BODY_CHOICES,
                                 verbose_name="Тип кузова")
    seats = models.IntegerField(verbose_name="Число мест")
    engine = models.ForeignKey(Engine, on_delete=models.CASCADE,
                               verbose_name="Двигатель")
    transmission = models.ForeignKey(Transmission, on_delete=models.CASCADE,
                                     verbose_name="Трансмиссия")

    def __str__(self):
        return f"{self.model} ({self.get_body_type_display()})"

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"
        ordering = ["id"]


class AssembledCar(models.Model):
    """Собранный автомобиль."""
    ASSEMBLY_CHOICES = [
        ("auto", "Автоматическая"),
        ("manual", "Ручная"),
    ]
    car = models.ForeignKey(Car, on_delete=models.CASCADE,
                            verbose_name="Автомобиль")
    assembly_type = models.CharField(max_length=10, choices=ASSEMBLY_CHOICES,
                                     verbose_name="Способ сборки")
    assembled_at = models.DateTimeField(auto_now_add=True,
                                        verbose_name="Дата сборки")

    def __str__(self):
        return f"{self.car.model} [{self.get_assembly_type_display()}]"

    class Meta:
        verbose_name = "Собранный автомобиль"
        verbose_name_plural = "Собранные автомобили"
        ordering = ["-assembled_at"]