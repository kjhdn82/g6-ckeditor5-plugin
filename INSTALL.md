# CKEditor 5 플러그인 설치 가이드

## 📦 설치 방법

### 1️⃣ 파일 복사

#### A. plugin 폴더
```
g6_ckeditor5/ 폴더를 plugin/ 폴더에 복사
```

복사 경로:
```
[G6 설치 경로]/plugin/g6_ckeditor5/
```

#### B. lib/editor/templates 폴더 (필수!)
```
lib/editor/templates/g6_ckeditor5/ 폴더를 lib/editor/templates/ 폴더에 복사
```

복사 경로:
```
[G6 설치 경로]/lib/editor/templates/g6_ckeditor5/
```

### 2️⃣ 플러그인 활성화

1. 관리자 페이지 접속
2. **플러그인 관리** 메뉴로 이동
3. **CKEditor 5** 플러그인 찾기
4. **활성화** 버튼 클릭

### 3️⃣ 에디터 선택에서 CKEditor 5 선택

1. **환경설정** → **기본 환경설정**
2. **에디터 선택** 드롭다운에서 **CKEditor 5** 선택
3. **설정 저장**

---

## ✅ 설치 확인

- 글쓰기 페이지에서 CKEditor 5 에디터가 나타나는지 확인
- 이미지 업로드 버튼이 작동하는지 확인
- 드래그 앤 드롭으로 이미지 업로드가 되는지 확인

---

## 🎨 설정

관리자 페이지 → **플러그인 관리** → **CKEditor 5 설정**에서:

- **툴바 스타일**: full, standard, basic 중 선택
- **에디터 높이**: 픽셀 단위로 설정
- **이미지 업로드**: 활성화/비활성화

---

## 📋 필요한 파일

```
plugin/g6_ckeditor5/
  ├── __init__.py
  ├── admin/
  │   ├── __init__.py
  │   └── admin_router.py
  ├── user/
  │   ├── __init__.py
  │   └── user_router.py
  ├── templates/
  │   └── admin/
  │       └── config.html
  ├── models.py
  ├── plugin_config.py
  ├── readme.txt
  ├── upload.py
  └── utils.py

lib/editor/templates/g6_ckeditor5/
  └── macros.html
```

---

## ⚠️ 주의사항

- **lib/editor/templates/g6_ckeditor5/** 폴더를 빠뜨리지 마세요!
- 이 폴더가 없으면 에디터가 표시되지 않습니다.

---

## 🆘 문제 해결

### 에디터가 나타나지 않는 경우
1. `lib/editor/templates/g6_ckeditor5/macros.html` 파일이 있는지 확인
2. 플러그인이 활성화되어 있는지 확인
3. 브라우저 콘솔에서 오류 메시지 확인

### 이미지 업로드가 안 되는 경우
1. `data/editor/` 폴더에 쓰기 권한이 있는지 확인
2. 서버 로그에서 오류 메시지 확인

---

## 📞 지원

- GitHub: [G6 Repository]
- 문의: [support@gnuboard.com]

