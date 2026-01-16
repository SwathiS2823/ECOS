import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'esp32_control.settings')
django.setup()

from rooms.models import Room, Fan, Tubelight

def populate():
    # Create or Get Room C405
    room, created = Room.objects.get_or_create(name="C405")
    if created:
        print(f"Created Room: {room.name}")
    else:
        print(f"Room {room.name} already exists. Checking devices...")

    # Create 4 Fans for C405
    current_fans = room.fans.count()
    # We want 4 fans total. If we have 0, we add 4. If we have 4, we add 0.
    # New IDs should strictly follow existing ones or be unique per room? 
    # Usually ESP IDs are unique per room (e.g. Fan 1, Fan 2).
    for i in range(current_fans + 1, 5):
        Fan.objects.create(room=room, esp_id=str(i), is_on=False)
        print(f"Added Fan {i} to {room.name}")

    # Create 4 Tubelights for C405
    current_lights = room.tubelights.count()
    for i in range(current_lights + 1, 5):
        Tubelight.objects.create(room=room, esp_id=str(i), is_on=False)
        print(f"Added Tubelight {i} to {room.name}")

    print("Done! Room C405 is ready.")

if __name__ == "__main__":
    populate()
