from fastapi import APIRouter
from app.api import sms_messages, sms_templates, sms_platforms, users
from app.core import settings

# 创建主路由
api_router = APIRouter()

# 包含子路由
api_router.include_router(sms_messages.router)
api_router.include_router(sms_templates.router)
api_router.include_router(sms_platforms.router)
api_router.include_router(users.router)