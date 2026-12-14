# ------------------------------------------------------------------
# File        : Dockerfile
# Description : design.itdice.net 정적 서버. 커밋된 dist/를 이미지에 담는다 (서버에서 빌드 스크립트를 돌리지 않는다)
#               파일을 이미지에 복사하므로 NAS에서 bind mount ACL을 줄 필요가 없다.
# Created     : 2026-12-08
# Last Updated: 2026-12-11
# ------------------------------------------------------------------
FROM nginx:1.31.10-alpine

COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY dist /usr/share/nginx/html/dist
COPY templates /usr/share/nginx/html/templates
COPY docs /usr/share/nginx/html/docs
COPY releases /usr/share/nginx/html/releases
COPY AGENTS.md llms.txt README.md /usr/share/nginx/html/
# 소개 사이트는 루트(/)에 둔다. 페이지의 ../dist/ 같은 상대 경로는 루트에서도 /dist/로 풀린다
COPY site /usr/share/nginx/html/

# 빌드한 곳의 파일 권한(Synology ACL 등)과 상관없이 non-root가 읽을 수 있게 한다
RUN chmod -R a+rX /usr/share/nginx/html /etc/nginx/conf.d
