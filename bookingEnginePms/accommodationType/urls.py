from django.urls import path
from . import views

urlpatterns = [
    # Accommdation Type or Room Type Related Urls
    path('accommodationPropertyChainDetails/', views.accommodationPropertyChainDetails, name='accommodationPropertyChainDetails'),

    path('accommodationPropertyDetails/<int:pk>', views.accommodationPropertyDetails, name="accommodationPropertyDetails"),

    path('accommodationCategoryDetails/<int:pk>', views.accommodationCategoryDetails, name='accommodationCategoryDetails'),

    path('createNewAccommodation/<int:pk>/<int:ct>', views.createNewAccommodation, name="createNewAccommodation"),

    path('saveRoomCategory/', views.saveRoomCategoryDetails, name="saveRoomCategory"),

    path('RoomsTypeByHotelId/', views.RoomsTypeByHotelId, name="RoomsTypeByHotelId"),

    path('getCategoryDetailsByID/', views.getCategoryDetailsByID, name="getCategoryDetailsByID"),

    path('getCategoryInclusionDetailsByID/', views.getCategoryInclusionDetailsByID, name="getCategoryInclusionDetailsByID"),

    path('saveRoomCategoryInclusion/', views.saveRoomCategoryInclusion, name="saveRoomCategoryInclusion"),

    path('saveRoomCategoryOccupancy/', views.saveRoomCategoryOccupancy, name="saveRoomCategoryOccupancy"),

    path('getCategoryOccupancyDetailsByID/', views.getCategoryOccupancyDetailsByID, name="getCategoryOccupancyDetailsByID"),

    path('saveRoomUnderCategory/', views.saveRoomUnderCategory, name="saveRoomUnderCategory"),

    path('uploadCategoryImg/', views.saveRoomCategoryImg, name="uploadCategoryImg"),

    path('saveMealPlan/', views.saveMealPlan, name="saveMealPlan"),

    path('SaveCategoryAmenities/', views.SaveCategoryAmenities, name="SaveCategoryAmenities"),

    path('saveRoomCategoryTerms/', views.saveRoomCategoryTerms, name="saveRoomCategoryTerms"),

    path('getTermDetailsByID/', views.getTermDetailsByID, name="getTermDetailsByID"),

    path('deleteTermsByID/', views.deleteTermsByID, name="deleteTerms"),

    path('updateTermDetails/', views.updateTermDetails, name="updateTermDetails"),
]
