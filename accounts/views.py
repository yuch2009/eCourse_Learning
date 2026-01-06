from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import (
    PasswordResetView,
    PasswordResetDoneView,
    PasswordResetConfirmView,
    PasswordResetCompleteView
)
from django.views.decorators.http import require_http_methods
from django.urls import reverse_lazy
from functools import wraps
from .forms import (
    UserRegistrationForm,
    UserLoginForm,
    UserProfileForm,
    CustomPasswordResetForm,
    CustomSetPasswordForm
)
from .models import User


def admin_required(view_func):
    """装饰器：要求用户必须是管理员"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, '请先登录。')
            return redirect('accounts:login')
        if not request.user.is_admin_user():
            messages.error(request, '您没有权限访问此页面。')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return _wrapped_view


@require_http_methods(["GET", "POST"])
def register_view(request):
    """用户注册视图"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # 如果是教师，设置为待审核状态，不自动登录
            if user.is_teacher():
                user.is_approved = False
                user.save()
                messages.success(request, f'注册成功！您的账户正在等待管理员审核，审核通过后即可登录使用。')
                return redirect('accounts:login')
            else:
                # 学生注册后直接登录
                messages.success(request, f'注册成功！欢迎 {user.username}')
                login(request, user)
                return redirect('home')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


@require_http_methods(["GET", "POST"])
def login_view(request):
    """用户登录视图"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            # 检查教师是否已审核
            if user.is_teacher() and not user.is_approved:
                messages.warning(request, '您的账户正在等待管理员审核，审核通过后才能登录。')
                return render(request, 'accounts/login.html', {'form': form})
            
            # 检查用户是否可以登录
            if not user.can_login():
                messages.warning(request, '您的账户暂时无法登录，请联系管理员。')
                return render(request, 'accounts/login.html', {'form': form})
            
            login(request, user)
            messages.success(request, f'欢迎回来，{user.username}！')
            
            # 重定向到登录前页面或首页
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            # 登录失败时，显示密码找回提示
            messages.error(request, '用户名或密码错误。如果您忘记了密码，可以使用密码找回功能。')
    else:
        form = UserLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})


# 密码重置相关视图
class CustomPasswordResetView(PasswordResetView):
    """密码重置请求视图"""
    form_class = CustomPasswordResetForm
    template_name = 'accounts/password_reset.html'
    email_template_name = 'accounts/password_reset_email.html'
    subject_template_name = 'accounts/password_reset_subject.txt'
    success_url = reverse_lazy('accounts:password_reset_done')
    
    def form_valid(self, form):
        messages.info(self.request, '如果该邮箱已注册，密码重置链接已发送到您的邮箱，请查收。')
        return super().form_valid(form)


class CustomPasswordResetDoneView(PasswordResetDoneView):
    """密码重置邮件已发送视图"""
    template_name = 'accounts/password_reset_done.html'


class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    """密码重置确认视图"""
    form_class = CustomSetPasswordForm
    template_name = 'accounts/password_reset_confirm.html'
    success_url = reverse_lazy('accounts:password_reset_complete')
    
    def form_valid(self, form):
        messages.success(self.request, '密码重置成功！请使用新密码登录。')
        return super().form_valid(form)


class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    """密码重置完成视图"""
    template_name = 'accounts/password_reset_complete.html'


@login_required
@require_http_methods(["POST"])
def logout_view(request):
    """用户登出视图"""
    logout(request)
    messages.info(request, '您已成功登出')
    return redirect('home')


@login_required
@require_http_methods(["GET", "POST"])
def profile_view(request):
    """用户个人资料视图"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, '资料更新成功！')
            return redirect('accounts:profile')
        else:
            messages.error(request, '请检查表单中的错误。')
    else:
        form = UserProfileForm(instance=request.user)
    
    return render(request, 'accounts/profile.html', {'form': form})


@login_required
@admin_required
def teacher_approval_list(request):
    """管理员审核教师列表视图"""
    pending_teachers = User.objects.filter(role='teacher', is_approved=False).order_by('-created_at')
    approved_teachers = User.objects.filter(role='teacher', is_approved=True).order_by('-created_at')
    
    context = {
        'pending_teachers': pending_teachers,
        'approved_teachers': approved_teachers,
    }
    return render(request, 'accounts/teacher_approval.html', context)


@login_required
@admin_required
@require_http_methods(["POST"])
def approve_teacher(request, user_id):
    """审核通过教师"""
    teacher = get_object_or_404(User, id=user_id, role='teacher')
    teacher.is_approved = True
    teacher.save()
    messages.success(request, f'已审核通过教师：{teacher.username}')
    return redirect('accounts:teacher_approval_list')


@login_required
@admin_required
@require_http_methods(["POST"])
def reject_teacher(request, user_id):
    """拒绝教师申请"""
    teacher = get_object_or_404(User, id=user_id, role='teacher')
    username = teacher.username
    teacher.delete()  # 或者可以设置为拒绝状态，这里简单删除
    messages.success(request, f'已拒绝教师申请：{username}')
    return redirect('accounts:teacher_approval_list')

