#!/usr/bin/env python3
"""
Asset Maker & Cutout Helper (`asset_maker.py`)
1. `cutout`: Converts solid-background AI-generated icon PNGs into clean transparent
   game-ready RGBA PNGs using flood-fill from image borders + anti-halo edge cleanup.
2. `make-fx`: Generates seamless procedural UI textures (radial glow, edge-faded
   halftone dots/squares, scanlines) guaranteed NEVER to show hard cut-off rectangle seams.

Usage:
  python asset_maker.py cutout --input raw_sword.png --output ../resources/generated/sword.png
  python asset_maker.py make-fx --kind radial-glow --color "#38BDF8" --size 256 --output glow_cyan.png
  python asset_maker.py make-fx --kind halftone-dots --color "#FFFFFF" --size 256 --output ht_soft.png
"""

import argparse
import json
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image


def hex_to_rgb(h: str):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def cutout_solid_bg(input_path: Path, output_path: Path, tolerance: int = 36):
    img = Image.open(input_path).convert("RGBA")
    arr = np.array(img, dtype=np.int16)
    h, w, _ = arr.shape

    # Sample median color of 4 corners to identify the solid backdrop
    corners = np.array([arr[0, 0, :3], arr[0, w - 1, :3], arr[h - 1, 0, :3], arr[h - 1, w - 1, :3]])
    bg = np.median(corners, axis=0)

    rgb = arr[:, :, :3]
    dist = np.sqrt(np.sum((rgb - bg) ** 2, axis=2))

    # Flood-fill from all border pixels so enclosed bright regions inside the icon stay opaque
    visited = np.zeros((h, w), dtype=bool)
    mask_bg = np.zeros((h, w), dtype=bool)
    q = deque()

    for x in range(w):
        for y in (0, h - 1):
            if dist[y, x] <= tolerance and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if dist[y, x] <= tolerance and not visited[y, x]:
                visited[y, x] = True
                q.append((y, x))

    while q:
        cy, cx = q.popleft()
        mask_bg[cy, cx] = True
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx]:
                if dist[ny, nx] <= tolerance:
                    visited[ny, nx] = True
                    q.append((ny, nx))

    alpha = arr[:, :, 3].copy().astype(np.float32)
    alpha[mask_bg] = 0.0

    # Soft feather 1px fringe bordering background to reduce color halo
    soft_band = (~mask_bg) & (dist < tolerance * 1.45)
    # Check 4-neighbor adjacency to removed background
    adj_bg = np.zeros((h, w), dtype=bool)
    adj_bg[1:, :] |= mask_bg[:-1, :]
    adj_bg[:-1, :] |= mask_bg[1:, :]
    adj_bg[:, 1:] |= mask_bg[:, :-1]
    adj_bg[:, :-1] |= mask_bg[:, 1:]
    fringe = soft_band & adj_bg
    alpha[fringe] = np.clip((dist[fringe] - tolerance * 0.8) / (tolerance * 0.65), 0.0, 1.0) * 255.0

    out_arr = arr.astype(np.uint8)
    out_arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    out_img = Image.fromarray(out_arr, mode="RGBA")

    bbox = out_img.getbbox()
    if bbox:
        out_img = out_img.crop(bbox)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    out_img.save(output_path)
    return {"status": "success", "output": str(output_path), "size": list(out_img.size)}


def make_seamless_fx(kind: str, color_hex: str, size: int, output_path: Path):
    r, g, b = hex_to_rgb(color_hex)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    cx = (size - 1) / 2.0
    cy = (size - 1) / 2.0
    dist_norm = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2)

    # Universal edge fade: reaches 0.0 well before edges so ZERO straight cutoff ever appears!
    radial_fade = np.clip(1.0 - dist_norm, 0.0, 1.0) ** 1.8

    if kind == "radial-glow":
        alpha = radial_fade * 255.0
    elif kind == "halftone-dots":
        step = max(8, size // 16)
        gx = np.abs((xx % step) - step / 2.0)
        gy = np.abs((yy % step) - step / 2.0)
        rad = step * 0.28 * radial_fade
        dot = (np.sqrt(gx ** 2 + gy ** 2) <= rad).astype(np.float32)
        alpha = dot * radial_fade * 220.0
    elif kind == "halftone-squares":
        step = max(8, size // 16)
        gx = np.abs((xx % step) - step / 2.0)
        gy = np.abs((yy % step) - step / 2.0)
        rad = step * 0.28 * radial_fade
        sq = ((gx <= rad) & (gy <= rad)).astype(np.float32)
        alpha = sq * radial_fade * 220.0
    elif kind == "scanlines":
        stripe = ((yy.astype(np.int32) % 6) < 2).astype(np.float32)
        alpha = stripe * radial_fade * 160.0
    else:
        raise ValueError(f"Unsupported FX kind: {kind}")

    rgba = np.zeros((size, size, 4), dtype=np.uint8)
    rgba[:, :, 0] = r
    rgba[:, :, 1] = g
    rgba[:, :, 2] = b
    rgba[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgba, mode="RGBA").save(output_path)
    return {"status": "success", "kind": kind, "output": str(output_path), "size": [size, size]}


def main():
    parser = argparse.ArgumentParser(description="Create transparent icon cutouts & seamless FX.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cut = sub.add_parser("cutout")
    p_cut.add_argument("--input", required=True)
    p_cut.add_argument("--output", required=True)
    p_cut.add_argument("--tolerance", type=int, default=36)

    p_fx = sub.add_parser("make-fx")
    p_fx.add_argument("--kind", choices=["radial-glow", "halftone-dots", "halftone-squares", "scanlines"], required=True)
    p_fx.add_argument("--color", default="#FFFFFF")
    p_fx.add_argument("--size", type=int, default=256)
    p_fx.add_argument("--output", required=True)

    args = parser.parse_args()
    if args.cmd == "cutout":
        print(json.dumps(cutout_solid_bg(Path(args.input), Path(args.output), args.tolerance), indent=2))
    elif args.cmd == "make-fx":
        print(json.dumps(make_seamless_fx(args.kind, args.color, args.size, Path(args.output)), indent=2))


if __name__ == "__main__":
    main()
