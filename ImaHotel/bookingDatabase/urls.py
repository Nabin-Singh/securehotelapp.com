from django.urls import path
from .views import PaymentConfirmed,PaymentFailure,PaymentConfirmedSearchDateWise,PaymentFailureSearchDateWise,InvoiceReservation

urlpatterns = [
    path('paymentConfirmed/',PaymentConfirmed.as_view()),
    path('PaymentFailure/',PaymentFailure.as_view()),
    path('PaymentConfirmedSearchDateWise/',PaymentConfirmedSearchDateWise.as_view()),
    path('PaymentFailureSearchDateWise/',PaymentFailureSearchDateWise.as_view()),
    path('InvoiceReservation/',InvoiceReservation.as_view())
]