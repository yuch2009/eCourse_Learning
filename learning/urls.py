from django.urls import path
from . import views

app_name = 'learning'

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('course/<slug:course_slug>/', views.course_progress_view, name='course_progress'),
    path('save-progress/', views.save_progress_view, name='save_progress'),
]

