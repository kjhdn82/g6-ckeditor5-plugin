"""CKEditor5 데이터베이스 모델"""
from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime
from datetime import datetime
from core.models import Base


class CKEditor5Config(Base):
    """CKEditor5 설정"""
    __tablename__ = "ckeditor5_config"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    enabled = Column(Boolean, default=False, comment="에디터 활성화")
    toolbar = Column(String(20), default="full", comment="툴바 타입")
    height = Column(Integer, default=400, comment="에디터 높이")
    language = Column(String(10), default="ko", comment="언어")
    upload_enabled = Column(Boolean, default=True, comment="이미지 업로드 활성화")
    custom_config = Column(Text, nullable=True, comment="커스텀 설정 JSON")
    created_at = Column(DateTime, default=datetime.now, comment="생성일")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="수정일")

