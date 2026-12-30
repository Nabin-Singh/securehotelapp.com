from django.conf.urls import url
from django.urls import path

# from rest_framework import views
from . import views

urlpatterns = [       
    path("new/", views.hotel_new),
    path("viewall/<int:pk>", views.hotel_view_all),
    path("viewsingle/<int:pk>", views.hotel_view_single),
    path("update/<int:pk>", views.hotel_view_update),
    path("delete/<int:pk>", views.hotel_view_delete),
    
    path("services/add", views.hotelservices_new),   
    path("services/update/<int:pk>", views.hotelservices_update),
    path("services/delete/<int:pk>", views.hotelservices_delete),
    path("services/viewall/<int:pk>", views.hotelservices_view_all),
    path("services/viewsingle/<int:pk>", views.hotelservices_view_single),
    
    path("detail/new/", views.propertydetail_new),   
    path("detail/update/<int:pk>", views.propertydetail_view_update),
    path("detail/delete/<int:pk>", views.propertydetail_view_delete),
    path("detail/view/<int:pk>", views.propertydetail_view_all),
    path("uploadImage/<int:pk>", views.hotel_logo),
]