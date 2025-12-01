from sqlalchemy.orm import Session
from .models import SmsPlatform, User, Role
from .schemas import (
    SmsPlatformCreate, SmsPlatformUpdate,
    UserCreate, UserUpdate,
    RoleCreate, RoleUpdate
)
import bcrypt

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

# 角色相关CRUD操作

def get_role(db: Session, role_id: int):
    """根据ID获取角色"""
    return db.query(Role).filter(Role.id == role_id).first()

def get_role_by_name(db: Session, name: str):
    """根据名称获取角色"""
    return db.query(Role).filter(Role.name == name).first()

def get_roles(
    db: Session,
    name: str = None,
    page: int = 1,
    page_size: int = 10
):
    """获取角色列表（支持分页和搜索）"""
    query = db.query(Role)

    # 搜索条件
    if name:
        query = query.filter(Role.name.contains(name))

    # 分页
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return items, total

def create_role(db: Session, role: RoleCreate):
    """创建角色"""
    # 检查角色名称是否已存在
    existing_role = get_role_by_name(db, role.name)
    if existing_role:
        raise ValueError("角色名称已存在")

    db_role = Role(
        name=role.name,
        description=role.description
    )
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    return db_role

def update_role(
    db: Session,
    db_role: Role,
    role_update: RoleUpdate
):
    """更新角色"""
    update_data = role_update.dict(exclude_unset=True)

    # 如果更新名称，检查是否已存在
    if "name" in update_data and update_data["name"] != db_role.name:
        existing_role = get_role_by_name(db, update_data["name"])
        if existing_role:
            raise ValueError("角色名称已存在")

    for field, value in update_data.items():
        setattr(db_role, field, value)

    db.commit()
    db.refresh(db_role)
    return db_role

def delete_role(db: Session, db_role: Role):
    """删除角色"""
    db.delete(db_role)
    db.commit()
    return db_role

# 用户相关CRUD操作

def get_user(db: Session, user_id: int):
    """根据ID获取用户"""
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    """根据用户名获取用户"""
    return db.query(User).filter(User.username == username).first()

def get_user_by_email(db: Session, email: str):
    """根据邮箱获取用户"""
    return db.query(User).filter(User.email == email).first()

def get_user_by_phone(db: Session, phone: str):
    """根据手机号获取用户"""
    return db.query(User).filter(User.phone == phone).first()

def get_users(
    db: Session,
    username: str = None,
    email: str = None,
    phone: str = None,
    status: int = None,
    role_id: int = None,
    page: int = 1,
    page_size: int = 10
):
    """获取用户列表（支持分页和搜索）"""
    query = db.query(User).join(User.role)

    # 搜索条件
    if username:
        query = query.filter(User.username.contains(username))
    if email:
        query = query.filter(User.email.contains(email))
    if phone:
        query = query.filter(User.phone.contains(phone))
    if status is not None:
        query = query.filter(User.status == status)
    if role_id is not None:
        query = query.filter(User.role_id == role_id)

    # 分页
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return items, total

def create_user(db: Session, user: UserCreate):
    """创建用户"""
    # 检查用户名是否已存在
    existing_user = get_user_by_username(db, user.username)
    if existing_user:
        raise ValueError("用户名已存在")

    # 检查邮箱是否已存在
    existing_email = get_user_by_email(db, user.email)
    if existing_email:
        raise ValueError("邮箱已存在")

    # 检查手机号是否已存在
    existing_phone = get_user_by_phone(db, user.phone)
    if existing_phone:
        raise ValueError("手机号已存在")

    # 检查角色是否存在
    existing_role = get_role(db, user.role_id)
    if not existing_role:
        raise ValueError("角色不存在")

    # 加密密码
    hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt())

    db_user = User(
        username=user.username,
        email=user.email,
        phone=user.phone,
        password=hashed_password.decode('utf-8'),
        status=user.status,
        role_id=user.role_id
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(
    db: Session,
    db_user: User,
    user_update: UserUpdate
):
    """更新用户"""
    update_data = user_update.dict(exclude_unset=True)

    # 如果更新用户名，检查是否已存在
    if "username" in update_data and update_data["username"] != db_user.username:
        existing_user = get_user_by_username(db, update_data["username"])
        if existing_user:
            raise ValueError("用户名已存在")

    # 如果更新邮箱，检查是否已存在
    if "email" in update_data and update_data["email"] != db_user.email:
        existing_email = get_user_by_email(db, update_data["email"])
        if existing_email:
            raise ValueError("邮箱已存在")

    # 如果更新手机号，检查是否已存在
    if "phone" in update_data and update_data["phone"] != db_user.phone:
        existing_phone = get_user_by_phone(db, update_data["phone"])
        if existing_phone:
            raise ValueError("手机号已存在")

    # 如果更新角色，检查角色是否存在
    if "role_id" in update_data and update_data["role_id"] != db_user.role_id:
        existing_role = get_role(db, update_data["role_id"])
        if not existing_role:
            raise ValueError("角色不存在")

    # 如果更新密码，加密密码
    if "password" in update_data:
        hashed_password = bcrypt.hashpw(update_data["password"].encode('utf-8'), bcrypt.gensalt())
        update_data["password"] = hashed_password.decode('utf-8')

    for field, value in update_data.items():
        setattr(db_user, field, value)

    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, db_user: User):
    """删除用户"""
    db.delete(db_user)
    db.commit()
    return db_user
