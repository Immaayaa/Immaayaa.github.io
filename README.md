# 이 게임은 어떤 재미가 있을까?

**20231803 성진우** · AI데이터분석및실습 Final Project

[**게임 18편 비교하기 ↗**](https://immaayaa.github.io/steam-review/#game-guide)　·　[분석 과정 읽기](https://immaayaa.github.io/steam-review/#read-more)　·　[Python 노트북](steam-review/steam_review_tutorial.ipynb)

> **500시간 넘게 즐긴 게임에 왜 비추천을 남길까?**
>
> 친구와 함께하는 전투는 재미있지만 접속할 때마다 한참을 기다려야 한다면, 다른 친구에게도 그 게임을 권할 수 있을까? Steam 리뷰 9,000건에서 게임의 매력과 구매를 망설이게 하는 이유를 함께 살펴봤다.

## 플레이 시간과 추천의 관계

[![누적 플레이 시간대별 비추천율. 10시간 미만 36.2%, 10시간 이상 100시간 미만 15.3%, 100시간 이상 500시간 미만 17.5%, 500시간 이상 20.8%.](steam-review/playtime.png)](https://immaayaa.github.io/steam-review/#ch3)

500시간 이상 플레이한 리뷰 1,221건 중 **254건(20.8%)**이 비추천이었다. 시간은 수집 당시의 누적 기록이며, 각 구간에 포함된 게임과 이용자 구성은 다르다.

## 재미와 불만을 함께 쓴 리뷰

| Steam 평가 | 두 표현이 함께 나온 글 | 집단 내 비율 |
|:--|--:|--:|
| 비추천 | 330 / 1,758 | **18.8%** |
| 추천 | 424 / 7,242 | **5.9%** |

‘예전에는 재미있었다’와 ‘지금도 재미있다’는 단어만 세면 같은 결과가 나온다. 두 게임에서 동시 언급 후보를 12건씩 뽑아 문맥을 살폈다. 현재의 매력을 인정한 글은 6건이었고, 과거의 즐거움을 회상한 글도 6건이었다. [24건의 판정 근거 보기](https://immaayaa.github.io/steam-review/#ch4)

## 질문별로 살펴보기

| 질문 | 분석 방법 |
|---|---|
| [비추천 한 건 차이로 순위를 매겨도 될까?](https://immaayaa.github.io/steam-review/#ch2) | 게임별 관찰 기간과 윌슨 95% 신뢰구간 |
| [기술 관련 표현은 비추천 쪽에 더 흔할까?](https://immaayaa.github.io/steam-review/#ch5) | 게임별 언급률 차이, 부호검정과 민감도 분석 |
| [처음 보는 게임의 추천 여부도 예측할 수 있을까?](https://immaayaa.github.io/steam-review/#ch6) | TF-IDF와 로지스틱 회귀, 게임 단위 교차검증 |
| [림월드를 좋아한다면 다음에는 어떤 게임을 해 볼까?](https://immaayaa.github.io/steam-review/#ch7) | 추천 리뷰의 경험 주제 10개와 코사인 유사도 |

## 직접 실행하기

1. 저장소를 내려받아 압축을 풀고 `steam-review` 폴더에서 터미널을 연다.
2. Python과 Jupyter 환경에서 아래 명령으로 분석 패키지를 설치한다.
3. [분석 노트북](steam-review/steam_review_tutorial.ipynb)을 열어 첫 셀부터 실행한다. 저장된 그래프와 표는 실행 전에도 확인할 수 있다.

```bash
python -m pip install -r requirements.txt
```

한국어 그래프를 다시 그릴 때는 맑은 고딕, AppleGothic, Noto Sans CJK 또는 나눔고딕이 필요하다. 웹페이지를 오프라인으로 읽으려면 `steam-review` 폴더에서 `index.html`을 연다.

<details>
<summary><strong>데이터 구성과 재현 범위</strong></summary>

| 파일 | 내용 |
|---|---|
| [games.csv](steam-review/games.csv) | Steam 상점 출처, 한국 가격, 영어 누적 추천율 |
| [reviews.csv](steam-review/reviews.csv) | 게임별 최신순 500건의 추천 여부, 누적 시간, 주제 특성 |
| [dictionary.json](steam-review/dictionary.json) · [preprocess.py](steam-review/preprocess.py) | 주제별 표현 사전과 텍스트 전처리 예시 |
| [counts.npz](steam-review/counts.npz) | 리뷰 표와 행 순서가 같은 단어 빈도 희소행렬 |
| [notes.csv](steam-review/notes.csv) · [audit.csv](steam-review/audit.csv) | 게임별 사례 요지와 문맥 분류 근거 |

2026년 12월 21일 Steam 커뮤니티에서 영어 필터로 최신순 리뷰를 수집했다. 게임마다 500건이 포괄하는 기간이 다르므로 표본 비추천율과 상점의 누적 추천율은 구분해 읽어야 한다. 원문과 작성자 정보는 제외했다. 공개한 파생 자료로 표와 그래프, 검정 결과와 분류 모델을 재현할 수 있다. 리뷰 표와 단어 빈도 행렬의 행 순서는 유지해야 한다.

</details>

게임별 상점과 리뷰 출처는 [게임 목록](steam-review/games.csv)에 정리했다. 게임 이미지는 각 작품의 Steam 상점에서 가져왔다.
