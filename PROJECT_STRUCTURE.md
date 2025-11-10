# 프로젝트 구조

```
woongjin-final-project/
│
├── README.md                          # 프로젝트 분석 가이드 (상세 분석 방향)
├── PROJECT_STRUCTURE.md               # 이 파일 (프로젝트 구조 설명)
├── requirements.txt                   # Python 패키지 의존성
├── .gitignore                         # Git 무시 파일 설정
├── utils.py                           # 공통 유틸리티 함수 (데이터 로딩, 전처리, 시각화)
│
├── data/                              # 데이터 디렉토리
│   ├── raw/                           # 원본 데이터 (CSV 파일 등)
│   │   └── 서울시 공공자전거 신규가입자 정보(월별).csv  (※ 여기에 데이터 파일 추가)
│   │
│   └── processed/                     # 처리된 데이터
│       ├── cleaned_seoulbike_newusers.csv
│       ├── segment_summary.csv
│       └── aggregated_monthly.csv
│
├── notebooks/                         # Jupyter 노트북 (분석 과정)
│   ├── 01_data_exploration.ipynb      # 데이터 탐색
│   ├── 02_trend_analysis.ipynb        # 트렌드 분석
│   ├── 03_demographic_analysis.ipynb  # 인구통계 분석
│   └── 04_insights_and_recommendations.ipynb  # 인사이트 및 권고사항
│
└── outputs/                           # 출력물 디렉토리
    ├── figures/                       # 시각화 결과 (PNG, JPG 등)
    │   ├── monthly_trend.png
    │   ├── gender_distribution.png
    │   ├── age_distribution.png
    │   ├── segment_heatmap.png
    │   ├── growth_rate.png
    │   └── comprehensive_dashboard.png
    │
    └── reports/                       # 분석 리포트 (PDF, PPTX 등)
        ├── executive_summary.pdf
        ├── detailed_analysis.pdf
        └── presentation.pptx
```

## 시작하기

### 1. 환경 설정

```bash
# 가상환경 생성 (선택)
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate   # Windows

# 패키지 설치
pip install -r requirements.txt
```

### 2. 데이터 준비

- `data/raw/` 디렉토리에 원본 CSV 파일을 추가하세요
- 파일명: `서울시 공공자전거 신규가입자 정보(월별).csv`

### 3. 분석 실행

Jupyter Notebook을 실행하고 순서대로 노트북을 실행하세요:

```bash
jupyter notebook
```

실행 순서:
1. `01_data_exploration.ipynb` - 데이터 로딩 및 탐색
2. `02_trend_analysis.ipynb` - 트렌드 분석
3. `03_demographic_analysis.ipynb` - 인구통계 분석
4. `04_insights_and_recommendations.ipynb` - 최종 인사이트

### 4. 유틸리티 사용 (선택)

Python 스크립트로 직접 사용할 수도 있습니다:

```python
from utils import SeoulBikeAnalyzer, setup_korean_font

# 분석기 초기화
analyzer = SeoulBikeAnalyzer()

# 데이터 로딩 및 전처리
analyzer.load_data()
analyzer.preprocess_data()

# 요약 통계
monthly = analyzer.get_monthly_summary()
gender = analyzer.get_gender_summary()
age = analyzer.get_age_summary()

# 데이터 저장
analyzer.save_processed_data()
```

## 주요 기능

### Jupyter 노트북
- **01_data_exploration**: 데이터 구조 파악, 결측치 확인, 기초 통계
- **02_trend_analysis**: 월별 추이, 성장률, 성별/연령대 트렌드
- **03_demographic_analysis**: 성별 분포, 연령대 분석, 세그먼트 교차 분석
- **04_insights_and_recommendations**: 핵심 인사이트, SWOT 분석, 실행 권고사항

### 유틸리티 함수 (utils.py)
- `SeoulBikeAnalyzer`: 데이터 분석 메인 클래스
- `setup_korean_font()`: 한글 폰트 설정
- `plot_monthly_trend()`: 월별 추이 시각화
- `plot_gender_distribution()`: 성별 분포 시각화
- `print_summary_statistics()`: 요약 통계 출력

## 결과물

### 시각화 파일 (outputs/figures/)
- 월별 추이 그래프
- 성별 분포 차트
- 연령대 분포 차트
- 세그먼트 히트맵
- 성장률 그래프
- 종합 대시보드

### 처리된 데이터 (data/processed/)
- 클렌징된 원본 데이터
- 세그먼트별 요약 데이터
- 월별 집계 데이터

## 분석 프레임워크

이 프로젝트는 **ULTRA-THINK** 프레임워크를 기반으로 합니다:

- **U**nderstand: 데이터 이해 및 탐색
- **L**ook Deeper: 심층 분석
- **T**ransform: 데이터 변환 및 파생변수 생성
- **R**eveal Insights: 인사이트 도출
- **A**nticipate: 예측 및 시나리오 분석
- **T**ell Story: 스토리텔링
- **H**ypothesize: 가설 수립
- **I**ntegrate: 외부 데이터 통합
- **N**avigate Complexity: 복잡성 관리
- **K**eep Ethical: 윤리 준수

## 문의 및 기여

포트폴리오 목적의 프로젝트입니다. 개선 사항이나 질문이 있으면 이슈를 열어주세요.

## 라이선스

이 프로젝트는 교육 및 포트폴리오 목적으로 제작되었습니다.
