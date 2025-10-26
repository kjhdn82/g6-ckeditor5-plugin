"""CKEditor5 플러그인 초기화"""
from .plugin_config import plugin_name, module_name


def register_admin_router():
    """관리자 라우터 등록"""
    try:
        from admin.admin import router as admin_router_main
        from .admin.admin_router import admin_router
        from .plugin_config import admin_router_prefix
        
        # 관리자 라우터 등록
        admin_router_main.include_router(
            admin_router,
            prefix=admin_router_prefix if admin_router_prefix else "",
            tags=["CKEditor5 Admin"]
        )
        print(f"✅ {plugin_name} Admin Router registered")
    except Exception as e:
        print(f"❌ {plugin_name} Admin Router Error: {e}")


def register_user_router():
    """사용자 라우터 등록"""
    try:
        from main import app
        from .user.user_router import router as user_router
        from .upload import router as upload_router
        from .plugin_config import router_prefix
        
        # 사용자 라우터 등록
        app.include_router(
            user_router,
            prefix=router_prefix,
            tags=["CKEditor5"]
        )
        
        # 업로드 라우터 등록
        app.include_router(
            upload_router,
            tags=["CKEditor5 Upload"]
        )
        
        print(f"✅ {plugin_name} User Router registered")
        print(f"✅ {plugin_name} Upload Router registered")
    except Exception as e:
        print(f"❌ {plugin_name} User Router Error: {e}")


def register_plugin():
    """플러그인 활성화시 실행"""
    # 데이터베이스 테이블 생성
    try:
        from core.database import DBConnect
        from core.models import Base
        from .models import CKEditor5Config
        
        Base.metadata.create_all(
            bind=DBConnect().engine,
            tables=[CKEditor5Config.__table__],
            checkfirst=True
        )
        print(f"✅ {plugin_name} Config table created successfully")
        
        # 기본 설정 생성
        from .plugin_config import DEFAULT_CONFIG
        db = DBConnect().sessionLocal()
        try:
            config = db.query(CKEditor5Config).first()
            if not config:
                config = CKEditor5Config(
                    enabled=DEFAULT_CONFIG["enabled"],
                    toolbar=DEFAULT_CONFIG["toolbar"],
                    height=DEFAULT_CONFIG["height"],
                    language=DEFAULT_CONFIG["language"],
                    upload_enabled=DEFAULT_CONFIG["upload_enabled"]
                )
                db.add(config)
                db.commit()
                print(f"✅ {plugin_name} Default config created")
        finally:
            db.close()
            
    except Exception as e:
        print(f"❌ {plugin_name} Table Creation Error: {e}")
    
    # 라우터 등록
    register_admin_router()
    register_user_router()


def unregister_plugin():
    """플러그인 비활성화시 실행"""
    print(f"✅ {plugin_name} Plugin unregistered")


__all__ = ['register_plugin', 'unregister_plugin', 'plugin_name', 'module_name']

