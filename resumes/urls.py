from django.urls import path

from . import views

app_name = 'resumes'

urlpatterns = [
    path('upload/', views.upload_resume, name='upload'),
    path('list/', views.resume_list, name='list'),
    path('<int:pk>/', views.resume_detail, name='detail'),
]
