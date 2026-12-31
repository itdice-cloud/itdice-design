<!--
File        : docs/components.md
Description : 컴포넌트 마크업
Created     : 2026-12-08
Last Updated: 2026-12-31
-->
# 컴포넌트

직접 눌러 보려면 [요소 페이지](https://design.itdice.net/components.html)(`site/components.html`). 이미지는 `scripts/make-screenshots.py`가 실제 CSS로 찍은 것이다.

## Button

<img src="images/c-button.png" alt="버튼 종류, 크기, 로딩, 비활성">

```html
<button class="ids-btn ids-btn--primary">저장</button>
<button class="ids-btn ids-btn--secondary"><i class="ids-icon ids-icon--retry" aria-hidden="true"></i>새로고침</button>
<button class="ids-btn ids-btn--ghost ids-btn--icon" aria-label="더보기"><i class="ids-icon ids-icon--more" aria-hidden="true"></i></button>
<button class="ids-btn ids-btn--primary" aria-busy="true">
  <span class="ids-spinner" aria-hidden="true"><i></i><i></i><i></i><i></i></span>연결 중
</button>
```

로딩은 `aria-busy="true"`. 글자를 바꾸지 않는다(폭이 변한다). 아이콘이 있으면 아이콘이 돌고, 로딩 중에는 다시 눌리지 않는다.

변형: `--primary` `--secondary` `--ghost` `--danger` / 크기: `--sm` `--lg` / `--icon` `--block`. 링크에도 같은 클래스를 쓴다.

**아이콘 버튼의 이름표**: `ids-btn--icon`(그리고 `ids-avatar`)은 마우스를 올리거나 키보드로 포커스하면 `aria-label`이 이름표로 자동으로 뜬다. 따로 쓸 코드는 없다.

- 이름은 동작을 짧게 적는다(예: "전체 화면", "삭제"). 라벨이 바뀌면(예: "전체 화면" → "전체 화면 끝내기") 이름표도 따라 바뀐다.
- 이름표는 최상위 레이어라서 대화상자, Drawer, 전체 화면 위에서도 보인다.
- 포커스로는 Tab 키로 옮겨 왔을 때만 뜬다. Drawer나 대화상자가 열리며 첫 버튼이 자동으로 포커스를 받을 때는 뜨지 않는다.
- 터치에서는 띄우지 않는다. 스크린 리더에는 `aria-label`로만 한 번 읽힌다.
- 제목과 설명을 함께 보여주려면 `data-ids-tip="제목|설명"`을 쓴다. 이때는 `data-ids-tip`이 우선한다.

## Card, Stat

<img src="images/c-card.png" alt="KPI 카드와 목록 카드">

```html
<section class="ids-card">
  <header class="ids-card__head"><h2>제목</h2><button class="ids-btn ids-btn--ghost ids-btn--sm">상세</button></header>
  …
</section>

<article class="ids-card ids-stat">
  <header><span>요청 수</span><span class="ids-iconbox"><i class="ids-icon ids-icon--route" aria-hidden="true"></i></span></header>
  <strong>128.4K</strong>
  <p class="ids-delta ids-delta--up">+8.2% 어제 대비</p>
</article>
```

`ids-delta--up`은 **좋아짐**, `ids-delta--down`은 **나빠짐**이다. 값의 증감 방향이 아니다. 방향은 글자의 `+`/`-`로 적는다.

## List

```html
<ul class="ids-list">
  <li><span class="ids-iconbox">…</span><div><b>제목</b><span>설명</span></div><time>14:32</time></li>
</ul>
```

## Field

<img src="images/c-field.png" alt="입력 필드, 오류 상태, 체크와 스위치">

```html
<label class="ids-field"><span>머신 이름</span><input class="ids-input"><small>도움말</small></label>

<label class="ids-field ids-field--invalid">
  <span>IP 주소</span>
  <input class="ids-input ids-input--mono" aria-invalid="true" aria-describedby="ip-err">
  <small id="ip-err">0–255 범위를 벗어났어요</small>
</label>

<div class="ids-fieldrow">…두세 칸을 나란히…</div>
<label class="ids-check"><input type="checkbox">WOL 사용</label>
<label class="ids-switch"><input type="checkbox" role="switch"><i></i>자동 절전</label>
```

`select`, `textarea`에도 `ids-input`을 쓴다.

## Table

<img src="images/c-table.png" alt="머신 표">

```html
<div class="ids-scroll">
  <table class="ids-table">
    <thead><tr><th>이름</th><th>상태</th><th class="ids-table__num">용량</th><th><span class="ids-sr">동작</span></th></tr></thead>
    <tbody><tr>
      <th scope="row">lab-mini</th>
      <td><span class="ids-badge ids-badge--off">절전</span></td>
      <td class="ids-table__num">12.4</td>
      <td class="ids-table__actions"><button class="ids-btn ids-btn--secondary ids-btn--sm">깨우기</button></td>
    </tr></tbody>
  </table>
</div>
```

미터: `<span class="ids-meter" aria-hidden="true"><i style="width:62%"></i></span><span class="ids-mono">62%</span>`

## Chart

<img src="images/c-chart.png" alt="선 차트와 컬럼 차트">

`itdice-design.js`가 필요하다.

```js
IDS.lineChart(element, {
  title: "시각",               // 표 보기의 첫 열 이름
  unit: "GB",
  labels: ["00", "02", "04"],
  series: [{ name: "수신", values: [12, 9, 7] }, { name: "송신", values: [6, 5, 4] }]
});

IDS.columnChart(element, { unit: "h", labels: ["월", "화"], values: [5.2, 6.8] });
```

- 선 차트는 시리즈 3개까지. 같은 단위끼리만 함께 그린다.
- 컬럼 차트는 단일 시리즈이고 최댓값을 강조한다.
- 값 하나는 차트 대신 `ids-stat`을 쓴다.
- 데이터가 바뀌면 같은 함수를 다시 부른다.

## Badge, Alert, Toast

<img src="images/c-feedback.png" alt="배지, 알림, 빈 상태, 로딩">

```html
<span class="ids-badge ids-badge--ok">정상</span>   <!-- --ok --warn --err --info --off -->

<div class="ids-alert ids-alert--err" role="alert"><b>접속할 수 없어요</b><span>잠시 후 다시 시도해 주세요.</span></div>

<div class="ids-toasts">
  <div class="ids-toast" role="status">설정을 저장했어요<button class="ids-btn ids-btn--ghost ids-btn--sm">되돌리기</button></div>
</div>
```

## Empty, Loading

```html
<div class="ids-empty">
  <span class="ids-logo ids-logo--mark" aria-hidden="true"></span>
  <b>등록된 라우트가 없어요</b><span>첫 라우트를 추가하면 여기에 표시돼요.</span>
  <button class="ids-btn ids-btn--secondary ids-btn--sm">라우트 추가</button>
</div>
<div class="ids-loading" role="status"><span class="ids-spinner" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span>불러오는 중</span></div>
<div class="ids-skeleton" aria-hidden="true"><i></i><i></i><i></i></div>
```

## Dialog, Menu

<img src="images/c-overlay.png" alt="확인 대화상자, 메뉴, 토스트">

```html
<button class="ids-btn ids-btn--secondary" data-ids-open="#confirm">삭제</button>
<dialog class="ids-dialog" id="confirm" aria-labelledby="confirm-title">
  <h3 id="confirm-title">머신을 삭제할까요?</h3>
  <p>되돌릴 수 없어요.</p>
  <div class="ids-row ids-row--end">
    <button class="ids-btn ids-btn--ghost" data-ids-close autofocus>취소</button>
    <button class="ids-btn ids-btn--danger">삭제</button>
  </div>
</dialog>

<button class="ids-btn ids-btn--secondary" popovertarget="menu">메뉴</button>
<div class="ids-menu" id="menu" popover><button>편집</button><hr><button>삭제</button></div>
```

## Segmented, Tabs, Pagination, Breadcrumb

<img src="images/c-nav.png" alt="탭, 페이지네이션, 코드 블록">

```html
<div class="ids-segmented" role="group" aria-label="기간" data-ids-toggle-group>
  <button aria-pressed="true">24h</button><button aria-pressed="false">7d</button>
</div>
<div class="ids-tabs" role="group" aria-label="필터" data-ids-toggle-group>…</div>
<nav class="ids-pager" aria-label="페이지"><button disabled>이전</button><button aria-current="page">1</button><button>다음</button></nav>
<nav class="ids-crumb" aria-label="현재 위치"><a href="/">Cloud</a><a href="/m" aria-current="page">머신</a></nav>
```

`href="#todo"`는 템플릿에서 아직 연결하지 않은 자리다. 서비스에서 실제 주소로 바꾼다.

선택이 바뀌면 그룹에서 `ids-change` 이벤트가 난다 (`event.detail.button`).

## Code, Kbd, 복사

```html
<pre class="ids-code"><code id="cmd">ssh admin@host</code></pre>
<button class="ids-btn ids-btn--ghost ids-btn--sm" data-ids-copy="#cmd">복사</button>
<kbd>Ctrl K</kbd>
```

## 배치

`ids-grid` + `--2` `--3` `--4` `--2-1`, `ids-row` + `--end` `--between`, `ids-stack`, `ids-muted`, `ids-mono`, `ids-sr`(화면낭독 전용).

## Toast, Confirm

![톤별 알림과 삭제 확인 대화상자](images/c-toast.png)

모서리에 잠깐 떴다 사라지는 **결과 알림**과, 되돌릴 수 없는 동작 전의 **확인**이다. 둘 다 코드로 부른다.

```js
IDS.toast("설정을 저장했어요");
IDS.toast("접속할 수 없어요", { tone: "err" });                    // ok(기본) · info · warn · err
IDS.toast("삭제했어요", { tone: "info", label: "삭제",
  action: { label: "되돌리기", onClick: () => restore() } });     // 버튼이 있는 알림

if (await IDS.confirm({ title: "lab-mini를 삭제할까요?", message: "되돌릴 수 없어요.",
                        confirm: "삭제", tone: "danger" })) { remove(); }
```

- 4초(`err`는 7초) 뒤에 사라지고, 마우스를 올리거나 포커스가 있으면 멈춘다. `timeout: 0`은 닫을 때까지 둔다. 최대 4개가 쌓인다.
- 알림은 `aria-live`로 읽히고 `err`는 `role="alert"`다.
- Drawer, 대화상자, 확인창이 열려 있는 동안에는 알림이 그 모달 안으로 옮겨 가서, 어두운 배경에 가리지 않고 눌러서 되돌릴 수 있다. 모달이 닫히면 원래 자리로 돌아간다. 서비스에서 따로 할 일은 없다.
- `confirm`은 `true`/`false`를 돌려준다. `tone: "danger"`는 포커스가 **취소**에 있어서 Enter로 실수로 지우지 않는다.
- 화면 안에 계속 남아야 하는 안내(폼 오류, 장애 공지)는 Toast가 아니라 `ids-alert`다.

## Tabs (패널)

<img src="images/c-tabs.png" alt="개요, 로그, 설정 탭" width="640">

화면 안에서 **내용 구역을 바꾸는** 탭이다. 목록을 거르는 `ids-tabs`(버튼)와 섞어 쓰지 않는다.

```html
<div class="ids-tablist" role="tablist" aria-label="머신 상세">
  <button class="ids-tab" role="tab" id="tab-logs" aria-controls="logs" aria-selected="false">로그</button> …
</div>
<div class="ids-tabpanel" role="tabpanel" id="logs" aria-labelledby="tab-logs" hidden>…</div>
```

화살표, Home, End 키로 옮기고, 주소가 `#logs`처럼 패널 id면 그 탭이 열린다. 바뀔 때 `ids-tab-change` 이벤트(`detail.tab`, `detail.panel`)가 난다. 코드로는 `IDS.selectTab(tab)`.

## Field 확장

<img src="images/c-field-more.png" alt="필수 표시, 접두·접미 입력, 숫자 스테퍼, 비밀번호 보기, 파일 선택, 글자 수" width="560">

```html
<div class="ids-field ids-field--required">                         <!-- 필수 표시(*) -->
  <label class="ids-field__label" for="host">주소</label>
  <div class="ids-input-group"><span class="ids-input-group__text">rdp://</span><input class="ids-input" id="host"><span class="ids-input-group__text">.local</span></div>
</div>

<div class="ids-input-group" data-ids-stepper>                       <!-- 숫자 스테퍼 -->
  <button class="ids-input-group__btn" type="button" data-ids-step="-1" aria-label="줄이기"><i class="ids-icon ids-icon--minus"></i></button>
  <input class="ids-input" type="number" min="1" max="65535" value="3389">
  <button class="ids-input-group__btn" type="button" data-ids-step="1" aria-label="늘리기"><i class="ids-icon ids-icon--plus"></i></button>
</div>

<div class="ids-input-group">                                        <!-- 비밀번호 보기 -->
  <input class="ids-input" type="password" id="pw">
  <button class="ids-input-group__btn" type="button" data-ids-reveal aria-label="비밀번호 보기" aria-pressed="false"><i class="ids-icon ids-icon--eye"></i></button>
</div>

<label class="ids-file"><input type="file"><i class="ids-icon ids-icon--upload"></i>   <!-- 파일 선택(끌어다 놓기) -->
  <span class="ids-file__text"><b>파일 선택</b><span class="ids-file__name">끌어다 놓거나 눌러서 선택해요</span></span></label>

<textarea class="ids-input" data-ids-count="120"></textarea><small class="ids-count">0 / 120</small>   <!-- 글자 수 -->

<fieldset class="ids-fieldset"><legend>연결 정보</legend> … </fieldset>                          <!-- 필드 묶음 -->
```

## Status, Progress, Steps

<img src="images/c-status.png" alt="상태 점, 진행 바, 단계 표시" width="640">

```html
<span class="ids-status"><i class="ids-dot ids-dot--ok" aria-hidden="true"></i>온라인</span>
<!-- --ok 원 · --warn 마름모 · --err 사각 · --off 빈 원 · --busy 파문(깨우는 중) · --info -->

<div class="ids-progress" role="progressbar" aria-label="업로드" aria-valuemin="0" aria-valuemax="100" aria-valuenow="60" style="--ids-progress:60%"><i></i></div>
<!-- 모디파이어: --ok --err --indeterminate(얼마나 걸릴지 모를 때). 값 바꾸기: IDS.setProgress(el, 80) -->

<ol class="ids-steps" aria-label="연결 단계">
  <li class="is-done"><span class="ids-steps__mark"><i class="ids-icon ids-icon--check"></i></span><span class="ids-steps__label">깨우는 중</span></li>
  <li class="is-current" aria-current="step"><span class="ids-steps__mark">2</span><span class="ids-steps__label">부팅 대기</span></li> …
</ol>
```

점은 항상 **글자와 함께** 쓴다. 색을 못 보는 사람도 점의 모양과 글자로 구분한다.

## Drawer

<img src="images/c-drawer.png" alt="머신 추가 Drawer" width="360">

목록을 떠나지 않고 옆에서 편집한다. `dialog` 요소이고 `data-ids-open`으로 연다.

```html
<button class="ids-btn ids-btn--primary" data-ids-open="#add">머신 추가</button>
<dialog class="ids-drawer" id="add" aria-labelledby="add-title">
  <div class="ids-drawer__head"><h3 id="add-title">머신 추가</h3><button class="ids-btn ids-btn--ghost ids-btn--icon ids-btn--sm" data-ids-close aria-label="닫기">…</button></div>
  <form class="ids-drawer__body" id="add-form" method="dialog"> … </form>
  <div class="ids-drawer__foot"><button class="ids-btn ids-btn--ghost" data-ids-close>취소</button><button class="ids-btn ids-btn--primary" type="submit" form="add-form">추가</button></div>
</dialog>
```

Esc, 닫기 버튼, 바깥 클릭으로 닫히고 열려 있는 동안 뒤 화면은 스크롤되지 않는다. `method="dialog"` 폼은 제출하면 닫힌다(`submit` 이벤트에서 값을 읽는다).

## Table 확장

<img src="images/c-table-more.png" alt="정렬 가능한 열, 행 선택, 선택 바" width="640">

```html
<table class="ids-table ids-table--sticky" data-ids-table data-ids-bulkbar="#bulk">
  <thead><tr>
    <th class="ids-table__check"><input type="checkbox" data-ids-select-all aria-label="전체 선택"></th>
    <th aria-sort="none"><button class="ids-sort" data-ids-sort>이름<i class="ids-icon ids-icon--sort"></i></button></th> …
  <tbody><tr><td class="ids-table__check"><input type="checkbox" data-ids-select aria-label="workstation-01 선택"></td>
         <th scope="row">workstation-01</th><td data-sort="62">62%</td> …
</table>
<div class="ids-bulkbar" id="bulk" hidden><span><b data-ids-selected>0</b>개 선택</span> … <button data-ids-clear-selection aria-label="선택 해제">…</button></div>
```

- 정렬은 셀의 `data-sort` 값(없으면 글자)을 쓴다. 숫자면 숫자로, 아니면 한글 순서로 정렬한다.
- 선택 바는 화면 아래에 떠서, 나타나고 사라져도 표가 밀리지 않는다.
- 높이를 제한하려면 표를 `ids-scroll ids-scroll--tall`로 감싼다(헤더가 고정된다).
- 코드로 행을 지우거나 되돌린 뒤에는 `IDS.syncSelection(table)`로 선택 상태를 다시 계산한다. 이벤트: `ids-select`, `ids-sort`.

## Toolbar, Viewer

<img src="images/c-toolbar.png" alt="원격 화면 도구줄과 화면 프레임" width="640">

```html
<div class="ids-toolbar" role="toolbar" aria-label="원격 화면 도구">
  <div class="ids-toolbar__group"><span class="ids-status"><i class="ids-dot ids-dot--ok"></i>연결됨</span> …</div>
  <span class="ids-toolbar__spacer"></span>
  <div class="ids-toolbar__group"><button class="ids-btn ids-btn--ghost ids-btn--icon ids-btn--sm" aria-label="전체 화면" data-ids-fullscreen="#screen">…</button></div>
  <span class="ids-toolbar__sep" aria-hidden="true"></span>
  <button class="ids-btn ids-btn--danger ids-btn--sm">연결 끊기</button>
</div>
<div class="ids-viewer" id="screen"> … </div>
```

`data-ids-fullscreen`은 대상을 전체 화면으로 바꾸고, 끝나면 아이콘과 `aria-label`이 돌아온다.

### 작업 영역 `ids-stage`, 몰입형

도구줄과 원격 화면을 `ids-stage`로 묶는 것이 기본형이다. 평소에는 상단바 아래의 창을 가득 채우고, 전체 화면과 몰입형(창 가득)이 이것을 기준으로 한다. 상태와 규칙은 [layout.md](layout.md#원격-화면-몰입형).

```html
<div class="ids-stage" id="stage">
  <div class="ids-toolbar" role="toolbar" aria-label="원격 화면 도구">
    …
    <button class="ids-btn ids-btn--ghost ids-btn--icon ids-btn--sm" type="button" aria-label="창 가득" aria-pressed="false" data-ids-immersive-toggle><i class="ids-icon ids-icon--window" aria-hidden="true"></i></button>
    <button class="ids-btn ids-btn--ghost ids-btn--icon ids-btn--sm" type="button" aria-label="전체 화면" aria-pressed="false" data-ids-fullscreen="#stage"><i class="ids-icon ids-icon--maximize" aria-hidden="true"></i></button>
  </div>
  <div class="ids-viewer" id="screen"> … </div>
</div>
```

- 전체 화면 중에는 `data-ids-immersive-toggle` 버튼이 비활성화된다(`disabled`). 전체 화면이 끝나면 다시 켜지고, 그 전에 켜 둔 몰입형은 유지된다.
- `data-ids-immersive-toggle`을 누르면 `<html>`에 `data-ids-immersive`가 붙고, 상단바·레일·경로·페이지 머리·하단이 숨는다. 버튼의 `aria-pressed`와 `aria-label`("창 가득" ↔ "창 가득 끝내기")이 바뀐다.
- 코드에서는 `IDS.setImmersive(true|false)`. 바뀔 때 `document`에서 `ids-immersive-change` 이벤트(`detail.on`)가 난다. 원격 화면 크기가 바뀌므로 이 이벤트나 `ResizeObserver`로 원격 해상도를 다시 맞춘다.
- 뷰어 화면은 하단(`ids-footer`)을 넣지 않는다.
- 창 가득과 전체 화면에서는 `ids-viewer`가 둘레 여백과 둥근 모서리 없이 끝까지 채워지고, 도구줄은 화면 위에 붙는 납작한 막대가 된다(라이트 테마에서 검은 화면 둘레에 밝은 틀이 보이지 않게). 자동 숨김으로 접힌 도구줄은 이전처럼 화면 위에 뜨는 둥근 막대다.
- `ids-viewer`는 키 입력을 받는 면이라 입력하는 동안 **포커스 테두리를 그리지 않는다.** 대신 표시를 거꾸로 해서, 포커스가 *없을 때*(키 입력이 원격으로 가지 않을 때)만 연한 테두리와 아래 가운데에 안내 칩("화면을 누르면 입력해요")을 보여 준다. `tabindex="0"`을 단 원격 화면에만 적용되며, 문구는 `data-ids-hint="…"`로 바꾼다. 화면을 덮거나 그라데이션을 쓰지 않는다.

### 도구줄 자동 숨김

창 가득과 전체 화면에서 도구줄을 접어 화면을 더 크게 쓰는 선택 기능이다. 도구줄에 버튼 하나를 두면 `IDS`가 나머지를 처리한다.

```html
<button class="ids-btn ids-btn--ghost ids-btn--icon ids-btn--sm" type="button" aria-label="도구줄 자동 숨김" aria-pressed="false" data-ids-autohide-toggle disabled>
  <i class="ids-icon ids-icon--toolbar-hide" aria-hidden="true"></i>
</button>
```

- 버튼은 `ids-stage` 안에 둔다. 창 가득이나 전체 화면이 아니면 `IDS`가 비활성화하고, 그 상태가 되면 켠다. 처음 마크업에는 `disabled`를 적는다.
- 켜면 `ids-stage`에 `data-ids-autohide`가 붙고, 도구줄이 화면 위로 접힌다. 화면 위쪽에 작은 손잡이만 남는다. 내려올 때는 전체 폭이 아니라 내용 폭의 작은 막대로 가운데에 뜬다. `ids-stage`에 이 속성을 직접 붙이지 않는다.
- 마우스를 화면 위쪽(24px)에 가져가거나 키보드(Tab)로 도구줄에 들어오면 내려온다. 마우스로 버튼을 눌러 남은 포커스로는 펼쳐 두지 않는다. 벗어나면 0.8초 뒤 접힌다. 터치에서는 위쪽을 누르면 내려온다.
- 켠 직후와 창 가득·전체 화면에 들어간 직후에는 2.2초 동안 보여 준다.
- 선택은 `localStorage "ids-autohide"`에 저장된다. 접고 펴면 원격 화면 크기가 도구줄 높이만큼 바뀐다.
- 버튼 이름은 켜면 "도구줄 항상 표시", 끄면 "도구줄 자동 숨김"이 된다.

## JS API와 속성

| API | 설명 |
|---|---|
| `IDS.toast(message, opts)` | 알림 (위 참고) |
| `IDS.confirm(opts)` | 확인 대화상자, `Promise<boolean>` |
| `IDS.setProgress(el, n)` | 진행 바 값 |
| `IDS.syncSelection(table)` | 표 선택 상태 다시 계산 |
| `IDS.selectTab(tab)` | 탭 선택 |
| `IDS.lineChart(el, opts)`, `IDS.columnChart(el, opts)` | 차트 |
| `IDS.setTheme("light"\|"dark")`, `IDS.busy(btn)`, `IDS.idle()`, `IDS.plexus(canvas)` | 테마, 로딩, 배경 |
| `IDS.setImmersive(on)` | 몰입형 전환 (위 참고) |


| 속성 | 동작 |
|---|---|
| `data-ids-theme-toggle` | Light/Dark 전환, 선택 저장 |
| `data-ids-toggle-group` | 자식 버튼 중 하나만 눌림 |
| `data-ids-tip="제목\|줄1"` | 툴팁(제목과 설명 줄). 없어도 `ids-btn--icon`과 `ids-avatar`는 `aria-label`을 이름표로 자동 표시 |
| `data-ids-copy="선택자"` | 대상의 글자 복사, 말풍선으로 알림 (`data-ids-copied`: 문구) |
| `data-ids-open="선택자"`, `data-ids-close` | 대화상자, Drawer 열기·닫기 |
| `data-ids-retry` | 누르면 로딩 상태 (`data-ids-busy-label`: 화면낭독 문구) |
| `form[data-ids-busy]` | 제출하면 누른 버튼이 로딩 상태 |
| `.ids-search` 안의 입력창 | Ctrl K(⌘ K)로 이동 |
| `.ids-menu` 항목 | 누르거나 스크롤하면 메뉴가 닫힘 |
| `data-ids-reveal` | 앞의 입력창의 비밀번호 보기·숨기기 |
| `data-ids-step="-1\|1"` | 숫자 입력 스테퍼 버튼 |
| `data-ids-count="120"` | 글자 수 표시와 최대 길이 |
| `data-ids-table`, `data-ids-sort`, `data-ids-select`, `data-ids-select-all`, `data-ids-bulkbar`, `data-ids-clear-selection` | 표의 정렬과 행 선택 |
| `data-ids-fullscreen="선택자"` | 대상을 전체 화면으로 (원격 뷰어는 `#stage`) |
| `data-ids-immersive-toggle` | 몰입형(창 가득) 전환. `<html data-ids-immersive>`가 붙는다 |
| `data-ids-autohide-toggle` | 도구줄 자동 숨김 전환(`ids-stage` 안, 창 가득·전체 화면에서만 켜진다) |
| `role="tablist"` | 패널 탭 (화살표, Home, End) |
| `canvas.ids-plexus` | 네트워크 배경. 부모는 `position: relative`여야 한다 (`ids-frame`, `ids-login__aside`) |
