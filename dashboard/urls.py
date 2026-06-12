from django.urls import path

from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.landing_view, name='landing'),
    path('dashboard/', views.home_view, name='dashboard'),
]
