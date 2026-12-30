from django.urls import path
from . import views


urlpatterns = [
     path('indexpackdetail/', views.indexpackdetail, name="indexpackdetail"),
     path('AvailableRooms/', views.getAvailableRooms, name="AvailableRooms"),
     path('bookingForm/', views.bookingForm, name="bookingForm"),
     path('findTotalPrice/', views.findTotalPrice, name="findTotalPrice"),
     path('guestInfo/', views.guestInformation, name="guestInfo"),
]