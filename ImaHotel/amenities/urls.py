from django.conf.urls import url
from django.urls import path

from . import views

urlpatterns = [    
   
    path("add", views.amenities_new),   
    path("update/<int:pk>", views.amenities_update),
    path("delete/<int:pk>", views.amenities_delete),
    path("viewall", views.amenities_view_all),
    path("viewsingle/<int:pk>", views.amenities_view_single),
    # path("overview/", views.roomtype_api_overview),    
]