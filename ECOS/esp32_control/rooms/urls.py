from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('room/<int:pk>/', views.room_detail, name='room_detail'),
    path('3rd-floor/', views.third_floor, name='third_floor'),
    path('ground-floor/', views.ground_floor, name='ground_floor'),
    path('first-floor/', views.first_floor, name='first_floor'),
    path('second-floor/', views.second_floor, name='second_floor'),
    path('signup/', views.signup, name='signup'),
    path('api/fan/<int:pk>/toggle/', views.toggle_fan, name='toggle_fan'),
    path('api/light/<int:pk>/toggle/', views.toggle_light, name='toggle_light'),
    path('api/fan/<int:pk>/status/', views.check_fan_status, name='check_fan_status'),
    path('api/light/<int:pk>/status/', views.check_light_status, name='check_light_status'),
]
