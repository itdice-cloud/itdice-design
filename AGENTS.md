<!--
File        : AGENTS.md
Description : AI 에이전트용 디자인 규칙
Created     : 2026-12-08
Last Updated: 2026-12-31
-->
# AGENTS.md — itdice-design

IT DICE 서비스의 UI를 만들거나 고치는 AI 에이전트를 위한 규칙이다. 이 문서의 규칙은 취향보다 우선한다.

## 이름

- 프로젝트는 **itdice-design**, 그 안의 디자인 시스템은 **itdice-design-system**이다. 짧게 쓸 때는 **IDS**(대문자) 또는 **ids**(소문자)를 쓴다.
- `itdice`는 전부 소문자, `ITDICE`는 전부 대문자로 쓴다. `ITDice`, `ItDice`처럼 섞지 않는다. 화면의 로고 글자 `IT DICE`는 전부 대문자라 그대로 쓴다.
- 코드의 이름은 모두 `ids`로 시작한다. 짧은 이름은 이 뜻을 항상 함께 적는다.

| 종류 | 이름 | 예 |
|---|---|---|
| CSS 클래스 | `ids-` | `ids-btn`, `ids-card` |
| CSS 변수 | `--ids-` | `--ids-color-fg` |
| data 속성 | `data-ids-` | `data-ids-theme-toggle` |
| 이벤트, 저장 키 | `ids-` | `ids-change`, `localStorage "ids-theme"` |
| JS 전역 객체 | `IDS` | `IDS.lineChart()` |
| 파일 | `itdice-design` | `itdice-design.css`, `itdice-design.js` |

## 목표 모습

![앱 셸의 구역과 클래스 이름](docs/images/anatomy.png)

## 먼저 할 일

1. CSS와 JS를 연결한다. 자체 reset, 자체 색 변수, 다른 UI 프레임워크를 함께 넣지 않는다.
   ```html
   <link rel="stylesheet" href="https://design.itdice.net/v1/itdice-design.css">
   <script src="https://design.itdice.net/v1/itdice-design.js" defer></script>
   ```
   > 임시: 게이트웨이 컷오버 전에는 주소에 `:8443`을 붙인다(`https://design.itdice.net:8443/v1/…`). 자세한 내용은 `docs/usage.md`. <!-- 삭제 예정: 컷오버 -->

   오프라인이거나 게이트웨이 장애 때도 보여야 하면 `dist/`를 복사한다. 자세한 방법은 `docs/usage.md`, 서비스에 적용하는 전체 순서는 `docs/adoption.md`.
2. 화면 종류에 맞는 템플릿에서 시작한다: `templates/app-shell.html`, `login.html`, `error.html`, `landing.html`.
3. 컴포넌트 마크업은 `docs/components.md`와 `site/components.html`을 그대로 따른다. 클래스 이름을 추측하지 않는다.

## 반드시 지킨다

- 색, 간격, 모서리, 글꼴은 `var(--ids-…)` 토큰만 쓴다. hex, rgb 값을 직접 적지 않는다.
- 클래스는 `ids-` 접두사의 것을 쓴다(`ids` = itdice-design-system). 서비스 전용 클래스에는 `ids-`를 붙이지 않는다.
- Light와 Dark 모두에서 확인한다. `color: black`, `background: white` 같은 고정값을 쓰지 않는다.
- 360px 폭에서 가로 스크롤이 없어야 한다. 넓은 표는 `.ids-scroll`로 감싼다.
- 화면마다 primary 버튼은 하나다. 삭제처럼 되돌릴 수 없는 동작은 `.ids-btn--danger`와 확인 대화상자를 쓴다.
- 상태는 색만으로 표시하지 않는다. `.ids-badge`에 글자를 함께 적는다. ok/warn/err/info 색은 상태에만 쓴다.
- 아이콘만 있는 버튼(`ids-btn--icon`)에는 `aria-label`을 단다. 마우스를 올리거나 포커스하면 이 이름이 이름표(툴팁)로 자동으로 뜨므로, 이름은 동작을 짧게(예: "전체 화면") 적고 따로 `title`이나 툴팁을 달지 않는다. 입력창에는 `<label>`을 단다.
- 코드, IP, ID, 수치 열은 고정폭(`<code>`, `.ids-mono`)으로 쓴다.
- 상태(선택, 로딩, 복사 완료, 오류)가 바뀌어도 크기와 위치가 변하지 않게 한다.
- 고정 요소끼리 겹치지 않는다. 레일과 하단, 선택 바(`ids-bulkbar`)와 알림은 `ids-shell`과 `IDS.toast()`가 알아서 비켜 주므로, 직접 `position: fixed`로 비슷한 것을 만들지 않는다.
- 같은 서비스의 화면은 같은 상단바를 쓴다. 좁은 화면에서 이동 메뉴를 숨기지 않는다. (예외: 원격 뷰어의 몰입형, `docs/layout.md`)
- 상단 GNB는 **그 서비스 안**의 화면 이동이다. 다른 서비스로 가는 링크는 두지 않는다. 꼭 필요하면 사용자에게 먼저 확인받는다(`docs/layout.md`).
- 원격 화면은 도구줄과 화면을 `ids-stage`로 묶는다. 전체 화면은 `ids-stage`를 대상으로 하고, 창 가득(몰입형)에서도 도구줄은 남긴다. `ids-viewer`는 포커스가 있을 때 테두리를 그리지 않고, 거꾸로 포커스가 *없을 때*만 연한 테두리와 안내 칩("화면을 누르면 입력해요")을 보여 준다. 서비스는 `tabindex="0"`만 달면 된다. 도구줄 자동 숨김(`data-ids-autohide-toggle`)은 이 두 상태에서만 켤 수 있고, `ids-stage`에 `data-ids-autohide`를 직접 붙이지 않는다. 전체 화면 중에는 창 가득 버튼이 비활성화된다(`IDS`가 처리하므로 직접 끄지 않는다).
- 동작하지 않는 UI(단축키 표시, 눌러도 반응 없는 버튼)를 두지 않는다.
- 되돌릴 수 없는 동작은 `await IDS.confirm({ tone: "danger" })`로 먼저 묻는다. 직접 `confirm()`이나 `alert()`를 쓰지 않는다.
- 동작의 결과는 `IDS.toast()`로 알린다. 되돌릴 수 있으면 `action`으로 되돌리기를 준다. 화면에 계속 남아야 하는 안내만 `ids-alert`다.
- 머신·서비스의 상태는 `ids-status`(점 + 글자)로 쓴다. 점만 두지 않는다. 깨우기·연결처럼 시간이 걸리는 일은 `ids-steps`, `ids-progress`로 어디까지 왔는지 보여준다.
- 옆에서 편집하는 폼은 Drawer, 화면 안 구역 전환은 패널 탭(`role="tablist"`)이다. 필터는 `ids-tabs`(버튼)로 쓴다.
- 비밀번호 입력에는 보기 버튼(`data-ids-reveal`)을 달고, 필수 입력에는 `ids-field--required`와 `required`를 함께 쓴다.
- 표의 정렬과 행 선택은 직접 짜지 않고 `data-ids-table`을 쓴다.
- 화면 문구는 `~해요`체로 짧게 쓴다. 오류는 무슨 일이 났는지와 다음에 할 일을 적는다.
- 하단 문구는 `© <연도> IT DICE. All rights reserved.` 이다.

## 하지 않는다

- 그라데이션 배경, 글래스모피즘, 네온 효과
- 이모지를 아이콘으로 쓰기. `ids-icon--*`를 쓴다
- 로고를 다시 그리거나 비율, 각도, 사선 개수를 바꾸기. `ids-logo--*` 또는 `dist/logo/`를 쓴다
- Inter 등 다른 글꼴 추가, 외부 CDN에서 글꼴·CSS·JS 불러오기
- plexus 배경을 로그인, 오류, 소개 첫 화면 밖에서 쓰기
- 카드 안에 카드 넣기, 그림자를 새로 정의하기
- 차트에 y축 두 개, 시리즈 4개 이상, 무지개색

## 필요한 것이 없을 때

1. `docs/components.md`의 조합으로 해결되는지 먼저 본다.
2. 안 되면 서비스 안에서 임의로 만들지 말고, `itdice-design` 저장소에 추가하는 방향을 사용자에게 제안한다. 절차는 `docs/extending.md`.

## 끝내기 전 확인

- [ ] 직접 적은 색 값이 없다
- [ ] Light/Dark, 360px와 데스크톱에서 확인했다
- [ ] 키보드만으로 조작되고 포커스 테두리가 보인다
- [ ] 외부 도메인 요청이 `design.itdice.net`뿐이다
