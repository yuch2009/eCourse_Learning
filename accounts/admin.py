from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """自定义用户管理界面"""
    
    list_display = ('username', 'email', 'phone', 'role', 'is_approved', 'is_staff', 'is_active', 'created_at')
    list_filter = ('role', 'is_approved', 'is_staff', 'is_active', 'created_at')
    search_fields = ('username', 'email', 'phone')
    ordering = ('-created_at',)
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('额外信息', {
            'fields': ('role', 'phone', 'avatar', 'bio', 'is_approved')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('额外信息', {
            'fields': ('role', 'phone', 'email', 'is_approved')
        }),
    )

