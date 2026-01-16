from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from django.db.models import Count
from rest_framework.response import Response
from rest_framework import status
from .models import Room, Fan, Tubelight

@login_required
def dashboard(request):
    return render(request, 'rooms/dashboard.html')

@login_required
def ground_floor(request):
    # Filter for Ground Floor rooms (you can define specific rooms here later)
    # For now, we'll show all rooms that are NOT C410 or C405, or just empty
    # Logic: Show rooms that are NOT in the 3rd floor list
    third_floor_rooms = ['C410', 'C405']
    rooms = Room.objects.exclude(name__in=third_floor_rooms).annotate(
        num_fans=Count('fans', distinct=True), 
        num_lights=Count('tubelights', distinct=True)
    )
    context = {'rooms': rooms}
    return render(request, 'rooms/ground_floor.html', context)

@login_required
def first_floor(request):
    # Placeholder or filter logic for First Floor
    rooms = Room.objects.none() # Replace with filter if data exists
    context = {'rooms': rooms}
    return render(request, 'rooms/first_floor.html', context)

@login_required
def second_floor(request):
    # Placeholder or filter logic for Second Floor
    rooms = Room.objects.none() # Replace with filter if data exists
    context = {'rooms': rooms}
    return render(request, 'rooms/second_floor.html', context)

@login_required
def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'rooms/room_detail.html', {'room': room})

@login_required
def third_floor(request):
    # Filter for classrooms C410 and C405
    target_rooms = ['C410', 'C405']
    rooms = Room.objects.filter(name__in=target_rooms).annotate(
        num_fans=Count('fans', distinct=True), 
        num_lights=Count('tubelights', distinct=True)
    )
    context = {'rooms': rooms}
    return render(request, 'rooms/third_floor.html', context)

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

@api_view(['POST'])
def toggle_fan(request, pk):
    try:
        fan = Fan.objects.get(pk=pk)
        fan.is_on = not fan.is_on
        fan.save()
        return Response({'status': 'success', 'is_on': fan.is_on})
    except Fan.DoesNotExist:
        return Response({'error': 'Fan not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
def toggle_light(request, pk):
    try:
        light = Tubelight.objects.get(pk=pk)
        light.is_on = not light.is_on
        light.save()
        return Response({'status': 'success', 'is_on': light.is_on})
    except Tubelight.DoesNotExist:
        return Response({'error': 'Light not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def check_fan_status(request, pk):
    try:
        fan = Fan.objects.get(pk=pk)
        return Response({'is_on': fan.is_on})
    except Fan.DoesNotExist:
        return Response({'error': 'Fan not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def check_light_status(request, pk):
    try:
        light = Tubelight.objects.get(pk=pk)
        return Response({'is_on': light.is_on})
    except Tubelight.DoesNotExist:
        return Response({'error': 'Light not found'}, status=status.HTTP_404_NOT_FOUND)
