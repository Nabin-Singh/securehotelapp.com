from django.urls import path
from .views import CheckAvailableHotelInRooms,CheckAvailableHotelInRooms2

urlpatterns = [
    path('room_details/', CheckAvailableHotelInRooms.as_view()),
    path('room_details2/', CheckAvailableHotelInRooms2.as_view()),
]