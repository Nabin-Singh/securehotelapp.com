from django.urls import path
from . import views

urlpatterns = [
    path('booking/',views.bookings),
    path('getSingleBooking/<int:pk>',views.getSingleBooking),
    path('getAllBooking/<int:pk>',views.getAllBooking),
    path('update/<int:pk>',views.bookingUpdate),
    path('delete/<int:pk>',views.bookingsDelete),
    path('deleteBookingGuest/<int:pk>',views.bookingsGuestDelete),
    path('getAllBookingDateWise/<int:pk>',views.getAllBookingDareWise),
]