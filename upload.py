"""CKEditor5 이미지 업로드"""
import os
import uuid
from fastapi import APIRouter, File, UploadFile, Request
from starlette.responses import JSONResponse

router = APIRouter(prefix="/ckeditor5")

@router.post("/upload")
async def image_upload(request: Request):
    """CKEditor 5 이미지 업로드 - 유연한 버전"""
    print(f"🔍 CKEditor 5 Upload - Request received")
    
    try:
        # multipart/form-data 파싱
        form = await request.form()
        
        # 모든 form 필드 확인
        print(f"🔍 CKEditor 5 Upload - Form keys: {list(form.keys())}")
        print(f"🔍 CKEditor 5 Upload - Form values: {list(form.values())}")
        
        # 파일 찾기
        upload = None
        for key, value in form.items():
            print(f"🔍 Field: {key}, Type: {type(value)}, Value: {value}")
            if hasattr(value, 'filename'):
                upload = value
                break
        
        if not upload:
            print("❌ CKEditor 5 Upload - No file found")
            return JSONResponse(
                status_code=400,
                content={"error": {"message": "파일이 없습니다."}}
            )
        
        print(f"🔍 CKEditor 5 Upload - File: {upload.filename}")
        print(f"🔍 CKEditor 5 Upload - Content Type: {upload.content_type}")
        
        # 파일명 생성
        filename = f"{uuid.uuid4()}.{upload.filename.split('.')[-1]}"
        
        # 저장 경로
        upload_path = "data/editor"
        os.makedirs(upload_path, exist_ok=True)
        
        # 파일 저장
        with open(f"{upload_path}/{filename}", "wb") as buffer:
            content = await upload.read()
            buffer.write(content)
        
        # URL 생성
        url = f"http://127.0.0.1:8000/{upload_path}/{filename}"
        
        print(f"✅ CKEditor 5 Upload - Success: {url}")
        
        return {"url": url}
        
    except Exception as e:
        print(f"❌ CKEditor 5 Upload Error: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": {"message": str(e)}}
        )

@router.post("/test")
async def test_upload(upload: UploadFile = File(...)):
    """테스트용 간단한 업로드 엔드포인트"""
    print(f"🔍 Test Upload - File: {upload.filename}")
    print(f"🔍 Test Upload - Content Type: {upload.content_type}")
    return {"message": "Test successful", "filename": upload.filename}