#!/bin/bash
# eCourse Learning 启动脚本

echo "=========================================="
echo "eCourse Learning 启动脚本"
echo "=========================================="

# 检查虚拟环境
if [ -d "venv" ]; then
    echo "激活虚拟环境..."
    source venv/bin/activate
elif [ -d ".venv" ]; then
    echo "激活虚拟环境..."
    source .venv/bin/activate
else
    echo "警告: 未找到虚拟环境，使用系统 Python"
fi

# 检查 Django 是否安装
python3 -c "import django" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "错误: Django 未安装"
    echo "请先运行: pip install -r requirements.txt"
    exit 1
fi

# 检查数据库
if [ ! -f "db.sqlite3" ]; then
    echo "初始化数据库..."
    python3 manage.py makemigrations
    python3 manage.py migrate
    echo ""
    echo "提示: 如需创建超级用户，请运行: python3 manage.py createsuperuser"
fi

# 启动服务器
echo ""
echo "启动开发服务器..."
echo "访问地址: http://127.0.0.1:8000/"
echo "管理后台: http://127.0.0.1:8000/admin/"
echo ""
echo "按 Ctrl+C 停止服务器"
echo "=========================================="
python3 manage.py runserver

