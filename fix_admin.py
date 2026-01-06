#!/usr/bin/env python
"""
修复Django admin登录问题的诊断和修复脚本
"""
import os
import sys
import django
from django.contrib.auth import get_user_model

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

def diagnose_admin_user(username='admin'):
    """诊断admin用户状态"""
    User = get_user_model()
    
    print("=" * 60)
    print("🔍 诊断Admin用户状态")
    print("=" * 60)
    
    try:
        user = User.objects.get(username=username)
        
        print(f"\n✅ 用户 '{username}' 存在")
        print(f"\n📋 用户详细信息:")
        print(f"   用户名: {user.username}")
        print(f"   邮箱: {user.email}")
        print(f"   角色: {user.role}")
        print(f"   is_active: {user.is_active} {'✅' if user.is_active else '❌'}")
        print(f"   is_staff: {user.is_staff} {'✅' if user.is_staff else '❌'}")
        print(f"   is_superuser: {user.is_superuser} {'✅' if user.is_superuser else '❌'}")
        print(f"   创建时间: {user.created_at}")
        print(f"   最后登录: {user.last_login if user.last_login else '从未登录'}")
        
        # 检查权限
        can_access_admin = user.is_active and user.is_staff and user.is_superuser
        print(f"\n🔐 权限检查:")
        print(f"   可以访问admin后台: {'✅ 是' if can_access_admin else '❌ 否'}")
        
        if not can_access_admin:
            print("\n⚠️  发现问题:")
            if not user.is_active:
                print("   - 用户未激活 (is_active=False)")
            if not user.is_staff:
                print("   - 用户不是员工 (is_staff=False)")
            if not user.is_superuser:
                print("   - 用户不是超级用户 (is_superuser=False)")
        
        # 测试密码
        print(f"\n🔑 密码测试:")
        test_passwords = ['admin123', 'admin', 'password', '']
        for pwd in test_passwords:
            if pwd:
                result = user.check_password(pwd)
                print(f"   密码 '{pwd}': {'✅ 正确' if result else '❌ 错误'}")
        
        return user, can_access_admin
        
    except User.DoesNotExist:
        print(f"\n❌ 用户 '{username}' 不存在！")
        return None, False
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        return None, False

def fix_admin_user(username='admin', password='admin123', force=False):
    """修复admin用户"""
    User = get_user_model()
    
    print("\n" + "=" * 60)
    print("🔧 修复Admin用户")
    print("=" * 60)
    
    try:
        user = User.objects.get(username=username)
        
        # 修复权限
        fixed = False
        if not user.is_active:
            user.is_active = True
            fixed = True
            print("✅ 已激活用户")
        
        if not user.is_staff:
            user.is_staff = True
            fixed = True
            print("✅ 已设置为员工")
        
        if not user.is_superuser:
            user.is_superuser = True
            fixed = True
            print("✅ 已设置为超级用户")
        
        # 重置密码
        if force or input(f"\n是否要重置密码为 '{password}'? (y/n): ").lower() == 'y':
            user.set_password(password)
            fixed = True
            print(f"✅ 已重置密码为 '{password}'")
        
        if fixed:
            user.save()
            print("\n✅ 用户已修复并保存")
        else:
            print("\n✅ 用户状态正常，无需修复")
        
        return True
        
    except User.DoesNotExist:
        print(f"\n❌ 用户 '{username}' 不存在！")
        print("💡 提示: 请先运行 create_admin.py 创建用户")
        return False
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        return False

def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description='诊断和修复Django admin用户')
    parser.add_argument('--username', default='admin', help='用户名 (默认: admin)')
    parser.add_argument('--password', default='admin123', help='新密码 (默认: admin123)')
    parser.add_argument('--fix', action='store_true', help='自动修复用户权限')
    parser.add_argument('--reset-password', action='store_true', help='重置密码')
    
    args = parser.parse_args()
    
    # 诊断
    user, can_access = diagnose_admin_user(args.username)
    
    if user:
        # 如果需要修复
        if args.fix or not can_access:
            if args.fix or input("\n是否要自动修复用户权限? (y/n): ").lower() == 'y':
                fix_admin_user(args.username, args.password, force=args.reset_password)
                # 重新诊断
                print("\n" + "=" * 60)
                diagnose_admin_user(args.username)
        
        print("\n" + "=" * 60)
        print("💡 使用提示")
        print("=" * 60)
        print("1. 访问管理后台: http://127.0.0.1:8000/admin/")
        print(f"2. 用户名: {args.username}")
        print(f"3. 密码: {args.password if args.reset_password else '(当前密码)'}")
        print("4. 如果仍然无法登录，请检查:")
        print("   - 服务器是否正在运行")
        print("   - 浏览器是否清除了缓存")
        print("   - 是否使用了正确的URL")
        print("=" * 60)
    else:
        print("\n💡 提示: 运行以下命令创建admin用户:")
        print(f"   python create_admin.py --username {args.username}")

if __name__ == '__main__':
    main()


