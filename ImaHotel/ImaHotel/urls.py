"""ImaHotel URL Configuration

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
from allauth.account.views import confirm_email
from django import urls
from django.contrib import admin
from django.http import JsonResponse
from django.urls import path,include
from rest_framework_simplejwt import views
from django.conf import settings
from django.conf.urls.static import static


def api_root(request):
    return JsonResponse({
        'service': 'Ima PMS API',
        'status': 'ok',
        'health': '/healthz',
        'admin': '/admin/',
        'agent_api': '/api/agent/',
    })

urlpatterns = [
    path('', api_root, name='api_root'),
    path('admin/', admin.site.urls),
    path('api/token/', views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', views.TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', views.TokenVerifyView.as_view(), name='token_Verify'),
    path('api/user/', include('rest_auth.urls')),
    path('api/user/registration/', include('rest_auth.registration.urls')),
    path('api/account/', include('allauth.urls')),
    path('api/accounts-rest/registration/account-confirm-email/<key>/', confirm_email, name='account_confirm_email'),
    path('api/user/', include('user.urls')),
    path('api/hotelchain/', include('hotelchain.urls')),
    path('api/amenities/', include('amenities.urls')),
    path('api/mealplan/', include('mealplan.urls')),
    path('api/hotel/', include('hotel.urls')),
    path('api/hotel/', include('rooms.urls')),
    path('api/rate_mapping/', include('rate_mapping.urls')),
    path('api/rate_plan/', include('rate_plan.urls')),
    path('api/roomhotellistview/', include('nsroom_hotelproject.urls')),
    path('api/bookings/', include('bookings.urls')),
    path('api/hotel_terms_condition/', include('hotel_terms_condition.urls')),
    path('api/hotel_details/', include('hotel_details.urls')),
    path('api/room_details/', include('room_details.urls')),
    path('api/taxes/',include('tax_setup.urls')),
    path('api/rate_planner/',include('rate_planner.urls')),
    path('api/guests/',include('guests.urls')),
    path('api/payment/',include('payments.urls')),
    path('api/bookingDatabase/',include('bookingDatabase.urls')),
    path('api/agent/', include('ai_agent.urls')),

]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
