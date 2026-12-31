<!--
File        : docs/layout.md
Description : 화면 구성 규격
Created     : 2026-12-08
Last Updated: 2026-12-31
-->
# 화면 구성

## 앱 셸

`templates/app-shell.html`

<img src="images/anatomy.png" alt="앱 셸의 구역과 클래스 이름">

### 메뉴 규격

| 구역 | 내용 | 규칙 |
|---|---|---|
| 상단 왼쪽 | `ids-brand` | 누르면 서비스 첫 화면 |
| 상단 GNB | **이 서비스 안**의 주요 화면 이동 | 5개 이하. 현재 항목에 `aria-current="page"`. 다른 서비스로 가는 링크는 두지 않는다([예외](#다른-서비스로-가는-링크)) |
| 상단 오른쪽 | 검색 → 테마 → 사용자 | 이 순서를 지킨다. 없는 것은 뺀다. 사용자는 계정 메뉴를 여는 `button.ids-avatar` |
| 레일 위 | 서비스 안 주 메뉴 | 7개 이하. 아이콘 + 짧은 이름(두 줄 이내) |
| 레일 아래 | 주 메뉴가 아닌 보조 메뉴(설정, 도움말, 마이페이지 등) | 항상 아래. 계정 메뉴에 있는 항목을 여기에 한 번 더 두어도 된다 |

- 721px 이상: 상단바와 레일은 스크롤해도 고정된다.
- 1100px 이하: 검색 폭이 줄고 단축키 표시를 숨긴다. 860px 이하에서는 서비스 이름도 숨긴다.
- 720px 이하: 고정을 풀고, GNB는 상단바 둘째 줄, 레일은 그 아래 가로 스크롤 메뉴가 된다. 이동 메뉴는 어떤 폭에서도 숨기지 않는다.
- 메뉴가 없는 단순한 서비스는 레일을 빼고 상단과 `ids-main`만 쓴다. 이때는 `ids-shell`을 쓰지 않는다.

### 다른 서비스로 가는 링크

상단 GNB는 그 서비스 안의 이동 메뉴다. IT DICE의 다른 서비스로 가는 링크는 원칙적으로 두지 않는다.

- 꼭 필요하면 사용자(서비스 담당자)에게 먼저 확인받고, GNB 맨 끝에 **하나만** 둔다. 같은 탭에서 열고, 이유를 서비스 문서에 적는다.
- 서비스끼리 오가는 일이 잦아서 생기는 요구라면 GNB를 늘리지 말고 공용 진입 화면(허브)을 만드는 쪽으로 itdice-design에 제안한다.
- 로그인(SSO)처럼 인증을 거치며 이동하는 것은 GNB가 아니라 로그인 화면의 규칙을 따른다.

### 화면 폭에 따라

| 태블릿 (900px) | 모바일 (370px): 앱 셸 · 로그인 · 오류 |
|---|---|
| <img src="images/tablet.png" alt="태블릿 폭의 앱 셸" width="300"> | <img src="images/mobile.png" alt="모바일 폭의 세 화면" width="520"> |

### 본문 순서

1. 경로 `ids-crumb`
2. 페이지 머리 `ids-pagehead`: 제목(h1)과 한 줄 설명, 오른쪽에 기간 선택과 primary 버튼 하나
3. 요약 수치 `ids-grid--4` + `ids-stat`
4. 차트 `ids-grid--2-1`
5. 표와 목록

간격은 `ids-grid`, `ids-stack`의 기본값(14px)을 쓴다.

## 화면 사이의 일관성

- 같은 서비스의 모든 화면은 같은 상단바(같은 메뉴, 같은 순서)를 쓴다.
- 레일이 없는 화면(문서, 소개)의 본문은 `ids-container`를 쓴다.
- 본문은 **가운데 정렬**이다. 앱 셸의 `ids-main`은 레일 오른쪽 열 안에서, `ids-container`는 화면 안에서 최대 폭(각각 `--ids-size-content`, 1180px)까지만 쓰고 남는 공간을 양쪽에 똑같이 둔다. 4K 같은 넓은 화면에서도 왼쪽으로 쏠리지 않고, 레일이 있든 없든 같은 방식으로 보인다. 앱 셸의 하단도 본문과 같은 폭에 맞춘다.
- **주로 쓰는 화면**: 사용자는 주로 **2160p(3840×2160, 4K)** 모니터에서 쓴다. 넓은 화면에서의 정렬과 여백은 이 크기에서 먼저 확인한다(1440p 이하와 720px 이하 좁은 화면도 함께 본다).
- 선택·로딩·완료 같은 상태가 바뀌어도 요소의 크기와 위치가 변하지 않게 한다.

## 원격 화면 (몰입형)

`templates/viewer.html`

원격 데스크톱, 터미널처럼 **화면이 작업의 전부인** 뷰어에는 앱 셸 규칙의 예외가 있다. 상단바 규칙("같은 서비스의 화면은 같은 상단바")은 아래 **몰입형** 상태에만 적용하지 않는다.

| 상태 | 보이는 것 | 켜는 법 |
|---|---|---|
| 기본 | 상단바 + 도구줄 + 원격 화면(상단바 아래를 가득 채움) | 화면에 들어오면 이 상태 |
| **창 가득** (몰입형) | 도구줄 + 원격 화면만. 브라우저 창을 여백과 둥근 모서리 없이 끝까지 채움 | 도구줄의 `data-ids-immersive-toggle` 버튼 |
| **전체 화면** | 도구줄 + 원격 화면만. 사용자의 디스플레이 전체를 여백과 둥근 모서리 없이 덮음 | 도구줄의 `data-ids-fullscreen="#stage"` 버튼 |

- 도구줄과 원격 화면은 `ids-stage` 하나로 묶는다. 전체 화면의 대상도 `ids-stage`다. 원격 화면(`ids-viewer`)만 대상으로 하면 전체 화면에서 도구줄이 사라진다.
- 창 가득에서도 **도구줄은 남는다.** 끝내기 버튼과 연결 끊기를 항상 누를 수 있어야 한다.
- 전체 화면 중에는 창 가득 버튼이 비활성화된다. 전체 화면이 이미 브라우저 창 전체를 덮기 때문이다.
- 창 가득은 저장하지 않는다. 화면에 다시 들어오면 기본 상태다.
- **도구줄 자동 숨김**은 창 가득과 전체 화면에서만 쓴다. 도구줄의 `data-ids-autohide-toggle` 버튼으로 켜고 끈다(두 상태가 아니면 비활성화).
  켜면 도구줄이 접히고 화면 위쪽에 작은 손잡이만 남는다. 내려올 때는 내용 폭의 작은 막대로 가운데에 뜬다. 마우스를 위쪽에 가져가거나 키보드(Tab)로 도구줄에 들어오면 내려오고, 벗어나면 잠시 뒤 접힌다.
  켠 직후와 창 가득·전체 화면에 들어간 직후에는 위치를 알리려고 2초쯤 보여 준다. 선택은 브라우저에 저장된다(`ids-autohide`).
  접으면 원격 화면이 도구줄 높이만큼 커지므로 서비스는 원격 크기를 다시 맞춘다(`ResizeObserver`).
- 뷰어 화면에는 하단을 넣지 않는다.
- Esc는 원격 컴퓨터로 전달되는 키라서 창 가득을 끝내는 데 쓰지 않는다.

## 하단

<img src="images/footer.png" alt="하단: 로고와 저작권, 링크, 버전">

```html
<footer class="ids-footer">
  <div class="ids-footer__brand">
    <span class="ids-logo ids-logo--full" role="img" aria-label="IT DICE"></span>
    <span>© 2026 IT DICE. All rights reserved.</span>
  </div>
  <nav aria-label="하단 메뉴">
    <a href="…">서비스 상태</a><a href="…">문서</a><a href="…">개인정보처리방침</a>
  </nav>
  <span class="ids-footer__version">Cloud Console v1.0.0</span>
</footer>
```

- 저작권 문구는 위 형식 그대로 쓴다. 연도는 현재 연도.
- 링크는 실제로 있는 페이지만 넣는다. 순서는 서비스 상태 → 문서 → 개인정보처리방침 → GitHub.
- 버전은 `<서비스 이름> v<버전>`.
- 넓은 화면(1100px 초과)에서는 **로고·저작권은 왼쪽, 링크는 정중앙, 버전은 오른쪽**에 놓는다. 왼쪽과 오른쪽의 폭이 달라도 링크는 하단의 가운데에 온다. 1100px 이하에서는 세 덩어리를 세로로 쌓고 모두 가운데에 맞춘다. 직접 `justify-content`로 맞추지 않는다.
- 로그인, 오류, 원격 뷰어 화면에는 하단을 넣지 않는다.
- 앱 셸에서 하단은 **레일 오른쪽(본문 열) 아래**에만 놓인다. 레일은 하단 옆까지 이어지고, 두 영역은 겹치지 않는다. 직접 `ids-shell`의 구역을 바꾸지 않는다.

## 로그인

`templates/login.html`

<img src="images/screen-login.png" alt="왼쪽에 네트워크 배경, 오른쪽에 로그인 폼">

- 왼쪽: plexus + 심볼 + 서비스 이름과 한 줄 설명. 720px 이하에서는 숨긴다.
- 오른쪽: 로고 → 제목 → 아이디 → 비밀번호 → 로그인 유지/찾기 → 로그인 → SSO.
- SSO만 쓰는 서비스는 SSO 버튼을 primary로 하고 입력창을 뺀다.
- 실패 문구는 비밀번호 칸과 버튼 사이의 `ids-alert--err`에 쓴다. 아이디가 있는지 알 수 있는 문구는 쓰지 않는다.

## HTTP 오류

`templates/error.html`

| Light | Dark |
|---|---|
| <img src="images/screen-error.png" alt="Light 404 화면"> | <img src="images/screen-error-dark.png" alt="Dark 404 화면"> |

- 구성: 로고 / 큰 코드 / 제목 / 설명 / 다시 시도 + IT DICE 홈 / URL·시각.
- 코드가 없는 오류는 `ids-error__code ids-error__code--word`에 "오류"를 쓴다.
- 문구는 `dist/error/`의 것을 그대로 쓴다 (400, 401, 403, 404, 405, 408, 413, 429, 500, 502, 503, 504, default).
- 게이트웨이처럼 디자인 서버에 기댈 수 없는 곳은 `dist/error/<ko|en>/<code>.html`을 복사한다. 글꼴은 시스템 글꼴로 나온다.
- API 응답(JSON)의 오류는 HTML로 바꾸지 않는다.

## 소개 화면

`templates/landing.html` — 상단, plexus 첫 화면, 기능 카드 3개, 하단.

<img src="images/screen-landing.png" alt="소개 화면">

## Favicon

검은 바탕에 흰 사선 네 개. 작은 크기(16–48px)는 획을 두껍게 따로 만들었다. 모양은 [로고](principles.md#로고)의 favicon 칸을 본다.

`dist/favicon/`을 서비스의 정적 폴더에 복사하고 아래를 넣는다.

```html
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
```

`site.webmanifest`의 `name`, `short_name`, `start_url`은 서비스에 맞게 바꾼다. 아이콘 그림은 모든 서비스가 같다.

## 페이지 제목

`<화면 이름> · IT DICE`. 오류는 `<코드> · <제목> | IT DICE`.
