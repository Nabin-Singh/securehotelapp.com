from django.urls import path

# from rest_framework import views
from . import views

urlpatterns = [       
    path("new/", views.hotelchain_new),
    path("viewall/", views.hotelchain_view_all),
    path("viewsingle/<int:pk>", views.hotelchain_view_single),
    path("update/<int:pk>", views.hotelchain_view_update),
    path("delete/<int:pk>", views.hotelchain_view_delete),
]

