<!--
File        : docs/components.md
Description : 컴포넌트 마크업
Created     : 2026-12-08
Last Updated: 2026-12-08
-->
# 컴포넌트

직접 눌러 보려면 `templates/components.html`. 이미지는 `scripts/make-screenshots.py`가 실제 CSS로 찍은 것이다.

## Button

<img src="images/c-button.png" alt="버튼 종류, 크기, 로딩, 비활성" width="640">

```html
<button class="dc-btn dc-btn--primary">저장</button>
<button class="dc-btn dc-btn--secondary"><i class="dc-icon dc-icon--retry" aria-hidden="true"></i>새로고침</button>
<button class="dc-btn dc-btn--ghost dc-btn--icon" aria-label="더보기"><i class="dc-icon dc-icon--more" aria-hidden="true"></i></button>
<button class="dc-btn dc-btn--primary" aria-busy="true">
  <span class="dc-spinner" aria-hidden="true"><i></i><i></i><i></i><i></i></span>연결 중
</button>
```

로딩은 `aria-busy="true"`. 글자를 바꾸지 않는다(폭이 변한다). 아이콘이 있으면 아이콘이 돌고, 로딩 중에는 다시 눌리지 않는다.

변형: `--primary` `--secondary` `--ghost` `--danger` / 크기: `--sm` `--lg` / `--icon` `--block`. 링크에도 같은 클래스를 쓴다.

## Card, Stat

<img src="images/c-card.png" alt="KPI 카드와 목록 카드" width="640">

```html
<section class="dc-card">
  <header class="dc-card__head"><h2>제목</h2><button class="dc-btn dc-btn--ghost dc-btn--sm">상세</button></header>
  …
</section>

<article class="dc-card dc-stat">
  <header><span>요청 수</span><span class="dc-iconbox"><i class="dc-icon dc-icon--route" aria-hidden="true"></i></span></header>
  <strong>128.4K</strong>
  <p class="dc-delta dc-delta--up">+8.2% 어제 대비</p>
</article>
```

`dc-delta--up`은 **좋아짐**, `dc-delta--down`은 **나빠짐**이다. 값의 증감 방향이 아니다. 방향은 글자의 `+`/`-`로 적는다.

## List

```html
<ul class="dc-list">
  <li><span class="dc-iconbox">…</span><div><b>제목</b><span>설명</span></div><time>14:32</time></li>
</ul>
```

## Field

<img src="images/c-field.png" alt="입력 필드, 오류 상태, 체크와 스위치" width="640">

```html
<label class="dc-field"><span>머신 이름</span><input class="dc-input"><small>도움말</small></label>

<label class="dc-field dc-field--invalid">
  <span>IP 주소</span>
  <input class="dc-input dc-input--mono" aria-invalid="true" aria-describedby="ip-err">
  <small id="ip-err">0–255 범위를 벗어났어요</small>
</label>

<div class="dc-fieldrow">…두세 칸을 나란히…</div>
<label class="dc-check"><input type="checkbox">WOL 사용</label>
<label class="dc-switch"><input type="checkbox" role="switch"><i></i>자동 절전</label>
```

`select`, `textarea`에도 `dc-input`을 쓴다.

## Table

<img src="images/c-table.png" alt="머신 표" width="640">

```html
<div class="dc-scroll">
  <table class="dc-table">
    <thead><tr><th>이름</th><th>상태</th><th class="dc-table__num">용량</th><th><span class="dc-sr">동작</span></th></tr></thead>
    <tbody><tr>
      <th scope="row">lab-mini</th>
      <td><span class="dc-badge dc-badge--off">절전</span></td>
      <td class="dc-table__num">12.4</td>
      <td class="dc-table__actions"><button class="dc-btn dc-btn--secondary dc-btn--sm">깨우기</button></td>
    </tr></tbody>
  </table>
</div>
```

미터: `<span class="dc-meter" aria-hidden="true"><i style="width:62%"></i></span><span class="dc-mono">62%</span>`

## Chart

<img src="images/c-chart.png" alt="선 차트와 컬럼 차트" width="640">

`itdice.js`가 필요하다.

```js
ITDice.lineChart(element, {
  title: "시각",               // 표 보기의 첫 열 이름
  unit: "GB",
  labels: ["00", "02", "04"],
  series: [{ name: "수신", values: [12, 9, 7] }, { name: "송신", values: [6, 5, 4] }]
});

ITDice.columnChart(element, { unit: "h", labels: ["월", "화"], values: [5.2, 6.8] });
```

- 선 차트는 시리즈 3개까지. 같은 단위끼리만 함께 그린다.
- 컬럼 차트는 단일 시리즈이고 최댓값을 강조한다.
- 값 하나는 차트 대신 `dc-stat`을 쓴다.
- 데이터가 바뀌면 같은 함수를 다시 부른다.

## Badge, Alert, Toast

<img src="images/c-feedback.png" alt="배지, 알림, 빈 상태, 로딩" width="640">

```html
<span class="dc-badge dc-badge--ok">정상</span>   <!-- --ok --warn --err --info --off -->

<div class="dc-alert dc-alert--err" role="alert"><b>접속할 수 없어요</b><span>잠시 후 다시 시도해 주세요.</span></div>

<div class="dc-toasts">
  <div class="dc-toast" role="status">설정을 저장했어요<button class="dc-btn dc-btn--ghost dc-btn--sm">되돌리기</button></div>
</div>
```

## Empty, Loading

```html
<div class="dc-empty">
  <span class="dc-logo dc-logo--mark" aria-hidden="true"></span>
  <b>등록된 라우트가 없어요</b><span>첫 라우트를 추가하면 여기에 표시돼요.</span>
  <button class="dc-btn dc-btn--secondary dc-btn--sm">라우트 추가</button>
</div>
<div class="dc-loading" role="status"><span class="dc-spinner" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span>불러오는 중</span></div>
<div class="dc-skeleton" aria-hidden="true"><i></i><i></i><i></i></div>
```

## Dialog, Menu

<img src="images/c-overlay.png" alt="확인 대화상자, 메뉴, 토스트" width="640">

```html
<button class="dc-btn dc-btn--secondary" data-dc-open="#confirm">삭제</button>
<dialog class="dc-dialog" id="confirm" aria-labelledby="confirm-title">
  <h3 id="confirm-title">머신을 삭제할까요?</h3>
  <p>되돌릴 수 없어요.</p>
  <div class="dc-row dc-row--end">
    <button class="dc-btn dc-btn--ghost" data-dc-close autofocus>취소</button>
    <button class="dc-btn dc-btn--danger">삭제</button>
  </div>
</dialog>

<button class="dc-btn dc-btn--secondary" popovertarget="menu">메뉴</button>
<div class="dc-menu" id="menu" popover><button>편집</button><hr><button>삭제</button></div>
```

## Segmented, Tabs, Pagination, Breadcrumb

<img src="images/c-nav.png" alt="탭, 페이지네이션, 코드 블록" width="640">

```html
<div class="dc-segmented" role="group" aria-label="기간" data-dc-toggle-group>
  <button aria-pressed="true">24h</button><button aria-pressed="false">7d</button>
</div>
<div class="dc-tabs" role="group" aria-label="필터" data-dc-toggle-group>…</div>
<nav class="dc-pager" aria-label="페이지"><button disabled>이전</button><button aria-current="page">1</button><button>다음</button></nav>
<nav class="dc-crumb" aria-label="현재 위치"><a href="/">Cloud</a><a href="/m" aria-current="page">머신</a></nav>
```

`href="#todo"`는 템플릿에서 아직 연결하지 않은 자리다. 서비스에서 실제 주소로 바꾼다.

선택이 바뀌면 그룹에서 `dc-change` 이벤트가 난다 (`event.detail.button`).

## Code, Kbd, 복사

```html
<pre class="dc-code"><code id="cmd">ssh admin@host</code></pre>
<button class="dc-btn dc-btn--ghost dc-btn--sm" data-dc-copy="#cmd">복사</button>
<kbd>Ctrl K</kbd>
```

## 배치

`dc-grid` + `--2` `--3` `--4` `--2-1`, `dc-row` + `--end` `--between`, `dc-stack`, `dc-muted`, `dc-mono`, `dc-sr`(화면낭독 전용).

## JS 속성

| 속성 | 동작 |
|---|---|
| `data-dc-theme-toggle` | Light/Dark 전환, 선택 저장 |
| `data-dc-toggle-group` | 자식 버튼 중 하나만 눌림 |
| `data-dc-tip="제목\|줄1"` | 툴팁 |
| `data-dc-copy="선택자"` | 대상의 글자 복사, 말풍선으로 알림 (`data-dc-copied`: 문구) |
| `data-dc-open="선택자"`, `data-dc-close` | 대화상자 열기·닫기 |
| `data-dc-retry` | 누르면 로딩 상태 (`data-dc-busy-label`: 화면낭독 문구) |
| `form[data-dc-busy]` | 제출하면 누른 버튼이 로딩 상태 |
| `.dc-search` 안의 입력창 | Ctrl K(⌘ K)로 이동 |
| `.dc-menu` 항목 | 누르거나 스크롤하면 메뉴가 닫힘 |
| `canvas.dc-plexus` | 네트워크 배경. 부모는 `position: relative`여야 한다 (`dc-frame`, `dc-login__aside`) |
