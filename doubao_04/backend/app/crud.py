from sqlalchemy.orm import Session
from .models import SmsPlatform
from .schemas import SmsPlatformCreate, SmsPlatformUpdate

def get_sms_platform(db: Session, platform_id: int):
    """根据ID获取短信平台"""
    return db.query(SmsPlatform).filter(SmsPlatform.id == platform_id).first()

def get_sms_platform_by_name(db: Session, name: str):
    """根据名称获取短信平台"""
    return db.query(SmsPlatform).filter(SmsPlatform.name == name).first()

def get_sms_platforms(
    db: Session,
    name: str = None,
    status: int = None,
    page: int = 1,
    page_size: int = 10
):
    """获取短信平台列表（支持分页和搜索）"""
    query = db.query(SmsPlatform)

    # 搜索条件
    if name:
        query = query.filter(SmsPlatform.name.contains(name))
    if status is not None:
        query = query.filter(SmsPlatform.status == status)

    # 分页
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return items, total

def create_sms_platform(db: Session, platform: SmsPlatformCreate):
    """创建短信平台"""
    db_platform = SmsPlatform(
        name=platform.name,
        api_url=str(platform.api_url),
        api_key=platform.api_key,
        status=platform.status
    )
    db.add(db_platform)
    db.commit()
    db.refresh(db_platform)
    return db_platform

def update_sms_platform(
    db: Session,
    db_platform: SmsPlatform,
    platform_update: SmsPlatformUpdate
):
    """更新短信平台"""
    update_data = platform_update.dict(exclude_unset=True)

    # 转换api_url类型
    if "api_url" in update_data:
        update_data["api_url"] = str(update_data["api_url"])

    for field, value in update_data.items():
        setattr(db_platform, field, value)

    db.commit()
    db.refresh(db_platform)
    return db_platform

def delete_sms_platform(db: Session, db_platform: SmsPlatform):
    """删除短信平台"""
    db.delete(db_platform)
    db.commit()
    return db_platform
