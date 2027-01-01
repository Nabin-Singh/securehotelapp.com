from django.urls import path
from . import views

urlpatterns = [
    path('property/', views.property_info, name='agent_property_info'),
    path('media/', views.get_media, name='agent_media'),
    path('availability/', views.check_availability, name='agent_availability'),
    path('quote/', views.get_quote, name='agent_quote'),
    path('reserve/', views.reserve_room, name='agent_reserve'),
    path('bookings/<int:booking_id>/', views.get_booking_status, name='agent_booking_status'),
    path('bookings/<int:booking_id>/confirm-payment/', views.confirm_payment, name='agent_confirm_payment'),
    path('bookings/<int:booking_id>/cancel/', views.cancel_booking, name='agent_cancel_booking'),
]
