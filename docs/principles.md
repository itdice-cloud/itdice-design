<!--
File        : docs/principles.md
Description : 디자인 원칙, 로고, 글꼴, 색
Created     : 2026-12-08
Last Updated: 2026-12-19
-->
# 원칙

이 문서는 **itdice-design**(디자인 시스템 이름은 itdice-design-system, 줄여서 **IDS**)의 원칙이다. 코드의 이름은 모두 `ids`로 시작하고, 규칙은 [AGENTS.md](../AGENTS.md#이름)에 있다.

## 점과 선으로 이어진 하나의 네트워크

<img src="images/screen-error.png" alt="흰 화면에 점과 선의 네트워크, 큰 오류 코드">

IT DICE의 서비스는 각각이 점이고, 사용자는 그 사이를 오간다. 어느 서비스에 있어도 같은 도구처럼 느껴져야 한다.

1. **잉크 하나.** 키 컬러는 흑(Light)과 백(Dark)이다. 색은 상태와 데이터에만 쓴다.
2. **둥글고 가볍게.** 카드는 크게 둥글고 버튼은 pill이다. 깊이는 정해진 그림자 두 단계로만 만든다.
3. **사선 네 개.** 로고의 `////`는 로고, 로딩, 빈 상태에 쓴다. 장식으로 남발하지 않는다.
4. **네트워크는 대문에만.** plexus 배경은 로그인, 오류, 소개 첫 화면에만 쓴다. 작업 화면은 조용해야 한다.
5. **읽히는 것이 먼저.** 본문 대비 4.5:1 이상, 키보드 조작, 동작 줄이기 설정을 지킨다.

## 로고

<img src="images/logo.png" alt="로고 가로형, 심볼, 워드마크, 반전, 서비스 이름 표기, favicon">

| 형태 | 클래스 | 파일 (`dist/logo/`) | 쓰는 곳 |
|---|---|---|---|
| 가로형 | `ids-logo--full` | `itdice-horizontal*.svg` | 상단 메뉴, 하단, 로그인 |
| 심볼 | `ids-logo--mark` | `itdice-symbol*.svg` | 빈 상태, 좁은 자리 |
| 워드마크 | `ids-logo--word` | `itdice-wordmark*.svg` | 심볼이 이미 보이는 자리 |
| 세로형 | — | `itdice-vertical*.svg` | 프로필, 인쇄물 |

- 파일 이름에 `-black`, `-white`가 붙은 것은 색이 고정된 것이다. 없는 것은 `currentColor`라서 SVG를 HTML에 직접 넣을 때 쓴다.
- 클래스 로고는 글자색을 따른다. 크기는 `height`로만 바꾼다.
- 로고 주위에는 심볼 높이의 절반 이상 여백을 둔다.
- 서비스 이름은 로고를 바꾸지 말고 `ids-brand`로 옆에 붙인다.

```html
<a class="ids-brand" href="/">
  <span class="ids-logo ids-logo--full" role="img" aria-label="IT DICE"></span>
  <span class="ids-brand__svc">Gateway</span>
</a>
```

## 글꼴

<img src="images/typography.png" alt="Pretendard 글자 크기 단계와 Hack 견본">

| 글꼴 | 토큰 | 쓰는 곳 |
|---|---|---|
| Pretendard | `--ids-font-sans` | 모든 UI와 본문 |
| Hack | `--ids-font-mono` | 코드, IP·ID, 수치 라벨, 단축키 |

Hack에는 한글이 없어서 코드 안의 한글은 Pretendard로 나온다. Hack은 Latin 위주 subset이라 Nerd Font 아이콘은 들어 있지 않다.

## 색

<img src="images/colors.png" alt="Light와 Dark의 색 토큰">

값은 [tokens.md](tokens.md)에 있다. 상태색(ok, warn, err, info)은 상태에만 쓰고 항상 글자와 함께 쓴다. 차트는 `chart-1`(잉크), `chart-2`(파랑), `chart-3`(회색 점선) 순서로 고정해서 쓴다.

## 모서리와 깊이

<img src="images/shape.png" alt="모서리 다섯 단계와 그림자 두 단계">

카드는 `md`, 입력창은 `sm`, 버튼과 배지는 `pill`. 그림자는 카드와 떠 있는 것(대화상자, 메뉴) 두 가지뿐이다.

## 아이콘

<img src="images/c-icons.png" alt="기본 아이콘 목록">

24×24 격자, 선 굵기 1.6, 둥근 끝. 새 아이콘은 같은 규격으로 `scripts/build.py`에 추가한다.
