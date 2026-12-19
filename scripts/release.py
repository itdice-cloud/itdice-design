#!/usr/bin/env python3
# ------------------------------------------------------------------
# File        : scripts/release.py
# Description : 릴리스 준비와 배포 전 검사. 표준 라이브러리만 사용
#               python3 scripts/release.py prepare 1.0.1   버전 반영 + dist/ + releases/<버전>/
#               python3 scripts/release.py check           배포해도 되는 상태인지 검사
# Created     : 2026-12-08
# Last Updated: 2026-12-19
# ------------------------------------------------------------------
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACKAGE = ROOT / "package.json"
COMPOSE = ROOT / "compose.yaml"
SEMVER = r"\d+\.\d+\.\d+"


def read(path):
    return path.read_text(encoding="utf-8")


def package():
    return json.loads(read(PACKAGE))


def build(*args):
    subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), *args], check=True, stdout=subprocess.DEVNULL)


def snapshot():
    """빌드 결과물의 지문"""
    digest = hashlib.sha256()
    files = sorted(p for p in (ROOT / "dist").rglob("*") if p.is_file()) + [ROOT / "docs/tokens.md", ROOT / "src/css/tokens.generated.css"]
    for path in files:
        digest.update(str(path.relative_to(ROOT)).encode() + b"\0" + path.read_bytes())
    return digest.hexdigest()


def git(*args):
    result = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return result.returncode, result.stdout.strip()


def prepare(version):
    if not re.fullmatch(SEMVER, version):
        raise SystemExit(f"버전 형식이 아니다: {version} (예: 1.0.1)")
    if (ROOT / "releases" / version).exists():
        raise SystemExit(f"releases/{version}이 이미 있다. 릴리스한 버전은 다시 쓰지 않는다.")
    PACKAGE.write_text(re.sub(rf'("version": "){SEMVER}"', rf'\g<1>{version}"', read(PACKAGE), count=1), encoding="utf-8")
    COMPOSE.write_text(re.sub(rf"(image: itdice-design:){SEMVER}", rf"\g<1>{version}", read(COMPOSE), count=1), encoding="utf-8")
    build("--release")
    print(f"v{version} 준비 완료. 다음 순서:")
    print(f"  1. CHANGELOG.md에 '## {version}' 항목 작성")
    print(f"  2. git add -A && git commit -m 'release: v{version}'")
    print("  3. python3 scripts/release.py check")
    print(f"  4. git tag v{version} && git push origin main v{version}")


def check():
    errors, warnings = [], []
    version = package()["version"]

    before = snapshot()
    build()
    if snapshot() != before:
        errors.append("dist/가 원본보다 오래됐었다. 방금 다시 만들었으니 확인하고 커밋한다")

    changelog = ROOT / "CHANGELOG.md"
    if not changelog.is_file() or not re.search(rf"^## {re.escape(version)}\b", read(changelog), re.M):
        errors.append(f"CHANGELOG.md에 '## {version}' 항목이 없다")
    if not (ROOT / "releases" / version / "itdice-design.css").is_file():
        errors.append(f"releases/{version}/이 없다 (python3 scripts/build.py --release)")
    if f"image: itdice-design:{version}" not in read(COMPOSE):
        errors.append("compose.yaml의 이미지 태그가 버전과 다르다")

    code, status = git("status", "--porcelain")
    if code or status:
        errors.append("커밋하지 않은 변경이 있다")
    if f"v{version}" not in git("tag", "--points-at", "HEAD")[1].split():
        warnings.append(f"HEAD에 v{version} 태그가 아직 없다")

    print(f"itdice-design v{version}")
    for message in warnings:
        print(f"  [주의] {message}")
    for message in errors:
        print(f"  [실패] {message}")
    if errors:
        raise SystemExit(f"{len(errors)}건 해결 후 배포한다")
    print("  배포 가능")


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        check()
    elif len(sys.argv) == 3 and sys.argv[1] == "prepare":
        prepare(sys.argv[2])
    else:
        raise SystemExit("사용법: python3 scripts/release.py check | prepare <버전>")
