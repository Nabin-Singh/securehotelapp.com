from django.urls import path
from . import views

urlpatterns = [
    path('add',views.guests),
    path('single/<int:pk>',views.guestsSingle),
    path('all/<int:pk>',views.guestsAll),
    path('getAllDateWise/<int:pk>',views.guestsAllDateWise),
    path('update/<int:pk>',views.guestsUpdate),
    path('delete/<int:pk>',views.guestsDelete),
]