"""
따릉이 데이터 분석 유틸리티 함수 모음

이 모듈은 데이터 로딩, 전처리, 시각화를 위한 공통 함수를 제공합니다.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Optional, List, Tuple


class SeoulBikeAnalyzer:
    """따릉이 데이터 분석을 위한 클래스"""

    def __init__(self, data_path: str = 'data/raw/서울시 공공자전거 신규가입자 정보(월별).csv'):
        """
        초기화

        Args:
            data_path: 데이터 파일 경로
        """
        self.data_path = data_path
        self.df = None
        self.age_order = ['~10대', '20대', '30대', '40대', '50대', '60대', '70대이상', '기타']

    def load_data(self, encoding: str = 'cp949') -> pd.DataFrame:
        """
        데이터 로딩

        Args:
            encoding: 파일 인코딩 (기본값: cp949)

        Returns:
            로딩된 DataFrame
        """
        try:
            self.df = pd.read_csv(self.data_path, encoding=encoding)
            print(f"✅ 데이터 로딩 완료: {len(self.df):,}개 레코드")
            return self.df
        except FileNotFoundError:
            print(f"❌ 파일을 찾을 수 없습니다: {self.data_path}")
            return None
        except Exception as e:
            print(f"❌ 데이터 로딩 중 오류 발생: {e}")
            return None

    def preprocess_data(self) -> pd.DataFrame:
        """
        데이터 전처리

        Returns:
            전처리된 DataFrame
        """
        if self.df is None:
            print("❌ 먼저 load_data()를 실행하세요.")
            return None

        # 날짜 변환
        self.df['대여월'] = pd.to_datetime(self.df['대여월'], format='%Y%m')

        # 결측치 확인
        null_count = self.df.isnull().sum().sum()
        if null_count > 0:
            print(f"⚠️ 결측치 {null_count}개 발견")
        else:
            print("✅ 결측치 없음")

        print("✅ 데이터 전처리 완료")
        return self.df

    def get_monthly_summary(self) -> pd.DataFrame:
        """
        월별 요약 통계

        Returns:
            월별 집계 DataFrame
        """
        if self.df is None:
            print("❌ 먼저 load_data()를 실행하세요.")
            return None

        monthly = self.df.groupby('대여월')['신규가입자수'].sum().reset_index()
        monthly.columns = ['월', '신규가입자수']
        monthly['전월대비증감'] = monthly['신규가입자수'].diff()
        monthly['증감률(%)'] = monthly['신규가입자수'].pct_change() * 100

        return monthly

    def get_gender_summary(self) -> pd.DataFrame:
        """
        성별 요약 통계

        Returns:
            성별 집계 DataFrame
        """
        if self.df is None:
            print("❌ 먼저 load_data()를 실행하세요.")
            return None

        gender = self.df.groupby('성별')['신규가입자수'].sum().reset_index()
        gender.columns = ['성별', '신규가입자수']
        gender['비율(%)'] = (gender['신규가입자수'] / gender['신규가입자수'].sum()) * 100

        return gender

    def get_age_summary(self) -> pd.DataFrame:
        """
        연령대 요약 통계

        Returns:
            연령대 집계 DataFrame
        """
        if self.df is None:
            print("❌ 먼저 load_data()를 실행하세요.")
            return None

        age = self.df.groupby('연령대코드')['신규가입자수'].sum().reindex(self.age_order).reset_index()
        age.columns = ['연령대', '신규가입자수']
        age['비율(%)'] = (age['신규가입자수'] / age['신규가입자수'].sum()) * 100

        return age

    def get_segment_pivot(self) -> pd.DataFrame:
        """
        성별 × 연령대 피벗 테이블

        Returns:
            피벗 테이블 DataFrame
        """
        if self.df is None:
            print("❌ 먼저 load_data()를 실행하세요.")
            return None

        pivot = self.df.pivot_table(
            values='신규가입자수',
            index='성별',
            columns='연령대코드',
            aggfunc='sum'
        )[self.age_order]

        return pivot

    def save_processed_data(self, output_path: str = 'data/processed/cleaned_seoulbike_newusers.csv'):
        """
        처리된 데이터 저장

        Args:
            output_path: 저장 경로
        """
        if self.df is None:
            print("❌ 먼저 load_data()를 실행하세요.")
            return

        # 디렉토리 생성
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)

        # 저장
        self.df.to_csv(output_path, index=False, encoding='utf-8-sig')
        print(f"✅ 데이터 저장 완료: {output_path}")


def setup_korean_font():
    """한글 폰트 설정"""
    try:
        plt.rc('font', family='AppleGothic')  # Mac
    except:
        try:
            plt.rc('font', family='Malgun Gothic')  # Windows
        except:
            print("⚠️ 한글 폰트 설정 실패. 기본 폰트 사용")

    plt.rc('axes', unicode_minus=False)  # 마이너스 기호 깨짐 방지
    sns.set_style('whitegrid')


def plot_monthly_trend(df: pd.DataFrame, save_path: Optional[str] = None):
    """
    월별 추이 그래프

    Args:
        df: 데이터프레임
        save_path: 저장 경로 (옵션)
    """
    monthly = df.groupby('대여월')['신규가입자수'].sum()

    plt.figure(figsize=(14, 7))
    plt.plot(monthly.index, monthly.values, marker='o', linewidth=3, markersize=10, color='#4A90E2')
    plt.title('월별 신규가입자 수 추이', fontsize=18, fontweight='bold', pad=20)
    plt.xlabel('월', fontsize=14)
    plt.ylabel('신규가입자 수 (명)', fontsize=14)
    plt.grid(True, alpha=0.3)

    for idx, val in zip(monthly.index, monthly.values):
        plt.text(idx, val, f"{val:,.0f}", ha='center', va='bottom', fontsize=11, fontweight='bold')

    plt.tight_layout()

    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ 그래프 저장: {save_path}")

    plt.show()


def plot_gender_distribution(df: pd.DataFrame, save_path: Optional[str] = None):
    """
    성별 분포 그래프

    Args:
        df: 데이터프레임
        save_path: 저장 경로 (옵션)
    """
    gender = df.groupby('성별')['신규가입자수'].sum()

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # 바차트
    colors = ['#4A90E2', '#E24A90']
    axes[0].bar(gender.index, gender.values, color=colors, edgecolor='black', alpha=0.8)
    axes[0].set_title('성별 신규가입자 수', fontsize=16, fontweight='bold')
    axes[0].set_ylabel('신규가입자 수 (명)', fontsize=12)
    axes[0].grid(axis='y', alpha=0.3)

    # 파이차트
    axes[1].pie(gender.values, labels=gender.index, autopct='%1.1f%%',
                colors=colors, startangle=90, textprops={'fontsize': 14, 'fontweight': 'bold'})
    axes[1].set_title('성별 비율', fontsize=16, fontweight='bold')

    plt.tight_layout()

    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ 그래프 저장: {save_path}")

    plt.show()


def print_summary_statistics(df: pd.DataFrame):
    """
    요약 통계 출력

    Args:
        df: 데이터프레임
    """
    print("=" * 70)
    print("📊 데이터 요약 통계")
    print("=" * 70)

    total_users = df['신규가입자수'].sum()
    date_range = f"{df['대여월'].min().strftime('%Y-%m')} ~ {df['대여월'].max().strftime('%Y-%m')}"
    monthly_avg = df.groupby('대여월')['신규가입자수'].sum().mean()

    print(f"\n총 신규가입자: {total_users:,}명")
    print(f"분석 기간: {date_range}")
    print(f"월평균 신규가입자: {monthly_avg:,.0f}명")

    print("\n" + "=" * 70)


if __name__ == "__main__":
    # 사용 예시
    print("따릉이 데이터 분석 유틸리티")
    print("=" * 50)

    # 분석기 초기화
    analyzer = SeoulBikeAnalyzer()

    # 데이터 로딩
    analyzer.load_data()

    # 전처리
    analyzer.preprocess_data()

    # 요약 통계
    if analyzer.df is not None:
        print_summary_statistics(analyzer.df)

        # 한글 폰트 설정
        setup_korean_font()

        # 시각화 예시
        # plot_monthly_trend(analyzer.df, 'outputs/figures/test_monthly_trend.png')
        # plot_gender_distribution(analyzer.df, 'outputs/figures/test_gender_dist.png')
