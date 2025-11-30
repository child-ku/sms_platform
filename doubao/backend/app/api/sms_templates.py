from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.sms_platform import SmsTemplate
from app.schemas.sms_platform import (
    SmsTemplateCreate, 
    SmsTemplateUpdate, 
    SmsTemplateResponse,
    PaginatedResponse
)

router = APIRouter(prefix="/templates", tags=["sms_templates"])


@router.post("", response_model=SmsTemplateResponse, status_code=201)
def create_sms_template(
    template_data: SmsTemplateCreate,
    db: Session = Depends(get_db)
):
    """
    创建新的短信模板
    
    - **name**: 模板名称（唯一）
    - **type**: 模板类型（1验证码，2通知，3营销）
    - **content**: 模板内容
    - **status**: 状态（1启用，0禁用）
    """
    # 检查模板名称是否已存在
    existing_template = db.query(SmsTemplate).filter(
        SmsTemplate.name == template_data.name
    ).first()
    if existing_template:
        raise HTTPException(
            status_code=400,
            detail=f"模板名称 '{template_data.name}' 已存在"
        )
    
    try:
        # 创建新模板
        db_template = SmsTemplate(**template_data.model_dump())
        db.add(db_template)
        db.commit()
        db.refresh(db_template)
        return db_template
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=PaginatedResponse)
def get_sms_templates(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页大小"),
    name: Optional[str] = Query(None, description="模板名称搜索"),
    type: Optional[int] = Query(None, ge=1, le=3, description="模板类型筛选"),
    status: Optional[int] = Query(None, ge=0, le=1, description="状态筛选"),
    db: Session = Depends(get_db)
):
    """
    获取短信模板列表（带分页和搜索）
    
    - **page**: 页码（从1开始）
    - **page_size**: 每页大小（1-100）
    - **name**: 模板名称搜索（模糊匹配）
    - **type**: 模板类型筛选（1验证码，2通知，3营销）
    - **status**: 状态筛选（1启用，0禁用）
    """
    query = db.query(SmsTemplate)
    
    # 应用搜索和筛选条件
    if name:
        query = query.filter(SmsTemplate.name.contains(name))
    if type is not None:
        query = query.filter(SmsTemplate.type == type)
    if status is not None:
        query = query.filter(SmsTemplate.status == status)
    
    # 计算总数
    total = query.count()
    
    # 计算总页数
    total_pages = (total + page_size - 1) // page_size
    
    # 分页查询
    templates = query.order_by(SmsTemplate.id.desc()).offset(
        (page - 1) * page_size
    ).limit(page_size).all()
    
    # 转换为字典列表
    items = [
        {
            "id": t.id,
            "name": t.name,
            "type": t.type,
            "content": t.content,
            "status": t.status,
            "create_time": t.create_time.strftime("%Y-%m-%d %H:%M:%S") if t.create_time else None
        }
        for t in templates
    ]
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/{template_id}", response_model=SmsTemplateResponse)
def get_sms_template(
    template_id: int,
    db: Session = Depends(get_db)
):
    """
    根据ID获取短信模板详情
    """
    db_template = db.query(SmsTemplate).filter(
        SmsTemplate.id == template_id
    ).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="短信模板不存在")
    return db_template


@router.put("/{template_id}", response_model=SmsTemplateResponse)
def update_sms_template(
    template_id: int,
    template_update: SmsTemplateUpdate,
    db: Session = Depends(get_db)
):
    """
    更新短信模板
    
    - **name**: 更新模板名称（如果更改，会检查唯一性）
    - **type**: 更新模板类型
    - **content**: 更新模板内容
    - **status**: 更新状态
    """
    db_template = db.query(SmsTemplate).filter(
        SmsTemplate.id == template_id
    ).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="短信模板不存在")
    
    update_data = template_update.model_dump(exclude_unset=True)
    
    # 如果要更改模板名称，检查新名称是否已存在
    if "name" in update_data:
        existing_template = db.query(SmsTemplate).filter(
            SmsTemplate.name == update_data["name"],
            SmsTemplate.id != template_id
        ).first()
        if existing_template:
            raise HTTPException(
                status_code=400,
                detail=f"模板名称 '{update_data['name']}' 已存在"
            )
    
    # 更新字段
    for field, value in update_data.items():
        setattr(db_template, field, value)
    
    db.commit()
    db.refresh(db_template)
    return db_template


@router.delete("/{template_id}", status_code=204)
def delete_sms_template(
    template_id: int,
    db: Session = Depends(get_db)
):
    """
    删除短信模板
    """
    db_template = db.query(SmsTemplate).filter(
        SmsTemplate.id == template_id
    ).first()
    if not db_template:
        raise HTTPException(status_code=404, detail="短信模板不存在")
    
    # 检查是否有短信消息使用了该模板
    from app.models.sms_platform import SmsMessage
    if db.query(SmsMessage).filter(SmsMessage.template_id == template_id).first():
        raise HTTPException(
            status_code=400,
            detail="该模板正在被使用，无法删除"
        )
    
    db.delete(db_template)
    db.commit()
    return None