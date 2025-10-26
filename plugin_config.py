"""CKEditor5 플러그인 설정"""

# 기본 정보
plugin_name = "CKEditor 5"
module_name = "g6_ckeditor5"
version = "1.0.0"
author = "G6 Team"
description = "CKEditor 5 에디터를 사용할 수 있습니다"

# 라우터 설정
router_prefix = "/ckeditor5"
admin_router_prefix = ""

# 템플릿 경로
TEMPLATE_PATH = f"plugin/{module_name}/templates"

# 관리자 메뉴 설정
admin_menu = {
    f"{module_name}": [
        {
            "parent_id": "200",
            "id": module_name + "1",
            "name": "에디터 설정",
            "url": "/ckeditor5/config",
            "tag": "ckeditor5_config",
        },
    ]
}

# CKEditor 5 설정
CKEDITOR5_VERSION = "40.2.0"  # 최신 버전
CKEDITOR5_CDN = f"https://cdn.ckeditor.com/ckeditor5/{CKEDITOR5_VERSION}"

# 기본 설정
DEFAULT_CONFIG = {
    "enabled": True,
    "toolbar": "standard",  # full, standard, basic
    "height": 400,
    "language": "ko",
    "upload_enabled": True,
}

# 툴바 설정
TOOLBAR_CONFIGS = {
    "full": [
        "heading", "|",
        "bold", "italic", "strikethrough", "underline", "subscript", "superscript", "|",
        "link", "uploadImage", "blockQuote", "codeBlock", "|",
        "bulletedList", "numberedList", "todoList", "|",
        "fontFamily", "fontSize", "fontColor", "fontBackgroundColor", "|",
        "alignment", "|",
        "outdent", "indent", "|",
        "insertTable", "mediaEmbed", "horizontalLine", "|",
        "undo", "redo", "|",
        "sourceEditing"
    ],
    "standard": [
        "heading", "|",
        "bold", "italic", "underline", "|",
        "fontSize", "fontColor", "|",
        "link", "|",
        "bulletedList", "numberedList", "|",
        "uploadImage", "blockQuote", "insertTable", "|",
        "undo", "redo"
    ],
    "basic": [
        "heading", "|",
        "bold", "italic", "underline", "|",
        "fontSize", "fontColor", "|",
        "link", "|",
        "bulletedList", "numberedList", "|",
        "uploadImage", "insertTable", "|",
        "undo", "redo"
    ]
}

