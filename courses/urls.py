from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.course_list_view, name='list'),
    path('create/', views.course_create_view, name='create'),
    path('<slug:slug>/', views.course_detail_view, name='detail'),
    path('<slug:slug>/edit/', views.course_edit_view, name='edit'),
    path('<slug:slug>/enroll/', views.enroll_course_view, name='enroll'),
    path('<slug:slug>/chapters/create/', views.chapter_create_view, name='chapter_create'),
    path('<slug:slug>/chapters/<int:chapter_id>/lessons/create/', views.lesson_create_view, name='lesson_create'),
    path('<slug:slug>/lessons/<int:lesson_id>/', views.lesson_detail_view, name='lesson_detail'),
]

