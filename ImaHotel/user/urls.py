from user.views import get_email_verification_link
from django.urls import path
from user import views

urlpatterns = [
    path('email', get_email_verification_link.as_view()),
    path('profile/update/<int:pk>', views.updateUserProfile, name="update"),
	path('profile/delete/<int:pk>', views.deleteUserProfile, name="delete"),
	path('profile/create', views.createUserProfile, name="create"),
	path('profile', views.getUserProfile, name="detail")    
]