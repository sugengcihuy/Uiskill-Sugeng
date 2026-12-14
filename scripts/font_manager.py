#!/usr/bin/env python3
"""
Portable Font Checker & Auto-Installer (`font_manager.py`)
Checks installed fonts and installs missing Google Fonts / TTF / OTF per-user
without requiring Administrator privileges on Windows.

Usage:
  python font_manager.py list [--filter poppins]
  python font_manager.py check --font "Press Start 2P"
  python font_manager.py install --font "Press Start 2P"
  python font_manager.py recommend --style sci-fi-hud
"""

import argparse
import ctypes
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

STYLE_FONT_MAP = {
    "clean-ui": ["Poppins", "Montserrat", "Inter"],
    "simulator-glossy": ["Fredoka", "Poppins", "Luckiest Guy"],
    "radial-glass-neon": ["Poppins", "Montserrat"],
    "dark-neon": ["Poppins", "Space Grotesk", "Inter"],
    "anime-rpg": ["Cinzel", "Poppins", "Rajdhani"],
    "event-cartoon": ["Luckiest Guy", "Fredoka", "Bangers"],
    "pixel-bold": ["Press Start 2P", "Silkscreen", "VT323"],
    "medieval-rpg": ["Cinzel", "MedievalSharp", "Uncial Antiqua"],
    "sci-fi-hud": ["Orbitron", "Chakra Petch", "Rajdhani"],
    "tactical-fps": ["Black Ops One", "Teko", "Russo One"],
    "cozy-kawaii": ["Fredoka", "Quicksand", "Nunito"],
}

UA_CHROME = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)


def get_font_dirs():
    dirs = []
    if os.name == "nt":
        win_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
        local_dir = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"
        for d in (win_dir, local_dir):
            if d and d.exists():
                dirs.append(d)
    elif sys.platform == "darwin":
        for d in (Path("/System/Library/Fonts"), Path("/Library/Fonts"), Path.home() / "Library" / "Fonts"):
            if d.exists():
                dirs.append(d)
    else:
        for d in (Path("/usr/share/fonts"), Path.home() / ".local" / "share" / "fonts"):
            if d.exists():
                dirs.append(d)
    return dirs


def list_installed_fonts():
    entries = {}
    for d in get_font_dirs():
        for ext in ("*.ttf", "*.otf", "*.ttc"):
            for p in d.rglob(ext):
                entries[p.stem.lower()] = str(p)

    if os.name == "nt":
        try:
            import winreg
            for hive, sub in [
                (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts"),
                (winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows NT\CurrentVersion\Fonts"),
            ]:
                try:
                    with winreg.OpenKey(hive, sub) as k:
                        i = 0
                        while True:
                            try:
                                name, val, _ = winreg.EnumValue(k, i)
                                entries[name.lower()] = str(val)
                                i += 1
                            except OSError:
                                break
                except OSError:
                    pass
        except ImportError:
            pass
    return entries


def is_font_installed(font_name: str):
    needle = re.sub(r"[^a-z0-9]", "", font_name.lower())
    installed = list_installed_fonts()
    matches = []
    for k, v in installed.items():
        clean_k = re.sub(r"[^a-z0-9]", "", k)
        if needle and needle in clean_k:
            matches.append({"name": k, "path": v})
    return len(matches) > 0, matches


def fetch_google_font_files(font_family: str):
    # Query Google Fonts CSS2 API with a legacy/desktop UA or fetch raw TTF URLs
    q = urllib.parse.quote_plus(font_family)
    css_url = f"https://fonts.googleapis.com/css2?family={q}:wght@400;600;700;800;900"
    req = urllib.request.Request(css_url, headers={"User-Agent": "Mozilla/4.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        css = resp.read().decode("utf-8", errors="replace")
    urls = re.findall(r"url\((https://fonts\.gstatic\.com/[^)]+\.(?:ttf|otf))\)", css)
    if not urls:
        # Fallback: try bare family query (for display/single-weight fonts like Press Start 2P / Luckiest Guy)
        css_url2 = f"https://fonts.googleapis.com/css2?family={q}"
        req2 = urllib.request.Request(css_url2, headers={"User-Agent": "Mozilla/4.0"})
        with urllib.request.urlopen(req2, timeout=20) as resp2:
            css2 = resp2.read().decode("utf-8", errors="replace")
        urls = re.findall(r"url\((https://fonts\.gstatic\.com/[^)]+\.(?:ttf|otf))\)", css2)
    return list(dict.fromkeys(urls))


def install_font_windows_user(font_files: list[Path], family_name: str):
    import winreg
    dest_dir = Path(os.environ["LOCALAPPDATA"]) / "Microsoft" / "Windows" / "Fonts"
    dest_dir.mkdir(parents=True, exist_ok=True)
    installed_paths = []
    reg_path = r"Software\Microsoft\Windows NT\CurrentVersion\Fonts"
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, reg_path) as key:
        for idx, src in enumerate(font_files):
            dst = dest_dir / src.name
            shutil.copy2(src, dst)
            reg_label = f"{family_name}" if len(font_files) == 1 else f"{family_name} {src.stem}"
            ext_tag = "(OpenType)" if dst.suffix.lower() == ".otf" else "(TrueType)"
            winreg.SetValueEx(key, f"{reg_label} {ext_tag}", 0, winreg.REG_SZ, str(dst))
            try:
                ctypes.windll.gdi32.AddFontResourceW(str(dst))
            except Exception:
                pass
            installed_paths.append(str(dst))
    try:
        HWND_BROADCAST = 0xFFFF
        WM_FONTCHANGE = 0x001D
        ctypes.windll.user32.SendMessageTimeoutW(HWND_BROADCAST, WM_FONTCHANGE, 0, 0, 2, 1000, None)
    except Exception:
        pass
    return installed_paths


def install_font(font_family: str, direct_url: str | None = None):
    already, existing = is_font_installed(font_family)
    if already and not direct_url:
        return {"status": "already_installed", "font": font_family, "matches": existing[:5]}

    tmp_dir = Path.home() / ".cache" / "uiskill_fonts" / re.sub(r"[^a-zA-Z0-9_-]", "_", font_family)
    tmp_dir.mkdir(parents=True, exist_ok=True)
    downloaded: list[Path] = []

    if direct_url:
        req = urllib.request.Request(direct_url, headers={"User-Agent": UA_CHROME})
        data = urllib.request.urlopen(req, timeout=30).read()
        if direct_url.lower().endswith(".zip"):
            with zipfile.ZipFile(io.BytesIO(data)) as zf:
                for member in zf.namelist():
                    if member.lower().endswith((".ttf", ".otf")) and "__MACOSX" not in member:
                        out = tmp_dir / Path(member).name
                        out.write_bytes(zf.read(member))
                        downloaded.append(out)
        else:
            ext = ".otf" if direct_url.lower().endswith(".otf") else ".ttf"
            out = tmp_dir / f"{font_family.replace(' ', '')}{ext}"
            out.write_bytes(data)
            downloaded.append(out)
    else:
        urls = fetch_google_font_files(font_family)
        if not urls:
            raise RuntimeError(f"No .ttf/.otf font URLs found on Google Fonts for '{font_family}'. Pass --url with a .ttf/.zip link.")
        for idx, u in enumerate(urls):
            req = urllib.request.Request(u, headers={"User-Agent": UA_CHROME})
            data = urllib.request.urlopen(req, timeout=30).read()
            ext = ".otf" if ".otf" in u.lower() else ".ttf"
            fname = f"{font_family.replace(' ', '_')}_{idx}{ext}"
            out = tmp_dir / fname
            out.write_bytes(data)
            downloaded.append(out)

    if os.name == "nt":
        paths = install_font_windows_user(downloaded, font_family)
    elif sys.platform == "darwin":
        dest = Path.home() / "Library" / "Fonts"
        dest.mkdir(parents=True, exist_ok=True)
        paths = []
        for p in downloaded:
            d = dest / p.name
            shutil.copy2(p, d)
            paths.append(str(d))
    else:
        dest = Path.home() / ".local" / "share" / "fonts" / font_family.replace(" ", "_")
        dest.mkdir(parents=True, exist_ok=True)
        paths = []
        for p in downloaded:
            d = dest / p.name
            shutil.copy2(p, d)
            paths.append(str(d))
        subprocess.run(["fc-cache", "-f"], check=False)

    return {
        "status": "installed",
        "font": font_family,
        "files": paths,
        "note": "Restart FigCraft desktop app once if it was already open so its font picker refreshes.",
    }


def main():
    parser = argparse.ArgumentParser(description="Portable Font Checker & Installer")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list")
    p_list.add_argument("--filter", default="")

    p_chk = sub.add_parser("check")
    p_chk.add_argument("--font", required=True)

    p_ins = sub.add_parser("install")
    p_ins.add_argument("--font", required=True)
    p_ins.add_argument("--url", default=None)

    p_rec = sub.add_parser("recommend")
    p_rec.add_argument("--style", required=True)

    args = parser.parse_args()
    if args.cmd == "list":
        all_f = list_installed_fonts()
        filt = args.filter.lower().strip()
        out = {k: v for k, v in sorted(all_f.items()) if not filt or filt in k}
        print(json.dumps({"count": len(out), "fonts": out}, indent=2))
    elif args.cmd == "check":
        ok, matches = is_font_installed(args.font)
        print(json.dumps({"font": args.font, "installed": ok, "matches": matches[:10]}, indent=2))
    elif args.cmd == "install":
        print(json.dumps(install_font(args.font, args.url), indent=2))
    elif args.cmd == "recommend":
        fams = STYLE_FONT_MAP.get(args.style.lower(), ["Poppins", "Montserrat"])
        report = []
        for f in fams:
            ok, _ = is_font_installed(f)
            report.append({"font": f, "installed": ok})
        print(json.dumps({"style": args.style, "recommendations": report}, indent=2))


if __name__ == "__main__":
    main()
