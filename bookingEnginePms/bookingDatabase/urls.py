from django.urls import path
from . import views

urlpatterns = [
    path('bookingConfirmed',views.bookingConfirmed,name='bookingConfirmed'),
    path('bookingFailure',views.bookingFailure,name='bookingFailure'),
]