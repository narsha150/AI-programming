
import pandas as pd


def 정제(df):
    print("시작:", len(df))

    # 1. 점수가 비어 있는 행 제거
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거:", len(df))

    # 2. 완전히 중복된 행 제거
    df = df.drop_duplicates()
    print("중복 제거:", len(df))

    # 3. 반과 과목의 앞뒤 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("공백 제거:", len(df))

    # 4. 점수가 0~100 범위를 벗어난 행 제거
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거:", len(df))

    return df

def 반별평균(df):
    return df.groupby("반")["점수"].mean()

if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv")
    df = 정제(df)

    print("반 종류:", sorted(df["반"].unique()))
    print("과목 종류:", sorted(df["과목"].unique()))

    # 필터링: 수학 과목만 남기기
    math_df = df[df["과목"] == "수학"]
    print("수학 과목 행 수:", len(math_df))

        # 그룹화: 반별 평균
    print("\n[반별 평균]")
    print(반별평균(df))

    # 그룹화: 과목별·반별 평균
    print("\n[과목별·반별 평균]")
    print(df.groupby(["과목", "반"])["점수"].mean())

        # 통계: 반별 개수, 평균, 중앙값, 최댓값
    print("\n[반별 통계]")
    print(df.groupby("반")["점수"]
          .agg(["count", "mean", "median", "max"])
          .round(2))

        # 검증 1: 합계 일치
    print("\n[합계 일치 검증]")
    print("그룹별 합계:", df.groupby("반")["점수"].sum().sum())
    print("전체 합계:", df["점수"].sum())

    # 검증 2: 개수 일치
    print("\n[개수 일치 검증]")
    print("그룹별 개수:", df.groupby("반")["점수"].count().sum())
    print("전체 행 수:", len(df))

    # 검증 3: 스팟 체크
    print("\n[1반 수학 점수 스팟 체크]")
    spot = df[(df["반"] == "1반") & (df["과목"] == "수학")]["점수"]
    print(spot)

        # mini.csv 손계산 검증
    print("\n[mini.csv 검증]")
    mini = 정제(pd.read_csv("mini.csv"))

    print("정제 후 행 수:", len(mini))
    print("반별 평균:")
    print(반별평균(mini))
