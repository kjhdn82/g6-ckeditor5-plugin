"""CKEditor5 관리자 라우터"""
from fastapi import APIRouter, Request, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from core.database import get_db
from core.template import AdminTemplates
from lib.dependency.dependencies import validate_super_admin
from ..models import CKEditor5Config
from ..plugin_config import module_name, TEMPLATE_PATH, TOOLBAR_CONFIGS, admin_router_prefix

admin_router = APIRouter(prefix=admin_router_prefix)
templates = AdminTemplates()


@admin_router.get("/ckeditor5/config", dependencies=[Depends(validate_super_admin)])
async def ckeditor5_config(request: Request, db: Session = Depends(get_db)):
    """CKEditor5 설정 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "1"
    
    # 설정 가져오기
    config = db.query(CKEditor5Config).first()
    if not config:
        config = CKEditor5Config()
        db.add(config)
        db.commit()
        db.refresh(config)
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/config.html",
        {
            "request": request,
            "config": config,
            "toolbar_configs": TOOLBAR_CONFIGS,
        }
    )


@admin_router.post("/ckeditor5/config", dependencies=[Depends(validate_super_admin)])
async def save_ckeditor5_config(
    request: Request,
    enabled: bool = Form(False),
    toolbar: str = Form("full"),
    height: int = Form(400),
    language: str = Form("ko"),
    upload_enabled: bool = Form(True),
    db: Session = Depends(get_db)
):
    """CKEditor5 설정 저장"""
    config = db.query(CKEditor5Config).first()
    if not config:
        config = CKEditor5Config()
        db.add(config)
    
    config.enabled = enabled
    config.toolbar = toolbar
    config.height = height
    config.language = language
    config.upload_enabled = upload_enabled
    
    db.commit()
    
    return RedirectResponse(url="/admin/ckeditor5/config?saved=1", status_code=303)

