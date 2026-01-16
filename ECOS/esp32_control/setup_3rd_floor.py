import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'esp32_control.settings')
django.setup()

from rooms.models import Room, Fan, Tubelight

def setup_floors():
    rooms_data = ['C410', 'C405']
    
    for room_name in rooms_data:
        room, created = Room.objects.get_or_create(name=room_name)
        if created:
            print(f"Created room: {room_name}")
            # Add some dummy devices
            Fan.objects.create(room=room, esp_id=f"fan_{room_name}_1", is_on=False)
            Tubelight.objects.create(room=room, esp_id=f"light_{room_name}_1", is_on=False)
        else:
            print(f"Room {room_name} already exists")

if __name__ == '__main__':
    setup_floors()
