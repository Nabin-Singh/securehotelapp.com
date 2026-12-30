from django.urls import path
from . import views

# urlpatterns = [
#     path('add',views.ratePlan),
#     path('viewall/<int:pk>/<int:hid>',views.ratePlan_view_all),
#     path('ratePlanConnectRateMapping/<int:pk>/<int:hid>',views.ratePlan_view_all_rate_mapping),
#     path('update/<int:pk>/<int:hid>',views.ratePlanUpdate),
#     path('delete/<int:pk>/<int:hid>',views.ratePlanDelete),
# ]

urlpatterns = [
    path('add',views.ratePlan),
    path('view_single/<int:pk>/<int:hid>',views.ratePlan_view_single),
    path('ratePlanConnectRateMapping/<int:pk>/<int:hid>',views.ratePlan_view_all_rate_mapping),
    path('update/<int:pk>/<int:hid>',views.ratePlanUpdate),
    path('delete/<int:pk>/<int:hid>',views.ratePlanDelete),
]