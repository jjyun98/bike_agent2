# 포켓몬 정보 노션 대시보드 생성기

포켓몬 API에서 피카츄 정보를 가져와 노션 페이지에 대시보드를 자동으로 생성하는 도구입니다.

## 기능

- PokeAPI를 통해 피카츄의 상세 정보 수집
- 노션 API를 사용하여 자동으로 대시보드 생성
- 피카츄의 기본 정보, 능력치, 이미지를 포함한 멋진 대시보드

## 설치

1. 필요한 라이브러리 설치:
```bash
pip install requests python-dotenv
```

또는 requirements.txt 사용:
```bash
pip install -r requirements.txt
```

## 노션 설정

### 1. 노션 Integration 생성

1. [Notion Integrations](https://www.notion.so/my-integrations)에 접속
2. "New integration" 클릭
3. Integration 이름 입력 (예: "Pokemon Dashboard")
4. "Submit" 클릭
5. "Internal Integration Token" 복사 (이것이 API 토큰입니다)

### 2. 노션 페이지 준비

1. 노션에서 새 페이지를 생성하거나 기존 페이지 선택
2. 페이지 우측 상단의 "..." 메뉴 클릭
3. "Add connections" 선택
4. 방금 생성한 Integration 선택하여 연결
5. 페이지 URL에서 페이지 ID 복사
   - URL 형식: `https://www.notion.so/페이지이름-[페이지ID]`
   - 페이지ID는 32자리 문자열입니다

### 3. 환경 변수 설정

`.env.example` 파일을 복사하여 `.env` 파일 생성:

```bash
cp .env.example .env
```

`.env` 파일을 편집하여 노션 정보 입력:

```
NOTION_API_TOKEN=secret_xxxxxxxxxxxxxxxxxxxxx
NOTION_PAGE_ID=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## 사용 방법

스크립트 실행:

```bash
python pokemon_to_notion.py
```

스크립트는 다음 단계를 수행합니다:

1. PokeAPI에서 피카츄 정보 가져오기
2. 환경 변수에서 노션 연결 정보 확인 (없으면 입력 요청)
3. 노션 페이지에 대시보드 생성

## 생성되는 대시보드 내용

- 피카츄 공식 일러스트
- 기본 정보
  - 도감 번호
  - 키
  - 몸무게
  - 타입
  - 특성
- 능력치
  - HP, Attack, Defense, Special Attack, Special Defense, Speed

## 문제 해결

### API 토큰 오류
- 노션 Integration이 페이지에 연결되어 있는지 확인
- API 토큰이 올바르게 입력되었는지 확인

### 페이지 ID 오류
- 페이지 ID가 32자리 문자열인지 확인
- 하이픈(-)이 포함되어 있으면 제거

### 권한 오류
- Integration이 페이지에 대한 "편집" 권한이 있는지 확인
