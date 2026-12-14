# Local & Bundled Roblox UI Asset Catalog (Portable)

All paths below are relative to the skill root (`./resources/`).
Use `python scripts/find_assets.py --query "<keyword>"` to resolve exact paths automatically across `./resources/`, workspace `./assets/`, or custom `FIGCRAFT_ASSET_DIRS`.

## 1. KekUIEssentials Textures & Decorative FX (`./resources/mntahan_icon/`)
- **Stud / Surface Tiles (`scale_mode: "tile"`, `scale: 0.25`):** `kek_universal.png`, `kek_stud.png`, `kek_weld.png`
- **Halftones (Corner-anchored `blend: "overlay"`, `opacity: 0.14–0.36`, NEVER floating cut-off inside cards):**
  - `kek_square_halftone_1.png` .. `kek_square_halftone_5.png`
  - `kek_circle_halftone_1.png` .. `kek_circle_halftone_12.png`
- **Glows, Rays, Sparkles & Theme FX (`blend: "screen"` / `"lighten"` / `"overlay"`):**
  - `rays_effect.png`, `kek_sparkle_1.png` .. `11.png`, `kek_spark_1.png` .. `12.png`, `kek_light_1.png` .. `3.png`
  - `kek_galaxy_1.png` .. `2.png`, `quelly_spiral_1.png` .. `7.png`, `kek_circle_magic_1.png` .. `2.png`
  - `kek_flame_1.png` .. `6.png`, `kek_speedlines_1.png` .. `2.png`, `kek_slash_1.png` .. `4.png`, `kek_smoke_1.png` .. `4.png`
  - `kek_chain_1.png` .. `7.png`, `kek_circle_1.png` .. `8.png`, `kek_design_1.png` .. `6.png`

## 2. Primary Cartoony Icons (`./resources/mntahan_icon/`)
Available in 3 outline weights (`Icons Stroke 50/`, `Icons Stroke 25/`, `Icons/`):
- **Shop & Economy:** `shop.png`, `vip.png`, `gift.png`, `gift locked.png`, `trade.png`, `coin.png`, `coin pile.png`, `coin chest.png`, `money.png`, `money pile.png`, `money chest.png`, `gem.png`, `gem pile.png`, `gem chest.png`, `diamond.png`, `diamond pile.png`, `diamond chest.png`
- **Pets & Eggs:** `egg default.png`, `egg golden.png`, `egg rainbow.png`, `pet paw.png`, `pet storage.png`, `pet storage multiple.png`
- **Boosts & Progression:** `boost potion.png`, `luck.png`, `level up.png`, `rebirth.png`, `achievement.png`, `leaderboard.png`
- **Navigation & Controls:** `settings.png`, `inventory.png`, `map.png`, `menu.png`, `search.png`, `notification.png`, `social.png`, `favorite.png`, `confirm.png`, `cancel.png`, `lock.png`, `unlock.png`

## 3. Extended Game & UI Packs (`./resources/icon_ui/`)
- **`AxePNG/` (72 Fantasy/Elemental Weapons):** `Galaxy Axe(Mythic).png`, `Flame Axe(Rare).png`, `Frost Axe(Rare).png`, `Heavenly Axe(Epic).png`, `Demon Axe(Legendary).png`, `Devil's Axe(Godly).png`, `Neon Axe(Legendary).png`, `Shadow Axe(Rare).png`, `Iron Axe(UnCommon).png`, `Stone Axe(Common).png`, etc.
- **`Currency/`:** `Robux_White.png`, `Robux_Green.png`, `Coin.png`
- **`General/`:** `Crown.png`, `Shopping_Cart.png`, `Settings.png`, `Egg.png`, `Paw.png`, `Energy.png`, `Heart.png`, `Star.png`, `Rocket.png`, `Skull.png`, `Clock.png`, `Bell.png`, `Eye.png`, `Stats.png`, `Trade.png`, `Robux_Gold.png`, `Volume_Up.png`, `Verified.png`, `Script.png`
- **`MozertFreeIconPack/`:** `robux.png`, `coin.png`, `blue gem.png`, `purple gem.png`, `clover.png`, `codes.png`, `gift.png`, `pets.png`, `rebirth.png`, `settings.png`, `spinner.png`, `trading.png`
- **`Ui/`:** `Close_icon.png`, `Check_icon.png`, `Hamburger.png`, `Arrow_Up/Down/Left/Right.png`, `User.png`, `Warning.png`
- **`20ICONS_Icons/`**, **`Random/`**, **`Social Media/`**, **`Free Icon Pack 3.0.1 (Basic)/`**, **`Raven Icons/`**, **`256px/`**, **`SVG/`**.

## 4. Custom & Generated Assets (`./resources/generated/`)
- When no local icon/texture fits a custom style, generate a solid-background icon via `image-generator` and run:
  `python scripts/asset_maker.py cutout --input raw.png --output ./resources/generated/<name>.png`
- For guaranteed-seamless glow/halftone/scanline textures with `0%` edge fade:
  `python scripts/asset_maker.py make-fx --kind radial-glow --color "#38BDF8" --size 256 --output ./resources/generated/glow.png`
