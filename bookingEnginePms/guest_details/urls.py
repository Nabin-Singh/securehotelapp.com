from django.urls import path
from . import views

urlpatterns = [
    path('guestDetailsPropertyChainDetails/', views.guestDetailsPropertyChainDetails,name="guestDetailsPropertyChainDetails"),
    path('guestDetailsPropertyDetails/<int:pk>', views.guestDetailsPropertyDetails,name="guestDetailsPropertyDetails"),
    path('guestDetails/<int:pk>', views.guestDetails, name="guestDetails"),
    path('updateGuestDetails', views.updateGuestDetails, name="updateGuestDetails"),
    path('getSingleGuestDetailsByGuestID', views.getSingleGuestDetailsByGuestID, name="getSingleGuestDetailsByGuestID"),
    path('deleteGuestById', views.deleteGuestById, name="deleteGuestById"),
    path('addGuestDetails', views.addGuestDetails, name="addGuestDetails")
]
