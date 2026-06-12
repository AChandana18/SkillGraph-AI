from django.urls import path

from . import views

app_name = 'tracker'

urlpatterns = [
    path('', views.tracker_view, name='view'),
    path('update/<int:pk>/', views.update_status, name='update'),
    path('update-topics/<int:progress_pk>/', views.update_topics, name='update_topics'),
    path('toggle-topic/<int:progress_pk>/', views.toggle_topic, name='toggle_topic'),
]
