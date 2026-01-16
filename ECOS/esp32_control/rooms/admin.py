from django.contrib import admin
from .models import Room, Fan, Tubelight

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'fan_count', 'light_count')

@admin.register(Fan)
class FanAdmin(admin.ModelAdmin):
    list_display = ('esp_id', 'room', 'is_on')
    list_filter = ('room', 'is_on')

@admin.register(Tubelight)
class TubelightAdmin(admin.ModelAdmin):
    list_display = ('esp_id', 'room', 'is_on')
    list_filter = ('room', 'is_on')
