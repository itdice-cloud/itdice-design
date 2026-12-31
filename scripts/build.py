#!/usr/bin/env python3
# ------------------------------------------------------------------
# File        : scripts/build.py
# Description : tokens/ + src/ + assets/ + vendor/ → dist/
#               dist/는 커밋한다 (소비하는 쪽은 빌드가 필요 없다). 표준 라이브러리만 사용.
#               docs/tokens.md도 함께 만든다.
#               사용법: python3 scripts/build.py            dist/ 갱신
#                       python3 scripts/build.py --release  releases/<버전>/ 고정본 추가
# Created     : 2026-12-08
# Last Updated: 2026-12-19
# ------------------------------------------------------------------
import base64
import html
import json
import pathlib
import re
import shutil
import sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SRC = ROOT / "src"
ASSETS = ROOT / "assets"
VERSION = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
MAJOR = VERSION.split(".")[0]
BANNER = f"/*! itdice-design v{VERSION} | 생성 파일: scripts/build.py. 직접 고치지 않는다 */\n"

COMPONENTS = ["button", "card", "field", "data", "feedback", "nav", "screens"]

# 24x24, stroke 1.6. 새 아이콘은 여기에 추가한다 (같은 격자와 굵기)
ICONS = {
    "grid": "M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z",
    "monitor": "M3 5h18v11H3zM9 20h6M12 16v4",
    "route": "M6 16a2 2 0 1 0 0 4 2 2 0 1 0 0-4M18 4a2 2 0 1 0 0 4 2 2 0 1 0 0-4M8 18h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7",
    "globe": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18",
    "user": "M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8M4 21c0-4 4-6 8-6s8 2 8 6",
    "log": "M5 4h14v16H5zM8 8h8M8 12h8M8 16h5",
    "gear": "M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.2 2.2M16.2 16.2l2.2 2.2M5.6 18.4l2.2-2.2M16.2 7.8l2.2-2.2",
    "help": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .9-1 1.7M12 17v.1",
    "search": "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14M20 20l-4-4",
    "theme": "M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16M12 4v16M12 8h5M12 12h8M12 16h5",
    "plus": "M12 5v14M5 12h14",
    "power": "M12 3v8M7 6.5a8 8 0 1 0 10 0",
    "more": "M4 12a1 1 0 1 0 2 0 1 1 0 1 0-2 0M11 12a1 1 0 1 0 2 0 1 1 0 1 0-2 0M18 12a1 1 0 1 0 2 0 1 1 0 1 0-2 0",
    "retry": "M20 12a8 8 0 1 1-2.34-5.66M20 4v5h-5",
    "home": "M3 11.5 12 4l9 7.5M5 10v10h14V10",
    "key": "M8 11a4 4 0 1 0 0 8 4 4 0 0 0 0-8M11 12l9-9M16 7l3 3",
    "close": "M6 6l12 12M18 6 6 18",
    "check": "M4 12.5 9.5 18 20 6.5",
    "chevron-down": "M6 9l6 6 6-6",
    "chevron-right": "M9 6l6 6-6 6",
    "edit": "M4 20h4L19 9l-4-4L4 16zM13 7l4 4",
    "trash": "M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5",
    "external": "M14 4h6v6M20 4l-9 9M18 14v6H4V6h6",
    "warning": "M12 4 2.5 20h19zM12 10v4M12 17v.1",
    "info": "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M12 11v6M12 7v.1",
    "copy": "M9 9h11v11H9zM5 15H4V4h11v1",
    "eye": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6",
    "eye-off": "M3 3l18 18M10.6 6.2A9.8 9.8 0 0 1 12 6c6 0 10 6 10 6a17 17 0 0 1-3.2 3.7M6.6 6.7C3.9 8.4 2 12 2 12s4 7 10 7c1.6 0 3-.4 4.3-1M9.9 9.9a3 3 0 0 0 4.2 4.2",
    "upload": "M12 16V4M7 9l5-5 5 5M4 20h16",
    "download": "M12 4v12M7 11l5 5 5-5M4 20h16",
    "maximize": "M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5",
    "minimize": "M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5",
    "window": "M3 5h18v14H3zM3 9h18",
    "toolbar-hide": "M4 4h16v5H4zM12 20v-7M9 16l3-3 3 3",
    "clipboard": "M9 4h6v3H9zM7 5.5H5v15h14v-15h-2M8 12h8M8 16h5",
    "keyboard": "M3 6h18v12H3zM7 10h.01M11 10h.01M15 10h.01M7 14h10",
    "chevron-up": "M6 15l6-6 6 6",
    "sort": "M8 9l4-4 4 4M8 15l4 4 4-4",
    "minus": "M5 12h14",
    "lock": "M6 11h12v9H6zM8 11V8a4 4 0 0 1 8 0v3",
    "server": "M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01",
}
LOGOS = {"full": ("itdice-horizontal.svg", 18), "mark": ("itdice-symbol.svg", 28), "word": ("itdice-wordmark.svg", 20)}

# 에러 문구(ERROR_UI, ERRORS)의 기준은 이 파일이다. universal-gateway는 dist/error/를 복사해서 쓴다.
# dist/error/의 경로·파일명·구조를 바꾸면 게이트웨이의 복사 절차에 영향이 있으니 알린다.
ERROR_UI = {
    "en": {"retry": "Try again", "retrying": "Retrying…", "home": "Go to IT DICE", "url": "URL", "time": "Time", "error": "Error"},
    "ko": {"retry": "다시 시도", "retrying": "다시 시도하는 중…", "home": "IT DICE 홈", "url": "URL", "time": "시각", "error": "오류"},
}
ERRORS = {  # 코드: (영어 제목, 영어 설명, 한국어 제목, 한국어 설명)
    "400": ("Bad request", "The request couldn't be understood. Check the address and try again.", "잘못된 요청이에요", "요청을 이해할 수 없어요. 주소를 확인하고 다시 시도해 주세요."),
    "401": ("Sign-in required", "You need to sign in to view this page.", "로그인이 필요해요", "이 페이지를 보려면 먼저 로그인해야 해요."),
    "403": ("Access denied", "You don't have permission to view this page from where you are.", "접근할 수 없어요", "지금 계신 곳에서는 이 페이지를 볼 권한이 없어요."),
    "404": ("Page not found", "The page you're looking for doesn't exist or has been moved.", "페이지를 찾을 수 없어요", "찾으시는 페이지가 없거나 다른 곳으로 옮겨졌어요."),
    "405": ("Method not allowed", "This page doesn't accept that kind of request.", "허용되지 않은 요청이에요", "이 페이지는 해당 방식의 요청을 받지 않아요."),
    "408": ("Request timed out", "The server waited too long for your request. Please try again.", "요청 시간이 초과됐어요", "서버가 요청을 너무 오래 기다렸어요. 다시 시도해 주세요."),
    "413": ("Upload too large", "The file or request is larger than this service allows.", "업로드 용량을 초과했어요", "파일이나 요청이 이 서비스에서 허용하는 크기보다 커요."),
    "429": ("Too many requests", "You're going a little fast. Wait a moment and try again.", "요청이 너무 많아요", "조금 빠르게 요청하고 있어요. 잠시 후 다시 시도해 주세요."),
    "500": ("Something went wrong", "An unexpected error occurred on our side.", "문제가 발생했어요", "서버에서 예상하지 못한 오류가 발생했어요."),
    "502": ("Service unreachable", "The gateway couldn't get a valid response from the service.", "서비스에 연결할 수 없어요", "게이트웨이가 서비스로부터 올바른 응답을 받지 못했어요."),
    "503": ("Temporarily unavailable", "The service is under maintenance or overloaded. Please try again soon.", "잠시 사용할 수 없어요", "점검 중이거나 사용량이 많아요. 잠시 후 다시 시도해 주세요."),
    "504": ("Service timed out", "The service took too long to respond.", "서비스 응답이 늦어요", "서비스가 제시간에 응답하지 않았어요."),
    "default": ("Something went wrong", "An error occurred while handling your request.", "문제가 발생했어요", "요청을 처리하는 중 오류가 발생했어요."),
}


# ---------------------------------------------------------------- tokens
def flatten(node, path=(), inherited=None):
    kind = node.get("$type", inherited)
    if "$value" in node:
        yield path, kind, node
        return
    for key, child in node.items():
        if not key.startswith("$"):
            yield from flatten(child, path + (key,), kind)


def load_tokens():
    tree = json.loads((ROOT / "tokens/tokens.json").read_text(encoding="utf-8"))
    return {path: (kind, node) for path, kind, node in flatten(tree)}


def css_name(path):
    return "--ids-" + "-".join(path)


def css_value(tokens, kind, value):
    if kind == "fontFamily":
        return ", ".join(f'"{f}"' if " " in f else f for f in value)
    ref = re.fullmatch(r"\{([\w.-]+)\}", str(value))
    if ref:
        path = tuple(ref.group(1).split("."))
        if path not in tokens:
            raise SystemExit(f"없는 토큰 참조: {value}")
        return f"var({css_name(path)})"
    return str(value)


def tokens_css(tokens):
    lines = []
    for path, (kind, node) in tokens.items():
        light = css_value(tokens, kind, node["$value"])
        dark = node.get("$extensions", {}).get("net.itdice.dark")
        if dark is None:
            value = light
        elif kind == "color":
            value = f"light-dark({light}, {dark})"
        else:  # light-dark()는 색 전용이라 그림자는 색 부분만 나눈다
            geometry, color_light = light.split(" rgb", 1)
            color_dark = "rgb" + dark.split(" rgb", 1)[1]
            value = f"{geometry} light-dark(rgb{color_light}, {color_dark})"
        lines.append(f"  {css_name(path)}: {value};")
    return ":root {\n  color-scheme: light dark;\n" + "\n".join(lines) + "\n}\n"


def tailwind_css(tokens):
    mapping = {"color": "color", "font": "font", "radius": "radius", "shadow": "shadow", "text": "text", "breakpoint": "breakpoint"}
    theme = []
    for path, (kind, node) in tokens.items():
        group, name = path[0], "-".join(path[1:])
        if group not in mapping:
            continue
        # breakpoint는 media query에 들어가서 var()를 쓸 수 없다
        value = node["$value"] if group == "breakpoint" else f"var({css_name(path)})"
        theme.append(f"  --{mapping[group]}-ids-{name}: {value};")
    return (BANNER + "/* Tailwind v4: @import \"tailwindcss\"; 다음에 이 파일을 import 한다.\n"
            "   예) bg-ids-surface text-ids-muted rounded-ids-md shadow-ids-card font-ids-mono */\n"
            '@import "./itdice-design.tokens.css";\n\n@theme inline {\n' + "\n".join(theme) + "\n}\n")


def tokens_doc(tokens):
    titles = {"color": "색", "font": "글꼴", "text": "글자 크기", "space": "간격", "radius": "모서리",
              "size": "크기", "shadow": "그림자", "motion": "동작 시간", "breakpoint": "분기점"}
    out = ["<!-- 생성 파일: scripts/build.py. tokens/tokens.json을 고친 뒤 다시 만든다 -->", "# 토큰", "",
           "CSS에서는 `var(--ids-…)`로 쓴다. hex 값을 직접 적지 않는다."]
    figures = {"color": "colors", "text": "typography", "radius": "shape"}
    group = None
    for path, (kind, node) in tokens.items():
        if path[0] != group:
            group = path[0]
            out += ["", f"## {titles.get(group, group)}", ""]
            if group in figures:
                out += [f"![{titles[group]}](images/{figures[group]}.png)", ""]
            out += ["| 변수 | Light | Dark | 용도 |", "|---|---|---|---|"]
        value = node["$value"]
        value = ", ".join(value[:2]) + " …" if isinstance(value, list) else value
        dark = node.get("$extensions", {}).get("net.itdice.dark", "")
        note = node.get("$description", "")
        if group == "breakpoint":
            name = f"`{path[1]}`"
        else:
            name = f"`{css_name(path)}`"
        out.append(f"| {name} | `{value}` | {f'`{dark}`' if dark else ''} | {note} |")
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------- css
def read(path):
    return path.read_text(encoding="utf-8")


def strip_header(css):
    return re.sub(r"\A\s*/\*\n \* File.*?\*/\n", "", css, flags=re.S)


def data_uri(svg):
    return "url(\"data:image/svg+xml," + quote(svg.strip(), safe=" =:/'(),.-") + "\")"


def glyph_css():
    """로고와 아이콘을 CSS mask로 넣는다. 다른 도메인에서도 CORS 없이 currentColor로 칠해진다."""
    out = [".ids-logo, .ids-icon { display: inline-block; flex: none; background-color: currentColor; "
           "-webkit-mask: var(--ids-glyph) center / contain no-repeat; mask: var(--ids-glyph) center / contain no-repeat; }",
           ".ids-icon { width: 16px; height: 16px; vertical-align: -3px; }"]
    for name, (filename, height) in LOGOS.items():
        svg = read(ASSETS / "logo" / filename)
        _, _, w, h = map(float, re.search(r'viewBox="([^"]+)"', svg).group(1).split())
        svg = re.sub(r' role="img" aria-label="IT DICE"', "", svg).replace("currentColor", "#000").replace('"', "'")
        out.append(f".ids-logo--{name} {{ height: {height}px; aspect-ratio: {w / h:.4f}; --ids-glyph: {data_uri(svg)}; }}")
    for name, d in ICONS.items():
        svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='#000' stroke-width='1.6' "
               f"stroke-linecap='round' stroke-linejoin='round'><path d='{d}'/></svg>")
        out.append(f".ids-icon--{name} {{ --ids-glyph: {data_uri(svg)}; }}")
    out.append("@media (forced-colors: active) { .ids-logo, .ids-icon { forced-color-adjust: none; background-color: CanvasText; } }")
    return "\n".join(out) + "\n"


def font_css():
    pretendard = read(ASSETS / "fonts/pretendard/pretendard.css")
    pretendard = pretendard.replace("url(./woff2-dynamic-subset/", "url(fonts/pretendard/woff2-dynamic-subset/")
    hack = "".join(
        f'@font-face {{ font-family: "Hack"; font-weight: {weight}; font-style: {style}; font-display: swap; '
        f'src: url(fonts/hack/hack-{name}-subset.woff2) format("woff2"); }}\n'
        for name, weight, style in (("regular", 400, "normal"), ("bold", 700, "normal"),
                                    ("italic", 400, "italic"), ("bolditalic", 700, "italic")))
    return pretendard + "\n" + hack


def layers(tokens, normalize, base, components):
    return ("@layer ids.reset, ids.tokens, ids.base, ids.components, ids.utilities;\n"
            f"@layer ids.reset {{\n{normalize}}}\n@layer ids.tokens {{\n{tokens}}}\n"
            f"@layer ids.base {{\n{base}}}\n@layer ids.components {{\n{components}}}\n"
            f"@layer ids.utilities {{\n{strip_header(read(SRC / 'css/utilities.css'))}{glyph_css()}}}\n")


def minify(css):
    css = re.sub(r"/\*(?!!).*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r" ?([{};]) ?", r"\1", css).strip() + "\n"


# ---------------------------------------------------------------- standalone error pages
def error_pages(core_css, script):
    """외부 요청이 0개인 오류 페이지. 게이트웨이처럼 디자인 서버에 기댈 수 없는 곳에서 복사해 쓴다."""
    favicon = "data:image/svg+xml;base64," + base64.b64encode((ASSETS / "favicon/favicon.svg").read_bytes()).decode()
    css = minify(core_css)
    for lang, ui in ERROR_UI.items():
        out = DIST / "error" / lang
        out.mkdir(parents=True, exist_ok=True)
        for code, (en_title, en_desc, ko_title, ko_desc) in ERRORS.items():
            title, desc = (en_title, en_desc) if lang == "en" else (ko_title, ko_desc)
            is_default = code == "default"
            page_title = f"{title} | IT DICE" if is_default else f"{code} · {title} | IT DICE"
            big = ui["error"] if is_default else code
            word = " ids-error__code--word" if is_default else ""
            e = html.escape
            (out / f"{code}.html").write_text(f"""<!doctype html>
<!-- itdice-design v{VERSION} 생성 파일: scripts/build.py -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>{e(page_title)}</title>
<link rel="icon" href="{favicon}">
<style>{css}</style>
</head>
<body class="ids-page">
<main class="ids-frame ids-error">
<canvas class="ids-plexus" aria-hidden="true"></canvas>
<header><span class="ids-logo ids-logo--full" role="img" aria-label="IT DICE"></span></header>
<div class="ids-error__body">
<div class="ids-error__code{word}">{e(big)}</div>
<h1>{e(title)}</h1>
<p>{e(desc)}</p>
<div class="ids-row">
<a class="ids-btn ids-btn--primary" href="" data-ids-retry data-ids-busy-label="{e(ui['retrying'])}"><i class="ids-icon ids-icon--retry"></i><span>{e(ui['retry'])}</span></a>
<a class="ids-btn ids-btn--secondary" href="https://itdice.net/"><i class="ids-icon ids-icon--home"></i>{e(ui['home'])}</a>
</div>
</div>
<footer class="ids-meta"><span data-url hidden><b>{e(ui['url'])}</b><i></i></span><span data-time hidden><b>{e(ui['time'])}</b><i></i></span></footer>
</main>
<script>{script}</script>
<script>
(function(){{
const u=document.querySelector("[data-url]"),t=document.querySelector("[data-time]");
const url=location.href.replace(/^https?:\\/\\//,"");u.lastElementChild.textContent=url;u.title=url;u.hidden=false;
t.lastElementChild.textContent=new Date().toLocaleString("{'ko-KR' if lang == 'ko' else 'en-US'}",{{dateStyle:"medium",timeStyle:"medium"}});t.hidden=false;
}})();
</script>
</body>
</html>
""", encoding="utf-8")


# ---------------------------------------------------------------- main
def main():
    tokens = load_tokens()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for sub in ("fonts", "logo", "favicon"):
        shutil.copytree(ASSETS / sub, DIST / sub)
    (DIST / "licenses").mkdir()
    shutil.copy(ROOT / "vendor/modern-normalize.LICENSE", DIST / "licenses")

    variables = tokens_css(tokens)
    # IDE가 var(--ids-…)를 해석·자동완성할 수 있게 원본 폴더에도 둔다. 빌드 입력으로는 쓰지 않는다
    (SRC / "css/tokens.generated.css").write_text(
        "/* 생성 파일: scripts/build.py. tokens/tokens.json을 고친다 */\n" + variables, encoding="utf-8")
    normalize = read(ROOT / "vendor/modern-normalize.css")
    base = strip_header(read(SRC / "css/base.css"))
    components = "".join(strip_header(read(SRC / f"css/components/{name}.css")) for name in COMPONENTS)
    core = layers(variables, normalize, base, components)
    full = BANNER + font_css() + core

    (DIST / "itdice-design.tokens.css").write_text(BANNER + variables +
                                            ':root[data-theme="light"] { color-scheme: light; }\n'
                                            ':root[data-theme="dark"] { color-scheme: dark; }\n', encoding="utf-8")
    (DIST / "itdice-design.css").write_text(full, encoding="utf-8")
    (DIST / "itdice-design.min.css").write_text(BANNER + minify(full.removeprefix(BANNER)), encoding="utf-8")
    (DIST / "tailwind.css").write_text(tailwind_css(tokens), encoding="utf-8")
    shutil.copy(ROOT / "tokens/tokens.json", DIST / "tokens.json")
    script = read(SRC / "js/itdice-design.js")
    (DIST / "itdice-design.js").write_text(BANNER + script, encoding="utf-8")
    error_pages(core, script)
    (ROOT / "docs/tokens.md").write_text(tokens_doc(tokens), encoding="utf-8")

    if "--release" in sys.argv:
        target = ROOT / "releases" / VERSION
        if target.exists():
            raise SystemExit(f"releases/{VERSION}이 이미 있다. 고정본은 바꾸지 않는다. package.json의 버전을 올린다.")
        # 글꼴은 용량이 커서 복사하지 않는다. nginx.conf가 현재 글꼴로 연결한다
        shutil.copytree(DIST, target, ignore=shutil.ignore_patterns("fonts"))
        print(f"releases/{VERSION} 생성")
    print(f"dist/ 생성 (v{VERSION}, 경로 /v{MAJOR}/)")


if __name__ == "__main__":
    main()
