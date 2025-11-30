from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.sql import func
from .database import Base

class SmsPlatform(Base):
    __tablename__ = "sms_platforms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False, unique=True, index=True)
    api_url = Column(String(200), nullable=False)
    api_key = Column(String(100), nullable=False)
    status = Column(Integer, nullable=False, default=1)
    create_time = Column(DateTime(timezone=True), server_default=func.now())
    update_time = Column(DateTime(timezone=True), onupdate=func.now())

    def __repr__(self):
        return f"<SmsPlatform(id={self.id}, name={self.name}, status={self.status})>"
