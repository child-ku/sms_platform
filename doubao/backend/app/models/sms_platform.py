from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from app.database import Base


class SmsPlatform(Base):
    """短信平台模型"""
    __tablename__ = "sms_platforms"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, comment="平台名称")
    api_url = Column(String(255), nullable=False, comment="API地址")
    api_key = Column(String(255), nullable=False, comment="API密钥")
    status = Column(Integer, default=1, comment="状态：1启用，0禁用")
    create_time = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    update_time = Column(DateTime(timezone=True), onupdate=func.now(), comment="更新时间")


class SmsTemplate(Base):
    """短信模板模型（更新以匹配前端需求）"""
    __tablename__ = "sms_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, comment="模板名称")
    type = Column(Integer, nullable=False, comment="模板类型：1验证码，2通知，3营销")
    content = Column(String(500), nullable=False, comment="模板内容")
    status = Column(Integer, default=1, comment="状态：1启用，0禁用")
    create_time = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")


class SmsMessage(Base):
    """短信消息模型（更新以匹配前端需求）"""
    __tablename__ = "sms_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String(20), index=True, nullable=False, comment="手机号码")
    content = Column(String(500), nullable=False, comment="短信内容")
    status = Column(String(20), default="pending", comment="状态：pending, sent, failed")
    create_time = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    update_time = Column(DateTime(timezone=True), onupdate=func.now(), comment="更新时间")
    error_message = Column(String(500), nullable=True, comment="错误信息")
    platform_id = Column(Integer, nullable=False, comment="使用的平台ID")
    template_id = Column(Integer, nullable=True, comment="使用的模板ID")