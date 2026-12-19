<!--
File        : README.md
Description : 저장소 소개
Created     : 2026-12-08
Last Updated: 2026-12-19
-->
# itdice-design

IT DICE 서비스가 함께 쓰는 디자인 시스템(**itdice-design-system**, 줄여서 **IDS**)의 리소스 팩과 가이드라인이다. 코드의 이름은 모두 `ids`로 시작한다(`ids-btn`, `--ids-color-fg`, `IDS.lineChart()`). 이름 규칙은 [AGENTS.md](AGENTS.md#이름).

**https://design.itdice.net** — 소개, 설계 방향, 규칙, 요소, 예시 화면을 웹에서 볼 수 있다.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hero-dark.png">
  <img src="docs/images/hero-light.png" alt="IT DICE Cloud 콘솔 화면: 상단 메뉴, 아이콘 레일, KPI 카드, 차트, 머신 표">
</picture>

## Soft Console

점과 선으로 이어진 하나의 네트워크. 어느 서비스에 있어도 같은 도구처럼 느껴지게 한다.

- **잉크 하나** — 키 컬러는 흑(Light)과 백(Dark). 색은 상태와 데이터에만 쓴다.
- **둥글고 가볍게** — 큰 라운드 카드, pill 버튼, 그림자 두 단계.
- **사선 네 개** — 로고의 `////`는 로고, 로딩, 빈 상태에.
- **네트워크는 대문에만** — plexus 배경은 로그인, 오류, 소개 화면에.

![로고 가로형, 심볼, 워드마크, 반전, 서비스 이름 표기, favicon](docs/images/logo.png)
![Light와 Dark의 색 토큰](docs/images/colors.png)

자세한 원칙은 [docs/principles.md](docs/principles.md).

## 화면

| 로그인 | HTTP 오류 |
|---|---|
| <img src="docs/images/screen-login.png" alt="로그인 화면"> | <img src="docs/images/screen-error.png" alt="404 화면"> |
| **소개** | **HTTP 오류 (Dark)** |
| <img src="docs/images/screen-landing.png" alt="소개 화면"> | <img src="docs/images/screen-error-dark.png" alt="Dark 404 화면"> |
| **머신 목록** | **원격 화면** |
| <img src="docs/images/screen-machines.png" alt="머신 목록 화면"> | <img src="docs/images/screen-viewer.png" alt="원격 화면"> |

모바일에서도 같은 구성이다. 이동 메뉴는 숨기지 않는다.

![모바일 폭의 앱 셸, 로그인, 오류 화면](docs/images/mobile.png)

화면 규격(메뉴, 하단, favicon)은 [docs/layout.md](docs/layout.md).

## 컴포넌트

| | |
|---|---|
| <img src="docs/images/c-button.png" alt="버튼"> | <img src="docs/images/c-card.png" alt="카드와 목록"> |
| <img src="docs/images/c-table.png" alt="표"> | <img src="docs/images/c-feedback.png" alt="배지, 알림, 빈 상태"> |
| <img src="docs/images/c-chart.png" alt="차트"> | <img src="docs/images/c-field.png" alt="입력 필드"> |
| <img src="docs/images/c-toast.png" alt="알림과 확인"> | <img src="docs/images/c-status.png" alt="상태, 진행, 단계"> |
| <img src="docs/images/c-table-more.png" alt="정렬과 행 선택"> | <img src="docs/images/c-field-more.png" alt="폼 확장"> |

마크업은 [docs/components.md](docs/components.md).

## 바로 쓰기

```html
<link rel="stylesheet" href="https://design.itdice.net/v1/itdice-design.css">
<script src="https://design.itdice.net/v1/itdice-design.js" defer></script>

<button class="ids-btn ids-btn--primary">저장</button>
```

> `design.itdice.net`은 2026-12-11부터 서비스 중이다. 오프라인이어야 하는 곳은 `dist/`를 복사해서 쓴다.

파일 복사, Tailwind, 오프라인 사용법은 [docs/usage.md](docs/usage.md).

## 직접 눌러 보기

```sh
python3 -m http.server 8766
# http://localhost:8766/site/
```

| 화면 | 파일 |
|---|---|
| 소개, 설계 방향, 규칙 (대문) | `site/index.html` |
| 요소 전체 | `site/components.html` |
| 예시 화면 모아보기 | `site/examples.html` |
| 앱 셸 + 대시보드 | `templates/app-shell.html` |
| 로그인 | `templates/login.html` |
| HTTP 오류 | `templates/error.html`, 외부 요청 없는 완성본 `dist/error/<ko\|en>/<code>.html` |
| 서비스 소개 | `templates/landing.html` |
| 머신 목록 (상태 점, 정렬·선택, Drawer, 연결 단계) | `templates/machines.html` |
| 머신 상세 (패널 탭, 진행 바, 설정 폼) | `templates/machine-detail.html` |
| 원격 화면 (도구줄, 전체 화면) | `templates/viewer.html` |

## 문서

| 문서 | 내용 |
|---|---|
| [principles](docs/principles.md) | 원칙, 로고, 글꼴, 색, 모서리, 아이콘 |
| [layout](docs/layout.md) | 화면 구성, 메뉴, 하단, 로그인, 오류, favicon |
| [components](docs/components.md) | 컴포넌트 마크업 |
| [tokens](docs/tokens.md) | 토큰 표 |
| [adoption](docs/adoption.md) | 서비스에 적용하는 순서 (사람, AI 에이전트 공용) |
| [usage](docs/usage.md) | 서비스에서 가져다 쓰는 법 |
| [extending](docs/extending.md) | 새 리소스 추가, 릴리스, 배포 |
| [AGENTS.md](AGENTS.md) | AI 에이전트용 규칙 |

## 구조

```
tokens/      색·타이포·간격 원본 (DTCG JSON)
src/         CSS 컴포넌트와 itdice-design.js
assets/      로고, favicon, 글꼴
vendor/      modern-normalize
scripts/     build.py (dist 생성), release.py (릴리스 검사),
             make-assets.py (로고·favicon), make-screenshots.py (문서 이미지)
dist/        배포물. 커밋한다
site/        design.itdice.net 소개 사이트 (대문, 요소, 예시)
templates/   복사해서 쓰는 화면
docs/        문서와 이미지
releases/    버전 고정본
```

수정은 `tokens/`, `src/`, `assets/`에서 하고 `python3 scripts/build.py`를 실행한다. `dist/`는 직접 고치지 않는다.

## 라이선스

IT DICE 로고와 이름은 IT DICE의 것이다. 포함한 오픈소스:

- Pretendard — SIL OFL 1.1 (`assets/fonts/pretendard/LICENSE.txt`)
- Hack — MIT + Bitstream Vera (`assets/fonts/hack/LICENSE.md`)
- modern-normalize — MIT (`vendor/modern-normalize.LICENSE`)
