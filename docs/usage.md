<!--
File        : docs/usage.md
Description : 서비스에서 쓰는 법
Created     : 2026-12-08
Last Updated: 2026-12-19
-->
# 사용법

## 어떻게 가져가나

```mermaid
flowchart LR
  src["itdice-design<br>tokens · src · assets"] -->|build.py| dist["dist/"]
  dist -->|Docker| host["design.itdice.net/v1/"]
  host -->|link · script| web["웹 서비스"]
  dist -->|폴더 복사| offline["오프라인 · 내부 도구"]
  dist -->|dist/error 복사| gw["게이트웨이 오류 페이지"]
  dist -->|tailwind.css| tw["Tailwind v4 앱"]
```

## 파일

| 파일 (`dist/`) | 내용 |
|---|---|
| `itdice-design.css` / `itdice-design.min.css` | 전부: 글꼴, reset, 토큰, 컴포넌트, 로고·아이콘 |
| `itdice-design.tokens.css` | CSS 변수만 |
| `itdice-design.js` | 선택 동작 (테마, 차트, 툴팁, 대화상자, plexus) |
| `tailwind.css` | Tailwind v4 테마 |
| `tokens.json` | 토큰 원본 |
| `fonts/` `logo/` `favicon/` | 에셋 |
| `error/<ko\|en>/<code>.html` | 외부 요청 없는 오류 페이지 |

## 1. design.itdice.net

<!-- 삭제 예정: 컷오버 전 임시 규칙 시작 -->
> **임시 (게이트웨이 컷오버 전까지)**: 지금은 공유기의 80/443이 아직 DSM으로 가서, 포트 없는 `https://design.itdice.net/`은 이 사이트가 아니라 DSM 화면을 돌려준다. CSS 자리에 HTML이 와서 화면이 깨진다. 컷오버 전에는 주소에 테스트 포트 `:8443`을 붙인다. 내부망에서도 같다.
>
> ```html
> <!-- TODO(컷오버): 컷오버가 끝나면 ":8443"을 지운다 -->
> <link rel="stylesheet" href="https://design.itdice.net:8443/v1/itdice-design.css">
> <script src="https://design.itdice.net:8443/v1/itdice-design.js" defer></script>
> ```
>
> - 글꼴 CORS는 `https://*.itdice.net:8443` 출처도 허용한다.
> - 이 주소를 쓰는 곳에는 `TODO(컷오버)` 주석을 달아 `grep`으로 찾을 수 있게 한다.
> - 컷오버가 끝나면 `:8443`을 모두 지우고 이 블록을 삭제한다.
<!-- 삭제 예정: 컷오버 전 임시 규칙 끝 -->

```html
<link rel="stylesheet" href="https://design.itdice.net/v1/itdice-design.min.css">
<script src="https://design.itdice.net/v1/itdice-design.js" defer></script>
```

- `/v1/`: 최신 1.x. 호환되는 수정이 자동으로 반영된다.
- `/v1.0.0/`: 릴리스한 버전만 있다. 바뀌지 않는다.
- 글꼴은 `https://*.itdice.net`에서만 불러올 수 있다(CORS). 그 밖의 주소(`localhost` 포함)에서는 시스템 글꼴로 보인다. 같은 글꼴이 필요하면 아래 2번으로 자체 서빙한다.
- 서비스에 CSP가 있으면 `style-src`, `script-src`, `font-src`에 `https://design.itdice.net`을, `img-src`에 `data:`를 허용한다(로고와 아이콘이 data URI다).

## 2. 파일 복사

`dist/`를 통째로 서비스의 정적 폴더에 복사한다. CSS가 글꼴을 상대 경로(`fonts/…`)로 찾으므로 구조를 유지한다. 복사한 버전은 `itdice-design.css` 첫 줄에 적혀 있다.

## Tailwind v4

```css
@import "tailwindcss";
@import "./vendor/itdice/tailwind.css";   /* dist/를 복사한 위치 */
```

`bg-ids-surface`, `text-ids-muted`, `rounded-ids-md`, `shadow-ids-card`, `font-ids-mono`처럼 쓴다. 컴포넌트 클래스(`ids-btn` 등)도 쓰려면 `itdice-design.css`를 함께 불러온다.

## 테마

기본은 OS 설정을 따른다. 고정하려면 `<html data-theme="light">` 또는 `"dark"`. 저장한 선택이 있을 때 깜박임을 없애려면 `<head>` 맨 앞에 넣는다.

```html
<script>try{var t=localStorage.getItem("ids-theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
```

선택은 도메인(origin)별로 저장되므로 서비스끼리 공유되지 않는다.

## 덮어쓰기

모든 스타일이 `@layer ids.*` 안에 있어서, 서비스의 일반 CSS가 선택자 우선순위와 상관없이 이긴다. 그래도 색과 모서리는 토큰을 쓴다.

## 지원 브라우저

`light-dark()`, `color-mix()`, `@layer`, popover를 쓴다. Chrome/Edge 123+, Safari 17.5+, Firefox 125+ 기준이다. 실제 확인은 Chrome에서만 했다.
