from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.hotelTermsConditions),
    path('single/<int:pk>',views.hotelTermsConditionSingle),
    path('all/<int:pk>',views.hotelTermsConditionViewAll),
    path('update/<int:pk>',views.hotelTermsConditionUpdate),
    path('delete/<int:pk>',views.hotelTermsConditionDelete),
]