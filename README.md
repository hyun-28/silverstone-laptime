# 실버스톤 F1 레이스 랩타임 예측

타이어 상태와 레이스 상황(Tabular data)으로 F1 레이스에서 **한 랩의 랩타임(초)을 예측하는 회귀 문제**를 정의하고 머신러닝으로 해결한 프로젝트입니다.

- 데이터: 2021·2022 영국 그랑프리(실버스톤 서킷) 레이스 랩 데이터 (FastF1로 수집, 1,785행 × 26열, 0.26MB)
- 모델: Baseline(평균), 선형회귀, Random Forest, Gradient Boosting(HistGradientBoosting) 비교 + 하이퍼파라미터 튜닝
- 평가: 드라이버 단위 분할(학습에 쓰지 않은 드라이버로 테스트), MAE(초)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hyun-28/silverstone-laptime/blob/main/silverstone_laptime.ipynb)

---

## 실행 방법 (Google Colab)

**설치, 데이터 업로드, 경로 수정이 모두 필요 없습니다.** 노트북의 첫 코드 셀이 이 저장소를 자동으로 내려받아 `data/silverstone_laps.csv`를 사용합니다.

### 방법 1. 링크로 바로 열기 (권장)

1. 아래 주소를 브라우저에서 엽니다. (위의 **Open In Colab** 버튼을 눌러도 같습니다.)

   https://colab.research.google.com/github/hyun-28/silverstone-laptime/blob/main/silverstone_laptime.ipynb

2. 상단 메뉴에서 **런타임 → 모두 실행** (단축키 `Ctrl + F9`, Mac은 `⌘ + F9`)을 누릅니다.
3. "경고: 이 노트북은 Google에서 작성하지 않았습니다" 창이 나오면 **무시하고 계속하기**를 누릅니다.
4. 약 1~2분 뒤 마지막 셀까지 실행이 끝납니다. 기본 CPU 런타임이면 되고 GPU는 필요 없습니다.

### 방법 2. Colab 메뉴에서 GitHub로 열기

1. https://colab.research.google.com 에 접속해 **파일 → 노트북 열기**를 누릅니다.
2. **GitHub** 탭을 고르고 검색창에 `hyun-28/silverstone-laptime`을 입력한 뒤 Enter를 누릅니다.
3. 목록에서 `silverstone_laptime.ipynb`를 누릅니다.
4. 방법 1의 2~4단계와 같이 **런타임 → 모두 실행**을 누릅니다.

### 방법 3. 노트북 파일만 업로드해서 실행

1. 이 저장소에서 `silverstone_laptime.ipynb`를 내려받습니다.
2. Colab에서 **파일 → 노트북 업로드**로 그 파일을 엽니다.
3. **런타임 → 모두 실행**을 누릅니다. 데이터 폴더를 따로 올리지 않아도 첫 코드 셀이 저장소를 내려받아 데이터를 찾습니다.

### 정상 실행 확인

| 위치 | 나와야 하는 출력 |
|---|---|
| 첫 코드 셀 (0장) | `데이터 파일 확인: data/silverstone_laps.csv (0.26 MB)` |
| 3장 전처리 | `정상 주행 랩: 1466 \| 연도별: {2021: 827, 2022: 639}` |
| 6장 최종 테스트 표 | Gradient Boosting (tuned) MAE `0.364` |

교차검증 fold와 난수 시드를 고정해 두어 실행할 때마다, 그리고 scikit-learn 버전이 달라도 같은 숫자가 나옵니다. (pandas 2.2 + scikit-learn 1.6, pandas 3.0 + scikit-learn 1.8 두 환경에서 결과가 동일한 것을 확인했습니다.)

### 실행 환경
- Colab 기본 런타임 (Python 3)
- Colab에 기본으로 설치된 `pandas`, `numpy`, `scikit-learn`, `matplotlib`만 사용합니다. `pip install`이 없습니다.
- 외부 API나 인터넷 데이터 요청이 없습니다. 저장소 안의 CSV만 읽습니다. (첫 셀의 `git clone`은 이 저장소 자체를 내려받는 것입니다.)

### (참고) Colab이 아닌 내 컴퓨터에서 실행
```bash
git clone https://github.com/hyun-28/silverstone-laptime.git
cd silverstone-laptime
pip install pandas numpy scikit-learn matplotlib jupyter
jupyter notebook silverstone_laptime.ipynb
```
노트북은 반드시 `silverstone-laptime` 폴더 안에서 열어야 `data/` 폴더를 찾습니다.

---

## 폴더 구조

```
silverstone-laptime/
├── README.md                              # 프로젝트 설명 및 실행 방법 (이 파일)
├── silverstone_laptime.ipynb              # 메인 노트북: 문제 정의 → 전처리 → EDA → 모델링 → 해석 → 결론
├── silverstone_laptime_presentation.pptx  # 발표 자료
├── extract_data.py                        # (선택) 데이터 생성 스크립트. 채점용 실행에는 필요 없음
└── data/
    └── silverstone_laps.csv               # 랩 데이터 (0.26MB). 노트북이 읽는 유일한 데이터 파일
```

`data/silverstone_laps.csv`의 위치와 이름을 바꾸면 노트북이 데이터를 찾지 못합니다.

### (선택) 데이터 다시 만들기
`data/silverstone_laps.csv`는 `extract_data.py`로 FastF1에서 한 번 수집해 저장한 파일입니다. 노트북 실행에는 필요 없고, 수집 과정을 확인하고 싶을 때만 사용합니다. 인터넷 연결이 필요하며 약 2분 걸립니다.
```python
# Colab 셀에서 (저장소 폴더 안에서)
!pip install -q fastf1
!python extract_data.py
```

---

## 문제 정의

| 항목 | 내용 |
|---|---|
| 목표 | 한 랩의 상황이 주어졌을 때 그 랩의 랩타임(초) 예측 |
| 입력 특성 (10개) | 타이어 컴파운드, 타이어 사용 랩 수, 레이스 진행 랩(연료 감소 대리 변수), 스틴트, 팀, 순위, 기온, 노면 온도, 습도, 풍속 |
| 대상 랩 | 정상 주행 랩 1,466개 (피트 인/아웃, 세이프티카, 부정확 기록, 이상치 제외) |
| 제외한 컬럼 | 섹터 타임(합이 곧 랩타임 → 정답 누출), 스피드트랩 속도(그 랩의 결과값) |
| 주 평가 지표 | MAE (초) |

## 주요 결과

최종 테스트 세트 (학습에 쓰지 않은 드라이버 5명, 320랩)

| 모델 | MAE (초) | R² |
|---|---|---|
| Baseline (평균) | 1.103 | -0.02 |
| Linear Regression | 0.480 | 0.78 |
| Random Forest | 0.404 | 0.84 |
| **Gradient Boosting (튜닝)** | **0.364** | **0.87** |

- 튜닝한 Gradient Boosting이 Baseline 오차를 약 3분의 1로 줄였습니다. 테스트 랩의 77%를 0.5초 이내로 맞혔습니다.
- 무작위 분할로 평가하면 트리 모델 성능이 크게 과대평가됩니다(같은 드라이버의 인접 랩 누출). 그래서 드라이버 단위 평가를 사용했습니다.
- 가장 중요한 특성은 레이스 진행 랩(연료 감소)과 순위였습니다. 타이어 마모 효과는 연료 효과에 가려 데이터만으로는 분리되지 않았습니다.
- 2021년으로 학습하고 2022년(규정 변경)으로 테스트하면 절대 랩타임 예측은 어렵지만, 레이스 중앙값 대비 상대 랩타임은 패턴이 상당 부분 유지됩니다.

## 한계

- **연료 탑재량, 차량 세팅, 엔진·ERS 모드, 타이어 온도·압력 등 랩타임을 좌우하는 핵심 공학 요소가 팀 내부 정보라 공개되지 않아**, 특성이 부족합니다.
- 앞차와의 간격(트래픽) 정보가 없습니다.
- 한 서킷의 레이스 2개만 다루므로 다른 서킷이나 비 오는 레이스로 일반화하기는 어렵습니다.

## 데이터 출처

[FastF1](https://github.com/theOehrly/Fast-F1) 라이브러리로 수집한 F1 공식 타이밍 데이터입니다. 2021년 10라운드와 2022년 10라운드 영국 그랑프리 레이스입니다.
