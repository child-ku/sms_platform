# SMS Platform Backend

基于Python FastAPI构建的短信平台后端服务。

## 功能特性

- 短信发送和管理
- 短信模板管理
- RESTful API接口
- 自动生成API文档（Swagger UI和ReDoc）
- SQLite数据库存储

## 技术栈

- Python 3.7+
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite

## 项目结构

```
backend/
├── app/
│   ├── api/            # API路由
│   ├── core/           # 核心配置
│   ├── database/       # 数据库配置
│   ├── models/         # 数据模型
│   ├── schemas/        # 请求/响应模型
│   └── utils/          # 工具函数
├── venv/              # Python虚拟环境
├── .env               # 环境变量配置
├── main.py            # 应用入口
├── requirements.txt   # 项目依赖
└── README.md          # 项目说明
```

## 快速开始

### 1. 安装依赖

首先激活虚拟环境并安装依赖：

```bash
# Windows
.\venv\Scripts\Activate
pip install -r requirements.txt
```

### 2. 配置环境变量

根据需要修改`.env`文件中的配置：

```
# 数据库配置
DATABASE_URL="sqlite:///./sms_platform.db"

# API配置
API_V1_STR="/api/v1"
PROJECT_NAME="SMS Platform Backend"

# 应用配置
DEBUG=True
```

### 3. 启动服务

```bash
# 使用uvicorn启动
uvicorn main:app --reload --host 0.0.0.0 --port 8001

# 或者直接运行Python文件
python main.py
```

### 4. 访问API文档

- Swagger UI文档：http://localhost:8000/docs
- ReDoc文档：http://localhost:8000/redoc

## API接口列表

### 短信消息管理

- `POST /api/v1/sms/messages` - 创建新短信
- `GET /api/v1/sms/messages` - 获取短信列表
- `GET /api/v1/sms/messages/{sms_id}` - 获取短信详情
- `PUT /api/v1/sms/messages/{sms_id}` - 更新短信状态
- `DELETE /api/v1/sms/messages/{sms_id}` - 删除短信

### 短信模板管理

- `POST /api/v1/templates` - 创建新模板
- `GET /api/v1/templates` - 获取模板列表
- `GET /api/v1/templates/{template_id}` - 获取模板详情
- `PUT /api/v1/templates/{template_id}` - 更新模板
- `DELETE /api/v1/templates/{template_id}` - 删除模板

## 开发指南

### 添加新的API端点

1. 在`app/api/`目录下创建新的路由文件
2. 在`app/schemas/`中定义请求和响应模型
3. 在`app/api/__init__.py`中包含新路由

### 数据库操作

- 数据库会话通过依赖注入获取：`db: Session = Depends(get_db)`
- 数据库模型定义在`app/models/`目录下

## 注意事项

1. 生产环境中请修改CORS配置，设置具体的前端域名
2. 生产环境建议使用PostgreSQL或MySQL等更强大的数据库
3. 考虑添加身份验证和权限控制
4. 实现真正的短信发送功能需要集成第三方短信服务提供商