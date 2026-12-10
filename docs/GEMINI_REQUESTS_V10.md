# Gemini Asset Requests — V10 Battle Vertical Slice

Source: `docs/GEMINI_REQUESTS_V10.json` (same data). Visual Master: `mockups/battle_master.html`.
Pixel density rule: battle art is drawn on an 800×450 pixel grid and shown at 1.2× on the 960×540 game canvas, the same pixel size as Brikk's sprites. UI is high-resolution illustration (not pixel art).
Do not deliver text inside images. Send PNG with real alpha. Original designs only.

## BG-LD-01 — Layer 1 Sky/Far, parallax 0.05

| field | value |
|---|---|
| Asset ID | BG-LD-01 |
| Filename | art/bg/lantern_dojo/01_sky.png |
| Usage | Layer 1 Sky/Far, parallax 0.05 |
| Visual Description | Dusk-to-night sky over a mountain dojo: deep violet gradient, a large pale moon upper-right, thin layered clouds lit orange from below. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 1000x450 |
| Aspect Ratio | 16:9 (wide layers 20:9 for parallax overscan) |
| Frame Count | 1 |
| Frame Layout | single image |
| Transparency | opaque |
| Anchor | top-left (0,0) |
| Pivot | n/a |
| Blend Mode | normal |
| Render Layer | BG-1 (behind all) |
| Animation Timing | static |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Night sky only: smooth banded pixel gradient from #2A1D40 at top to #5A3050 near horizon, large pale moon with 2 soft halo rings in upper right third, three thin horizontal cloud bands lit warm orange underneath, a few 1-px stars. Nothing below the horizon line at y=300.
```

**Acceptance Criteria**

- No hard seams when tiled horizontally (left/right edges match)
- Horizon at y≈300
- Max 24 colours
- No characters, buildings or text

## BG-LD-02 — Layer 2 Distant environment, parallax 0.15

| field | value |
|---|---|
| Asset ID | BG-LD-02 |
| Filename | art/bg/lantern_dojo/02_distant.png |
| Usage | Layer 2 Distant environment, parallax 0.15 |
| Visual Description | Silhouetted mountain ridge with a far pagoda and lantern dots, cool haze. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 1000x450 |
| Aspect Ratio | 16:9 (wide layers 20:9 for parallax overscan) |
| Frame Count | 1 |
| Frame Layout | single image |
| Transparency | alpha |
| Anchor | top-left (0,0) |
| Pivot | n/a |
| Blend Mode | normal |
| Render Layer | BG-2 |
| Animation Timing | static |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Distant mountain ridge silhouettes in hazy purple-blue (#3A2C5A to #4A3A6A), a small far pagoda tower on the left third, tiny warm lantern dots along a mountain path, light mist bands. Transparent above the ridge line.
```

**Acceptance Criteria**

- Transparent sky area (true alpha)
- Ridge occupies y 220–330
- Tiles horizontally
- Haze reads as distance (lower contrast than layer 3)

## BG-LD-03 — Layer 3 Midground, parallax 0.35

| field | value |
|---|---|
| Asset ID | BG-LD-03 |
| Filename | art/bg/lantern_dojo/03_midground.png |
| Usage | Layer 3 Midground, parallax 0.35 |
| Visual Description | The Lantern Dojo hall facade: dark wood beams, glowing shoji panels, curved tiled roof edge, red paper lanterns hanging from the eaves. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 1000x450 |
| Aspect Ratio | 16:9 (wide layers 20:9 for parallax overscan) |
| Frame Count | 1 |
| Frame Layout | single image |
| Transparency | alpha |
| Anchor | top-left (0,0) |
| Pivot | n/a |
| Blend Mode | normal |
| Render Layer | BG-3 |
| Animation Timing | static |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Front facade of a large original wooden dojo hall seen straight-on: dark timber posts and beams (#3A2216, #24150E), rows of glowing paper sliding panels (#FFD8A0 lit), curved roof tiles along the top edge, 6 round red-orange paper lanterns hanging at varying heights, a raised wooden veranda along the bottom at y≈330. Center area kept calmer (no stairs, no strong vertical line at x=500) so characters read clearly. Transparent above the roof.
```

**Acceptance Criteria**

- Calm, lower-contrast zone between x 300–700 and y 250–380 (behind characters)
- No staircase in the centre
- Lanterns are separate shapes that can glow
- Pixel grid crisp at 1x

## BG-LD-04 — Layer 4 Battle ground, parallax 1.0 (fixed)

| field | value |
|---|---|
| Asset ID | BG-LD-04 |
| Filename | art/bg/lantern_dojo/04_ground.png |
| Usage | Layer 4 Battle ground, parallax 1.0 (fixed) |
| Visual Description | Polished wooden courtyard floor in mild perspective where both teams stand. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 800x170 |
| Aspect Ratio | 24:5 |
| Frame Count | 1 |
| Frame Layout | single image |
| Transparency | alpha (top edge feathered over 8px dither) |
| Anchor | top-left (0,0) |
| Pivot | n/a |
| Blend Mode | normal |
| Render Layer | BG-4 ground (characters feet at y 332–402 of the 800x450 grid) |
| Animation Timing | static |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Wide polished wooden plank floor in gentle side-view perspective (planks run left-right, slightly converging), warm lantern reflections as soft pixel highlights, a few worn spots and a faint circular training-mark in the centre. Top edge dithers into transparency.
```

**Acceptance Criteria**

- Top 8px dithered transparency
- Even lighting left vs right (no side bias between teams)
- No strong pattern under character feet that fights silhouettes

## BG-LD-05 — Layer 5 Foreground, parallax 1.25

| field | value |
|---|---|
| Asset ID | BG-LD-05 |
| Filename | art/bg/lantern_dojo/05_foreground.png |
| Usage | Layer 5 Foreground, parallax 1.25 |
| Visual Description | Out-of-focus lantern post and maple branch framing the left and right edges. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 1000x450 |
| Aspect Ratio | 20:9 |
| Frame Count | 1 |
| Frame Layout | single image |
| Transparency | alpha |
| Anchor | top-left (0,0) |
| Pivot | n/a |
| Blend Mode | normal |
| Render Layer | BG-5 (above characters, below HUD) |
| Animation Timing | static |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Foreground framing only at the extreme edges: left edge a dark wooden lantern post with a lit stone lantern, right edge a hanging maple branch with a few red leaves; both darker and slightly larger in pixel size to feel close. Everything between x 150 and x 850 fully transparent.
```

**Acceptance Criteria**

- Centre x 150–850 fully transparent
- Never covers the 2x2 formation zones
- Darker values than midground

## BG-LD-06 — Layer 6 Lighting overlay

| field | value |
|---|---|
| Asset ID | BG-LD-06 |
| Filename | art/bg/lantern_dojo/06_light.png |
| Usage | Layer 6 Lighting overlay |
| Visual Description | Warm light pools and god-rays from the lanterns, cool moon rim from upper right. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 800x450 |
| Aspect Ratio | 16:9 (wide layers 20:9 for parallax overscan) |
| Frame Count | 1 |
| Frame Layout | single image |
| Transparency | alpha |
| Anchor | top-left (0,0) |
| Pivot | n/a |
| Blend Mode | add (screen) at 60% |
| Render Layer | LIGHT (above characters, below VFX) |
| Animation Timing | static |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Lighting overlay only on transparent background: soft warm orange light pools under each lantern position, two faint diagonal light shafts from upper left, a cool blue rim glow from the upper right. Banded pixel dithering, no smooth airbrush.
```

**Acceptance Criteria**

- Pure light on transparent black-free alpha
- Looks correct with additive blending
- Does not wash out character faces (max alpha 0.45 over formation zones)

## BG-LD-07 — Layer 7 Ambient particles sprite sheet

| field | value |
|---|---|
| Asset ID | BG-LD-07 |
| Filename | art/bg/lantern_dojo/07_particles.png |
| Usage | Layer 7 Ambient particles sprite sheet |
| Visual Description | Floating embers and lantern fireflies. |
| Reference | mockups/battle_master.html (Visual Master v1); character density: art/brikk/base_idle.png shown at 1.2x on 960x540 |
| Resolution | 8 frames x 16x16 (128x16) |
| Aspect Ratio | 8:1 |
| Frame Count | 8 |
| Frame Layout | 8x1 row |
| Transparency | alpha |
| Anchor | cell centre |
| Pivot | cell centre |
| Blend Mode | add |
| Render Layer | PARTICLES |
| Animation Timing | 10 fps loop |

**Generation Prompt**

```
Original 2D pixel art, premium anime fantasy RPG, side-view battle backdrop, strict pixel grid (no anti-aliased blur, no painterly smudge), limited palette of warm lantern orange #FFB060/#FF9A3D against deep night purple #211632 and navy #111827, gold accents #D4AF37. Native resolution exactly as stated, 1 image pixel = 1 art pixel, no upscaling, no text, no logos, no characters, no watermark. Sprite sheet of 8 frames, 16x16 each, in one row: a tiny glowing ember particle flickering (frames 1–4) and a firefly blink (frames 5–8), warm #FFCF7A core with #FF9A3D glow, 1-px pixel art.
```

**Acceptance Criteria**

- Exact 16x16 cells, no bleed across cells
- Transparent background
- Readable at 1x

## UI-FRAME-01 — All windows (modal) 9-slice frame

| field | value |
|---|---|
| Asset ID | UI-FRAME-01 |
| Filename | art/ui/frame_window.png |
| Usage | All windows (modal) 9-slice frame |
| Visual Description | Ornamental window frame: layered gold rim, corner filigree with diamond gems, dark lacquer centre. |
| Reference | mockups/battle_master.html |
| Resolution | 512x512 |
| Aspect Ratio | 1:1 |
| Frame Count | 1 |
| Frame Layout | single; 9-slice 64/64/64/64 |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Square ornamental window frame designed for 9-slice: 64px border band with double gold rim, engraved vine filigree, diamond-shaped crimson gem at each corner, small gold diamond at the middle of each edge, flat dark purple-to-navy lacquer centre with faint diagonal texture.
```

**Acceptance Criteria**

- Corners fit inside 64px
- Edges tile seamlessly when stretched
- Centre is flat enough for text

## UI-FRAME-02 — Top-centre stage/wave plaque

| field | value |
|---|---|
| Asset ID | UI-FRAME-02 |
| Filename | art/ui/plaque_stage.png |
| Usage | Top-centre stage/wave plaque |
| Visual Description | Hexagonal-ended title plaque. |
| Reference | mockups/battle_master.html |
| Resolution | 800x116 |
| Aspect Ratio | ~7:1 |
| Frame Count | 1 |
| Frame Layout | single; 9-slice 80/0/80/0 |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Wide horizontal title plaque with pointed hexagonal ends, gold rim with gem studs at each point, dark lacquer interior, subtle top highlight.
```

**Acceptance Criteria**

- Interior area at least 720x80 for text
- Ends symmetric

## UI-FRAME-03 — Battle hero card (bottom HUD)

| field | value |
|---|---|
| Asset ID | UI-FRAME-03 |
| Filename | art/ui/card_hero.png |
| Usage | Battle hero card (bottom HUD) |
| Visual Description | Hero card frame with a circular portrait socket on the left. |
| Reference | mockups/battle_master.html |
| Resolution | 368x172 (2x of 184x86) |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Horizontal hero card: circular portrait socket on the left (diameter 156px at 2x) with a gold ring, right side a lacquer panel for name and two bars, gold diamond tabs on left and right edges.
```

**Acceptance Criteria**

- Socket centred at (86,86)
- Ring width ≤ 10px so energy ring can be overlaid
- Works at 1x and 2x

## UI-FRAME-04 — Currency / toast / DPS capsule

| field | value |
|---|---|
| Asset ID | UI-FRAME-04 |
| Filename | art/ui/capsule.png |
| Usage | Currency / toast / DPS capsule |
| Visual Description | Pill capsule with gold rim. |
| Reference | mockups/battle_master.html |
| Resolution | 256x80 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single; 9-slice 40/0/40/0 |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Pill-shaped capsule with gold rim and small gem diamonds on both rounded ends, dark lacquer centre.
```

**Acceptance Criteria**

- Stretchable centre

## UI-BTN-01 — Menu rail + control buttons

| field | value |
|---|---|
| Asset ID | UI-BTN-01 |
| Filename | art/ui/btn_medal.png |
| Usage | Menu rail + control buttons |
| Visual Description | Rounded-square medallion button, 4 states. |
| Reference | mockups/battle_master.html |
| Resolution | 4 frames x 128x128 (512x128) |
| Aspect Ratio | as resolution |
| Frame Count | 4 |
| Frame Layout | 4x1 row (normal, hover, pressed, disabled) |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Four states side by side of the same rounded-square medallion button: normal (gold rim, dark centre), hover (brighter rim, inner glow), pressed (rim darker, centre inset 2px), disabled (desaturated grey-gold). Empty centre for an icon.
```

**Acceptance Criteria**

- Identical silhouette across states
- Pressed reads as pushed in

## UI-BTN-02 — Summon medallion (bottom-right)

| field | value |
|---|---|
| Asset ID | UI-BTN-02 |
| Filename | art/ui/btn_summon.png |
| Usage | Summon medallion (bottom-right) |
| Visual Description | Large round arcane medallion with rotating rune ring as a separate layer. |
| Reference | mockups/battle_master.html |
| Resolution | 2 layers: 192x192 base + 192x192 rune ring |
| Aspect Ratio | as resolution |
| Frame Count | 2 |
| Frame Layout | 2 separate files |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Large round medallion: violet arcane crystal core with soft inner light, triple gold rim with gem studs; second separate image: a transparent rune circle ring to rotate on top.
```

**Acceptance Criteria**

- Ring is a separate file suffix _ring
- Core readable at 90px

## UI-ICON-01 — Menu icon: heroes

| field | value |
|---|---|
| Asset ID | UI-ICON-01 |
| Filename | art/ui/icon_heroes.png |
| Usage | Menu icon: heroes |
| Visual Description | Illustrated icon of a helmeted hero bust with a small sword. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a helmeted hero bust with a small sword, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-ICON-02 — Menu icon: bag

| field | value |
|---|---|
| Asset ID | UI-ICON-02 |
| Filename | art/ui/icon_bag.png |
| Usage | Menu icon: bag |
| Visual Description | Illustrated icon of a leather satchel with a buckle. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a leather satchel with a buckle, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-ICON-03 — Menu icon: pets

| field | value |
|---|---|
| Asset ID | UI-ICON-03 |
| Filename | art/ui/icon_pets.png |
| Usage | Menu icon: pets |
| Visual Description | Illustrated icon of a small fox spirit head. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a small fox spirit head, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-ICON-04 — Menu icon: quest

| field | value |
|---|---|
| Asset ID | UI-ICON-04 |
| Filename | art/ui/icon_quest.png |
| Usage | Menu icon: quest |
| Visual Description | Illustrated icon of a rolled scroll with a seal. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a rolled scroll with a seal, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-ICON-05 — Menu icon: map

| field | value |
|---|---|
| Asset ID | UI-ICON-05 |
| Filename | art/ui/icon_map.png |
| Usage | Menu icon: map |
| Visual Description | Illustrated icon of a folded map with a path line. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a folded map with a path line, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-ICON-06 — Menu icon: shop

| field | value |
|---|---|
| Asset ID | UI-ICON-06 |
| Filename | art/ui/icon_shop.png |
| Usage | Menu icon: shop |
| Visual Description | Illustrated icon of a market stall awning with a coin. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a market stall awning with a coin, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-ICON-07 — Menu icon: settings

| field | value |
|---|---|
| Asset ID | UI-ICON-07 |
| Filename | art/ui/icon_settings.png |
| Usage | Menu icon: settings |
| Visual Description | Illustrated icon of a gear with a gem centre. |
| Reference | mockups/battle_master.html |
| Resolution | 128x128 |
| Aspect Ratio | as resolution |
| Frame Count | 1 |
| Frame Layout | single |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Single illustrated game menu icon of a gear with a gem centre, gold and warm-ivory colours with dark outline, slight 3/4 view, soft rim light, readable at 40px.
```

**Acceptance Criteria**

- Readable at 40px
- Same line weight and lighting as the other UI-ICON files
- No text

## UI-RAR-R — Rarity identity R: portrait ring + badge + card trim

| field | value |
|---|---|
| Asset ID | UI-RAR-R |
| Filename | art/ui/rarity_R.png |
| Usage | Rarity identity R: portrait ring + badge + card trim |
| Visual Description | Rarity R made of brushed steel with one sapphire gem; distinct material and shape, not only colour. |
| Reference | mockups/battle_master.html |
| Resolution | 3 parts: ring 192x192, badge 96x48, card trim 368x172 |
| Aspect Ratio | as resolution |
| Frame Count | 3 |
| Frame Layout | 3 separate files suffix _ring/_badge/_trim |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Rarity set for tier R: (1) circular portrait ring, (2) small banner badge, (3) card trim overlay; material: brushed steel with one sapphire gem. Shape language must differ from other tiers (extra wings/spikes/halo for higher tiers).
```

**Acceptance Criteria**

- Recognisable as its tier in grayscale (shape, not just colour)
- Higher tiers more ornate but trim stays within 14px of edges

## UI-RAR-E — Rarity identity E: portrait ring + badge + card trim

| field | value |
|---|---|
| Asset ID | UI-RAR-E |
| Filename | art/ui/rarity_E.png |
| Usage | Rarity identity E: portrait ring + badge + card trim |
| Visual Description | Rarity E made of amethyst crystal with violet rim light; distinct material and shape, not only colour. |
| Reference | mockups/battle_master.html |
| Resolution | 3 parts: ring 192x192, badge 96x48, card trim 368x172 |
| Aspect Ratio | as resolution |
| Frame Count | 3 |
| Frame Layout | 3 separate files suffix _ring/_badge/_trim |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Rarity set for tier E: (1) circular portrait ring, (2) small banner badge, (3) card trim overlay; material: amethyst crystal with violet rim light. Shape language must differ from other tiers (extra wings/spikes/halo for higher tiers).
```

**Acceptance Criteria**

- Recognisable as its tier in grayscale (shape, not just colour)
- Higher tiers more ornate but trim stays within 14px of edges

## UI-RAR-L — Rarity identity L: portrait ring + badge + card trim

| field | value |
|---|---|
| Asset ID | UI-RAR-L |
| Filename | art/ui/rarity_L.png |
| Usage | Rarity identity L: portrait ring + badge + card trim |
| Visual Description | Rarity L made of polished gold with sun-ray filigree; distinct material and shape, not only colour. |
| Reference | mockups/battle_master.html |
| Resolution | 3 parts: ring 192x192, badge 96x48, card trim 368x172 |
| Aspect Ratio | as resolution |
| Frame Count | 3 |
| Frame Layout | 3 separate files suffix _ring/_badge/_trim |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Rarity set for tier L: (1) circular portrait ring, (2) small banner badge, (3) card trim overlay; material: polished gold with sun-ray filigree. Shape language must differ from other tiers (extra wings/spikes/halo for higher tiers).
```

**Acceptance Criteria**

- Recognisable as its tier in grayscale (shape, not just colour)
- Higher tiers more ornate but trim stays within 14px of edges

## UI-RAR-M — Rarity identity M: portrait ring + badge + card trim

| field | value |
|---|---|
| Asset ID | UI-RAR-M |
| Filename | art/ui/rarity_M.png |
| Usage | Rarity identity M: portrait ring + badge + card trim |
| Visual Description | Rarity M made of prismatic opal shifting cyan to magenta, floating shards; distinct material and shape, not only colour. |
| Reference | mockups/battle_master.html |
| Resolution | 3 parts: ring 192x192, badge 96x48, card trim 368x172 |
| Aspect Ratio | as resolution |
| Frame Count | 3 |
| Frame Layout | 3 separate files suffix _ring/_badge/_trim |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Rarity set for tier M: (1) circular portrait ring, (2) small banner badge, (3) card trim overlay; material: prismatic opal shifting cyan to magenta, floating shards. Shape language must differ from other tiers (extra wings/spikes/halo for higher tiers).
```

**Acceptance Criteria**

- Recognisable as its tier in grayscale (shape, not just colour)
- Higher tiers more ornate but trim stays within 14px of edges

## UI-RAR-S — Rarity identity S: portrait ring + badge + card trim

| field | value |
|---|---|
| Asset ID | UI-RAR-S |
| Filename | art/ui/rarity_S.png |
| Usage | Rarity identity S: portrait ring + badge + card trim |
| Visual Description | Rarity S made of black obsidian with crimson cracks and ember glow; distinct material and shape, not only colour. |
| Reference | mockups/battle_master.html |
| Resolution | 3 parts: ring 192x192, badge 96x48, card trim 368x172 |
| Aspect Ratio | as resolution |
| Frame Count | 3 |
| Frame Layout | 3 separate files suffix _ring/_badge/_trim |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Rarity set for tier S: (1) circular portrait ring, (2) small banner badge, (3) card trim overlay; material: black obsidian with crimson cracks and ember glow. Shape language must differ from other tiers (extra wings/spikes/halo for higher tiers).
```

**Acceptance Criteria**

- Recognisable as its tier in grayscale (shape, not just colour)
- Higher tiers more ornate but trim stays within 14px of edges

## UI-RAR-Z — Rarity identity Z: portrait ring + badge + card trim

| field | value |
|---|---|
| Asset ID | UI-RAR-Z |
| Filename | art/ui/rarity_Z.png |
| Usage | Rarity identity Z: portrait ring + badge + card trim |
| Visual Description | Rarity Z made of pure white void glass with inverted black halo and orbiting glyph dots; distinct material and shape, not only colour. |
| Reference | mockups/battle_master.html |
| Resolution | 3 parts: ring 192x192, badge 96x48, card trim 368x172 |
| Aspect Ratio | as resolution |
| Frame Count | 3 |
| Frame Layout | 3 separate files suffix _ring/_badge/_trim |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Rarity set for tier Z: (1) circular portrait ring, (2) small banner badge, (3) card trim overlay; material: pure white void glass with inverted black halo and orbiting glyph dots. Shape language must differ from other tiers (extra wings/spikes/halo for higher tiers).
```

**Acceptance Criteria**

- Recognisable as its tier in grayscale (shape, not just colour)
- Higher tiers more ornate but trim stays within 14px of edges

## UI-BAR-01 — HP / energy / boss bar skins

| field | value |
|---|---|
| Asset ID | UI-BAR-01 |
| Filename | art/ui/bars.png |
| Usage | HP / energy / boss bar skins |
| Visual Description | Bar frames and fills. |
| Reference | mockups/battle_master.html |
| Resolution | 512x96 sheet |
| Aspect Ratio | as resolution |
| Frame Count | 6 |
| Frame Layout | 6 rows |
| Transparency | alpha |
| Anchor | centre |
| Pivot | centre |
| Blend Mode | normal |
| Render Layer | HUD |
| Animation Timing | static |

**Generation Prompt**

```
Original premium anime fantasy RPG game UI element, high-resolution illustrated (NOT pixel art), polished metallic antique gold #D4AF37 to bright gold #FFE29A bevels, dark purple #211632 and navy #111827 lacquered surfaces with subtle fabric/engraved texture, soft inner shadows, small gem inlays, crisp edges, transparent background (real alpha, no checkerboard, no green screen), no text, no letters, no numbers, centered, no perspective. Sprite sheet of bar skins: slim unit HP frame (gold hairline), hero-card bar frame, boss bar frame with skull-free crest ends and phase notch markers, plus fill textures green, blue, crimson, each a separate row.
```

**Acceptance Criteria**

- Fills are separate rows
- Boss frame ends symmetric
