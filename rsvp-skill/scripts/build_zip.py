#!/usr/bin/env python3
"""Build dist/rsvp-skill.zip from skills/rsvp/ (SKILL.md + assets/).

The zip holds one folder, rsvp/, with SKILL.md inside it (the layout
Claude.ai's skill upload expects), plus rsvp/assets/ (the mark the skill
shows first every time, Rick 2026-12-12: "Any time people invoke /rsvp you
get the ascii art"). It is deterministic: fixed timestamps, fixed
permissions, no compression, files in sorted order, so the same inputs
always give the same zip bytes.

Usage: python3 scripts/build_zip.py [--check]
  --check  exit 1 if dist/rsvp-skill.zip is missing or out of date.
"""
import io
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "rsvp" / "SKILL.md"
ASSETS = ROOT / "skills" / "rsvp" / "assets"
# Only these files ship (preflight R2-HELLO-1: never whatever happens to be on
# disk, e.g. a .DS_Store or an .agent-backup).
ASSET_NAMES = ("mark.ansi", "mark.txt")
OUT = ROOT / "dist" / "rsvp-skill.zip"
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


def _dir(z, name):
    folder = zipfile.ZipInfo(name, FIXED_TIME)
    folder.external_attr = (0o40755 << 16) | 0x10
    z.writestr(folder, b"")


def _file(z, name, data):
    entry = zipfile.ZipInfo(name, FIXED_TIME)
    entry.external_attr = 0o100644 << 16
    z.writestr(entry, data)


def build(skill_bytes: bytes, assets: dict | None = None) -> bytes:
    """assets: {filename: bytes} for rsvp/assets/ (sorted for stable bytes)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        _dir(z, "rsvp/")
        _file(z, "rsvp/SKILL.md", skill_bytes)
        if assets:
            _dir(z, "rsvp/assets/")
            for name in sorted(assets):
                _file(z, f"rsvp/assets/{name}", assets[name])
    return buf.getvalue()


def _read_assets() -> dict:
    out = {}
    for name in ASSET_NAMES:
        p = ASSETS / name
        if p.is_symlink() or not p.is_file():
            raise SystemExit(f"missing or not a plain file: {p.relative_to(ROOT)}")
        out[name] = p.read_bytes()
    return out


def main() -> int:
    data = build(SKILL.read_bytes(), _read_assets())
    if "--check" in sys.argv[1:]:
        if not OUT.exists() or OUT.read_bytes() != data:
            print(f"{OUT.relative_to(ROOT)} is out of date. Run scripts/build_zip.py.")
            return 1
        print(f"{OUT.relative_to(ROOT)} is up to date.")
        return 0
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(data)
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
