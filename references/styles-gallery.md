# Roblox UI Style Presets (Distilled from User's 12 References)

Select the preset matching the user's request, or blend elements when appropriate.

## Preset 1: `simulator-glossy` (Default — Special Shop / Rebirth / Daily Rewards / Spin Wheel / Testing)
- **Shell:** Clean steel/slate-blue body (`#2B415C → #142132`) with subtle stud/halftone texture, thick `#000000` outer border (`3–3.5px`), and `6–8px` dark bottom 3D lip.
- **Header:** Bold full-width or slightly raised colored bar (Cyan, Red/Pink, Orange/Gold, or Purple) with studs + subtle stripes/halftone, **oversized theme icon popping slightly outside the left/top edge**, crisp bold title (`Melon Squishy` or `Poppins Black` with thick `#000` stroke + hard drop shadow), optional currency badge (`250 +`), and bold red `X` close button.
- **Cards:** Distinct color-coded 3D-lip cards with **unique layered FX per card** (`kek_rays`, `kek_sparkle`, `kek_flame`, `kek_galaxy`, `quelly_spiral`, `kek_speedlines`, `kek_circle_magic`, `kek_stud`/`kek_universal`, circle & square halftones) + subtle diagonal blur shine streaks (`-26.7°`).
- **Hero/Exclusive Card:** Rainbow/iridescent or cosmic galaxy gradient with `EXCLUSIVE` / `BEST VALUE` / `LIMITED` badge.
- **Action Buttons:** Integrated bright glossy green 3D **Buy** button (`Robux_White.png` + bold price, e.g. `499`) paired with a contrasting glossy purple/magenta or cyan **Gift** button (`gift.png`).

## Preset 2: `dark-neon` (Sleek Dark Shop / Team Select / Modern HUD)
- **Shell:** Deep obsidian charcoal `#0D0B10` / `#121118` rounded window (`cornerRadius: 14–16`), clean thin white horizontal divider under header, minimal red `<` or `X` button.
- **Cards:** Dark saturated translucent fills (deep amber, cobalt navy, plum magenta, crimson) with **bright glowing 2px colored border** + subtle bottom glow reflection + crisp subtle wave/light backdrop (`kek_light_*`).
- **Typography:** Clean uppercase/title-case **`Poppins Black` / `Poppins Bold`** + crisp smaller description text (`Poppins SemiBold`), no thick comic outlines on body copy.
- **Action Buttons:** Glowing neon-green rounded pill (`R$99`, `R$149`) paired with a compact glowing purple gift square on its left.

## Preset 3: `anime-rpg` (Summon Banner / Dark Fantasy Unit Inventory)
- **Shell:** Dark charcoal/obsidian interior (`#0A0B10`), beveled metallic silver/gold or cyan-glow outer border, sharp geometric/diamond corner ornaments.
- **Header:** Angled glowing energy banner or ornate crest bar on top-left (cyan flame/slash or purple-gold crest) with sharp diamond-framed `X` button on top-right.
- **Cards & Grids:** Rarity-bordered dark glowing squares (Red/Purple/Orange/Cyan/Gold glow + radial spotlight + corner halftone), sleek dark stat pills (`100 DMG`, `125 DEF`), rainbow/gradient pity/progress bars, and bold glowing action buttons (`Equip Best`, `Summon x1 / x3`).
- **Typography:** Bold sharp sans (`Poppins ExtraBold` / `Montserrat Black` / `aAsianNinja` for dramatic anime headers) with crisp thin dark stroke.

## Preset 4: `event-cartoon` (Advent Calendar / Halloween Shop / Cartoony Options / Dynamic Miners)
- **Shell:** Thick high-contrast `#000000` comic outlines (`3–4px`), playful asymmetric or skewed header ribbon, **seasonal/themed decorations overflowing outside frame corners** (pumpkins, stars, ribbons, fish/bubbles, candy canes).
- **Cards & Controls:** Bold bright colors, starburst rays behind hero prizes, tilted/perspective accent cards (`Miners` style), chunky pill rows with icon + bold outlined text + bright green/red `ON/OFF` toggle switches and rounded sliders (`Options` style).
- **Typography:** Heavy playful display (`Melon Squishy`, `dumbnerd`, `Poppins BlackItalic`) with thick black stroke (`1.5–2px`) + solid black hard drop shadow.

## Preset 5: `pixel-bold` (Minecraft / Retro Blocky Bold)
- **Shell:** Crisp low-radius (`2–4px`) chunky beveled frames with thick `#000000` borders and `kek_stud.png` / `kek_universal.png` blocky grid backdrops.
- **Typography:** `Press Start 2P` (when installed) or bold chunky uppercase (`Poppins Black` / `Melon Squishy`) with crisp unblurred hard shadow (`+3px Y`).

## Preset 6: `radial-glass-neon` (`Frame 4` Signature HUD / Compact Square Icon Button)
Distilled directly from the user's `Frame 4` (Red & Neon Purple variants on `Slide 16:9`):
- **Container (`105×105`, `cornerRadius: 5`, `clip: true`):**
  - **Radial Gradient Fill (`kind: "radial"`):** Center handle at `[0.5, 0.5]`, `to: [0.515, 1.141]` (elliptical spread) from **pure saturated neon (`0.0`)** to **deep dark edge (`1.0`)**:
    - Crimson Red: `#FF0000` (`0.0`) → `#350000` (`1.0`)
    - Neon Purple: `#BC00FF` (`0.0`) → `#300035` (`1.0`)
    - *(Same formula for Cyan `#00E5FF → #002638`, Green `#00FF66 → #003314`, Gold `#FFB800 → #382200`)*
  - **Inside Overlay Rim Stroke (`strokeAlign: "inside"`, `strokeWeight: 1.0`, `blend: "overlay"`):** Vertical linear gradient (`[0.5, 0] → [0.5, 1]`) from full bright accent (`0.0`) to mid-dark (`1.0`, e.g. `#630000` / `#5A0063`).
  - **Drop Shadow:** `offset: [0, 4]`, `radius: 4`, `color: #00000040`.
- **Nested `Subtract` Boolean Cut (Liquid-Glass Corner Bevel Arcs):**
  1. **Inner `Subtract` (`100×100` at `x: ~2, y: ~2`):** `Frame(100×100, r: 5)` MINUS `Frame(98×98, r: 5)` offset `(+1, +1)` → produces a razor-thin **`1px` rounded outline ring**.
  2. **Outer `Subtract`:** That `1px` ring MINUS a rotated diagonal bar (`116×169`, `rotation: -37.33°`, `x: ~52, y: -45` relative to ring) that cuts out the middle diagonal → **leaves ONLY the Top-Left and Bottom-Right curved corner arcs!**
  3. **Finish on Outer `Subtract`:**
     - **Glass Effect:** `type: "glass"`, `depth: 20`, `frost: 4`, `refraction: 0.8`, `dispersion: 0.5`, `lightAngle: 54`, `lightIntensity: 1.0`.
     - **Diagonal Linear Gradient Fill:** `from: [0.5, 0]`, `to: [0.76, 0.90]`, bright highlight (`#F10000` / `#BC00FF` at `0.0`) → deep shadow (`#420000` / `#420038` at `1.0`).
- **Diagonal Corner Overlay Decorations (ALL `blend: "overlay"`):**
  - **Halftones (`kek_square_halftone_3`) at Opposite Corners (NEVER covering center):**
    - Bottom-Left (`100×100`, `x: -40, y: 44`, `opacity: 0.54`, `rotation: 0°`)
    - Top-Right (`100×100`, `x: 168.7, y: 20.5`, `opacity: 0.36`, `rotation: -140.82°`)
  - **Center Halo Glow (`kek_light_3`):** `76×83` centered at `x: 14.5, y: 11`, `blend: "overlay"`, `layerBlur radius: 1.0`.
  - **4 Sparkles (`kek_sparkle_1`) in Opposite-Corner Pairs:**
    - Top-Left pair: `(x: 0, y: 1, 27×27)` + `(x: 14.5, y: 3.85, 20×19)`
    - Bottom-Right pair (rotated `-146.48°`!): `(27×27)` + `(20×19)` tucked in the bottom-right corner.
- **Icon:** Slightly oversized (`119×120` centered at `x: -7, y: -4` inside `105×105`), subtle filter (`contrast: -0.35, highlights: -0.1, saturation: -0.2, shadows: 0.35`) so light/metallic icons pop cleanly without washing out.

## Preset 7: `clean-ui` (Clean Roblox UI — Distilled from User's 4 Clean UI References)
Modern, crisp, dark-first Roblox UI with sharp neon borders, clean monochrome/vector icons, and geometric accents (NOT noisy 3D simulator lips, and NOT plain web SaaS pills):

### A. Clean HUD Square Icon Button (`PROFILE`, `STORE`, `SETTINGS`, `QUESTS`)
- **Outer Shell (`100×100` – `120×120`, `cornerRadius: 12–14`):**
  - **Dark Tinted Radial/Vertical Interior:** Deep rich dark tint matching the button color (e.g., Blue `#0C3B59 → #041524`, Green `#0E4D24 → #03170A`, Slate `#2E333B → #15181C`, Olive-Gold `#3B4008 → #181B03`).
  - **Bright Neon Solid Border:** `3–3.5px` crisp bright stroke (`#54C6FF`, `#32E855`, `#9CA3AF`, `#E2F042`) with soft outer glow (`dropShadow` matching the border color at ~40% opacity) + optional `1px` dark outer backing.
- **Subtle Surface Texture (Keep `opacity` low `0.06–0.16` so it stays CLEAN!):**
  - 2–3 faint diagonal light bands (`#FFFFFF10`, rotated `-26°` to `-32°`).
  - Very subtle corner halftone (`kek_square_halftone_3`, `blend: "overlay"`, `opacity: 0.14–0.22`) at opposite corners.
- **Crisp White Inner Corner Brackets (`Subtract` or Thin `2px` L-Arcs):**
  - Thin crisp white/light-pastel corner arcs (`~2px` thick) tucked `~5–7px` inside the **Top-Left** and **Bottom-Right** corners (built with nested `Subtract` or crisp vector paths).
- **2 Pairs of Crisp 4-Point Vector Sparkles:**
  - Clean solid white/pastel 4-point diamond stars (1 medium `14–15px` + 1 small `9px`) tucked at **Top-Right** and **Bottom-Left**.
- **Monochrome Glowing Icon + Bottom-Edge Label:**
  - Clean flat/vector monochrome icon tinted bright pastel matching the theme (`#A6E3FF`, `#86EFAC`, `#A1A1AA`, `#FEF08A`) with subtle soft outer glow (`dropShadow` matching neon color).
  - Bold uppercase **`Poppins Black` / `Montserrat Black` (`14–18px`)** label centered right across/above the bottom border (`PROFILE`, `STORE`, `SETTINGS`, `QUESTS`) with a crisp `#000000` stroke (`1.5–1.8px`) so it reads effortlessly.

### B. Clean Tech / Hotbar Slot Card (6-Color Slots + XP Bar — True Stepped-Notch Silhouette)
- **Stepped-Notch Neon Card Border:** Deep dark tinted radial interior with subtle corner halftone (anchored cleanly past the card edges — never cut off mid-card!). The top-left of the card border **steps down cleanly** (`~8px`) with a `45°` angled chamfer rising back to the main top edge, forming an **open recessed shelf** (NOT a separate closed box sitting on top of a flat border!).
- **Open Slanted `////` Stripes:** **4 crisp slanted parallelograms** (`/ / / /`, ~30° slant) sit inside the open top-left notch without any enclosing box stroke over/around them and without the card's border slicing underneath them.
- **Bottom-Center 4-Point Star Notch:** The bottom neon border **gaps/notches cleanly** around a centered 4-point diamond star so the stroke stops on both sides of the star cleanly.

### C. Clean Dark Gacha / Inventory Modal (`Skull Gacha`)
- **Outer Shell:** Matte dark charcoal (`#1A1D24`, `cornerRadius: 14`, `#000` outer stroke), housing a recessed darker inner tray (`#0F1116`) framed by a **clean thin `1.5–2px` gold/accent border (`#D99B26`)**.
- **Curved / Rounded Accent Header:** Rounded-bottom warm gold/orange banner (`Skull Gacha`) with faint halftone + bold outlined icon + clean `Poppins Black` white title.
- **Rarity Grid Cards:** Dark tinted square cards with subtle halftone + **bright `2.5px` rarity border** (Grey/Green/Blue/Purple/Gold/Red), **`40%` rate text at Top-Right**, clean outlined icon in center, and uppercase rarity (`COMMON`, `EPIC`, `SECRET`) at **Bottom-Center**.

### D. Clean Skewed Store (`Store` with Protruding Tabs)
- **Skewed/Trapezoid Dark Container** with `2.5px` bright cyan outline (`#38BDF8`), **angled cyan header ribbon** protruding top-left, small square icon tabs protruding along top & left borders, and vibrant sunburst-ray item cards inside.
