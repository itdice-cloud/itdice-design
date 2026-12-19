<!--
File        : docs/layout.md
Description : 화면 구성 규격
Created     : 2026-12-08
Last Updated: 2026-12-19
-->
# 화면 구성

## 앱 셸

`templates/app-shell.html`

<img src="images/anatomy.png" alt="앱 셸의 구역과 클래스 이름">

### 메뉴 규격

| 구역 | 내용 | 규칙 |
|---|---|---|
| 상단 왼쪽 | `ids-brand` | 누르면 서비스 첫 화면 |
| 상단 GNB | 서비스 사이 이동 | 5개 이하. 현재 항목에 `aria-current="page"` |
| 상단 오른쪽 | 검색 → 테마 → 사용자 | 이 순서를 지킨다. 없는 것은 뺀다. 사용자는 계정 메뉴를 여는 `button.ids-avatar` |
| 레일 위 | 서비스 안 주 메뉴 | 7개 이하. 아이콘 + 짧은 이름(두 줄 이내) |
| 레일 아래 | 설정, 도움말 | 항상 아래 |

- 721px 이상: 상단바와 레일은 스크롤해도 고정된다.
- 1100px 이하: 검색 폭이 줄고 단축키 표시를 숨긴다. 860px 이하에서는 서비스 이름도 숨긴다.
- 720px 이하: 고정을 풀고, GNB는 상단바 둘째 줄, 레일은 그 아래 가로 스크롤 메뉴가 된다. 이동 메뉴는 어떤 폭에서도 숨기지 않는다.
- 메뉴가 없는 단순한 서비스는 레일을 빼고 상단과 `ids-main`만 쓴다. 이때는 `ids-shell`을 쓰지 않는다.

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
- 선택·로딩·완료 같은 상태가 바뀌어도 요소의 크기와 위치가 변하지 않게 한다.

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
- 로그인과 오류 화면에는 하단을 넣지 않는다.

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
