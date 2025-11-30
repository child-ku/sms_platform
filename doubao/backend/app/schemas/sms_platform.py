from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional, List
import re


# 短信平台相关Schema
class SmsPlatformBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="平台名称")
    api_url: str = Field(..., description="API地址")
    api_key: str = Field(..., description="API密钥")
    status: int = Field(1, description="状态：1启用，0禁用")
    
    @field_validator('api_url')
    @classmethod
    def validate_api_url(cls, v):
        if not re.match(r'^https?:\/\/.+', v):
            raise ValueError('请输入有效的URL地址')
        return v
    
    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        if v not in [0, 1]:
            raise ValueError('状态只能是0或1')
        return v


class SmsPlatformCreate(SmsPlatformBase):
    """创建短信平台的请求模型"""
    pass


class SmsPlatformUpdate(BaseModel):
    """更新短信平台的请求模型"""
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    api_url: Optional[str] = Field(None)
    api_key: Optional[str] = Field(None)
    status: Optional[int] = Field(None)
    
    @field_validator('api_url')
    @classmethod
    def validate_api_url(cls, v):
        if v and not re.match(r'^https?:\/\/.+', v):
            raise ValueError('请输入有效的URL地址')
        return v
    
    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        if v is not None and v not in [0, 1]:
            raise ValueError('状态只能是0或1')
        return v


class SmsPlatformResponse(SmsPlatformBase):
    """短信平台的响应模型"""
    id: int
    create_time: datetime
    update_time: Optional[datetime]
    
    class Config:
        from_attributes = True


# 短信模板相关Schema（更新）
class SmsTemplateBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="模板名称")
    type: int = Field(..., description="模板类型：1验证码，2通知，3营销")
    content: str = Field(..., min_length=1, max_length=500, description="模板内容")
    status: int = Field(1, description="状态：1启用，0禁用")
    
    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v not in [1, 2, 3]:
            raise ValueError('模板类型只能是1、2或3')
        return v
    
    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        if v not in [0, 1]:
            raise ValueError('状态只能是0或1')
        return v


class SmsTemplateCreate(SmsTemplateBase):
    """创建短信模板的请求模型"""
    pass


class SmsTemplateUpdate(BaseModel):
    """更新短信模板的请求模型"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    type: Optional[int] = Field(None)
    content: Optional[str] = Field(None, min_length=1, max_length=500)
    status: Optional[int] = Field(None)
    
    @field_validator('type')
    @classmethod
    def validate_type(cls, v):
        if v is not None and v not in [1, 2, 3]:
            raise ValueError('模板类型只能是1、2或3')
        return v
    
    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        if v is not None and v not in [0, 1]:
            raise ValueError('状态只能是0或1')
        return v


class SmsTemplateResponse(SmsTemplateBase):
    """短信模板的响应模型"""
    id: int
    create_time: datetime
    
    class Config:
        from_attributes = True


# 分页响应Schema
class PaginatedResponse(BaseModel):
    """分页响应模型"""
    items: List[dict]
    total: int
    page: int
    page_size: int
    total_pages: int