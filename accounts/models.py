from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """自定义用户模型，扩展 Django 默认用户模型"""
    
    ROLE_CHOICES = [
        ('student', '学生'),
        ('teacher', '教师'),
        ('admin', '管理员'),
    ]
    
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='student',
        verbose_name='角色'
    )
    
    phone = models.CharField(
        max_length=11,
        blank=True,
        null=True,
        verbose_name='手机号'
    )
    
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=True,
        null=True,
        verbose_name='头像'
    )
    
    bio = models.TextField(
        max_length=500,
        blank=True,
        verbose_name='个人简介'
    )
    
    is_approved = models.BooleanField(
        default=False,
        verbose_name='审核状态',
        help_text='教师账户需要管理员审核后才能登录'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='创建时间'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='更新时间'
    )
    
    class Meta:
        verbose_name = '用户'
        verbose_name_plural = '用户'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.username
    
    def is_student(self):
        """判断是否为学生"""
        return self.role == 'student'
    
    def is_teacher(self):
        """判断是否为教师"""
        return self.role == 'teacher'
    
    def is_admin_user(self):
        """判断是否为管理员"""
        return self.role == 'admin' or self.is_superuser
    
    def can_login(self):
        """判断用户是否可以登录（学生和管理员可以直接登录，教师需要审核）"""
        if self.is_student() or self.is_admin_user():
            return True
        if self.is_teacher():
            return self.is_approved
        return False

