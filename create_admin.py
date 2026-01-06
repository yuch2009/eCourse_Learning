#!/usr/bin/env python
"""
创建Django admin超级用户账号的脚本
使用方法: python create_admin.py
或者: python create_admin.py --username admin --email admin@example.com --password admin123
"""
import os
import sys
import django
from django.contrib.auth import get_user_model

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

def create_admin_user(username='admin', email='admin@example.com', password='admin123', role='admin'):
    """创建admin超级用户"""
    User = get_user_model()
    
    # 检查用户是否已存在
    if User.objects.filter(username=username).exists():
        print(f"❌ 用户 '{username}' 已存在！")
        response = input("是否要重置密码？(y/n): ")
        if response.lower() == 'y':
            user = User.objects.get(username=username)
            user.set_password(password)
            user.email = email
            user.role = role
            user.is_superuser = True
            user.is_staff = True
            user.save()
            print(f"✅ 已更新用户 '{username}' 的密码和权限")
        return
    
    # 创建新用户
    try:
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            is_superuser=True,
            is_staff=True
        )
        print("=" * 50)
        print("✅ Admin账号创建成功！")
        print("=" * 50)
        print(f"用户名: {username}")
        print(f"邮箱: {email}")
        print(f"密码: {password}")
        print(f"角色: {role}")
        print("=" * 50)
        print("\n💡 提示: 请妥善保管密码，首次登录后建议修改密码")
        print("💡 访问管理后台: http://127.0.0.1:8000/admin/")
    except Exception as e:
        print(f"❌ 创建用户时出错: {e}")
        sys.exit(1)

if __name__ == '__main__':
    import argparse
    
    parser = argparse.ArgumentParser(description='创建Django admin超级用户')
    parser.add_argument('--username', default='admin', help='用户名 (默认: admin)')
    parser.add_argument('--email', default='admin@example.com', help='邮箱 (默认: admin@example.com)')
    parser.add_argument('--password', default='admin123', help='密码 (默认: admin123)')
    parser.add_argument('--role', default='admin', choices=['student', 'teacher', 'admin'], 
                       help='角色 (默认: admin)')
    
    args = parser.parse_args()
    
    # 交互式输入（如果没有通过命令行参数提供）
    if len(sys.argv) == 1:
        print("=" * 50)
        print("创建Django Admin账号")
        print("=" * 50)
        username = input("请输入用户名 [默认: admin]: ").strip() or 'admin'
        email = input("请输入邮箱 [默认: admin@example.com]: ").strip() or 'admin@example.com'
        password = input("请输入密码 [默认: admin123]: ").strip() or 'admin123'
        role = input("请输入角色 (student/teacher/admin) [默认: admin]: ").strip() or 'admin'
        
        create_admin_user(username, email, password, role)
    else:
        create_admin_user(args.username, args.email, args.password, args.role)

