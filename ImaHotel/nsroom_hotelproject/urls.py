from django.urls import path
from .views import CheckOccupiedRooms
from .views import CheckAvailableRooms
from .views import CheckAvailableRoomstesting
from .views import CheckAvailableHotelInRooms
from .views import RoomTypeListView
urlpatterns = [
    path('checkoccupiedrooms/',CheckOccupiedRooms.as_view()),
    path('checkavailablerooms/',CheckAvailableRooms.as_view()),
    path('checkavailableroomstesting/',CheckAvailableRoomstesting.as_view()),
    path('checkAvailableHotelInRooms/',CheckAvailableHotelInRooms.as_view()),
    path('roomTypeListView/',RoomTypeListView.as_view()),
]