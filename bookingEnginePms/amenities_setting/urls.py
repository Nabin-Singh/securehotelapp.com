from django.urls import path
from . import views

urlpatterns = [
    path('amenitiesSettingsPropertyChainDetails/',views.amenitiesSettingsPropertyChainDetails,name="amenitiesSettingsPropertyChainDetails"),
    path('amenitiesSettingsPropertyDetails/<int:pk>',views.amenitiesSettingsPropertyDetails,name="amenitiesSettingsPropertyDetails"),
    path('amenitiesSetting/<int:pk>',views.amenitiesSetting,name="amenitiesSetting"),
    path('getAllAmenitiesSetting/<int:pk>',views.getAllAmenitiesSetting,name="getAllAmenitiesSetting"),
    path('addAmenitiesSetting/',views.addAmenitiesSetting,name="addAmenitiesSetting"),
    path('updateAmenitiesSetting/',views.updateAmenitiesSetting,name="updateAmenitiesSetting"),
    path('getSingleAmenitiesByAmenitiesID/',views.getSingleAmenitiesByAmenitiesID,name="getSingleAmenitiesByAmenitiesID"),
    path('deleteAmenitiesById/',views.deleteAmenitiesById,name="deleteAmenitiesById"),
]