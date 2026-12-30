from django.urls import path
from .views import low_price_Rate_plan_hotel,bestAvailableRatesPlan


urlpatterns = [
    path('low_price_rate_plan_hotel/',low_price_Rate_plan_hotel.as_view()),
    path('best_available_rate_plan/',bestAvailableRatesPlan.as_view()),
]