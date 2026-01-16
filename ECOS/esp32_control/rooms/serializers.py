from rest_framework import serializers
from .models import Fan, Tubelight, Room

class FanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fan
        fields = ['id', 'room', 'esp_id', 'is_on']

class TubelightSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tubelight
        fields = ['id', 'room', 'esp_id', 'is_on']

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'name', 'fan_count', 'light_count']
