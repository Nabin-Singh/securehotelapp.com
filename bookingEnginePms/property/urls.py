from django.urls import path
from . import views

urlpatterns = [

    # Property Chain Details
    path('propertyChainDetails/', views.propertyChainDetails, name="propertyChainDetails"),

    # Hotel or Property Related Urls
    path('propertyDetails/<int:pk>/', views.property_details, name="propertyDetails"),

    path('upload/logo', views.uploadHotelLogo, name="uploadHoteLogo"),
    path('upload/banner', views.uploadBannerImage, name="uploadHotelbanner"),

    path('createUpdateProperty/<int:pk>/<int:ht>/', views.createUpdateProperty, name="createUpdateProperty"),
    
    path('savePropertyDetails/', views.savePropertyDetails, name="savePropertyDetails"),

    path('savePropertyProfileDetails/', views.savePropertyProfileDetails, name="savePropertyProfileDetails"),

    path('savePropertyServiceDetails/', views.savePropertyServiceDetails, name="savePropertyServiceDetails"),

    path('deleteService/', views.deleteServiceByID, name="deleteService"),

    path('updatePropertyServiceDetails/', views.updatePropertyServiceDetails, name="updatePropertyServiceDetails"),

    path('propertyAmenities/', views.propertyAmenities, name="propertyAmenities"),

    path('SavePropertyAmenities', views.SavePropertyAmenities, name="SavePropertyAmenities"),

    path('savePropertyTerms/', views.savePropertyTerms, name="savePropertyTerms"),

    path('getPropertyTermDetailsByID/', views.getPropertyTermDetailsByID, name="getPropertyTermDetailsByID"),

    path('deletePropertyTermsByID/', views.deletePropertyTermsByID, name="deletePropertyTermsByID"),

    path('updatePropertyTermDetails/', views.updatePropertyTermDetails, name="updatePropertyTermDetails"),
    
    path('PropertyByChainId/', views.PropertyByChainId, name="PropertyByChainId"),

    path('getPropertyDetailsByHotelID/', views.getPropertyDetailsByHotelID, name="getPropertyDetailsByHotelID"),

    path('getPropertyProfileDetailsByHotelID/', views.getPropertyProfileDetailsByHotelID, name="getPropertyProfileDetailsByHotelID"),

    path('getServiceDetailsByServiceID/', views.getServiceDetailsByServiceID, name="getServiceDetailsByServiceID")
]