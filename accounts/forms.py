from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm, SetPasswordForm
from .models import User


class UserRegistrationForm(UserCreationForm):
    """用户注册表单"""
    
    email = forms.EmailField(
        required=True,
        label='邮箱',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': '请输入邮箱'
        })
    )
    
    phone = forms.CharField(
        required=False,
        max_length=11,
        label='手机号',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '请输入手机号（可选）'
        })
    )
    
    role = forms.ChoiceField(
        choices=User.ROLE_CHOICES,
        initial='student',
        label='角色',
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'role', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '请输入用户名'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 排除管理员角色，只允许注册为学生或教师
        self.fields['role'].choices = [
            choice for choice in User.ROLE_CHOICES 
            if choice[0] != 'admin'
        ]
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': '请输入密码'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': '请再次输入密码'
        })
        self.fields['password1'].label = '密码'
        self.fields['password2'].label = '确认密码'
        self.fields['username'].label = '用户名'
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('该邮箱已被注册')
        return email
    
    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone and User.objects.filter(phone=phone).exists():
            raise forms.ValidationError('该手机号已被注册')
        return phone


class UserLoginForm(AuthenticationForm):
    """用户登录表单"""
    
    username = forms.CharField(
        label='用户名或邮箱',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '请输入用户名或邮箱'
        })
    )
    
    password = forms.CharField(
        label='密码',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': '请输入密码'
        })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = '用户名或邮箱'
        self.fields['password'].label = '密码'


class UserProfileForm(forms.ModelForm):
    """用户资料编辑表单"""
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'phone', 'bio', 'avatar')
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
            'avatar': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }
        labels = {
            'first_name': '名',
            'last_name': '姓',
            'email': '邮箱',
            'phone': '手机号',
            'bio': '个人简介',
            'avatar': '头像',
        }
    
    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        # 只对新上传的文件进行验证
        # 如果avatar是现有文件（ImageFieldFile），则没有content_type属性
        if avatar and hasattr(avatar, 'content_type'):
            # 检查文件大小（限制为5MB）
            if hasattr(avatar, 'size') and avatar.size > 5 * 1024 * 1024:
                raise forms.ValidationError('头像文件大小不能超过5MB')
            # 检查文件类型
            if not avatar.content_type.startswith('image/'):
                raise forms.ValidationError('请上传有效的图片文件')
        return avatar


class CustomPasswordResetForm(PasswordResetForm):
    """自定义密码重置表单"""
    
    email = forms.EmailField(
        label='邮箱',
        max_length=254,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': '请输入注册时使用的邮箱',
            'autocomplete': 'email'
        })
    )


class CustomSetPasswordForm(SetPasswordForm):
    """自定义设置新密码表单"""
    
    new_password1 = forms.CharField(
        label='新密码',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': '请输入新密码',
            'autocomplete': 'new-password'
        }),
        strip=False,
    )
    
    new_password2 = forms.CharField(
        label='确认新密码',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': '请再次输入新密码',
            'autocomplete': 'new-password'
        }),
        strip=False,
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['new_password1'].label = '新密码'
        self.fields['new_password2'].label = '确认新密码'

