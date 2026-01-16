import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'esp32_control.settings')
django.setup()

from rooms.models import Room, Fan, Tubelight

def populate():
    # Create or Get Room C410
    room, created = Room.objects.get_or_create(name="C410")
    if created:
        print(f"Created Room: {room.name}")
    else:
        print(f"Room {room.name} already exists. Adding missing devices...")

    # Create 6 Fans
    current_fans = room.fans.count()
    for i in range(current_fans + 1, 7):
        Fan.objects.create(room=room, esp_id=str(i), is_on=False)
        print(f"Added Fan {i}")

    # Create 6 Tubelights
    current_lights = room.tubelights.count()
    for i in range(current_lights + 1, 7):
        Tubelight.objects.create(room=room, esp_id=str(i), is_on=False)
        print(f"Added Tubelight {i}")

    print("Done! Room C410 is ready.")

if __name__ == "__main__":
    populate()
