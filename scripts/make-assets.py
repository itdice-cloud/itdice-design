#!/usr/bin/env python3
# ------------------------------------------------------------------
# File        : scripts/make-assets.py
# Description : 로고 path에서 assets/logo(SVG)와 assets/favicon(SVG/PNG/ICO/manifest)을 만든다.
#               원본은 assets/logo/itdice-horizontal.svg (앞의 path 4개가 사선, 5번째가 워드마크).
#               로고가 바뀔 때만 실행하고 결과를 커밋한다.
#               PNG/ICO 생성에는 Pillow가 필요하다. 사용법: python3 scripts/make-assets.py
# Created     : 2026-12-08
# Last Updated: 2026-12-08
# ------------------------------------------------------------------
import json
import pathlib
import re

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = ROOT / "assets" / "logo"
FAV = ROOT / "assets" / "favicon"

paths = re.findall(r"<path [^>]*/>", (LOGO / "itdice-horizontal.svg").read_text(encoding="utf-8"))
SLASHES, WORD = "".join(paths[:4]), paths[4]

VB = {"horizontal": "105.3 163.7 1717.6 328.3", "symbol": "108.3 166.7 747.7 322.3", "wordmark": "925 232 900 214"}
BODY = {"horizontal": SLASHES + WORD, "symbol": SLASHES, "wordmark": WORD}
# 세로형: 심볼 아래에 같은 폭의 워드마크
VERTICAL = (
    '<svg x="0" y="0" width="747.7" height="322.3" viewBox="{symbol}">{s}</svg>'
    '<svg x="0" y="392" width="747.7" height="177.8" viewBox="{wordmark}">{w}</svg>'
).format(s=SLASHES, w=WORD, **VB)


def svg(viewbox, body, fill):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" fill="{fill}" '
            f'role="img" aria-label="IT DICE">{body}</svg>\n')


# 심볼의 사선 하나(원본 path: m 0,0 -146,-202 20.25,-14.25 146.25,202.5)를 좌표로 옮긴 것
SLASH = [(0, 0), (-146, -202), (-125.75, -216.25), (20.5, -13.75)]
OFFSETS = [812, 652, 481.33333, 320]
MX, MY, MW, MH = 108.3, 166.7, 747.7, 322.3


def raster(size, rounded=True, scale=0.80, grow=0.0):
    """검은 바탕에 흰 사선 4개. grow는 작은 크기에서 획을 두껍게 하는 값(원본 좌표 단위)."""
    k = 8
    big = size * k
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    if rounded:
        draw.rounded_rectangle([0, 0, big - 1, big - 1], radius=big * 18 / 64, fill=(0, 0, 0, 255))
    else:
        draw.rectangle([0, 0, big, big], fill=(0, 0, 0, 255))
    s = big * scale / MW
    ox, oy = (big - MW * s) / 2, (big - MH * s) / 2
    for tx in OFFSETS:
        pts = [(1.3333333 * x + tx, -1.3333333 * y + 183.66667) for x, y in SLASH]
        poly = [(ox + (x - MX) * s, oy + (y - MY) * s) for x, y in pts]
        draw.polygon(poly, fill=(255, 255, 255, 255))
        if grow:
            draw.line(poly + poly[:2], fill=(255, 255, 255, 255), width=round(grow * s), joint="curve")
    return img.resize((size, size), Image.LANCZOS)


def main():
    LOGO.mkdir(parents=True, exist_ok=True)
    FAV.mkdir(parents=True, exist_ok=True)
    for name, vb in list(VB.items()) + [("vertical", "0 0 747.7 569.8")]:
        body = VERTICAL if name == "vertical" else BODY[name]
        for suffix, fill in (("", "currentColor"), ("-black", "#000"), ("-white", "#fff")):
            (LOGO / f"itdice-{name}{suffix}.svg").write_text(svg(vb, body, fill), encoding="utf-8")

    (FAV / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="18" fill="#000"/>'
        f'<svg x="5" y="20.35" width="54" height="23.3" viewBox="{VB["symbol"]}" fill="#fff" stroke="#fff" stroke-width="30">'
        f"{SLASHES}</svg></svg>\n", encoding="utf-8")
    small = [raster(16, scale=0.92, grow=24), raster(32, scale=0.86, grow=18), raster(48, scale=0.84, grow=12)]
    small[2].save(FAV / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)], append_images=small[:2])
    raster(180, rounded=False).convert("RGB").save(FAV / "apple-touch-icon.png")
    raster(192).save(FAV / "icon-192.png")
    raster(512).save(FAV / "icon-512.png")
    raster(512, rounded=False, scale=0.62).convert("RGB").save(FAV / "icon-maskable-512.png")
    manifest = {
        "name": "IT DICE", "short_name": "IT DICE", "display": "standalone", "start_url": "/",
        "background_color": "#000000", "theme_color": "#000000",
        "icons": [
            {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
            {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    (FAV / "site.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("assets/logo, assets/favicon 생성 완료")


if __name__ == "__main__":
    main()
