"""CKEditor5 사용자 라우터"""
from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session

from core.database import get_db
from ..models import CKEditor5Config

router = APIRouter()


@router.get("/config")
async def get_ckeditor5_config(db: Session = Depends(get_db)):
    """CKEditor5 설정 API"""
    config = db.query(CKEditor5Config).first()
    
    if not config or not config.enabled:
        return {"enabled": False}
    
    return {
        "enabled": True,
        "toolbar": config.toolbar,
        "height": config.height,
        "language": config.language,
        "upload_enabled": config.upload_enabled
    }

