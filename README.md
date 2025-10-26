# G6 CKEditor 5 플러그인

CKEditor 5를 G6 CMS에 통합하는 플러그인입니다.

## 기능

- CKEditor 5 WYSIWYG 에디터
- 이미지 업로드 지원
- 다양한 텍스트 포맷팅 도구
- 코드 블록 지원
- 테이블 편집
- 미디어 임베드 (YouTube, Vimeo 등)
- 사용자 정의 에디터 설정

## 설치 방법

자세한 설치 방법은 [INSTALL.md](INSTALL.md)를 참조하세요.

## 요구사항

- G6 CMS
- Python 3.8+
- FastAPI

## 설정

1. G6 관리자 페이지 로그인
2. 환경설정 > 플러그인 관리
3. "CKEditor 5" 플러그인 활성화
4. 게시판/콘텐츠 작성 페이지에서 자동으로 적용됨

## 파일 구조

- `static/` - CKEditor 5 정적 파일
- `templates/` - 에디터 템플릿
- `upload.py` - 이미지 업로드 핸들러
- `macros.html` - Jinja2 매크로

## 라이선스

MIT License

## 제작자

- **제작자**: G6 CMS Team
- **버전**: 1.0.0

