"""CKEditor5 유틸리티 함수"""


def get_ckeditor5_script(toolbar="full", height=400, language="ko") -> str:
    """CKEditor5 스크립트 반환"""
    from .plugin_config import CKEDITOR5_CDN, TOOLBAR_CONFIGS
    
    # 툴바 설정
    toolbar_items = TOOLBAR_CONFIGS.get(toolbar, TOOLBAR_CONFIGS["full"])
    toolbar_str = str(toolbar_items).replace("'", '"')
    
    return f'''
<!-- CKEditor 5 -->
<script src="{CKEDITOR5_CDN}/ckeditor.js"></script>
<script src="{CKEDITOR5_CDN}/translations/{language}.js"></script>

<script>
// CKEditor 5 초기화 함수
function initCKEditor5(elementId) {{
    const element = document.getElementById(elementId) || document.querySelector('textarea[name="wr_content"]');
    if (!element) return;
    
    ClassicEditor
        .create(element, {{
            toolbar: {toolbar_str},
            language: '{language}',
            height: {height},
            simpleUpload: {{
                uploadUrl: '/api/upload/editor_image',
            }},
            heading: {{
                options: [
                    {{ model: 'paragraph', title: '본문', class: 'ck-heading_paragraph' }},
                    {{ model: 'heading1', view: 'h1', title: '제목 1', class: 'ck-heading_heading1' }},
                    {{ model: 'heading2', view: 'h2', title: '제목 2', class: 'ck-heading_heading2' }},
                    {{ model: 'heading3', view: 'h3', title: '제목 3', class: 'ck-heading_heading3' }}
                ]
            }},
            image: {{
                toolbar: [
                    'imageStyle:inline',
                    'imageStyle:block',
                    'imageStyle:side',
                    '|',
                    'toggleImageCaption',
                    'imageTextAlternative'
                ]
            }},
            table: {{
                contentToolbar: [
                    'tableColumn',
                    'tableRow',
                    'mergeTableCells',
                    'tableCellProperties',
                    'tableProperties'
                ]
            }}
        }})
        .then(editor => {{
            window.editorInstance = editor;
            
            // 높이 설정
            editor.editing.view.change(writer => {{
                writer.setStyle('min-height', '{height}px', editor.editing.view.document.getRoot());
            }});
            
            console.log('✅ CKEditor 5 initialized');
        }})
        .catch(error => {{
            console.error('❌ CKEditor 5 initialization error:', error);
        }});
}}

// DOM 로드 후 자동 초기화
document.addEventListener('DOMContentLoaded', function() {{
    // textarea[name="wr_content"] 찾아서 초기화
    const textarea = document.querySelector('textarea[name="wr_content"]');
    if (textarea) {{
        initCKEditor5(textarea.id || 'wr_content');
    }}
}});
</script>

<style>
.ck-editor__editable {{
    min-height: {height}px !important;
}}

.ck.ck-editor {{
    margin-bottom: 20px;
}}

.ck-content {{
    font-family: 'Noto Sans KR', sans-serif;
}}
</style>
'''


def is_ckeditor5_enabled() -> bool:
    """CKEditor5가 활성화되어 있는지 확인"""
    try:
        from core.database import DBConnect
        from .models import CKEditor5Config
        
        db = DBConnect().sessionLocal()
        try:
            config = db.query(CKEditor5Config).first()
            return config and config.enabled
        finally:
            db.close()
    except:
        return False

