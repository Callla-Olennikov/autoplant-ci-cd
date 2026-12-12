from rest_framework import serializers


class CarInputSerializer(serializers.Serializer):
    model = serializers.CharField()
    body_type = serializers.ChoiceField(choices=["sedan", "hatchback", "wagon"])
    seats = serializers.IntegerField()
    engine_id = serializers.IntegerField()
    transmission_id = serializers.IntegerField()


class CarOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    model = serializers.CharField()
    body_type = serializers.CharField()
    seats = serializers.IntegerField()