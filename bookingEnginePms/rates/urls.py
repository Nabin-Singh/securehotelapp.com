from os import name
from django.urls import path
from . import views

urlpatterns = [
     path("ratesPropertyChainDetails/", views.ratesPropertyChainDetails, name="ratesPropertyChainDetails"),
     path("ratesPropertyDetails/<int:pk>", views.ratesPropertyDetails, name="ratesPropertyDetails"),
     path("ratesPlansDetails/<int:pk>", views.ratesPlansDetails, name="ratesPlansDetails"),
     path("saveRatesPlansDetails/", views.saveRatesPlansDetails, name="saveRatesPlansDetails"),
     path("rate-plans/<int:pk>/<int:rid>", views.fillRatesView, name="rate-plans"),
     path("updateRatesPlansDetails/", views.updateRatesPlansDetails, name="updateRatesPlansDetails"),
     path("addRateDetails/", views.addRateDetails, name="addRateDetails"),
     path("updateRateDetails/", views.updateRateDetails, name="updateRateDetails"),
     path("getRateDetailsById/", views.getSingleRateDetailsByRateID, name="getRateDetailsById"),
     path("deleteRateDetailsById/", views.deleteRateDetailsById, name="deleteRateDetailsById"),
]