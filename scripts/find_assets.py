#!/usr/bin/env python3
"""
Portable Asset Finder (`find_assets.py`)
Searches skill-bundled `resources/`, optional workspace `assets/`, or user-configured
directories (`FIGCRAFT_ASSET_DIRS`) for icons and decorative FX PNG/WebP/SVG files.

Usage:
  python find_assets.py --query "flame axe" --limit 10
  python find_assets.py --query "halftone" --kind fx
"""

import argparse
import json
import os
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
ALLOWED_EXTS = {".png", ".webp", ".jpg", ".jpeg", ".svg"}
FX_HINTS = ("kek_", "rays", "spiral", "halftone", "spark", "flame", "galaxy", "magic", "light", "speedlines", "smoke", "slash", "stud", "universal", "weld")


def get_search_roots(extra_dirs: list[str]):
    candidates = [
        SKILL_ROOT / "resources",
        Path.cwd() / "assets",
        Path.home() / "Pictures" / "mntahan icon",
        Path.home() / "Pictures" / "icon ui",
    ]
    env_dirs = os.environ.get("FIGCRAFT_ASSET_DIRS", "")
    for d in env_dirs.split(os.pathsep):
        if d.strip():
            candidates.append(Path(d.strip()))
    for d in extra_dirs:
        candidates.append(Path(d))

    roots = []
    seen = set()
    for c in candidates:
        try:
            r = c.resolve()
        except Exception:
            continue
        if r.exists() and str(r) not in seen:
            seen.add(str(r))
            roots.append(r)
    return roots


def score_file(p: Path, root: Path, terms: list[str], kind: str):
    if p.suffix.lower() not in ALLOWED_EXTS:
        return -1
    s_lower = str(p).lower()
    if "__macosx" in s_lower or ".ds_store" in s_lower:
        return -1
    name_lower = p.stem.lower()
    is_fx = any(h in name_lower for h in FX_HINTS)
    if kind == "fx" and not is_fx:
        return -1
    if kind == "icon" and is_fx:
        return -1

    rel = str(p.relative_to(root)).lower()
    if not terms:
        return 1
    score = 0
    for t in terms:
        if t in name_lower:
            score += 5
        elif t in rel:
            score += 2
        else:
            return -1
    # Prefer skill-local resources, Stroke 25 / 256px+ readable PNGs over tiny 64px icons
    if "stroke 25" in rel or "256px" in rel or "512" in rel or "generated" in rel:
        score += 2
    if "64px" in rel:
        score -= 1
    return score


def main():
    parser = argparse.ArgumentParser(description="Search portable skill & local UI assets.")
    parser.add_argument("--query", default="", help="Space-separated keywords, e.g. 'crown' or 'flame sword'")
    parser.add_argument("--kind", choices=["all", "icon", "fx"], default="all")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--extra-dir", action="append", default=[])
    args = parser.parse_args()

    terms = [t.strip().lower() for t in args.query.split() if t.strip()]
    roots = get_search_roots(args.extra_dir)
    results = []
    seen_paths = set()

    for r in roots:
        for p in r.rglob("*"):
            if not p.is_file():
                continue
            sc = score_file(p, r, terms, args.kind)
            if sc > 0 and str(p) not in seen_paths:
                seen_paths.add(str(p))
                results.append({"score": sc, "name": p.name, "path": str(p), "root": str(r)})

    results.sort(key=lambda x: (-x["score"], len(x["name"]), x["name"]))
    print(json.dumps({"roots": [str(r) for r in roots], "count": len(results), "matches": results[: args.limit]}, indent=2))


if __name__ == "__main__":
    main()
