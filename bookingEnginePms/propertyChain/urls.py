from django.urls import path
from . import views

urlpatterns = [
      # Hotel Chain Related Urls
      path('chainDetails/', views.chain_details, name="chainDetails"),
      path('propertyChainDetailsByID/<int:pk>', views.propertyChainDetailsByID, name="propertyChainDetailsByID"),
      path('createUpdatePropertyChain/<int:pk>', views.createPropertyChain, name="createPropertyChain"),
      path('savePropertyChain/', views.savePropertyChain, name="savePropertyChain"),
      path('getPropertyChainDataByChainID/', views.getPropertyChainDataByChainID, name="getPropertyChainDataByChainID")
]