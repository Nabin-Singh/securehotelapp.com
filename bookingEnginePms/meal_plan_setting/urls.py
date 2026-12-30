from django.urls import path
from . import views

urlpatterns = [
    path('mealPlanSettingsPropertyChainDetails/',views.mealPlanSettingsPropertyChainDetails,name="mealPlanSettingsPropertyChainDetails"),
    path('mealPlanSettingsPropertyDetails/<int:pk>',views.mealPlanSettingsPropertyDetails,name="mealPlanSettingsPropertyDetails"),
    path('mealPlanSetting/<int:pk>',views.mealPlanSetting,name="mealPlanSetting"),
    path('getAllMealPlanSetting/<int:pk>',views.getAllMealPlanSetting,name="getAllMealPlanSetting"),
    path('addMealPlanSetting/',views.addMealPlanSetting,name="addMealPlanSetting"),
    path('updateMealPlanSetting/',views.updateMealPlanSetting,name="updateMealPlanSetting"),
    path('getSingleMealPlanByMealPlanID/',views.getSingleMealPlanByMealPlanID,name="getSingleMealPlanByMealPlanID"),
    path('deleteMealPlanById/',views.deleteMealPlanById,name="deleteMealPlanById"),
]