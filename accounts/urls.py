from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    # 管理员审核相关URL
    path('teacher-approval/', views.teacher_approval_list, name='teacher_approval_list'),
    path('teacher-approval/approve/<int:user_id>/', views.approve_teacher, name='approve_teacher'),
    path('teacher-approval/reject/<int:user_id>/', views.reject_teacher, name='reject_teacher'),
    # 密码重置相关URL
    path('password-reset/', views.CustomPasswordResetView.as_view(), name='password_reset'),
    path('password-reset/done/', views.CustomPasswordResetDoneView.as_view(), name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', views.CustomPasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password-reset-complete/', views.CustomPasswordResetCompleteView.as_view(), name='password_reset_complete'),
]

