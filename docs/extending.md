<!--
File        : docs/extending.md
Description : 리소스 추가, 릴리스, 배포
Created     : 2026-12-08
Last Updated: 2026-12-19
-->
# 새 리소스 추가, 릴리스, 배포

서비스에서 새 컴포넌트가 필요하면 서비스 안에 만들지 않고 여기에 추가한 뒤 가져다 쓴다.

## 추가 절차

```mermaid
flowchart LR
  a["src · tokens 수정"] --> b["templates · docs에 예시"] --> c["build.py"] --> d["make-screenshots.py"] --> e["확인"] --> f["커밋"]
```

1. `src/css/components/`의 알맞은 파일에 `ids-` 클래스를 쓴다. 새 파일이면 `scripts/build.py`의 `COMPONENTS`에 이름을 넣는다.
2. 색·간격·모서리는 토큰만 쓴다. 새 값이 필요하면 `tokens/tokens.json`에 먼저 추가한다.
3. 아이콘은 `scripts/build.py`의 `ICONS`에 24×24 path로 추가한다.
4. `site/components.html`에 예시를, `docs/components.md`에 마크업을 넣는다.
5. `python3 scripts/build.py`, 이어서 `python3 scripts/make-screenshots.py` (Chrome, Pillow 필요)
6. Light/Dark, 360px와 데스크톱, 키보드 조작을 확인한다.
7. `dist/`와 `docs/images/`까지 함께 커밋한다.

## 버전

`package.json`의 `version`.

| 올리는 자리 | 언제 |
|---|---|
| patch | 모양 수정, 버그 |
| minor | 클래스·토큰 추가 |
| major | 클래스·토큰 삭제나 이름 변경, 마크업 변경 → 경로가 `/v2/`가 된다 (`nginx.conf`에 위치 추가) |

## 릴리스

```sh
python3 scripts/release.py prepare <버전>   # package.json, compose.yaml 태그, dist/, releases/<버전>/
```

명령이 끝나면 다음 순서(CHANGELOG, 커밋, 검사, 태그)를 알려준다. 배포 전 검사는 `python3 scripts/release.py check`.

## 배포 (design.itdice.net)

Universal Gateway 연결 규칙을 따른다. 서버 작업 전에 확인을 받는다.

```sh
git pull
docker compose up -d --build
```

확인:

```sh
GATEWAY_IP=   # 게이트웨이(Traefik)의 LAN IP. universal-gateway 문서를 본다
curl -s --resolve design.itdice.net:443:$GATEWAY_IP -D- -o /dev/null https://design.itdice.net/v1/itdice-design.css
curl -s --resolve design.itdice.net:443:$GATEWAY_IP -D- -o /dev/null -H 'Origin: https://remote.itdice.net' \
  https://design.itdice.net/v1/fonts/hack/hack-regular-subset.woff2    # access-control-allow-origin 확인
```

`design.itdice.net`은 게이트웨이 가이드의 "이미 쓰고 있는 호스트" 표에 등록돼 있다.

### 사이트와 오류 화면

- `site/`의 파일은 컨테이너의 루트(`/`)에 놓인다. 페이지의 `../dist/`는 루트에서도 `/dist/`로 풀리므로 저장소에서 열어도(`/site/`), 배포 후에도 같은 마크업이 동작한다.
- 없는 주소, 폴더, 허용되지 않는 메서드는 nginx 기본 화면 대신 `dist/error/`의 공통 오류 페이지로 응답한다 (`nginx.conf`의 `error_page`). 언어는 `Accept-Language`, 확인은 `?lang=ko|en`.
- 게이트웨이의 `error-pages-gateway` 미들웨어는 502~504만 바꾼다. 앱이 보낸 4xx를 바꾸면 JSON 응답이 깨지므로 정적 서비스는 이렇게 자기 nginx에서 처리한다.

## 로고나 favicon을 바꿀 때

`python3 scripts/make-assets.py` (Pillow 필요) → `python3 scripts/build.py`.
