#!/usr/bin/env python3
"""Build dist/rsvp-skill.zip from skills/rsvp/ (SKILL.md + assets/).

The zip holds one folder, rsvp/, with SKILL.md inside it (the layout
Claude.ai's skill upload expects), plus rsvp/assets/ (the mark the skill
shows first every time, Rick 2026-12-12: "Any time people invoke /rsvp you
get the ascii art"). It is deterministic: fixed timestamps, fixed
permissions, no compression, files in sorted order, so the same inputs
always give the same zip bytes.

Every change to what ships also bumps the version (Rick 2026-12-14: "anyone
using the /rsvp skill gets pointed at the repo and updated dynamically as we
make changes"). Plugin installers (Claude Code, Codex, Gemini) see an update
by its version, so a changed skill under the same version reaches nobody.
A build that changes the zip bumps the patch version in every manifest and
records {version, sha256} in dist/skill-version.json; --check fails if the zip
is stale, the manifests disagree, or the record doesn't match.

Usage: python3 scripts/build_zip.py [--check]
  --check  exit 1 if the zip, the manifests' versions or the record are out of date.
"""
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent
# Every manifest that carries the skill's version, kept equal.
MANIFESTS = (ROOT / ".claude-plugin" / "plugin.json", ROOT / "plugin.json",
             REPO / "gemini-extension.json")
RECORD = ROOT / "dist" / "skill-version.json"
_VERSION_RE = re.compile(r'("version"\s*:\s*")(\d+)\.(\d+)\.(\d+)(")')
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


def _versions() -> list:
    out = []
    for p in MANIFESTS:
        m = _VERSION_RE.search(p.read_text())
        if not m:
            raise SystemExit(f"no version in {p.relative_to(REPO)}")
        out.append(f"{m.group(2)}.{m.group(3)}.{m.group(4)}")
    return out


def _bump_all(current: str) -> str:
    major, minor, patch = (int(x) for x in current.split("."))
    new = f"{major}.{minor}.{patch + 1}"
    for p in MANIFESTS:
        text = p.read_text()
        p.write_text(_VERSION_RE.sub(lambda m: f"{m.group(1)}{new}{m.group(5)}", text, count=1))
    return new


def _record() -> dict:
    try:
        return json.loads(RECORD.read_text())
    except (OSError, ValueError):
        return {}


# The skill states its own version, so a run can compare itself with the
# latest (Rick 2026-12-14: "the skill should check to make sure it's the
# latest… If it's not, it should alert the user and download the latest").
_SKILL_VERSION_RE = re.compile(r"(Skill version: )(\d+\.\d+\.\d+)")


def _skill_version(text: str) -> str | None:
    m = _SKILL_VERSION_RE.search(text)
    return m.group(2) if m else None


def _content_sha(skill_text: str, assets: dict) -> str:
    """What ships, with the version line blanked: a change to anything but
    the version is a new version."""
    h = hashlib.sha256(_SKILL_VERSION_RE.sub(r"\g<1>X", skill_text).encode())
    for name in sorted(assets):
        h.update(name.encode() + b"\0" + assets[name])
    return h.hexdigest()


def _set_skill_version(text: str, version: str) -> str:
    return _SKILL_VERSION_RE.sub(lambda m: m.group(1) + version, text, count=1)


def main() -> int:
    assets = _read_assets()
    text = SKILL.read_text()
    if _skill_version(text) is None:
        raise SystemExit("SKILL.md has no 'Skill version: X.Y.Z' line")
    content = _content_sha(text, assets)
    versions = _versions() + [_skill_version(text)]
    rec = _record()
    if "--check" in sys.argv[1:]:
        problems = []
        if not OUT.exists() or OUT.read_bytes() != build(text.encode(), assets):
            problems.append(f"{OUT.relative_to(ROOT)} is out of date")
        if len(set(versions)) != 1:
            problems.append(f"the versions disagree (manifests, then SKILL.md): {versions}")
        if rec.get("content_sha256") != content or rec.get("version") != versions[0]:
            problems.append(f"{RECORD.relative_to(ROOT)} doesn't match (a change without a "
                            "version bump)")
        if problems:
            print("; ".join(problems) + ". Run scripts/build_zip.py.")
            return 1
        print(f"{OUT.relative_to(ROOT)} is up to date (version {versions[0]}).")
        return 0
    manifest_versions = versions[:-1]
    if len(set(manifest_versions)) != 1:
        raise SystemExit(f"the manifests' versions disagree: {manifest_versions}; fix them first")
    version = manifest_versions[0]
    if rec.get("content_sha256") != content and rec.get("version") in (None, version):
        version = _bump_all(version)       # new content, new version
    if _skill_version(text) != version:
        text = _set_skill_version(text, version)
        SKILL.write_text(text)
    data = build(text.encode(), assets)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(data)
    RECORD.write_text(json.dumps({"version": version, "content_sha256": content,
                                  "zip_sha256": hashlib.sha256(data).hexdigest()},
                                 indent=2) + "\n")
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(data)} bytes), version {version}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
