from django.urls import path
from . import views

urlpatterns = [
    path('add/',views.rateMapping),
    path('single/<int:pk>',views.rateMappingSingle),
    path('viewSingle/<int:pk>',views.rateMappingSingleID),
    path('updateRateMapping/<int:pk>',views.rateMappingUpdate),
    path('delete/<int:pk>',views.rateMappingDelete),
]