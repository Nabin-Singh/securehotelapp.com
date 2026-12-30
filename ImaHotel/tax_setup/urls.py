from django.urls import path
from . import views

urlpatterns = [
    path('add',views.taxesAdd),
    path('getSingle/<int:pk>',views.getTaxesSingle),
    path('getAll/<int:pk>',views.getTaxesViewsAll),
    path('update/<int:pk>',views.updateTaxes),
    path('delete/<int:pk>',views.deleteTaxes),
]