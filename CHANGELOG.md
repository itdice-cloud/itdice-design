<!--
File        : CHANGELOG.md
Description : 버전별 변경 내역
Created     : 2026-12-08
Last Updated: 2026-12-19
-->
# 변경 내역

## 1.2.0

원격 뷰어(몰입형)와 상단 메뉴 규칙을 정리했다. 1.1.x와 호환된다.

- **작업 영역** `ids-stage`: 도구줄과 원격 화면을 묶는다. 평소에는 상단바 아래의 창을 가득 채운다.
- **몰입형(창 가득)** `data-ids-immersive-toggle`, `IDS.setImmersive()`, `ids-immersive-change` 이벤트. 상단바·레일·경로·하단을 숨기고 도구줄과 화면만 브라우저에 가득 채운다. 같은 서비스는 같은 상단바를 쓴다는 규칙의 예외다.
- 전체 화면의 대상은 `ids-viewer`가 아니라 `ids-stage`를 쓴다(도구줄이 사라지지 않는다). 도구줄 버튼의 `aria-pressed="true"` 모양 추가.
- 아이콘 `window` 추가.
- 전체 화면에서도 `IDS.toast()` 알림이 보이도록, 알림 영역이 전체 화면 요소 안으로 따라간다.
- **규칙 변경(문서)**: 상단 GNB는 서비스 사이 이동이 아니라 **그 서비스 안의 화면 이동**이다. 다른 서비스로 가는 링크는 예외로만 둔다. 뷰어 화면에는 하단을 넣지 않는다.

## 1.1.1

이름 규칙 정리. 화면과 동작은 같다.

- CSS 레이어 이름을 `dc.*`에서 `ids.*`로 바꿨다(`ids.reset`, `ids.tokens`, `ids.base`, `ids.components`, `ids.utilities`). 서비스 CSS가 이 레이어 이름을 직접 쓰고 있었다면 맞춰서 바꾼다.
- 문서 추가: `docs/adoption.md`(서비스 적용 가이드)

## 1.1.0

새 요소를 추가했다. 1.0.0과 호환된다.

- **Toast API** `IDS.toast()`, **확인 대화상자** `IDS.confirm()`
- **패널 탭** (`role="tablist"`, 화살표·Home·End, `#해시` 열기)
- **Field 확장**: 필수 표시, 입력 그룹(접두·접미·버튼), 숫자 스테퍼, 비밀번호 보기, 파일 선택(끌어다 놓기), 글자 수, 필드 묶음
- **상태 점**(`ids-status`), **진행 바**, **단계 표시**
- **Drawer**
- **Table 확장**: 정렬, 행 선택과 선택 바, 고정 헤더
- **도구줄**, **원격 화면 프레임**, 전체 화면 전환
- 아이콘 13개 추가(eye, eye-off, upload, download, maximize, minimize, clipboard, keyboard, chevron-up, sort, minus, lock, server)
- 예시 화면: 머신 목록, 머신 상세, 원격 뷰어. 로그인에 비밀번호 보기와 필수 표시
- `dist/error/`의 페이지는 새 CSS와 JS를 함께 담아 커졌다. 모양은 같다.

## 1.0.0

- 첫 버전. Soft Console 디자인.
- 토큰, 컴포넌트 CSS(`ids-`), `itdice-design.js`(`IDS`: 테마, 차트, 대화상자, 메뉴, plexus), Tailwind v4 프리셋.
- 이름은 itdice-design-system(IDS)으로 통일한다: 클래스 `ids-`, 변수 `--ids-`, 전역 `IDS`.
- 로고, favicon, Pretendard·Hack 글꼴.
- 템플릿: 앱 셸, 로그인, 오류, 소개. 한/영 단독 오류 페이지.
- 소개 사이트(`site/`): 대문, 요소, 예시.

2026-12-19: 어디에도 쓰이기 전에 이름 규칙을 정해 1.0.0을 같은 번호로 다시 만들었다. 처음 낸 1.0.0은 접두사가 `dc-`, 전역이 `ITDice`, 파일이 `itdice.css`였다.
