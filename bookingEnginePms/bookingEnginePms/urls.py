"""bookingEnginePms URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django import urls
from django.contrib import admin
from django.urls import path
from django.urls.conf import include

urlpatterns = [
    path('', include('frontend_django.urls')),
    path('admin/', admin.site.urls),
    path('authentication/', include('authentication.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('propertyChain/', include('propertyChain.urls')),
    path('property/', include('property.urls')),
    path('accommodationType/', include('accommodationType.urls')),
    path('rates/', include('rates.urls')),
    path('bookingEngine/', include('bookingEngine.urls')),
    path('payment/', include('payments.urls')),
    path('taxes/', include('taxes.urls')),
    path('bookingDatabase/', include('bookingDatabase.urls')),
    path('bookingDetails/', include('booking_details.urls')),
    path('guest_details/', include('guest_details.urls')),
    path('payment_details/', include('payment_details.urls')),
    path('invoices_details/', include('invoices_details.urls')),
    path('meal_plan_setting/', include('meal_plan_setting.urls')),
    path('amenities_setting/', include('amenities_setting.urls'))
]