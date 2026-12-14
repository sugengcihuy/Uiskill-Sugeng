# FigCraft MCP JSON Recipes

Copy-ready patterns for `batch` / `node.create` calls. Replace `STUD_HASH`, `HALFTONE_HASH`, `ROBUX_HASH`, `GIFT_HASH` with hashes obtained from `inspect_document` or `image.place`.

## 1. Tiled Stud Texture Layer (scale 0.25)
```json
{
  "type": "rectangle",
  "name": "Studs Texture FX",
  "x": -4,
  "y": -4,
  "width": 180,
  "height": 220,
  "props": {
    "blend": "overlay",
    "opacity": 0.65,
    "fills": [
      {
        "type": "image",
        "image": "<STUD_HASH>",
        "scale_mode": "tile",
        "scale": 0.25,
        "rotation": 3,
        "blend": "screen",
        "opacity": 1.0,
        "visible": true
      }
    ]
  }
}
```

## 2. Diagonal Glossy Shine Streaks (Pair)
```json
[
  {
    "type": "frame",
    "name": "Shine Streak 1 FX",
    "x": 34,
    "y": -24,
    "width": 18,
    "height": 280,
    "props": {
      "rotation": -26.7,
      "effects": [{ "type": "layerBlur", "blurType": "uniform", "radius": 4, "visible": true }],
      "fills": [{
        "type": "linearGradient",
        "blend": "overlay",
        "from": [0.5, 0],
        "to": [0.5, 1],
        "stops": [
          { "position": 0, "color": "#FFFFFFFF" },
          { "position": 1, "color": "#FFFFFF00" }
        ]
      }]
    }
  },
  {
    "type": "frame",
    "name": "Shine Streak 2 FX",
    "x": 62,
    "y": -24,
    "width": 8,
    "height": 280,
    "props": {
      "rotation": -26.7,
      "effects": [{ "type": "layerBlur", "blurType": "uniform", "radius": 4, "visible": true }],
      "fills": [{
        "type": "linearGradient",
        "blend": "overlay",
        "from": [0.5, 0],
        "to": [0.5, 1],
        "stops": [
          { "position": 0, "color": "#FFFFFFFF" },
          { "position": 1, "color": "#FFFFFF00" }
        ]
      }]
    }
  }
]
```

## 3. Double-Layer Chunky Text (`Melon Squishy`)
```json
[
  {
    "type": "text",
    "name": "Buy Button Label Shadow",
    "text": "Buy",
    "x": 0,
    "y": 9,
    "width": 90,
    "props": {
      "fontFamily": "Melon Squishy",
      "fontSize": 19,
      "textAlign": "center",
      "fill": "#000000"
    }
  },
  {
    "type": "text",
    "name": "Buy Button Label",
    "text": "Buy",
    "x": 0,
    "y": 6,
    "width": 90,
    "props": {
      "fontFamily": "Melon Squishy",
      "fontSize": 19,
      "textAlign": "center",
      "fill": "#FFFFFF",
      "stroke": "#000000",
      "strokeAlign": "inside",
      "strokeWeight": 0.8
    }
  }
]
```

## 4. 3D Tactile Action Button (Green "Buy")
```json
{
  "type": "frame",
  "name": "Buy Button",
  "x": 9,
  "y": 156,
  "width": 90,
  "height": 43,
  "props": {
    "clip": true,
    "cornerRadius": 7,
    "fill": "#074211",
    "stroke": "#000000",
    "strokeAlign": "outside",
    "strokeWeight": 1.8
  },
  "children": [
    {
      "type": "frame",
      "name": "Button Top Frame",
      "x": 0,
      "y": 0,
      "width": 90,
      "height": 38,
      "props": {
        "clip": true,
        "cornerRadius": 7,
        "fills": [{
          "type": "linearGradient",
          "from": [0.5, 0],
          "to": [0.5, 1],
          "stops": [
            { "position": 0, "color": "#38E54D" },
            { "position": 0.45, "color": "#5BFF6B" },
            { "position": 1, "color": "#0F8A24" }
          ]
        }],
        "strokeAlign": "inside",
        "strokeWeight": 1.2,
        "strokes": [{
          "type": "linearGradient",
          "blend": "overlay",
          "from": [0.5, 0],
          "to": [0.5, 1],
          "stops": [
            { "position": 0, "color": "#FFFFFFCC" },
            { "position": 1, "color": "#FFFFFF11" }
          ]
        }]
      },
      "children": [
        "...shine + double-layer Buy text..."
      ]
    }
  ]
}
```

## 5. Dark Price Pill Frame with Robux Icon
```json
{
  "type": "frame",
  "name": "Price Pill Frame",
  "x": 24,
  "y": 122,
  "width": 105,
  "height": 26,
  "props": {
    "clip": true,
    "cornerRadius": 6,
    "fill": "#00000066",
    "stroke": "#FFFFFF33",
    "strokeAlign": "inside",
    "strokeWeight": 1
  },
  "children": [
    {
      "type": "rectangle",
      "name": "Robux Icon",
      "x": 20,
      "y": 5,
      "width": 16,
      "height": 16,
      "props": {
        "fills": [{
          "type": "image",
          "image": "<ROBUX_HASH>",
          "scale_mode": "fit",
          "scale": 1,
          "rotation": 0,
          "opacity": 1,
          "visible": true
        }]
      }
    },
    {
      "type": "text",
      "name": "Price Label Shadow",
      "text": "149",
      "x": 42,
      "y": 5,
      "props": { "fontFamily": "Melon Squishy", "fontSize": 16, "textAlign": "left", "fill": "#000000" }
    },
    {
      "type": "text",
      "name": "Price Label",
      "text": "149",
      "x": 42,
      "y": 3,
      "props": { "fontFamily": "Melon Squishy", "fontSize": 16, "textAlign": "left", "fill": "#FFF176" }
    }
  ]
}
```

## 6. Radial-Glass Neon Button (`Subtract` Corner Bevel + Corner Overlays)
1. **Outer Button Frame (`Shop Button`, `105×105`, `cornerRadius: 5`, `clip: true`):**
   - `fills`: `[{"type": "radialGradient", "from": [0.5, 0.5], "to": [0.515, 1.141], "stops": [{"position": 0, "color": "#FF0000"}, {"position": 1, "color": "#350000"}]}]`
   - `strokes`: `[{"type": "linearGradient", "blend": "overlay", "from": [0.5, 0], "to": [0.5, 1], "stops": ["#FF0000", "#630000"]}]`, `strokeAlign: "inside"`, `strokeWeight: 1`
   - `effects`: `[{"type": "dropShadow", "color": "#00000040", "offset": [0, 4], "radius": 4}]`
2. **Nested `Subtract` Glass Corner Arcs (`Corner Arcs Vector` via `bool.subtract`):**
   - Create `Ring Outer Temp` (`100×100`, `x: 2, y: 2`, `cornerRadius: 5`) and `Ring Inner Temp` (`98×98`, `x: 3, y: 3`, `cornerRadius: 5`), run `bool.subtract` -> `Ring 1px Temp`.
   - Create `Diagonal Cut Temp` (`116×169`, `rotation: -37.33`, positioned across center diagonal of `Ring 1px Temp`), select `[Ring 1px Temp, Diagonal Cut Temp]` and run `bool.subtract` -> rename result to `Corner Arcs Vector`.
   - Style `Corner Arcs Vector` with `effects: [{"type": "glass", "depth": 20, "frost": 4, "refraction": 0.8, "dispersion": 0.5, "lightAngle": 54, "lightIntensity": 1.0}]` and diagonal `linearGradient` fill (`#F10000` -> `#420000`).
3. **Opposite-Corner Overlay FX (`blend: "overlay"`):**
   - `Halftone Bottom-Left FX` (`kek_square_halftone_3`, `x: -40, y: 44, 100×100, opacity: 0.54`) + `Halftone Top-Right FX` (`rotation: -140.82, opacity: 0.36`).
   - `Center Glow FX` (`kek_light_3`, `x: 14.5, y: 11, 76×83, layerBlur: 1`).
   - 2 pairs of `Sparkle TL FX` / `Sparkle BR FX` (`kek_sparkle_1`, `27×27` + `20×19`) at Top-Left and Bottom-Right (`rotation: -146.48`).
   - Centered oversized icon (`Shop Icon`, `119×120` at `x: -7, y: -4`) on top!

## 7. `Clean UI` Neon-Border Square Button (`Store Button` / `Profile Button` / `Settings Button`)
- **Outer Button Wrapper (`Store Button`, `clip: false`, `112×118`)** so the bottom uppercase label can sit cleanly across/over the bottom border:
  - **Inner Card Frame (`Store Card Frame`, `112×112`, `cornerRadius: 14`, `clip: true`):**
    - `fills`: Deep dark tinted gradient (e.g. Store Green `#0A3818` → `#031409`, or Profile Cyan `#0A3552` → `#041422`)
    - `strokes`: `[{"type": "solid", "color": "#38E858"}]`, `strokeAlign: "inside"`, `strokeWeight: 3.5`
    - `effects`: Soft neon outer glow `dropShadow` (`color: "#38E85855"`, `radius: 10`, `offset: [0, 0]`)
    - **Subtle Backdrop:** 2 faint diagonal stripes (`#FFFFFF12`, `rotation: -26°`) + faint `kek_square_halftone_3` (`opacity: 0.14`, `blend: "overlay"`).
    - **Crisp White Inner Corner Brackets (`Subtract`):** `Frame(100×100, r: 9)` minus `Frame(96×96, r: 7, +2,+2)` minus diagonal center cut (`rotation: -42°`) → crisp `2px` white inner corner arcs at TL & BR (`opacity: 0.85`).
    - **4-Point Sparkle Pairs:** Vector 4-point diamond stars (`M10 0 Q10 10 20 10 Q10 10 10 20 Q10 10 0 10 Q10 10 10 0 Z`, fill `#86EFAC` / `#FFFFFF`) in pairs (14px + 8px) at Top-Right and Bottom-Left!
    - **Monochrome Pastel-Glowing Icon:** Crisp vector icon in `#86EFAC` (for Green) / `#93E2FF` (for Cyan) with soft matching `dropShadow` glow!
  - **Bottom-Edge Label (`Poppins Black`, `14px`, uppercase):** Centered at `y: 96` over the bottom border, pastel text color matching the icon (`#86EFAC`) + crisp `#000000` inside/outside stroke (`1.5px`) + hard shadow.

## 8. `Clean UI` Stepped-Notch Card (`////` Open Slashes + Seamless Halo / Corner Halftones)
- **NEVER** put a closed box with slashes on top of a flat border, and **NEVER** place bounded square PNG textures centered inside a card where rectangular edges cut off visibly (`terpotong`).
- Build the card (`<Item> Card Frame`) in 4 clearly named layers inside a `clip: false` wrapper:
  1. `Card Interior Frame` (`clip: false`): first child `Notch Mask Vector` (`vector`, `isMask: true`) with the stepped-notch SVG path (`M 0 {shelf+r} Q 0 {shelf} {r} {shelf} L {shelf_end} {shelf} L {shelf_end+chamfer} {top_y} L {w-r} {top_y} ... Z`), followed by `Card Background Frame` (radial gradient), `Icon Halo FX` (`ellipse` radial gradient fading to `0%` opacity), and opposite-corner `Halftone Corner FX` (`kek_square_halftone_3`) tucked past the card edges (`blend: "overlay"`, `opacity: 0.14`).
  2. `Card Border Vector` (`vector`, `fill: "none"`, `stroke` matching card neon hue, `strokeWeight: 2.5`, optional bottom gap around `Bottom Star Vector` using `M {cx+gap/2} {h} ... L {cx-gap/2} {h}`).
  3. `Tech Slashes Vector` (`vector`): 4 crisp slanted parallelograms (`M {x+slant} 0 L {x+slant+w} 0 L {x+w} {bot} L {x} {bot} Z`) sitting cleanly inside the stepped-down open top-left shelf without any enclosing box stroke!
  4. Content (`Corner Brackets Vector`, `Sparkles FX`, `<Item> Icon`, `Title Label`, and `Buy Button` / `Gift Button`).
