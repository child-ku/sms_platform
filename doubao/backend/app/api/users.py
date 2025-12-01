from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.user import User, Role, UserRole
from app.schemas.user import (
    UserCreate, 
    UserResponse,
    UserUpdate,
    PaginatedResponse,
    UserLogin
)
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

# 密码哈希上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT配置
SECRET_KEY = "your-secret-key"  # 在实际应用中应该从环境变量获取
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# 验证密码
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

# 哈希密码
def get_password_hash(password):
    return pwd_context.hash(password)

# 生成访问令牌
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# 验证访问令牌
def verify_access_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="无法验证凭据")
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="无法验证凭据")

router = APIRouter(prefix="/users", tags=["users"])

# 用户登录接口
@router.post("/login")
async def user_login(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):
    # 查找用户
    user = db.query(User).filter(User.username == login_data.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="用户名或密码错误")
    
    # 验证密码
    if not verify_password(login_data.password, user.password):
        raise HTTPException(status_code=400, detail="用户名或密码错误")
    
    # 生成访问令牌
    access_token = create_access_token(data={"sub": user.username})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "phone": user.phone,
            "roleName": user.roles[0].name if user.roles else "普通用户",
            "status": user.status
        }
    }

# 获取用户列表
@router.get("", response_model=PaginatedResponse[UserResponse])
async def get_users(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页数量"),
    username: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    # 构建查询
    query = db.query(User)
    
    # 应用过滤条件
    if username:
        query = query.filter(User.username.contains(username))
    if status:
        query = query.filter(User.status == status)
    
    # 计算总数
    total = query.count()
    
    # 分页查询
    users = query.offset((page - 1) * page_size).limit(page_size).all()
    
    # 计算总页数
    total_pages = (total + page_size - 1) // page_size
    
    # 构建响应数据
    items = [
        {
            "id": u.id,
            "username": u.username,
            "email": u.email,
            "phone": u.phone,
            "roleName": u.roles[0].name if u.roles else "普通用户",
            "status": u.status,
            "createTime": u.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "updateTime": u.updated_at.strftime("%Y-%m-%d %H:%M:%S") if u.updated_at else None
        }
        for u in users
    ]
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }

# 获取单个用户
@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "phone": user.phone,
        "roleName": user.roles[0].name if user.roles else "普通用户",
        "status": user.status,
        "createTime": user.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "updateTime": user.updated_at.strftime("%Y-%m-%d %H:%M:%S") if user.updated_at else None
    }

# 创建用户
@router.post("", response_model=UserResponse)
async def create_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    # 检查用户名是否已存在
    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    # 创建新用户
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        phone=user_data.phone,
        password=user_data.password,  # 在实际应用中应该加密密码
        status=user_data.status
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # 分配默认角色（普通用户）
    default_role = db.query(Role).filter(Role.name == "普通用户").first()
    if default_role:
        user_role = UserRole(user_id=new_user.id, role_id=default_role.id)
        db.add(user_role)
        db.commit()
    
    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "phone": new_user.phone,
        "roleName": "普通用户",
        "status": new_user.status,
        "createTime": new_user.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "updateTime": new_user.updated_at.strftime("%Y-%m-%d %H:%M:%S") if new_user.updated_at else None
    }

# 更新用户
@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 更新用户信息
    update_data = user_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "phone": user.phone,
        "roleName": user.roles[0].name if user.roles else "普通用户",
        "status": user.status,
        "createTime": user.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "updateTime": user.updated_at.strftime("%Y-%m-%d %H:%M:%S") if user.updated_at else None
    }

# 删除用户
@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 删除用户关联的角色
    db.query(UserRole).filter(UserRole.user_id == user_id).delete()
    
    # 删除用户
    db.delete(user)
    db.commit()
    
    return {"message": "用户删除成功"}

# 更新用户状态
@router.patch("/{user_id}/status", response_model=UserResponse)
async def update_user_status(
    user_id: int,
    status: dict,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    user.status = status.get("status", user.status)
    db.commit()
    db.refresh(user)
    
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "phone": user.phone,
        "roleName": user.roles[0].name if user.roles else "普通用户",
        "status": user.status,
        "createTime": user.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "updateTime": user.updated_at.strftime("%Y-%m-%d %H:%M:%S") if user.updated_at else None
    }

# 分配角色
@router.post("/{user_id}/roles")
async def assign_roles(
    user_id: int,
    role_data: dict,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 删除现有角色关联
    db.query(UserRole).filter(UserRole.user_id == user_id).delete()
    
    # 添加新角色关联
    role_ids = role_data.get("role_ids", [])
    for role_id in role_ids:
        user_role = UserRole(user_id=user_id, role_id=role_id)
        db.add(user_role)
    
    db.commit()
    
    return {"message": "角色分配成功"}
