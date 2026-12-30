from django.conf.urls import url
from django.urls import path

from . import views

urlpatterns = [   
    path("add", views.mealplan_new),   
    path("update/<int:pk>", views.mealplan_update),
    path("delete/<int:pk>", views.mealplan_delete),
    path("viewall/<int:pk>", views.mealplan_view_all),
    path("viewsingle/<int:pk>", views.mealplan_view_single),    
]