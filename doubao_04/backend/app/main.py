from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from .database import engine, get_db
from .models import Base
from .schemas import (
    SmsPlatformCreate, SmsPlatformUpdate, SmsPlatformResponse,
    SmsPlatformListResponse
)
from .crud import (
    get_sms_platform, get_sms_platform_by_name, get_sms_platforms,
    create_sms_platform, update_sms_platform, delete_sms_platform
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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8004)
