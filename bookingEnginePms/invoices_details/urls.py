from django.urls import path
from . import views

# from .views import GeneratePDF

urlpatterns = [
    path('invoiceDetailsPropertyChainDetails/', views.invoiceDetailsPropertyChainDetails,name="invoiceDetailsPropertyChainDetails"),
    path('invoiceDetailsPropertyDetails/<int:pk>', views.invoiceDetailsPropertyDetails,name="invoiceDetailsPropertyDetails"),
    path('invoices/<int:pk>', views.invoices, name='invoices'),
    path('download_excel_data/', views.download_excel_data, name='download_excel_data'),
    path('reservation/', views.reservation, name='reservation'),
    path('roomInvoice/', views.roomInvoice, name='roomInvoice'),
    path('invoice_pdf/', views.download_invoice_pdf, name='invoice_pdf'),
    path('send_invoice_email/', views.sendInvoiceEmail, name='send_invoice_email'),
]
