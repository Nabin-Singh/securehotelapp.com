from django.urls import path
from . import views
from .views import HotelDetails
from .views import HotelPropertyDetails
urlpatterns = [
    path('gethoteldetails/', HotelDetails.as_view()),
    path('HotelPropertyDetails/', HotelPropertyDetails.as_view()),
]