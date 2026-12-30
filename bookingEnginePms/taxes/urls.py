from django.urls import path
from . import views

urlpatterns = [
    path('taxPropertyChainDetails/',views.taxPropertyChainDetails,name="taxPropertyChainDetails"),
    path('taxPropertyDetails/<int:pk>',views.taxPropertyDetails,name="taxPropertyDetails"),
    path('taxPlan/<int:pk>',views.taxPlan,name="taxPlan"),
    path('getAlltaxesPlan/<int:pk>',views.getAlltaxesPlan,name="getAlltaxesPlan"),
    path('addTaxDetails/',views.addTaxDetails,name="addTaxDetails"),
    path('updateTaxDetails/',views.updateTaxDetails,name="updateTaxDetails"),
    path('getSingleTaxDetailsByTaxID/',views.getSingleTaxDetailsByTaxID,name="getSingleTaxDetailsByTaxID"),
    path('deleteTaxById/',views.deleteTaxById,name="deleteTaxById"),
]