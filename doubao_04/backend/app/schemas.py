from pydantic import BaseModel, Field, HttpUrl
from typing import Optional
from datetime import datetime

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
    items: list[SmsPlatformResponse] = Field(..., description="平台列表")
    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页大小")
