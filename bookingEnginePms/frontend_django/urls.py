from django.urls import path
from . import views

urlpatterns = [
    path('', views.Index, name='index'),
    path('request-demo/', views.request_demo, name='request_demo'),
    path('product/<slug:slug>/', views.product_page, name='product_page'),
    path('solutions/<slug:slug>/', views.solution_page, name='solution_page'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('llms.txt', views.llms_txt, name='llms_txt'),
    path('lllms.txt', views.lllms_redirect, name='lllms_redirect'),
]
