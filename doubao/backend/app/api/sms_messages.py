from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.sms_platform import SmsMessage, SmsTemplate, SmsPlatform
from app.schemas.sms_platform import (
    SmsMessageCreate, 
    SmsMessageResponse,
    SmsMessageUpdate,
    PaginatedResponse
)
from app.utils import validate_phone_number

router = APIRouter(prefix="/sms", tags=["sms_messages"])


@router.post("/messages", response_model=SmsMessageResponse, status_code=201)
def create_sms_message(
    message_data: SmsMessageCreate,
    db: Session = Depends(get_db)
):
    """
    发送短信消息
    
    - **phone_number**: 手机号码
    - **content**: 短信内容
    - **template_id**: 模板ID（可选）
    - **platform_id**: 短信平台ID
    """
    # 验证手机号码
    if not validate_phone_number(message_data.phone_number):
        raise HTTPException(status_code=400, detail="手机号码格式无效")
    
    try:
        # 验证短信平台是否存在且启用
        platform = db.query(SmsPlatform).filter(
            SmsPlatform.id == message_data.platform_id,
            SmsPlatform.status == 1
        ).first()
        if not platform:
            raise HTTPException(status_code=404, detail="短信平台不存在或未启用")
        
        # 如果提供了模板ID，验证模板是否存在且启用
        if message_data.template_id:
            template = db.query(SmsTemplate).filter(
                SmsTemplate.id == message_data.template_id,
                SmsTemplate.status == 1
            ).first()
            if not template:
                raise HTTPException(status_code=404, detail="短信模板不存在或未启用")
        
        # 创建新短信消息
        db_message = SmsMessage(**message_data.model_dump())
        db.add(db_message)
        db.commit()
        db.refresh(db_message)
        return db_message
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/messages", response_model=PaginatedResponse)
def get_sms_messages(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页大小"),
    phone_number: Optional[str] = Query(None, description="手机号码搜索"),
    platform_id: Optional[int] = Query(None, description="短信平台ID筛选"),
    start_time: Optional[str] = Query(None, description="开始时间（YYYY-MM-DD HH:MM:SS）"),
    end_time: Optional[str] = Query(None, description="结束时间（YYYY-MM-DD HH:MM:SS）"),
    db: Session = Depends(get_db)
):
    """
    获取短信消息列表（带分页和搜索）
    
    - **page**: 页码（从1开始）
    - **page_size**: 每页大小（1-100）
    - **phone_number**: 手机号码搜索（模糊匹配）
    - **platform_id**: 短信平台ID筛选
    - **start_time**: 开始时间
    - **end_time**: 结束时间
    """
    query = db.query(SmsMessage).join(
        SmsPlatform, SmsMessage.platform_id == SmsPlatform.id
    ).outerjoin(
        SmsTemplate, SmsMessage.template_id == SmsTemplate.id
    )
    
    # 应用搜索和筛选条件
    if phone_number:
        query = query.filter(SmsMessage.phone_number.contains(phone_number))
    if platform_id is not None:
        query = query.filter(SmsMessage.platform_id == platform_id)
    if start_time:
        try:
            from datetime import datetime
            start_datetime = datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
            query = query.filter(SmsMessage.create_time >= start_datetime)
        except ValueError:
            raise HTTPException(status_code=400, detail="开始时间格式无效，应为YYYY-MM-DD HH:MM:SS")
    if end_time:
        try:
            from datetime import datetime
            end_datetime = datetime.strptime(end_time, "%Y-%m-%d %H:%M:%S")
            query = query.filter(SmsMessage.create_time <= end_datetime)
        except ValueError:
            raise HTTPException(status_code=400, detail="结束时间格式无效，应为YYYY-MM-DD HH:MM:SS")
    
    # 计算总数
    total = query.count()
    
    # 计算总页数
    total_pages = (total + page_size - 1) // page_size
    
    # 分页查询
    results = query.order_by(SmsMessage.id.desc()).offset(
        (page - 1) * page_size
    ).limit(page_size).all()
    
    # 转换为字典列表
    items = []
    for message, platform, template in results:
        items.append({
            "id": message.id,
            "phone_number": message.phone_number,
            "content": message.content,
            "platform_id": message.platform_id,
            "platform_name": platform.name if platform else None,
            "template_id": message.template_id,
            "template_name": template.name if template else None,
            "status": message.status,
            "create_time": message.create_time.strftime("%Y-%m-%d %H:%M:%S") if message.create_time else None
        })
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }


@router.get("/messages/{sms_id}", response_model=SmsMessageResponse)
def get_sms_message(
    sms_id: int,
    db: Session = Depends(get_db)
):
    """
    根据ID获取短信消息详情
    """
    db_message = db.query(SmsMessage).filter(
        SmsMessage.id == sms_id
    ).first()
    if not db_message:
        raise HTTPException(status_code=404, detail="短信消息不存在")
    return db_message


@router.put("/messages/{sms_id}", response_model=SmsMessageResponse)
def update_sms_message(
    sms_id: int,
    sms_update: SmsMessageUpdate,
    db: Session = Depends(get_db)
):
    """
    更新短信消息
    
    - **status**: 更新状态
    - **error_message**: 更新错误信息
    """
    db_message = db.query(SmsMessage).filter(SmsMessage.id == sms_id).first()
    if not db_message:
        raise HTTPException(status_code=404, detail="短信消息不存在")
    
    # 更新字段
    for field, value in sms_update.items():
        if hasattr(db_message, field):
            setattr(db_message, field, value)
    
    db.commit()
    db.refresh(db_message)
    return db_message


@router.delete("/messages/{sms_id}", status_code=204)
def delete_sms_message(
    sms_id: int,
    db: Session = Depends(get_db)
):
    """
    删除短信消息
    """
    db_message = db.query(SmsMessage).filter(
        SmsMessage.id == sms_id
    ).first()
    if not db_message:
        raise HTTPException(status_code=404, detail="短信消息不存在")
    
    db.delete(db_message)
    db.commit()
    return None