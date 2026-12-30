from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.payments),
    path('getSingle/<str:pk>',views.paymentsSingle),
    path('getAll/<str:pk>',views.paymentsAll),
    path('getAllDateWise/<str:pk>',views.paymentsAllDateWise),
    path('update/<str:pk>',views.paymentsUpdate),
    path('delete/<int:pk>',views.paymentsDelete),
]