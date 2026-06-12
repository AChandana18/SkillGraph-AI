from django.urls import path

from . import views

app_name = 'careers'

urlpatterns = [
    path('recommendations/', views.recommendations_view, name='recommendations'),
    path('select/<int:pk>/', views.select_career_view, name='select'),
    path('job-match/', views.job_match_view, name='job_match'),
    path('skill-gap/', views.skill_gap_view, name='skill_gap'),
    path('skill-gap/report/', views.skill_gap_report_pdf, name='skill_gap_report'),
]
