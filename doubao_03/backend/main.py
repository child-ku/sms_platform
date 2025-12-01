from fastapi import FastAPI, HTTPException, Query, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from pydantic import BaseModel
from datetime import datetime
import os

# 创建FastAPI应用
app = FastAPI(
    title="SMS Platform API",
    description="SMS Platform Backend API Documentation",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据库配置
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'sms_platform.db')}"

# 创建数据库引擎
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# 创建会话本地类
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建基类
Base = declarative_base()

# 数据库模型
class SmsPlatform(Base):
    __tablename__ = "sms_platforms"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True, nullable=False)
    api_url = Column(String(200), nullable=False)
    api_key = Column(String(100), nullable=False)
    status = Column(Integer, default=1, nullable=False)
    create_time = Column(DateTime, default=datetime.now, nullable=False)
    update_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    phone = Column(String(20), nullable=True)
    password = Column(String(100), nullable=False)
    status = Column(String(20), default="active", nullable=False)
    create_time = Column(DateTime, default=datetime.now, nullable=False)
    update_time = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)

# 创建数据库表
Base.metadata.create_all(bind=engine)

# Pydantic模型
class SmsPlatformCreate(BaseModel):
    name: str
    api_url: str
    api_key: str
    status: int = 1

class SmsPlatformUpdate(BaseModel):
    name: str
    api_url: str
    api_key: str
    status: int

class SmsPlatformResponse(BaseModel):
    id: int
    name: str
    api_url: str
    api_key: str
    status: int
    create_time: datetime
    update_time: datetime

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    username: str
    email: str
    phone: str = None
    password: str
    status: str = "active"

class UserUpdate(BaseModel):
    username: str
    email: str
    phone: str = None
    status: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    phone: str
    status: str
    create_time: datetime
    update_time: datetime

    class Config:
        orm_mode = True

# 依赖项：获取数据库会话
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 健康检查路由
@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "SMS Platform API is running"}

# 获取短信平台列表
@app.get("/api/sms-platforms", response_model=list[SmsPlatformResponse])
async def get_sms_platforms(
    name: str = Query(None, description="平台名称"),
    status: int = Query(None, description="状态：1-启用，0-禁用"),
    page: int = Query(1, description="页码"),
    page_size: int = Query(10, description="每页数量"),
    db: SessionLocal = Depends(get_db)
):
    query = db.query(SmsPlatform)
    if name:
        query = query.filter(SmsPlatform.name.contains(name))
    if status is not None:
        query = query.filter(SmsPlatform.status == status)
    
    # 分页
    offset = (page - 1) * page_size
    platforms = query.offset(offset).limit(page_size).all()
    return platforms

# 获取单个短信平台
@app.get("/api/sms-platforms/{platform_id}", response_model=SmsPlatformResponse)
async def get_sms_platform(platform_id: int, db: SessionLocal = Depends(get_db)):
    platform = db.query(SmsPlatform).filter(SmsPlatform.id == platform_id).first()
    if not platform:
        raise HTTPException(status_code=404, detail="平台不存在")
    return platform

# 添加短信平台
@app.post("/api/sms-platforms", response_model=SmsPlatformResponse)
async def create_sms_platform(platform: SmsPlatformCreate, db: SessionLocal = Depends(get_db)):
    # 检查平台名称是否已存在
    existing_platform = db.query(SmsPlatform).filter(SmsPlatform.name == platform.name).first()
    if existing_platform:
        raise HTTPException(status_code=400, detail="平台名称已存在")
    
    db_platform = SmsPlatform(**platform.dict())
    db.add(db_platform)
    db.commit()
    db.refresh(db_platform)
    return db_platform

# 更新短信平台
@app.put("/api/sms-platforms/{platform_id}", response_model=SmsPlatformResponse)
async def update_sms_platform(platform_id: int, platform: SmsPlatformUpdate, db: SessionLocal = Depends(get_db)):
    db_platform = db.query(SmsPlatform).filter(SmsPlatform.id == platform_id).first()
    if not db_platform:
        raise HTTPException(status_code=404, detail="平台不存在")
    
    # 检查平台名称是否已存在（排除当前平台）
    existing_platform = db.query(SmsPlatform).filter(SmsPlatform.name == platform.name, SmsPlatform.id != platform_id).first()
    if existing_platform:
        raise HTTPException(status_code=400, detail="平台名称已存在")
    
    # 更新平台信息
    for key, value in platform.dict().items():
        setattr(db_platform, key, value)
    
    db.commit()
    db.refresh(db_platform)
    return db_platform

# 删除短信平台
@app.delete("/api/sms-platforms/{platform_id}")
async def delete_sms_platform(platform_id: int, db: SessionLocal = Depends(get_db)):
    db_platform = db.query(SmsPlatform).filter(SmsPlatform.id == platform_id).first()
    if not db_platform:
        raise HTTPException(status_code=404, detail="平台不存在")
    
    db.delete(db_platform)
    db.commit()
    return {"message": "平台删除成功"}

# 获取用户列表
@app.get("/api/users", response_model=list[UserResponse])
async def get_users(
    username: str = Query(None, description="用户名"),
    email: str = Query(None, description="邮箱"),
    status: str = Query(None, description="状态：active-启用，disabled-禁用"),
    page: int = Query(1, description="页码"),
    page_size: int = Query(10, description="每页数量"),
    db: SessionLocal = Depends(get_db)
):
    query = db.query(User)
    if username:
        query = query.filter(User.username.contains(username))
    if email:
        query = query.filter(User.email.contains(email))
    if status:
        query = query.filter(User.status == status)
    
    # 分页
    offset = (page - 1) * page_size
    users = query.offset(offset).limit(page_size).all()
    return users

# 获取单个用户
@app.get("/api/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: SessionLocal = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user

# 添加用户
@app.post("/api/users", response_model=UserResponse)
async def create_user(user: UserCreate, db: SessionLocal = Depends(get_db)):
    # 检查用户名是否已存在
    existing_user = db.query(User).filter(User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    # 检查邮箱是否已存在
    existing_email = db.query(User).filter(User.email == user.email).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="邮箱已存在")
    
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# 更新用户
@app.put("/api/users/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user: UserUpdate, db: SessionLocal = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 检查用户名是否已存在（排除当前用户）
    existing_user = db.query(User).filter(User.username == user.username, User.id != user_id).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    # 检查邮箱是否已存在（排除当前用户）
    existing_email = db.query(User).filter(User.email == user.email, User.id != user_id).first()
    if existing_email:
        raise HTTPException(status_code=400, detail="邮箱已存在")
    
    # 更新用户信息
    for key, value in user.dict().items():
        setattr(db_user, key, value)
    
    db.commit()
    db.refresh(db_user)
    return db_user

# 删除用户
@app.delete("/api/users/{user_id}")
async def delete_user(user_id: int, db: SessionLocal = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    db.delete(db_user)
    db.commit()
    return {"message": "用户删除成功"}

# 切换用户状态
@app.patch("/api/users/{user_id}/status")
async def toggle_user_status(user_id: int, db: SessionLocal = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 切换状态
    db_user.status = "active" if db_user.status == "disabled" else "disabled"
    db.commit()
    db.refresh(db_user)
    return db_user

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
