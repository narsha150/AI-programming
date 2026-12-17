# AI협업프로그래밍

- 학번 · 이름: 2026100520 임예슬

## 기말 프로젝트 — 배달주문 분석 프로그램

기말 프로젝트 최종 결과물은 [`final-project/`](final-project/) 폴더에 있습니다.

배달주문 CSV를 읽어 음식종류별로 합계·건수·최댓값과 전체 평균을 보여 주는 프로그램입니다. 금액이 비었거나 날짜·음식종류·금액이 모두 같은 중복 행은 이유를 세어 따로 알려 줍니다.

### 실행 방법

```bash
cd final-project
python3 main.py        # 전체 분석 + 결과.csv 저장
python3 main.py 치킨   # 치킨 분류만 요약해서 보여 준다
pytest -v              # 테스트 실행
```

자세한 프로젝트 개요와 처리 규칙은 [`final-project/README.md`](final-project/README.md)를 보세요.

## 수업 실습

주차별 실습 파일은 저장소 루트와 `week11/`, `week12/` 폴더에 있습니다.
