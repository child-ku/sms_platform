from pydantic import BaseModel, Field, HttpUrl, EmailStr
from typing import Optional, List
from datetime import datetime

# 角色相关Schema
class RoleBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="角色名称")
    description: Optional[str] = Field(None, max_length=200, description="角色描述")

class RoleCreate(RoleBase):
    pass

class RoleUpdate(RoleBase):
    name: Optional[str] = Field(None, min_length=2, max_length=50, description="角色名称")

class RoleResponse(RoleBase):
    id: int = Field(..., description="角色ID")
    create_time: datetime = Field(..., description="创建时间")
    update_time: Optional[datetime] = Field(None, description="更新时间")

    class Config:
        orm_mode = True

# 用户相关Schema
class UserBase(BaseModel):
    username: str = Field(..., min_length=2, max_length=50, description="用户名")
    email: EmailStr = Field(..., description="邮箱")
    phone: str = Field(..., pattern=r'^1[3-9]\d{9}$', description="手机号")
    status: int = Field(1, ge=0, le=1, description="状态：0-禁用，1-启用")
    role_id: int = Field(3, ge=1, description="角色ID")

class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=20, description="密码")

class UserUpdate(UserBase):
    username: Optional[str] = Field(None, min_length=2, max_length=50, description="用户名")
    email: Optional[EmailStr] = Field(None, description="邮箱")
    phone: Optional[str] = Field(None, pattern=r'^1[3-9]\d{9}$', description="手机号")
    status: Optional[int] = Field(None, ge=0, le=1, description="状态：0-禁用，1-启用")
    role_id: Optional[int] = Field(None, ge=1, description="角色ID")
    password: Optional[str] = Field(None, min_length=6, max_length=20, description="密码")

class UserResponse(UserBase):
    id: int = Field(..., description="用户ID")
    create_time: datetime = Field(..., description="创建时间")
    update_time: Optional[datetime] = Field(None, description="更新时间")
    role: RoleResponse = Field(..., description="角色信息")

    class Config:
        orm_mode = True

class UserListResponse(BaseModel):
    items: List[UserResponse] = Field(..., description="用户列表")
    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页大小")

# 短信平台相关Schema
class SmsPlatformBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="平台名称")
    api_url: HttpUrl = Field(..., description="API地址")
    api_key: str = Field(..., description="API密钥")
    status: int = Field(1, ge=0, le=1, description="状态：0-禁用，1-启用")

class SmsPlatformCreate(SmsPlatformBase):
    pass

class SmsPlatformUpdate(SmsPlatformBase):
    name: Optional[str] = Field(None, min_length=2, max_length=50, description="平台名称")
    api_url: Optional[HttpUrl] = Field(None, description="API地址")
    api_key: Optional[str] = Field(None, description="API密钥")
    status: Optional[int] = Field(None, ge=0, le=1, description="状态：0-禁用，1-启用")

class SmsPlatformResponse(SmsPlatformBase):
    id: int = Field(..., description="平台ID")
    create_time: datetime = Field(..., description="创建时间")
    update_time: Optional[datetime] = Field(None, description="更新时间")

    class Config:
        orm_mode = True

class SmsPlatformListResponse(BaseModel):
    items: List[SmsPlatformResponse] = Field(..., description="平台列表")
    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页大小")
