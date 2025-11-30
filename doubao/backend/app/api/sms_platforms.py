from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List
from app.database import get_db
from app.models.sms_platform import SmsPlatform
from app.schemas.sms_platform import (
    SmsPlatformCreate, 
    SmsPlatformUpdate, 
    SmsPlatformResponse,
    PaginatedResponse
)

router = APIRouter(prefix="/platforms", tags=["sms_platforms"])


@router.post("", response_model=SmsPlatformResponse, status_code=201)
def create_sms_platform(
    platform_data: SmsPlatformCreate,
    db: Session = Depends(get_db)
):
    """
    创建新的短信平台
    
    - **name**: 平台名称（2-50个字符）
    - **api_url**: API地址（必须是有效的URL）
    - **api_key**: API密钥
    - **status**: 状态（1启用，0禁用）
    """
    # 检查平台名称是否已存在
    existing_platform = db.query(SmsPlatform).filter(
        SmsPlatform.name == platform_data.name
    ).first()
    if existing_platform:
        raise HTTPException(
            status_code=400,
            detail=f"平台名称 '{platform_data.name}' 已存在"
        )
    
    try:
        # 创建新平台
        db_platform = SmsPlatform(**platform_data.model_dump())
        db.add(db_platform)
        db.commit()
        db.refresh(db_platform)
        return db_platform
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=PaginatedResponse)
def get_sms_platforms(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页大小"),
    name: Optional[str] = Query(None, description="平台名称搜索"),
    status: Optional[int] = Query(None, ge=0, le=1, description="状态筛选"),
    db: Session = Depends(get_db)
):
    """
    获取短信平台列表（带分页和搜索）
    
    - **page**: 页码（从1开始）
    - **page_size**: 每页大小（1-100）
    - **name**: 平台名称搜索（模糊匹配）
    - **status**: 状态筛选（1启用，0禁用）
    """
    # 构建查询
    query = db.query(SmsPlatform)
    
    # 应用搜索和筛选条件
    if name:
        query = query.filter(SmsPlatform.name.contains(name))
    if status is not None:
        query = query.filter(SmsPlatform.status == status)
    
    # 计算总数
    total = query.count()
    
    # 计算总页数
    total_pages = (total + page_size - 1) // page_size
    
    # 分页查询
    platforms = query.order_by(SmsPlatform.id.desc()).offset(
        (page - 1) * page_size
    ).limit(page_size).all()
    
    # 转换为字典列表
    items = [
        {
            "id": p.id,
            "name": p.name,
            "api_url": p.api_url,
            "api_key": p.api_key,
            "status": p.status,
            "create_time": p.create_time.strftime("%Y-%m-%d %H:%M:%S") if p.create_time else None,
            "update_time": p.update_time.strftime("%Y-%m-%d %H:%M:%S") if p.update_time else None
        }
        for p in platforms
    ]
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/{platform_id}", response_model=SmsPlatformResponse)
def get_sms_platform(
    platform_id: int,
    db: Session = Depends(get_db)
):
    """
    根据ID获取短信平台详情
    """
    db_platform = db.query(SmsPlatform).filter(
        SmsPlatform.id == platform_id
    ).first()
    if not db_platform:
        raise HTTPException(status_code=404, detail="短信平台不存在")
    return db_platform


@router.put("/{platform_id}", response_model=SmsPlatformResponse)
def update_sms_platform(
    platform_id: int,
    platform_update: SmsPlatformUpdate,
    db: Session = Depends(get_db)
):
    """
    更新短信平台信息
    
    - **name**: 平台名称（如果更改，会检查唯一性）
    - **api_url**: API地址
    - **api_key**: API密钥
    - **status**: 状态
    """
    db_platform = db.query(SmsPlatform).filter(
        SmsPlatform.id == platform_id
    ).first()
    if not db_platform:
        raise HTTPException(status_code=404, detail="短信平台不存在")
    
    update_data = platform_update.model_dump(exclude_unset=True)
    
    # 如果要更改平台名称，检查新名称是否已存在
    if "name" in update_data:
        existing_platform = db.query(SmsPlatform).filter(
            SmsPlatform.name == update_data["name"],
            SmsPlatform.id != platform_id
        ).first()
        if existing_platform:
            raise HTTPException(
                status_code=400,
                detail=f"平台名称 '{update_data['name']}' 已存在"
            )
    
    # 更新字段
    for field, value in update_data.items():
        setattr(db_platform, field, value)
    
    db.commit()
    db.refresh(db_platform)
    return db_platform


@router.delete("/{platform_id}", status_code=204)
def delete_sms_platform(
    platform_id: int,
    db: Session = Depends(get_db)
):
    """
    删除短信平台
    """
    db_platform = db.query(SmsPlatform).filter(
        SmsPlatform.id == platform_id
    ).first()
    if not db_platform:
        raise HTTPException(status_code=404, detail="短信平台不存在")
    
    # 检查是否有短信消息使用了该平台
    from app.models.sms_platform import SmsMessage
    if db.query(SmsMessage).filter(SmsMessage.platform_id == platform_id).first():
        raise HTTPException(
            status_code=400,
            detail="该平台正在被使用，无法删除"
        )
    
    db.delete(db_platform)
    db.commit()
    return None