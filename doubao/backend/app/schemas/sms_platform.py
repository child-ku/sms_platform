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


# 短信消息相关Schema
class SmsMessageBase(BaseModel):
    phone_number: str = Field(..., min_length=1, max_length=20, description="手机号码")
    content: str = Field(..., min_length=1, max_length=1000, description="短信内容")
    template_id: Optional[int] = Field(None, description="模板ID")
    platform_id: int = Field(..., description="短信平台ID")


class SmsMessageCreate(SmsMessageBase):
    """创建短信消息的请求模型"""
    pass


class SmsMessageUpdate(BaseModel):
    """更新短信消息的请求模型"""
    status: Optional[str] = Field(None, description="状态：pending, sent, failed")
    error_message: Optional[str] = Field(None, description="错误信息")
    update_time: Optional[datetime] = Field(None, description="更新时间")


class SmsMessageResponse(SmsMessageBase):
    """短信消息的响应模型"""
    id: int
    status: Optional[str] = Field("pending", description="发送状态")
    create_time: datetime
    update_time: Optional[datetime]
    error_message: Optional[str] = Field(None, description="错误信息")
    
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