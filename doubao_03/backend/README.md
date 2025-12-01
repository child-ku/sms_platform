# SMS Platform Backend

基于 Python 和 FastAPI 的 SMS 平台后端接口项目。

## 项目结构

```
backend/
├── main.py              # 主应用文件
├── requirements.txt     # 依赖文件
└── README.md           # 项目说明
```

## 环境配置

### 1. 创建虚拟环境

```bash
# Windows
python -m venv venv

# Linux/Mac
python3 -m venv venv
```

### 2. 激活虚拟环境

```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

## 运行项目

### 开发模式

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 生产模式

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 接口文档

项目启动后，可以通过以下地址访问接口文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 主要功能

- 健康检查接口
- 示例接口
- CORS 跨域支持
- 自动生成接口文档
