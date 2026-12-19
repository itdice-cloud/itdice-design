#!/usr/bin/env python3
# ------------------------------------------------------------------
# File        : scripts/make-screenshots.py
# Description : 문서에 넣는 이미지(docs/images/)를 실제 dist/와 templates/에서 찍는다.
#               디자인이 바뀌면 build.py 다음에 실행하고 결과를 커밋한다.
#               필요: google-chrome(또는 chromium), Pillow
#               사용법: python3 scripts/make-screenshots.py [이름…]
# Created     : 2026-12-08
# Last Updated: 2026-12-19
# ------------------------------------------------------------------
import functools
import http.server
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from urllib.parse import parse_qs, urlsplit

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images"
CHROME = next(filter(None, (shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser"))), None)

PAGES = {}  # /_shot/<이름> 으로 서빙하는 임시 페이지


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


# ---------------------------------------------------------------- server
ANATOMY = """<style>
/* 긴 캡처에서는 레일의 100dvh 높이가 화면을 늘리므로 푼다 */
.ids-side{position:static!important;height:auto!important;contain:none!important}
.an.below b{top:auto;bottom:-11px}
.an{position:absolute;z-index:200;border:2px dashed #e0447a;border-radius:10px;pointer-events:none}
.an b{position:absolute;left:-2px;top:-11px;background:#e0447a;color:#fff;font:700 11px/18px var(--ids-font-mono);padding:0 7px;border-radius:9px;white-space:nowrap}
</style><script>addEventListener("load",function(){
[[".ids-brand","ids-brand"],[".ids-gnb","ids-gnb"],[".ids-topbar__end","ids-topbar__end"],[".ids-side","ids-side"],[".ids-crumb","ids-crumb"],
[".ids-pagehead","ids-pagehead"],[".ids-grid--4","ids-grid--4 · ids-stat"],[".ids-grid--2-1","ids-grid--2-1"],[".ids-footer","ids-footer"]].forEach(function(p){
var e=document.querySelector(p[0]);if(!e)return;var r=e.getBoundingClientRect(),d=document.createElement("div"),pad=p[0]===".ids-side"||p[0]===".ids-footer"?-4:3;
d.className=r.top<40?"an below":"an";d.style.cssText="left:"+(r.left+scrollX-pad)+"px;top:"+(r.top+scrollY-pad)+"px;width:"+(r.width+pad*2)+"px;height:"+(r.height+pad*2)+"px";
var b=document.createElement("b");b.textContent=p[1];d.appendChild(b);document.body.appendChild(d)})});</script>"""

MEASURE = """<script>addEventListener("load",function(){document.fonts.ready.then(function(){setTimeout(function(){
document.documentElement.dataset.h=Math.ceil(document.body.getBoundingClientRect().height)},150)})});</script>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        url = urlsplit(self.path)
        query = parse_qs(url.query, keep_blank_values=True)
        if url.path.startswith("/_shot/"):
            body = PAGES[url.path.removeprefix("/_shot/")]
        elif url.path.endswith(".html") and query:
            body = read(url.path.lstrip("/"))
        else:
            return super().do_GET()
        if "theme" in query:
            body = body.replace("<html ", f'<html data-theme="{query["theme"][0]}" ', 1)
        extra = (ANATOMY if "anatomy" in query else "") + (MEASURE if "measure" in query else "")
        body = body.replace("</body>", extra + "</body>")
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


# ---------------------------------------------------------------- capture
def chrome(profile, width, height, *args):
    return subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-prefers-reduced-motion",
         f"--user-data-dir={profile}", f"--window-size={width},{height}", "--virtual-time-budget=6000", *args],
        capture_output=True, text=True, timeout=120, check=True).stdout


def capture(base, tmp, name, path, width, height=None, scale=1.0):
    join = "&" if "?" in path else "?"
    profile = f"{tmp}/{name}"
    if height is None:  # 문서 높이를 먼저 잰다
        dom = chrome(profile, max(width, 500), 900, "--dump-dom", f"{base}{path}{join}measure=1")
        height = int(re.search(r'data-h="(\d+)"', dom).group(1))
    target = OUT / f"{name}.png"
    chrome(profile, width, height, f"--force-device-scale-factor={scale}", f"--screenshot={target}", f"{base}{path}")
    # UI 화면은 색 수가 적어 256색으로 줄여도 차이가 거의 없다
    Image.open(target).convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(target, optimize=True)
    print(f"  {name}.png  {width}x{height}")


# ---------------------------------------------------------------- specimen pages
def specimen(body, width, script="", style=""):
    return f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><link rel="stylesheet" href="/dist/itdice-design.css"><script src="/dist/itdice-design.js"></script>
<style>html{{scrollbar-gutter:auto}} body{{width:{width}px;padding:20px;display:flex;flex-direction:column;gap:16px}}
.label{{font:12px var(--ids-font-mono);color:var(--ids-color-muted)}} {style}</style></head>
<body>{body}{f'<script>{script}</script>' if script else ''}</body></html>"""


def card(title):
    """site/components.html의 카드를 그대로 가져온다 (이미지와 실제 마크업이 어긋나지 않게)"""
    source = read("site/components.html")
    start = re.search(rf'<section class="ids-card"[^>]*><header class="ids-card__head"><h2>{re.escape(title)}</h2>', source).start()
    return source[start:source.index("</section>", start) + len("</section>")]


def icon(name):
    return f'<i class="ids-icon ids-icon--{name}"></i>'


def logo(kind, height, extra=""):
    return f'<span class="ids-logo ids-logo--{kind}" style="height:{height}px;{extra}"></span>'


def build_pages():
    tokens = json.loads(read("tokens/tokens.json"))
    chart_script = re.search(r"</footer>\n<script>\n(IDS\.lineChart.*?\n\}\);\nIDS\.columnChart.*?\n)", read("site/components.html"), re.S).group(1)

    two = ".two{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}"
    PAGES["c-button"] = specimen(card("Button"), 620)
    PAGES["c-field"] = specimen(card("Field"), 620)
    PAGES["c-feedback"] = specimen(f'<div class="two">{card("Badge · Alert")}{card("Empty · Loading")}</div>', 900, style=two)
    PAGES["c-nav"] = specimen(card("Tabs · Pagination · Code"), 620)
    PAGES["c-chart"] = specimen(card("Chart"), 900, chart_script)
    PAGES["c-icons"] = specimen(card("Icon"), 900)

    stat = "".join(
        f'<article class="ids-card ids-stat"><header><span>{t}</span><span class="ids-iconbox">{icon(i)}</span></header><strong>{v}</strong><p class="ids-delta {c}">{d}</p></article>'
        for t, v, d, i, c in [("요청 수", "128.4K", "+8.2% 어제 대비", "route", "ids-delta--up"),
                              ("p95 응답", "182<small>ms</small>", "+24ms 어제 대비", "globe", "ids-delta--down")])
    items = "".join(f'<li><span class="ids-iconbox">{icon(i)}</span><div><b>{t}</b><span>{s}</span></div><time>{w}</time></li>'
                    for i, t, s, w in [("user", "workstation-01에 접속", "RDP · 192.0.2.101", "14:32"), ("power", "lab-mini 절전 전환", "자동 정책", "13:05")])
    PAGES["c-card"] = specimen(f'<div class="two">{stat}</div><section class="ids-card"><header class="ids-card__head"><h2>최근 활동</h2><button class="ids-btn ids-btn--ghost ids-btn--sm">전체 보기</button></header><ul class="ids-list">{items}</ul></section>', 620, style=two)

    shell = read("templates/app-shell.html")
    table = shell[shell.index('<div class="ids-scroll">'):shell.index('<div class="ids-menu" id="row-menu"')]
    PAGES["c-table"] = specimen(f'<section class="ids-card"><header class="ids-card__head"><h2>머신</h2></header>{table}</section>', 900)

    PAGES["c-overlay"] = specimen(
        '<div class="two"><div class="ids-dialog"><h3>머신을 삭제할까요?</h3><p><code>lab-mini</code>의 설정과 접속 기록이 지워져요. 되돌릴 수 없어요.</p>'
        '<div class="ids-row ids-row--end"><button class="ids-btn ids-btn--ghost">취소</button><button class="ids-btn ids-btn--danger">삭제</button></div></div>'
        f'<div class="ids-stack"><div class="ids-menu" style="position:static"><button>{icon("edit")}편집</button><button>{icon("copy")}복제</button><hr><button>{icon("trash")}삭제</button></div></div></div>'
        '<div class="ids-toast" role="status"><span class="ids-badge ids-badge--ok">완료</span>설정을 저장했어요<button class="ids-btn ids-btn--ghost ids-btn--sm">되돌리기</button></div>',
        720, style=two)


    # ---- 1.1.0에서 추가한 요소
    PAGES["c-tabs"] = specimen(card("Tabs (패널)"), 660)
    PAGES["c-field-more"] = specimen(card("Field 확장"), 660)
    PAGES["c-status"] = specimen(card("Status · Progress · Steps"), 900)
    PAGES["c-toolbar"] = specimen(card("Toolbar · Viewer"), 900)
    toasts = "".join(
        f'<div class="ids-toast ids-toast--{t}"><span class="ids-badge ids-badge--{t}">{lb}</span><span class="ids-toast__msg">{msg}</span><button class="ids-btn ids-btn--ghost ids-btn--icon ids-btn--sm" aria-label="닫기">{icon("close")}</button></div>'
        for t, lb, msg in [("ok", "완료", "설정을 저장했어요"), ("info", "알림", "새 버전이 있어요"), ("warn", "주의", "디스크가 90%를 넘었어요"), ("err", "실패", "접속할 수 없어요. 잠시 후 다시 시도해 주세요.")])
    PAGES["c-toast"] = specimen(
        f'<div class="two"><div class="ids-stack" style="align-items:flex-start">{toasts}'
        '<div class="ids-toast ids-toast--info"><span class="ids-badge ids-badge--info">삭제</span><span class="ids-toast__msg">머신을 삭제했어요</span><button class="ids-btn ids-btn--ghost ids-btn--sm">되돌리기</button></div></div>'
        '<div class="ids-dialog"><h3>lab-mini를 삭제할까요?</h3><p>설정과 접속 기록이 지워져요. 되돌릴 수 없어요.</p>'
        '<div class="ids-row ids-row--end"><button class="ids-btn ids-btn--ghost">취소</button><button class="ids-btn ids-btn--danger">삭제</button></div></div></div>', 900, style=two)
    machines = read("templates/machines.html")
    drawer = machines[machines.index('<dialog class="ids-drawer" id="add-drawer"'):machines.index("</dialog>", machines.index('id="add-drawer"')) + len("</dialog>")]
    drawer = drawer.replace('<dialog class="ids-drawer" id="add-drawer"', '<dialog open class="ids-drawer" style="position:static;width:100%;height:auto;max-height:none;animation:none;border:1px solid var(--ids-color-line);border-radius:var(--ids-radius-md)"', 1)
    PAGES["c-drawer"] = specimen(f'<div style="width:480px">{drawer}</div>', 520)
    more = card("Table 확장")
    PAGES["c-table-more"] = specimen(more, 900, script='var b=document.querySelectorAll("[data-ids-select]");b[0].click();b[2].click();', style="body{padding-bottom:96px}")

    # 로고
    tile = "display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;height:150px"
    PAGES["logo"] = specimen(
        '<div class="three">'
        f'<div class="ids-card" style="{tile}">{logo("full", 34)}<span class="label">가로형 ids-logo--full</span></div>'
        f'<div class="ids-card" style="{tile}">{logo("mark", 46)}<span class="label">심볼 ids-logo--mark</span></div>'
        f'<div class="ids-card" style="{tile}">{logo("word", 30)}<span class="label">워드마크 ids-logo--word</span></div>'
        f'<div class="ids-card" style="{tile};background:var(--ids-color-fg);color:var(--ids-color-surface)">{logo("full", 34)}<span class="label" style="color:inherit;opacity:.7">반전</span></div>'
        f'<div class="ids-card" style="{tile}"><span class="ids-brand">{logo("full", 18)}<span class="ids-brand__svc">Gateway</span></span><span class="label">서비스 이름 ids-brand</span></div>'
        f'<div class="ids-card" style="{tile}"><span class="ids-row" style="align-items:flex-end;gap:16px">'
        + "".join(f'<img src="/dist/favicon/favicon.svg" width="{s}" height="{s}" alt="">' for s in (16, 32, 48, 72))
        + '</span><span class="label">favicon</span></div></div>',
        900, style=".three{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}")

    # 색: 같은 토큰을 Light/Dark로 나란히
    names = [k for k in tokens["color"] if not k.startswith("$") and k not in ("accent", "on-accent", "chart-1")]

    def palette(theme):
        cells = "".join(f'<div class="sw"><i style="background:var(--ids-color-{n})"></i><code>{n}</code></div>' for n in names)
        return f'<div class="panel" style="color-scheme:{theme}"><b>{theme.title()}</b><div class="grid">{cells}</div></div>'
    PAGES["colors"] = specimen(
        f'<div class="two">{palette("light")}{palette("dark")}</div>', 900,
        style=two + ".panel{background:var(--ids-color-bg);color:var(--ids-color-fg);border:1px solid var(--ids-color-line-strong);border-radius:22px;padding:18px}"
        ".grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:12px}.sw i{display:block;height:46px;border-radius:12px;border:1px solid var(--ids-color-line-strong);margin-bottom:4px}.sw code{font-size:11px}")

    sizes = [(k, v["$value"], v.get("$description", "")) for k, v in tokens["text"].items() if not k.startswith("$")]
    scale = "".join(f'<div class="row"><code class="label">text-{k} · {v}</code><span style="font-size:var(--ids-text-{k});font-weight:{700 if k in ("xl", "2xl", "3xl") else 400}">{d or "본문"} Aa 123</span></div>' for k, v, d in reversed(sizes))
    PAGES["typography"] = specimen(
        '<div class="two"><section class="ids-card"><header class="ids-card__head"><h2>Pretendard</h2><span class="label">UI · 본문</span></header>' + scale + "</section>"
        '<section class="ids-card"><header class="ids-card__head"><h2>Hack</h2><span class="label">코드 · 수치 · 단축키</span></header>'
        '<p class="ids-mono" style="font-size:34px;font-weight:700">0O1lI {}[]</p><p class="ids-mono">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 =&gt; != &lt;= #$%&amp;*</p>'
        '<pre class="ids-code"><code><span class="c"># 깨우고 접속</span>\nwakeonlan 00:00:5E:00:53:01\nssh admin@192.0.2.11</code></pre><p><kbd>Ctrl</kbd> <kbd>K</kbd></p></section></div>',
        900, style=two + ".row{display:flex;align-items:baseline;gap:14px;white-space:nowrap}.row code{width:104px;flex:none}")

    radii = "".join(f'<div class="cell"><i style="border-radius:var(--ids-radius-{k})"></i><code class="label">radius-{k}<br>{v["$value"]}</code></div>'
                    for k, v in tokens["radius"].items() if not k.startswith("$"))
    shadows = "".join(f'<div class="cell"><i style="border-radius:var(--ids-radius-md);box-shadow:var(--ids-shadow-{k})"></i><code class="label">shadow-{k}</code></div>' for k in ("card", "overlay"))
    PAGES["shape"] = specimen(f'<section class="ids-card"><div class="line">{radii}{shadows}</div></section>', 900,
                              style=".line{display:flex;gap:22px;justify-content:space-between;padding:6px 4px}.cell{display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}.cell i{width:92px;height:68px;background:var(--ids-color-surface);border:1px solid var(--ids-color-line-strong)}")

    foot = shell[shell.index('<footer class="ids-footer">'):shell.index("</footer>") + len("</footer>")]
    PAGES["footer"] = specimen(f'<div class="ids-frame">{foot}</div>', 900)

    # 모바일 3화면
    frames = "".join(f'<iframe src="/templates/{p}.html"></iframe>' for p in ("app-shell", "login", "error"))
    PAGES["mobile"] = specimen(f'<div class="phones">{frames}</div>', 1230,
                               style=".phones{display:flex;gap:30px}iframe{width:370px;height:760px;flex:none;border:1px solid var(--ids-color-line-strong);border-radius:28px;background:var(--ids-color-bg)}")


# (이름, 경로, 폭, 높이(None=자동), 배율)
SHOTS = [
    ("hero-light", "/templates/app-shell.html?theme=light", 1440, 900, 1.0),
    ("hero-dark", "/templates/app-shell.html?theme=dark", 1440, 900, 1.0),
    ("anatomy", "/templates/app-shell.html?anatomy=1", 1280, None, 1.0),
    ("screen-login", "/templates/login.html", 1200, 780, 0.8),
    ("screen-error", "/templates/error.html", 1200, 780, 0.8),
    ("screen-error-dark", "/templates/error.html?theme=dark", 1200, 780, 0.8),
    ("screen-landing", "/templates/landing.html", 1200, 900, 0.8),
    ("mobile", "/_shot/mobile", 1270, None, 0.75),
    ("tablet", "/templates/app-shell.html", 900, 760, 1.0),
    ("logo", "/_shot/logo", 940, None, 1.5),
    ("footer", "/_shot/footer", 940, None, 1.5),
    ("colors", "/_shot/colors", 940, None, 1.5),
    ("typography", "/_shot/typography", 940, None, 1.5),
    ("shape", "/_shot/shape", 940, None, 1.5),
    ("c-button", "/_shot/c-button", 660, None, 1.5),
    ("c-card", "/_shot/c-card", 660, None, 1.5),
    ("c-field", "/_shot/c-field", 660, None, 1.5),
    ("c-table", "/_shot/c-table", 940, None, 1.5),
    ("c-chart", "/_shot/c-chart", 940, None, 1.5),
    ("c-feedback", "/_shot/c-feedback", 940, None, 1.5),
    ("c-overlay", "/_shot/c-overlay", 760, None, 1.5),
    ("c-nav", "/_shot/c-nav", 660, None, 1.5),
    ("c-icons", "/_shot/c-icons", 940, None, 1.5),
    ("c-toast", "/_shot/c-toast", 940, None, 1.5),
    ("c-tabs", "/_shot/c-tabs", 700, None, 1.5),
    ("c-field-more", "/_shot/c-field-more", 700, None, 1.5),
    ("c-status", "/_shot/c-status", 940, None, 1.5),
    ("c-drawer", "/_shot/c-drawer", 560, None, 1.5),
    ("c-table-more", "/_shot/c-table-more", 940, None, 1.5),
    ("c-toolbar", "/_shot/c-toolbar", 940, None, 1.5),
    ("screen-machines", "/templates/machines.html?state=connecting", 1280, 880, 0.8),
    ("screen-machine-detail", "/templates/machine-detail.html", 1280, 880, 0.8),
    ("screen-viewer", "/templates/viewer.html", 1280, 780, 0.8),
]


def main():
    if not CHROME:
        raise SystemExit("google-chrome 또는 chromium이 필요하다")
    OUT.mkdir(parents=True, exist_ok=True)
    build_pages()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    wanted = sys.argv[1:]
    with tempfile.TemporaryDirectory() as tmp:
        for name, path, width, height, scale in SHOTS:
            if not wanted or name in wanted:
                capture(base, tmp, name, path, width, height, scale)
    server.shutdown()


if __name__ == "__main__":
    main()
