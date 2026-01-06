# eCourse Learning - 初高中在线课程学习平台

基于 Django 的在线课程学习平台，面向初高中学生。

## 功能特性

- 用户认证系统（学生/教师/管理员）
- 课程管理系统
- 视频课程学习
- 练习与测试
- 作业管理
- 学习进度跟踪
- 讨论区与答疑

## 技术栈

- Django 4.x
- PostgreSQL / SQLite
- Bootstrap 5

## 安装步骤

1. 创建虚拟环境（推荐）：
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. 安装依赖：
```bash
pip install -r requirements.txt
```

3. 运行数据库迁移：
```bash
python manage.py migrate
```

4. 创建超级用户：
```bash
python manage.py createsuperuser
```

5. 启动开发服务器：
```bash
python manage.py runserver
```

## 项目结构

```
eCourse_Learning/
├── config/          # 项目配置
├── accounts/        # 用户认证
├── courses/         # 课程管理
├── exercises/       # 练习测试
├── assignments/     # 作业管理
├── learning/        # 学习进度
├── discussions/     # 讨论区
├── core/            # 核心工具
├── templates/       # 模板文件
├── static/          # 静态文件
└── media/           # 媒体文件
```

## 开发阶段

- [x] **第一阶段：基础框架** ✅
  - [x] Django 项目初始化
  - [x] 用户认证系统（注册、登录、登出）
  - [x] 自定义用户模型（支持学生/教师/管理员角色）
  - [x] 用户个人资料管理
  - [x] Django Admin 后台配置
  - [x] 基础模板和前端框架（Bootstrap 5）
  - [x] 项目目录结构搭建

- [x] **第二阶段：核心功能** ✅
  - [x] 课程管理系统（创建、编辑、列表、详情）
  - [x] 课程分类管理
  - [x] 章节和课时管理
  - [x] 视频上传和播放功能
  - [x] 视频播放器（Video.js）
  - [x] 学习进度跟踪（进度记录、统计）
  - [x] 学习仪表板
  - [x] 课程报名功能

- [ ] 第三阶段：扩展功能
  - [ ] 练习测试系统
  - [ ] 作业管理
  - [ ] 讨论区

- [ ] 第四阶段：优化与完善
  - [ ] 前端 UI 优化
  - [ ] 性能优化
  - [ ] 测试与 bug 修复

## 第一阶段已完成功能

### 用户认证系统
- ✅ 用户注册（支持邮箱、手机号、角色选择）
- ✅ 用户登录（支持用户名或邮箱登录）
- ✅ 用户登出
- ✅ 个人资料编辑（头像、简介等）
- ✅ 密码验证和安全性

### 用户模型
- ✅ 扩展 Django User 模型
- ✅ 角色字段（学生/教师/管理员）
- ✅ 手机号、头像、个人简介等扩展字段
- ✅ 角色判断方法（is_student, is_teacher, is_admin_user）

### 后台管理
- ✅ Django Admin 自定义配置
- ✅ 用户列表、搜索、筛选功能
- ✅ 用户信息管理界面

### 前端界面
- ✅ 响应式导航栏
- ✅ 首页展示
- ✅ 注册/登录页面
- ✅ 个人资料页面
- ✅ Bootstrap 5 样式集成
- ✅ 消息提示系统

## 使用说明

### 首次运行

1. **安装依赖**（如果还未安装）：
```bash
pip install -r requirements.txt
```

2. **创建数据库迁移文件**：
```bash
python manage.py makemigrations
```

3. **执行数据库迁移**：
```bash
python manage.py migrate
```

4. **创建超级用户**（用于访问 Django Admin）：
```bash
python manage.py createsuperuser
```
按提示输入用户名、邮箱和密码。

5. **启动开发服务器**：
```bash
python manage.py runserver
```

6. **访问网站**：
- 首页：http://127.0.0.1:8000/
- 管理后台：http://127.0.0.1:8000/admin/
- 注册页面：http://127.0.0.1:8000/accounts/register/
- 登录页面：http://127.0.0.1:8000/accounts/login/

### 测试用户角色

注册时可以选择以下角色：
- **学生**：默认角色，用于学习课程
- **教师**：可以创建和管理课程
- **管理员**：拥有所有权限

### 注意事项

- 开发环境使用 SQLite 数据库，生产环境建议使用 PostgreSQL
- 媒体文件（头像、视频等）存储在 `media/` 目录
- 静态文件收集使用：`python manage.py collectstatic`
- 生产环境部署前请修改 `SECRET_KEY` 和 `DEBUG` 设置

