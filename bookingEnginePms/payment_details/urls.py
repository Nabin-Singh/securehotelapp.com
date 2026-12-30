from django.urls import path
from . import views

urlpatterns = [
    path('paymentDetailsPropertyChainDetails/', views.paymentDetailsPropertyChainDetails,name="paymentDetailsPropertyChainDetails"),
    path('paymentDetailsPropertyDetails/<int:pk>', views.paymentDetailsPropertyDetails,name="paymentDetailsPropertyDetails"),
    path('paymentDetails/<int:pk>', views.paymentDetails, name="paymentDetails"),
    path('updatePaymentDetails', views.updatePaymentDetails, name="updatePaymentDetails"),
    path('getSinglePaymentDetailsByPaymentID', views.getSinglePaymentDetailsByPaymentID,name="getSinglePaymentDetailsByPaymentID"),
    path('deletePaymentById', views.deletePaymentById, name="deletePaymentById")
]
