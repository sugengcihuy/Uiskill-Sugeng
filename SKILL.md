---
name: figcraft-roblox-ui
description: >-
  Universal Roblox & Game UI design + live FigCraft streaming skill. Supports
  any UI style via a 8-parameter Style DNA Engine, built-in presets (Clean UI,
  Simulator Glossy, Radial-Glass Neon, Dark Neon, Anime RPG, Event Cartoon,
  Pixel Bold), strict Game UI Anti-Slop Gate, 8,500+ bundled portable icons & FX,
  custom icon cutout & seamless FX generation, automatic Windows/macOS/Linux font
  installation, live step-by-step canvas streaming, and prototype linking.
---

# FigCraft Universal Game UI — All-in-One Live System (v2)

Design, generate assets/fonts for, and **visibly stream-build ANY Game / Roblox UI style live onto the user's FigCraft canvas** with zero generic AI slop.

---

## 1. Universal Style DNA Engine (Build ANY Style)

Whenever the user asks for a style — whether one of the 7 built-in presets OR a brand-new genre (*Medieval Wood/Parchment*, *Tactical Military FPS*, *Sci-Fi Hologram*, *Cozy Pastel Kawaii*, *Paper/Origami*, *Glassmorphic HUD*) — **first resolve these 8 Style DNA tokens** before creating nodes:

1. **Silhouette & Geometry:** Corner radius vs bevel/chamfer/skew, 3D bottom lip (`5–8px`) vs crisp flat frame, or stepped-notch SVG/`bool.subtract` cutout.
2. **Surface Material & Fill:** Matte dark, radial neon (`radialGradient`), liquid glass (`glass` frost + refraction), stud tile, brushed metal, or warm parchment/wood.
3. **Border & Framing:** Outer `#000` comic stroke (`2–4px`), bright neon rim (`2–3.5px`), thin gold/cyan recessed inner tray border, or double ornamental trim.
4. **Light & Texture Discipline:** Diagonal shimmer bands, corner-only halftones masked cleanly with `isMask`, or radial glow ellipses fading smoothly to `0%` edge alpha.
5. **Typography Pairing:** Choose a genre-appropriate bold display font and **verify/auto-install it first** via `scripts/font_manager.py`.
6. **Color Hierarchy (60 / 30 / 10):** `60%` deep container ground, `30%` card/panel surfaces, `10%` saturated CTA / rarity / active-state accents.
7. **Icon & Asset Strategy:** Search bundled `./resources/` first (`scripts/find_assets.py`), craft native SVG `vector` icons for crisp modern/tech UIs, or create custom PNG icons/FX (`image-generator` + `scripts/asset_maker.py`).
8. **Prototype & Interaction Motion:** Multi-tab/multi-screen links using `proto.interaction.add` (`smartAnimate`, `dissolve`, `slideIn`).

Read [references/styles-gallery.md](./references/styles-gallery.md) for the **7 pre-calibrated presets** (`clean-ui`, `simulator-glossy`, `radial-glass-neon`, `dark-neon`, `anime-rpg`, `event-cartoon`, `pixel-bold`) and [references/recipes.md](./references/recipes.md) for copy-ready JSON/SVG recipes.

### 1B. Reference-First Adaptation Mode (When User Provides Reference Images or Canvas Frames)

Whenever the user uploads 1+ reference images or points to a FigCraft node (`"buat seperti gambar ini"` / `"lihat Frame 4"`), **enter Reference Override Mode** BEFORE building anything:

1. **Override Built-In Presets:** Do NOT blindly default to `clean-ui` or `simulator-glossy` and do **NOT** leak foreign ornaments (e.g., never inject 4-point sparkles, `////` stepped-notches, studs, or neon card borders if the reference doesn't use them!).
2. **Reverse-Engineer Exact Visual DNA:**
   - *If a FigCraft frame/node is referenced:* Call `get_node {id, depth}` to read exact `fills` (linear/radial gradient stops + handles), `strokes`, `cornerRadius`, `effects` (`glass`, `dropShadow`, `layerBlur`), `bool.subtract` geometry, font family/weight, and texture hashes.
   - *If an image/screenshot is uploaded:* Extract all 5 visual layers explicitly:
     1. **Shapes & Silhouettes:** Real-world shaped props (e.g., tapered brake/gas pedals) vs chamfered frames vs rounded windows vs skewed banners.
     2. **Materials & Fills:** Brushed aluminum, smoked carbon, matte wood/parchment, frosted glass, flat solid, or multi-stop glossy gradient.
     3. **Borders, Depth & Accents:** Metallic rims, `#000` comic strokes, 3D lips, hex bolts/rivets, gauge arcs, or open notches.
     4. **Typography & Tone:** Match the reference's font family/case/weight/italic slant — check & install via `scripts/font_manager.py` if absent.
     5. **Exclusion List (Crucial!):** Explicitly note what the reference *omits* (e.g., *"no corner sparkles, no halftone, no 3D lip"*) so no unwanted style bleeds in.
3. **Live Parity Check & Persist Option:** Verify the finished `screenshot` side-by-side against the user's reference until visual fidelity matches, then save the distilled DNA/recipe into [references/styles-gallery.md](./references/styles-gallery.md) and [references/recipes.md](./references/recipes.md) when the user confirms they want to reuse that style.

---

## 2. Game UI Anti-Slop Delivery Gate (Hard Bans)

Unlike web/SaaS `antislop-ui` rules that forbid dark mode, neon glows, and gradients, **Game UI uses high-energy color, lighting, and tactile framing purposefully** — while enforcing strict anti-slop discipline:

1. **NO Generic AI / SaaS Status Pills:** NEVER draw flat tinted rounded boxes with a `1px` bright stroke and circle dot (`[● Connected: ...]`). Every badge, status tag, and indicator must match genuine game UI craft.
2. **NO `\\ ✦` / `// ✦` Text-Prefix Gimmicks:** NEVER put rotated double-slash bars + stars in front of section titles (`FEATURED PASSES`, etc.) or metadata labels. Use clean bold outlined typography (with at most 1 matching icon if appropriate).
3. **NO Unicode Emoji Icons:** NEVER use `★`, `⚡`, `🔥`, `●`, `↳` inside FigCraft text layers. Use crisp SVG `vector` shapes or local PNG icons.
4. **NO Visibly Cut-Off FX Edges (`Terpotong` Ban):** NEVER place bounded square textures (`rays_effect`, `kek_circle_halftone_*`, `kek_flame_*`) floating mid-card where horizontal/vertical edges slice visibly behind icons. Tuck halftones cleanly past clipped corners (via `isMask` or `clip: true`), or use radial gradient ellipses / `asset_maker.py make-fx` with `0%` edge fade.
5. **True Stepped-Notch `////` Tech Tabs (No Closed Box Over Flat Border):** NEVER put a closed bordered rectangle containing slashes on top of an unbroken horizontal card border. Step the top-left neon border *down* with a `~45°` diagonal chamfer to form an open shelf, float **4 open slanted parallelograms** inside it, and break the bottom border cleanly around any bottom-center 4-point star.
6. **Context-Accurate Icons Only:** NEVER put unrelated icons (e.g., shopping trolley or lightning bolt) on UI Bridge, Animation, or utility controls. Match every icon strictly to its action.
7. **No Repetitive Texture Reuse:** Never spam the same 1–2 textures across every card; diversify FX and icons by item theme.
8. **Heavy Game Typography + Crisp Contrast:** Use heavy/bold display weights (`Poppins Black/ExtraBold`, `Melon Squishy`, `Montserrat`, `Fredoka`, `Cinzel`, `Orbitron`, `Press Start 2P`, etc.) paired with crisp `#000000` outline + hard shadow — never thin weights on dark/colorful panels.
9. **NO Generic / Ambiguous Node Names:** NEVER leave default names (`Frame 1`, `Frame 4`, `Rectangle 2`, `Ellipse 1`, `Vector 3`, `Group`, `Text`, `image`) or unclear names (`Buy Top`, `Price Pill`, `Shopping_Cart`). Every node must clearly state its role per Section 2B.

---

## 2B. Clear Semantic Layer Naming Standard

Every node created on the FigCraft canvas MUST have a **human-readable, role-explicit name** (`<Purpose> <Role>`) so anyone inspecting the layers panel—or exporting to Roblox Studio/code—immediately knows what each layer is:

| UI Element | Required Naming Pattern | Clear Examples | Forbidden Examples |
| :--- | :--- | :--- | :--- |
| **Root Screen / Modal** | `<Topic> Screen` / `<Topic> Window` | `Shop Window`, `Racing HUD Screen`, `Admin Panel Window` | `Frame 1`, `Main`, `Screen` |
| **Containers / Cards / Trays** | `<Purpose> Frame` / `<Item> Card Frame` | `Header Frame`, `Items Grid Frame`, `VIP Card Frame`, `Price Pill Frame`, `Button Top Frame` | `Frame 4`, `Card Body`, `Box`, `Buy Top`, `Price Pill` |
| **Scroll / Grid Areas** | `<Topic> Scroll Frame` / `<Topic> Grid Frame` | `Passes Grid Frame`, `Chat Scroll Frame` | `List`, `Scrolling`, `Grid` |
| **Interactive Buttons / Tabs** | `<Action> Button` / `<Tab> Tab Button` | `Buy Button`, `Gift Button`, `Close Button`, `Store Tab Button` | `Buy`, `Shopping_Cart`, `Btn1`, `Close Frame` |
| **Icons & Artwork** | `<Subject> Icon` / `<Subject> Image` | `Shop Icon`, `Robux Icon`, `Cart Icon`, `Crown Icon`, `Player Avatar Image` | `image 1`, `Cart`, `Asset`, `Icon` |
| **Text & Shadows** | `<Purpose> Label` (`+ Label Shadow`) | `Title Label`, `Price Label`, `Price Label Shadow`, `Buy Button Label` | `Text`, `Label`, `149` |
| **Bars / Inputs / Toggles** | `<Topic> Bar Frame` / `Input Frame` / `Toggle Button` | `EXP Bar Track Frame`, `EXP Bar Fill Frame`, `Search Input Frame`, `OpenUse Toggle Button` | `Bar`, `Input`, `Check` |
| **Decorative FX / Overlays** | `<Effect> FX` | `Center Glow FX`, `Diagonal Shine FX`, `Halftone Top-Right FX`, `Studs Texture FX`, `Rays Backdrop FX`, `Sparkles TL FX` | `kek_light_3`, `kek_square_halftone_3`, `shine_1`, `studs` |
| **Masks / Borders / Vectors** | `<Purpose> Vector` / `<Shape> Mask Vector` | `Notch Mask Vector`, `Card Border Vector`, `Corner Brackets Vector`, `Tech Slashes Vector`, `Corner Arcs Vector` | `Subtract`, `Vector 9`, `ClipMask` |

**Hierarchy Rules:**
- **Frame stays a `Frame`, Button stays a `Button`, Icon stays an `Icon`:** Never name a clickable CTA `<Action> Frame` or `<Subject> Icon`, and never name a non-clickable decorative badge `<Something> Button`.
- **Rename every imported PNG/FX immediately:** Never leave raw asset filenames (`kek_square_halftone_3.png`, `kek_light_3.png`, `rays_effect.png`, `1234.png`) on the canvas — rename every decorative layer to `<Effect> FX` (`Halftone Top-Right FX`, `Center Glow FX`, `Rays Backdrop FX`, `Sparkles TL FX`).
- **Keep child layers scoped & unique:** Inside a card or button, name parts clearly (e.g., `Buy Button` → `Button Top Frame`, `Diagonal Shine FX`, `Button Label Shadow`, `Button Label`). For repeated grid items, differentiate each card (`Starter Pack Card Frame`, `VIP Pass Card Frame`, or `Item 1 Card Frame` .. `Item 8 Card Frame`).

---

## 3. Portable Assets, Custom Icons & Seamless FX

All bundled assets live inside `./resources/` (`mntahan_icon/`, `icon_ui/`, `generated/`). See [references/assets-index.md](./references/assets-index.md).

- **Search Bundled & Local Assets (`8,500+` PNG/SVG/WebP):**
  ```bash
  python scripts/find_assets.py --query "crown" --limit 15
  python scripts/find_assets.py --query "halftone" --kind fx
  ```
  Resolves automatically across `<skill>/resources/`, workspace `./assets/`, `FIGCRAFT_ASSET_DIRS`, and user `~/Pictures/` folders.
- **Create Custom Transparent Icons (`image-generator` + `asset_maker.py`):**
  1. Generate a single isolated object centered on a flat solid contrasting backdrop (no floor shadow, no grid) via `image-generator`.
  2. Convert to a trimmed transparent RGBA PNG:
     ```bash
     python scripts/asset_maker.py cutout --input raw_icon.png --output resources/generated/custom_icon.png
     ```
- **Generate Seamless Edge-Faded FX (`asset_maker.py make-fx`):**
  ```bash
  python scripts/asset_maker.py make-fx --kind radial-glow --color "#38BDF8" --size 256 --output resources/generated/glow_cyan.png
  python scripts/asset_maker.py make-fx --kind halftone-dots --color "#FFFFFF" --size 256 --output resources/generated/ht_soft.png
  ```
- **Native SVG `vector` Icons:** For `clean-ui`, `dark-neon`, or futuristic HUD icons, create clean multi-path `vector` nodes + `bool.subtract` directly in FigCraft.

---

## 4. Automatic Font Checking & Installation

Never guess whether a font is installed. Always check first and install missing Google Fonts automatically (zero Admin UAC needed on Windows):

```bash
# Check recommendations for a style
python scripts/font_manager.py recommend --style sci-fi-hud

# Check a specific font
python scripts/font_manager.py check --font "Press Start 2P"

# Auto-download & install per-user (Windows %LOCALAPPDATA%\Microsoft\Windows\Fonts, macOS ~/Library/Fonts, Linux ~/.local/share/fonts)
python scripts/font_manager.py install --font "Orbitron"
```
*(If FigCraft desktop was already open when a brand-new font was installed, ask the user to restart FigCraft once so its font list refreshes.)*

---

## 5. Live Step-by-Step FigCraft Streaming Workflow

1. **Pre-Check Canvas (Token-Saving):** Call `inspect_document` with `{depth: 2, fields: ["name", "absoluteBounds"]}` to find free canvas coordinates or target parent frames.
2. **Write Command Sequence + Stream Live:**
   Build a JSON list of commands (`node.create`, `node.set`, `bool.subtract`, `image.place`, `proto.interaction.add`, `edit.delete` with `"as"` and `"$ref"`) and run:
   ```bash
   python scripts/stream_build.py --commands path/to/build_ui.json --port 9123 --delay-ms 45
   ```
   Wait for every layer, `Subtract` bracket, sparkle, icon, and text to animate sequentially onto the user's live FigCraft canvas.
3. **Interactive Prototype Links:** Connect tabs and modal triggers using `proto.interaction.add` (`trigger: {type: "onClick"}`, `action: {type: "navigate", dest: ...}`, `transition: {type: "smartAnimate"}`, `durationMs: 250`).
4. **Visual & Layer-Tree Audit & Save:** Capture `screenshot` (`scale: 2, maxSize: 1800`), inspect via `read_file` against the Section 2 Anti-Slop Delivery Gate, verify via `get_node` that every layer name clearly identifies its role (`Frame`, `Button`, `Icon`, `Label`, `FX`, `Vector`) with zero generic `Frame N`/`Rectangle N` names, polish any flaw, and call `save_file`.

---

## 6. Connection Setup (FigCraft MCP)

- Launch FigCraft Desktop with `--control 9123` (e.g. Windows target: `"C:\Program Files\ArtCraft\FigCraft\figcraft.exe" --control 9123`).
- Configure MCP client (`mcp_config.json`) to run `figcraft-cli mcp --attach 9123` (or set `FIGCRAFT_CLI` env var if installed in a custom path).
- Never spawn a hidden FigCraft desktop instance in the background if the user wants to watch the build live.
