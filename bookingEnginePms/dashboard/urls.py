from django.urls import path
from . import views


urlpatterns = [
     path('', views.dashboard, name="dashboard"),
     # Logged in User Profile Related Urls
     path('userProfile/', views.userProfile, name="userProfile"),
     path('create_update_profile/', views.create_update_user_profile,name="create_update_profile"),
     path('paymentFailure/', views.paymentFailure, name="paymentFailure"),
     path('getSearchWiseDataPaymentSuccess/', views.getSearchWiseDataPaymentSuccess, name="getSearchWiseDataPaymentSuccess"),
     path('getSearchWiseDataPaymentFailure/', views.getSearchWiseDataPaymentFailure, name="getSearchWiseDataPaymentFailure"),
]