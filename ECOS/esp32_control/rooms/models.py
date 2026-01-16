from django.db import models

class Room(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    @property
    def fan_count(self):
        return self.fans.count()

    @property
    def light_count(self):
        return self.tubelights.count()

class Fan(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='fans')
    esp_id = models.CharField(max_length=50, help_text="Device ID on ESP32")
    is_on = models.BooleanField(default=False)

    def __str__(self):
        return f"Fan {self.esp_id} in {self.room.name}"

class Tubelight(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='tubelights')
    esp_id = models.CharField(max_length=50, help_text="Device ID on ESP32")
    is_on = models.BooleanField(default=False)

    def __str__(self):
        return f"Light {self.esp_id} in {self.room.name}"
