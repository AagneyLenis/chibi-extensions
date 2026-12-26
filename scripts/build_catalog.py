#!/usr/bin/env python3
"""Validate and package all Chibi Companion extensions into dist/ + extensions.json."""

import argparse
import hashlib
import json
import os
import pathlib
import struct
import sys
import tomllib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP_ICON = ROOT / "assets" / "app-icon.png"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_character(char_dir: pathlib.Path, out_dir: pathlib.Path, repo: str, tag: str) -> dict:
    cid = char_dir.name
    manifest_path = char_dir / "character.toml"
    if not manifest_path.is_file():
        raise ValueError(f"{char_dir}: missing character.toml")
    manifest_bytes = manifest_path.read_bytes()
    manifest = tomllib.loads(manifest_bytes.decode("utf-8"))

    files = {"character.toml": manifest_bytes, "icon.png": APP_ICON.read_bytes()}
    sprites_dir = char_dir / "sprites"
    if not (sprites_dir / "idle.png").is_file():
        raise ValueError(f"{char_dir}: missing required sprites/idle.png")
    for p in sorted(sprites_dir.iterdir()):
        if p.is_file() and p.suffix.lower() in (".png", ".webp"):
            files[f"sprites/{p.name}"] = p.read_bytes()

    skins_dir = char_dir / "skins"
    if skins_dir.is_dir():
        for skin in sorted(skins_dir.iterdir()):
            if skin.is_dir():
                for p in sorted(skin.iterdir()):
                    if p.is_file() and p.suffix.lower() in (".png", ".webp"):
                        files[f"skins/{skin.name}/{p.name}"] = p.read_bytes()

    theme_dir = char_dir / "theme"
    if theme_dir.is_dir():
        for p in sorted(theme_dir.iterdir()):
            if p.is_file() and p.suffix.lower() in (".ttf", ".otf"):
                files[f"theme/{p.name}"] = p.read_bytes()

    h = hashlib.sha256()
    for rel in sorted(files.keys()):
        rel_b = rel.encode("utf-8")
        data_b = files[rel]
        h.update(struct.pack("<Q", len(rel_b)))
        h.update(rel_b)
        h.update(struct.pack("<Q", len(data_b)))
        h.update(data_b)
    content_sha = h.hexdigest()

    sprite_count = sum(1 for k in files if k.startswith("sprites/") or k.startswith("skins/"))
    meta = {
        "format_version": 1,
        "id": cid,
        "name": manifest.get("name", cid),
        "author": manifest.get("author", "Vasitos"),
        "version": str(manifest.get("version", "1.0.0")),
        "sprite_count": sprite_count,
        "sha256": content_sha,
    }

    pack_name = f"{cid}.chibipack"
    pack_path = out_dir / pack_name
    with zipfile.ZipFile(pack_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("pack_meta.json", json.dumps(meta, indent=2))
        for rel in sorted(files.keys()):
            zf.writestr(rel, files[rel])

    pack_bytes = pack_path.read_bytes()
    skins = [s.get("name", s.get("id", "")) for s in manifest.get("skins", []) if isinstance(s, dict)]
    theme_cfg = manifest.get("theme") if isinstance(manifest.get("theme"), dict) else {}
    license_cfg = manifest.get("license") if isinstance(manifest.get("license"), dict) else {}
    return {
        "id": cid,
        "kind": "character",
        "name": meta["name"],
        "author": meta["author"],
        "version": meta["version"],
        "description": manifest.get("description", ""),
        "sprite_count": sprite_count,
        "skins": skins,
        "theme_name": str(theme_cfg.get("name", "")),
        "license_name": str(license_cfg.get("name", "")),
        "license_summary": str(license_cfg.get("summary", "")),
        "size_bytes": len(pack_bytes),
        "sha256": sha256_bytes(pack_bytes),
        "download_url": f"https://github.com/{repo}/releases/download/{tag}/{pack_name}",
    }


def build_simple_zip(
    src_dir: pathlib.Path,
    manifest_name: str,
    kind: str,
    ext: str,
    out_dir: pathlib.Path,
    repo: str,
    tag: str,
) -> dict:
    eid = src_dir.name
    mpath = src_dir / manifest_name
    if not mpath.is_file():
        raise ValueError(f"{src_dir}: missing {manifest_name}")
    manifest = tomllib.loads(mpath.read_text(encoding="utf-8"))
    pack_name = f"{eid}.{ext}"
    pack_path = out_dir / pack_name
    with zipfile.ZipFile(pack_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(src_dir.rglob("*")):
            if p.is_file():
                zf.writestr(p.relative_to(src_dir).as_posix(), p.read_bytes())
    pack_bytes = pack_path.read_bytes()
    return {
        "id": manifest.get("id", eid),
        "kind": kind,
        "name": manifest.get("name", eid),
        "author": manifest.get("author", "Vasitos"),
        "version": str(manifest.get("version", "1.0.0")),
        "description": manifest.get("description", ""),
        "sprite_count": 0,
        "skins": [],
        "theme_name": "",
        "license_name": "",
        "license_summary": "",
        "size_bytes": len(pack_bytes),
        "sha256": sha256_bytes(pack_bytes),
        "download_url": f"https://github.com/{repo}/releases/download/{tag}/{pack_name}",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=os.environ.get("REPO", "Vasitos/chibi-extensions"))
    parser.add_argument("--tag", default=os.environ.get("CATALOG_TAG", "catalog"))
    parser.add_argument("--out", default=str(ROOT / "dist"))
    parser.add_argument("--validate", action="store_true")
    args = parser.parse_args()

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    entries = []

    for sub, builder in [
        ("characters", lambda d: build_character(d, out_dir, args.repo, args.tag)),
        ("themes", lambda d: build_simple_zip(d, "theme.toml", "theme", "chibitheme", out_dir, args.repo, args.tag)),
        ("sounds", lambda d: build_simple_zip(d, "soundpack.toml", "sound", "chibisound", out_dir, args.repo, args.tag)),
        ("plugins", lambda d: build_simple_zip(d, "extension.toml", "plugin", "chibiext", out_dir, args.repo, args.tag)),
    ]:
        base = ROOT / sub
        if not base.is_dir():
            continue
        for item in sorted(base.iterdir()):
            if item.is_dir() and not item.name.startswith((".", "_")):
                entries.append(builder(item))

    catalog = {
        "format_version": 1,
        "repo_name": "Chibi Companion Official Extensions",
        "release_tag": args.tag,
        "extensions": entries,
    }
    (out_dir / "extensions.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"OK: built {len(entries)} extensions into {out_dir}/extensions.json")


if __name__ == "__main__":
    main()
