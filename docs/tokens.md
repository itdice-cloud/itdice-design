<!-- 생성 파일: scripts/build.py. tokens/tokens.json을 고친 뒤 다시 만든다 -->
# 토큰

CSS에서는 `var(--ids-…)`로 쓴다. hex 값을 직접 적지 않는다.

## 색

![색](images/colors.png)

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-color-bg` | `#eceded` | `#0d0d0f` | 페이지 바탕 |
| `--ids-color-surface` | `#ffffff` | `#000000` | 카드, 입력창, 메뉴 |
| `--ids-color-sunken` | `#f3f3f4` | `#141417` | 코드, 비활성, hover |
| `--ids-color-fg` | `#0b0b0c` | `#f4f4f5` | 본문 글자 |
| `--ids-color-muted` | `#63636a` | `#9a9aa2` | 보조 글자 |
| `--ids-color-line` | `rgb(0 0 0 / 0.09)` | `rgb(255 255 255 / 0.12)` | 구분선, 카드 테두리 |
| `--ids-color-line-strong` | `rgb(0 0 0 / 0.22)` | `rgb(255 255 255 / 0.28)` | 입력창 테두리 |
| `--ids-color-accent` | `{color.fg}` |  | 키 컬러. 잉크(흑/백) |
| `--ids-color-on-accent` | `{color.surface}` |  | 키 컬러 위의 글자 |
| `--ids-color-ok` | `#17703a` | `#52c47c` | 상태: 정상 |
| `--ids-color-warn` | `#8a5a00` | `#e3ae3d` | 상태: 주의 |
| `--ids-color-err` | `#b3261e` | `#ff7a70` | 상태: 장애, 삭제 |
| `--ids-color-info` | `#1d57b8` | `#7aa8ff` | 상태: 안내 |
| `--ids-color-chart-1` | `{color.fg}` |  | 차트 1번 시리즈 (실선) |
| `--ids-color-chart-2` | `#4f7fd6` | `#6f9cef` | 차트 2번 시리즈 (실선) |
| `--ids-color-chart-3` | `#85858c` | `#7c7c85` | 차트 3번 시리즈 (점선) |

## 글꼴

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-font-sans` | `Pretendard Variable, Pretendard …` |  |  |
| `--ids-font-mono` | `Hack, Pretendard Variable …` |  |  |

## 글자 크기

![글자 크기](images/typography.png)

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-text-xs` | `12px` |  | 캡션, 라벨 |
| `--ids-text-sm` | `13px` |  | 버튼, 표 보조 |
| `--ids-text-md` | `14px` |  | 본문 기본 |
| `--ids-text-lg` | `16px` |  | 강조 본문 |
| `--ids-text-xl` | `22px` |  | 화면 안 제목 |
| `--ids-text-2xl` | `30px` |  | 페이지 제목 |
| `--ids-text-3xl` | `34px` |  | KPI 수치 |

## 간격

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-space-1` | `4px` |  |  |
| `--ids-space-2` | `8px` |  |  |
| `--ids-space-3` | `12px` |  |  |
| `--ids-space-4` | `16px` |  |  |
| `--ids-space-5` | `22px` |  |  |
| `--ids-space-6` | `32px` |  |  |
| `--ids-space-7` | `48px` |  |  |

## 모서리

![모서리](images/shape.png)

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-radius-xs` | `6px` |  | kbd, 작은 표시 |
| `--ids-radius-sm` | `12px` |  | 입력창, 코드, 알림 |
| `--ids-radius-md` | `22px` |  | 카드 |
| `--ids-radius-lg` | `28px` |  | 화면 프레임 |
| `--ids-radius-pill` | `999px` |  | 버튼, 배지, 검색 |

## 크기

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-size-control-sm` | `32px` |  |  |
| `--ids-size-control` | `40px` |  |  |
| `--ids-size-control-lg` | `48px` |  |  |
| `--ids-size-topbar` | `64px` |  |  |
| `--ids-size-rail` | `92px` |  |  |
| `--ids-size-content` | `1440px` |  | 본문 최대 폭 |

## 그림자

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-shadow-card` | `0 10px 30px rgb(0 0 0 / 0.06)` | `0 10px 30px rgb(0 0 0 / 0.5)` |  |
| `--ids-shadow-overlay` | `0 16px 40px rgb(0 0 0 / 0.14)` | `0 16px 40px rgb(0 0 0 / 0.6)` |  |

## 동작 시간

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `--ids-motion-fast` | `150ms` |  |  |
| `--ids-motion-base` | `200ms` |  |  |

## 분기점

| 변수 | Light | Dark | 용도 |
|---|---|---|---|
| `mobile` | `720px` |  | 이하: 메뉴가 가로 스크롤 |
| `tablet` | `1100px` |  | 이하: 2열 → 1열, GNB 숨김 |
