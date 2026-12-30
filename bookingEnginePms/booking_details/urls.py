from django.urls import path
from . import views

urlpatterns = [
    path('bookingDetailsPropertyChainDetails/', views.bookingDetailsPropertyChainDetails, name="bookingDetailsPropertyChainDetails"),
    path('bookingDetailsPropertyDetails/<int:pk>', views.bookingDetailsPropertyDetails, name="bookingDetailsPropertyDetails"),
    path('bookingData/<int:pk>', views.bookingDetailsBooking, name="bookingData"),
    path("getSingleBookingDetailsByBookingID", views.getSingleBookingDetailsByBookingID,name="getSingleBookingDetailsByBookingID"),
    path("updateBookingDetails", views.updateBookingDetails, name="updateBookingDetails"),
    path("deleteBookingById", views.deleteBookingById, name="deleteBookingById"),
    path("addBookingDetails", views.addBookingDetails, name="addBookingDetails"),
]