# Uiskill-Sugeng — Universal Roblox & Game UI Skill for FigCraft

Skill *all-in-one* portabel untuk merancang dan membangun UI Game / Roblox bergaya apa pun secara **live step-by-step di FigCraft** lewat MCP — lengkap dengan **8,500+ aset ikon & FX terkurasi**, **auto-installer font Google Fonts**, **pembuat ikon transparan & efek seamless**, dan **aturan Anti-Slop Game UI**.

---

## Fitur Utama

1. **Universal Style DNA Engine (`SKILL.md` v2):**
   Tidak terbatas pada 1 gaya — mendukung **7 preset kalibrasi penuh** (`clean-ui`, `simulator-glossy`, `radial-glass-neon`, `dark-neon`, `anime-rpg`, `event-cartoon`, `pixel-bold`) serta style custom apa pun (*Medieval RPG*, *Tactical FPS*, *Sci-Fi Hologram*, *Cozy Kawaii*, dsb.).
2. **Game UI Anti-Slop Delivery Gate:**
   - Melarang status pill SaaS generik (`[● Connected: ...]`), gimmick prefix `\\ ✦`, emoji Unicode sebagai ikon, dan efek tekstur yang terpotong (`terpotong`) di tengah card.
   - Menggunakan geometri asli *stepped-notch* (`////` terbuka tanpa stroke bawah) + *bottom-star gap*, `Subtract` *corner brackets*, dan ikon yang sesuai konteks fungsi.
3. **8,500+ Aset Lokal Portabel (`resources/`):**
   Seluruh ikon & dekorasi (`mntahan_icon/` + `icon_ui/`) langsung dibundel dengan resolver portabel [`scripts/find_assets.py`](scripts/find_assets.py) tanpa path user yang *hardcoded*.
4. **Pembuat Ikon & Tekstur Sendiri (`scripts/asset_maker.py`):**
   - `cutout`: Ubah gambar ber-background polos dari AI (`image-generator`) menjadi PNG RGBA transparan rapi memakai `PIL` + `numpy`.
   - `make-fx`: Generate *radial glow*, *halftone*, dan *scanlines* dengan *edge fade* ke `0%` sehingga tidak pernah terlihat garis potongan kotak.
5. **Auto Check & Install Font (`scripts/font_manager.py`):**
   Mengecek font terpasang dan otomatis mengunduh & menginstall Google Fonts (`Poppins`, `Fredoka`, `Press Start 2P`, `Cinzel`, `Orbitron`, `Black Ops One`, dll.) per-user di Windows (`%LOCALAPPDATA%\Microsoft\Windows\Fonts`), macOS, dan Linux tanpa perlu Admin/UAC.
6. **Live Canvas Streaming (`scripts/stream_build.py`):**
   Membangun UI bertahap dengan `$ref` resolution, `bool.subtract`, `isMask`, `image.place`, dan `proto.interaction.add` (`smartAnimate`) langsung di layar FigCraft.

---

## Struktur Direktori

```text
Uiskill-Sugeng/
├── SKILL.md                    # Instruksi utama Universal Style Engine + Anti-Slop Gate
├── README.md                   # Dokumentasi instalasi & penggunaan
├── scripts/
│   ├── stream_build.py         # Live FigCraft MCP command streamer
│   ├── font_manager.py         # Cek & auto-install font Google Fonts (Windows/macOS/Linux)
│   ├── find_assets.py          # Pencari aset lintas resources/, workspace, & path lokal
│   └── asset_maker.py          # Cutout PNG transparan + generator FX seamless
├── references/
│   ├── styles-gallery.md       # Spesifikasi visual 7 preset + Clean UI varian
│   ├── recipes.md              # Resep JSON/SVG siap pakai (Subtract, Stepped-Notch, 3D Lip)
│   └── assets-index.md         # Katalog aset & konvensi penggunaan
└── resources/
    ├── mntahan_icon/           # Tekstur FX (halftone, rays, sparkle, flame, galaxy) & 44 game icons
    ├── icon_ui/                # AxePNG, Currency, General, Mozert, Raven Icons, Free Icon Pack, dll.
    └── generated/              # Folder output ikon/FX hasil generate custom
```

---

## Cara Pasang (Install Skill)

### Antigravity / Gemini / Codex / Claude
Clone repository ini langsung ke direktori skills Anda (contoh di Windows PowerShell):

```powershell
git clone https://github.com/sugengcihuy/Uiskill-Sugeng.git "$env:USERPROFILE\.gemini\config\skills\figcraft-roblox-ui"
```

Atau di macOS / Linux:

```bash
git clone https://github.com/sugengcihuy/Uiskill-Sugeng.git ~/.gemini/config/skills/figcraft-roblox-ui
```

### Prasyarat Python (untuk `asset_maker.py`)
```bash
pip install pillow numpy
```
*(Script `stream_build.py`, `find_assets.py`, dan `font_manager.py` hanya memakai library standar Python 3.9+.)*

### Koneksi FigCraft MCP
1. Jalankan FigCraft Desktop dengan kontrol port `9123`:
   ```powershell
   "C:\Program Files\ArtCraft\FigCraft\figcraft.exe" --control 9123
   ```
2. Pastikan `mcp_config.json` menjalankan `figcraft-cli mcp --attach 9123`.
