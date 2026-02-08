# 武侠小说在线阅读平台

基于Python Flask开发的武侠小说在线阅读平台，支持用户注册登录、小说阅读、收藏管理等功能。

## 技术栈

- **后端**: Python 3.8+ + Flask 2.0.3
- **数据库**: MySQL 8.0
- **ORM**: Flask-SQLAlchemy 2.5.1
- **前端**: HTML5 + CSS3 + Bootstrap 5 + 原生JavaScript
- **会话管理**: Flask-Session 0.5.0
- **数据库驱动**: PyMySQL 1.0.2

## 功能特性

### 游客功能
- 📚 首页展示热门小说和最新上架
- 🔍 小说搜索（支持标题和作者）
- 📖 小说预览（免费阅读前3章）
- 🏷️ 分类浏览（按作者/类型）

### 用户功能
- 👤 用户注册和登录
- 📖 完整小说阅读
- 🎨 阅读设置（字体大小、夜间模式）
- ☁️ 阅读记录自动保存
- ❤️ 小说收藏管理
- 👤 个人中心

### 管理员功能
- 🔧 管理员后台
- 📚 小说管理（增删改查）
- 📄 章节管理
- 👥 用户管理

## 项目结构

```
wuxia-novel-platform/
├── app/                    # 应用主目录
│   ├── __init__.py         # 应用工厂
│   ├── models.py           # 数据模型
│   ├── routes/             # 路由模块
│   │   ├── __init__.py
│   │   ├── main.py         # 主要路由
│   │   ├── auth.py         # 认证路由
│   │   ├── user.py         # 用户功能路由
│   │   └── admin.py        # 管理员路由
│   └── utils/              # 工具模块
│       ├── __init__.py
│       ├── errors.py       # 错误处理
│       └── template_helpers.py # 模板辅助函数
├── static/                 # 静态资源
│   ├── css/
│   │   └── style.css       # 主样式文件
│   ├── js/
│   │   └── main.js         # 主JavaScript文件
│   └── images/             # 图片资源
├── templates/              # HTML模板
│   ├── base.html           # 基础模板
│   ├── index.html          # 首页
│   ├── novel_detail.html   # 小说详情
│   ├── chapter_read.html   # 章节阅读
│   ├── auth/               # 认证相关模板
│   └── user/               # 用户相关模板
├── config.py               # 配置文件
├── run.py                  # 启动文件
├── requirements.txt        # 依赖文件
├── database_schema.sql     # 数据库结构
└── README.md              # 项目说明
```

## 安装部署

### 1. 环境要求
- Python 3.8+
- MySQL 8.0+
- pip (Python包管理器)

### 2. 克隆项目
```bash
git clone <repository-url>
cd wuxia-novel-platform
```

### 3. 创建虚拟环境
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 4. 安装依赖
```bash
pip install -r requirements.txt
```

### 5. 数据库配置
1. 创建MySQL数据库：
```sql
CREATE DATABASE wuxia_novel_platform CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. 导入数据库结构：
```bash
mysql -u username -p wuxia_novel_platform < database_schema.sql
```

3. 修改配置文件 `config.py` 中的数据库连接信息。

### 6. 启动应用
```bash
python run.py
```

访问地址：http://localhost:5000

## 默认账号

### 管理员账号
- 用户名：admin
- 密码：admin123

## 配置说明

### 数据库配置
在 `config.py` 中修改以下配置：
```python
MYSQL_HOST = 'localhost'
MYSQL_PORT = 3306
MYSQL_USER = 'your_username'
MYSQL_PASSWORD = 'your_password'
MYSQL_DATABASE = 'wuxia_novel_platform'
```

### 其他配置
- `NOVELS_PER_PAGE`: 每页显示小说数量（默认20）
- `CHAPTERS_PER_PAGE`: 每页显示章节数量（默认50）
- `MAX_CONTENT_LENGTH`: 文件上传大小限制（默认16MB）

## 开发说明

### 代码规范
- 所有变量名、函数名使用英文小写+下划线
- 注释使用简体中文
- 数据库操作通过ORM实现
- 前端使用Bootstrap 5框架

### 添加新功能
1. 在 `app/models.py` 中定义数据模型
2. 在 `app/routes/` 中添加路由
3. 在 `templates/` 中添加模板
4. 更新导航栏和菜单

### 样式定制
主样式文件位于 `static/css/style.css`，使用CSS变量定义主题色彩：
- 主色调：深蓝色系
- 辅助色：灰色系
- 避免使用紫色、橙色

## 部署建议

### 生产环境部署
1. 使用WSGI服务器（如Gunicorn）
2. 配置反向代理（如Nginx）
3. 设置环境变量存储敏感信息
4. 启用HTTPS
5. 配置日志记录

### 性能优化
- 启用数据库查询缓存
- 使用CDN加速静态资源
- 配置Gzip压缩
- 优化数据库索引

## 常见问题

### Q: 如何修改管理员密码？
A: 登录管理后台，在用户管理中修改admin用户的密码。

### Q: 如何批量导入小说？
A: 在管理后台的小说管理页面，支持批量导入TXT文件。

### Q: 如何自定义主题色彩？
A: 修改 `static/css/style.css` 中的CSS变量。

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 许可证

本项目采用MIT许可证。

## 联系方式

如有问题或建议，请提交Issue或联系开发者。
