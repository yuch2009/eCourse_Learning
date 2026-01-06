#!/bin/bash
# eCourse Learning 环境设置脚本

echo "=========================================="
echo "eCourse Learning 环境设置"
echo "=========================================="

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 升级 pip
echo "升级 pip..."
pip install --upgrade pip

# 安装依赖
echo "安装依赖包..."
pip install -r requirements.txt

# 创建数据库迁移
echo "创建数据库迁移..."
python3 manage.py makemigrations

# 执行数据库迁移
echo "执行数据库迁移..."
python3 manage.py migrate

echo ""
echo "=========================================="
echo "环境设置完成！"
echo "=========================================="
echo ""
echo "下一步操作："
echo "1. 创建超级用户: python3 manage.py createsuperuser"
echo "2. 启动服务器: ./start.sh 或 python3 manage.py runserver"
echo ""

