from django.conf.urls import url
from django.urls import path

from . import views

urlpatterns = [       
    path("roomtype/add", views.roomtype_new),
    path("roomtype/<int:pk>/pic", views.room_image_url),
    path("roomtype/update/<int:pk>", views.roomtype_update),
    path("roomtype/delete/<int:pk>", views.roomtype_delete),
    path("roomtype/viewall/<int:pk>", views.roomtype_view_all),
    path("roomtype/viewsingle/<int:pk>", views.roomtype_view_single), 

    path("room/detail/add", views.roomtypedetail_new),   
    path("room/detail/update/<int:pk>", views.roomtypedetail_update),
    path("room/detail/delete/<int:pk>", views.roomtypedetail_delete),
    path("room/detail/viewall/<int:pk>", views.roomtypedetail_view_all),
    path("room/detail/viewsingle/<int:pk>", views.roomtypedetail_view_single), 

    path("room/inclusion/add", views.roomtypeinclusion_new),   
    path("room/inclusion/update/<int:pk>", views.roomtypeinclusion_update),
    path("room/inclusion/delete/<int:pk>", views.roomtypeinclusion_delete),
    path("room/inclusion/viewall/<int:pk>", views.roomtypeinclusion_view_all),
    path("room/inclusion/viewsingle/<int:pk>", views.roomtypeinclusion_view_single), 

    path("room/termsconditions/add", views.roomtermsconditions_new),   
    path("room/termsconditions/update/<int:pk>", views.roomtermsconditions_update),
    path("room/termsconditions/delete/<int:pk>", views.roomtermsconditions_delete),
    path("room/termsconditions/viewall/<int:pk>", views.roomtermsconditions_view_all),
    path("room/termsconditions/viewsingle/<int:pk>", views.roomtermsconditions_view_single), 

    path("room/number/add", views.roomnumber_new),    
    path("room/number/update/<int:pk>", views.roomnumber_update),
    path("room/number/delete/<int:pk>", views.roomnumber_delete),
    path("room/number/viewall/<int:pk>", views.roomnumber_view_all),
    path("room/number/viewsingle/<int:pk>", views.roomnumber_view_single),
]