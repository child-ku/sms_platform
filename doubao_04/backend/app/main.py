from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from .database import engine, get_db
from .models import Base
from .schemas import (
    SmsPlatformCreate, SmsPlatformUpdate, SmsPlatformResponse,
    SmsPlatformListResponse,
    UserCreate, UserUpdate, UserResponse, UserListResponse,
    RoleCreate, RoleUpdate, RoleResponse
)
from .crud import (
    get_sms_platform, get_sms_platform_by_name, get_sms_platforms,
    create_sms_platform, update_sms_platform, delete_sms_platform,
    get_user, get_user_by_username, get_users, create_user, update_user, delete_user,
    get_role, get_role_by_name, get_roles, create_role, update_role, delete_role
)

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SMS Platform API",
    description="API documentation for SMS Platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

@app.get("/")
async def root():
    return {"message": "SMS Platform Backend"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# 短信平台维护接口

@app.get("/sms-platforms", response_model=SmsPlatformListResponse)
async def get_sms_platform_list(
    name: Optional[str] = Query(None, description="平台名称搜索"),
    status: Optional[int] = Query(None, ge=0, le=1, description="状态：0-禁用，1-启用"),
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页大小"),
    db: Session = Depends(get_db)
):
    """获取短信平台列表（支持分页和搜索）"""
    items, total = get_sms_platforms(db, name, status, page, page_size)
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@app.get("/sms-platforms/{platform_id}", response_model=SmsPlatformResponse)
async def get_sms_platform_detail(
    platform_id: int,
    db: Session = Depends(get_db)
):
    """获取短信平台详情"""
    db_platform = get_sms_platform(db, platform_id)
    if not db_platform:
        raise HTTPException(status_code=404, detail="短信平台不存在")
    return db_platform

@app.post("/sms-platforms", response_model=SmsPlatformResponse, status_code=201)
async def create_sms_platform_api(
    platform: SmsPlatformCreate,
    db: Session = Depends(get_db)
):
    """创建短信平台"""
    # 检查平台名称是否已存在
    existing_platform = get_sms_platform_by_name(db, platform.name)
    if existing_platform:
        raise HTTPException(status_code=400, detail="平台名称已存在")

    return create_sms_platform(db, platform)

@app.put("/sms-platforms/{platform_id}", response_model=SmsPlatformResponse)
async def update_sms_platform_api(
    platform_id: int,
    platform_update: SmsPlatformUpdate,
    db: Session = Depends(get_db)
):
    """更新短信平台"""
    db_platform = get_sms_platform(db, platform_id)
    if not db_platform:
        raise HTTPException(status_code=404, detail="短信平台不存在")

    # 如果更新名称，检查是否已存在
    if platform_update.name and platform_update.name != db_platform.name:
        existing_platform = get_sms_platform_by_name(db, platform_update.name)
        if existing_platform:
            raise HTTPException(status_code=400, detail="平台名称已存在")

    return update_sms_platform(db, db_platform, platform_update)

@app.delete("/sms-platforms/{platform_id}", response_model=SmsPlatformResponse)
async def delete_sms_platform_api(
    platform_id: int,
    db: Session = Depends(get_db)
):
    """删除短信平台"""
    db_platform = get_sms_platform(db, platform_id)
    if not db_platform:
        raise HTTPException(status_code=404, detail="短信平台不存在")

    return delete_sms_platform(db, db_platform)

# 角色管理接口

@app.get("/roles", response_model=list[RoleResponse])
async def get_roles_api(
    name: Optional[str] = Query(None, description="角色名称搜索"),
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页大小"),
    db: Session = Depends(get_db)
):
    """获取角色列表（支持分页和搜索）"""
    items, total = get_roles(db, name, page, page_size)
    return items

@app.get("/roles/{role_id}", response_model=RoleResponse)
async def get_role_detail_api(
    role_id: int,
    db: Session = Depends(get_db)
):
    """获取角色详情"""
    db_role = get_role(db, role_id)
    if not db_role:
        raise HTTPException(status_code=404, detail="角色不存在")
    return db_role

@app.post("/roles", response_model=RoleResponse, status_code=201)
async def create_role_api(
    role: RoleCreate,
    db: Session = Depends(get_db)
):
    """创建角色"""
    try:
        return create_role(db, role)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/roles/{role_id}", response_model=RoleResponse)
async def update_role_api(
    role_id: int,
    role_update: RoleUpdate,
    db: Session = Depends(get_db)
):
    """更新角色"""
    db_role = get_role(db, role_id)
    if not db_role:
        raise HTTPException(status_code=404, detail="角色不存在")

    try:
        return update_role(db, db_role, role_update)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/roles/{role_id}", response_model=RoleResponse)
async def delete_role_api(
    role_id: int,
    db: Session = Depends(get_db)
):
    """删除角色"""
    db_role = get_role(db, role_id)
    if not db_role:
        raise HTTPException(status_code=404, detail="角色不存在")

    return delete_role(db, db_role)

# 用户管理接口

@app.get("/users", response_model=UserListResponse)
async def get_users_api(
    username: Optional[str] = Query(None, description="用户名搜索"),
    email: Optional[str] = Query(None, description="邮箱搜索"),
    phone: Optional[str] = Query(None, description="手机号搜索"),
    status: Optional[int] = Query(None, ge=0, le=1, description="状态：0-禁用，1-启用"),
    role_id: Optional[int] = Query(None, ge=1, description="角色ID"),
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页大小"),
    db: Session = Depends(get_db)
):
    """获取用户列表（支持分页和搜索）"""
    items, total = get_users(db, username, email, phone, status, role_id, page, page_size)
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size
    }

@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user_detail_api(
    user_id: int,
    db: Session = Depends(get_db)
):
    """获取用户详情"""
    db_user = get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return db_user

@app.post("/users", response_model=UserResponse, status_code=201)
async def create_user_api(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    """创建用户"""
    try:
        return create_user(db, user)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/users/{user_id}", response_model=UserResponse)
async def update_user_api(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db)
):
    """更新用户"""
    db_user = get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")

    try:
        return update_user(db, db_user, user_update)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/users/{user_id}", response_model=UserResponse)
async def delete_user_api(
    user_id: int,
    db: Session = Depends(get_db)
):
    """删除用户"""
    db_user = get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="用户不存在")

    return delete_user(db, db_user)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
