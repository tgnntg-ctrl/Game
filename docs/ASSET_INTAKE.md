# Asset Intake Protocol — Pixel Spirit Clash

> **Rule:** don't draw characters in code anymore (Canvas pixel arrays / SVG). Every character image must come from a file sent to us. A character without an image shows an empty frame that says it's waiting for one.

## 1. File types to send

| Type | Used where | Recommended format |
|---|---|---|
| **Showcase / Team Profile** | EQUIPPED TEAM, profile card, battle card, summon page, Index | Transparent PNG, front or 3/4 view, full body |
| **Sprite Sheet** | Battle animations + the VIEW button | PNG, frames laid out as a grid (transparent background, or a solid color for chroma key) |
| **Skill Cut-in Portrait** | Banner when a skill is used | PNG, half body or bust (no huge zoom on the face) |

## 2. What to tell us with each Sprite Sheet

1. **Frame size**: `frameWidth × frameHeight`. If the frames aren't on an even grid, send the coordinates of each frame instead.
2. **Row/column of each animation**: Front/View, Idle Loop, Idle Fidget, Basic Attack, Skill Attack, Hurt (if any), VFX (if separate).
3. **Frame count and speed (fps)** for each animation.
4. **Foot point (anchor)**: where the character's feet sit inside the frame.
5. **Background**: transparent, or a solid color (give the hex code).

Until the spec arrives, we don't render anything and don't resize the image.

## 3. Rendering rules (already built)

- `imageSmoothingEnabled = false` on every canvas, and `image-rendering: pixelated` on every image (nearest-neighbor, no blur).
- Frames are cut to exact positions with `sliceFrames()`, which supports 3 layouts:
  - `{row, col, frames}`: a full grid laid out by row
  - `{start, frames}`: frames numbered continuously
  - `{rects:[[x,y,w,h], ...]}`: frames at irregular positions
- Background removal with `chromaKey()`:
  - `null`: already-transparent file
  - `{color:'#rrggbb', tol:24}`: remove a solid color
  - `{auto:true, tol:10}`: remove background connected to the image edges; it stops at the character's dark outline
- VFX is a separate layer: skill effects and slash marks are drawn on their own canvas, layered over the character without touching the sprite.

## 4. Config template (CHAR_REGISTRY)

```js
registerChar({
  id:'raiden', heroId:'raiden',
  name:'Raiden Shadow', rarity:'M',            // R E L M S Z
  role:'assassin', position:'front',           // front | back
  element:'storm', tagline:'Character tagline',
  basic:{name:'Thunder Slash', desc:'...'},
  skill:{name:'Thunderstorm Burst', desc:'...'},
  assets:{
    profile:{src:'art/raiden_profile.png', chroma:null},
    cutin:{src:'art/raiden_cutin.png', chroma:null, focusY:.3},
    sheet:{src:'art/raiden_sheet.png', chroma:{auto:true},
           frameWidth:128, frameHeight:128, anchor:{x:64,y:120},
           charHeight:100, battleHeight:32}
  },
  animations:{
    idle:{row:1, frames:6, fps:8, loop:true},
    fidget:{row:2, frames:4, fps:6},
    attack:{row:3, frames:6, fps:14},
    skill:{row:4, frames:8, fps:8},
    hurt:{row:3, col:0, frames:1}
  }
});
```

## 5. The 20-character roster plan

RARE 6 · EPIC 6 · LEGEND 4 · MYTHIC 2 · SECRET 1 · ZERO 1 (track it on the **MORE → ASSETS** page in-game)

| Slot | Character | Profile | Sheet | Cut-in |
|---|---|---|---|---|
| MYTHIC | Raiden Shadow | ✓ (front from the sheet) | ✓ | — (using the profile instead) |
| LEGEND | Flame Fist Ryugo | ✓ (front from the sheet) | ✓ | — (using the profile instead) |
| RARE | Kaito (BASE/EVO/MAX) | ✓ (from master variant 1) | ✓ (per form) | ✓ (per form) |
| The other 17 | Waiting for images | | | |

## 6. Characters with multiple forms (`forms`) — e.g. KAITO

When one character has separate art for each evolution tier (BASE / EVO / MAX), use `forms:[...]` instead of `assets` + `animations`. There is one entry per evo tier (index = `evo`):

```js
registerChar({id:'kaito', heroId:'kaito', name:'Kaito', rarity:'R', position:'front', role:'fighter', element:'storm',
 forms:[{base:'art/kaito/', charHeight:125, battleHeight:32,
   anims:{idle:{src:'base_idle.png', fw, fh, ax, ay, frames:8, fps:8, loop:true},
          attack:{..., impact:4}, skill2:{..., impact:6}, skill:{..., impact:6}, ...},
   vfx:{slash:{...}, burst:{...}}, vfxUse:{hit:'slash', ult:'burst'},
   profile:'base_profile.png', cutin:'base_cutin.png', battleAnims:[...]}, /* EVO */ {...}, /* MAX */ {...}]});
```

- Each animation is its own strip, and every frame keeps its own foot anchor (`ax, ay`).
- Frames are cut by ownership: every shape belongs to the frame whose cell contains its centre, and it is kept whole even when it reaches past the cell edge (large VFX no longer get clipped). Pieces of neighbouring frames are left out.
- `impact` = the frame where the blade connects; damage lands at the middle of that frame. The game delays damage and the skill effect until that frame, with the VFX on a separate layer (`sprVfx`).
- Only `idle/walk/run` loop. `evolve` plays once when evolving (BASE→EVO, EVO→MAX).
- Build the files with `python3 -I tools/build_kaito.py <asset_dir> art/kaito`, then `python3 -I tools/kaito_registry.py index.html art/kaito/manifest.json` to refresh the registry data in `index.html`. It detects frames from the art itself (dark outline / foreground projection) and writes `art/kaito/manifest.json`, which records the frame counts that were verified.

### KAITO — verified results
| Form | Weapon | Battle | Ultimate | Notes |
|---|---|---|---|---|
| BASE | single katana | idle 8 · fidget 6 · attack 8 · skill2 10 · skill 10 | Tempest Edge | 07_combat uses a different outfit (white coat) → kept for the VIEW page only |
| EVO | twin blades | idle 8 · fidget 6 · attack 8 · skill2 7 · skill 12 | Twin Gale Tempest | 07_combat uses a different outfit → VIEW page only |
| MAX | sovereign stormblade | idle 8 · fidget 8 · attack 9 · skill2 9 · skill 11 + run/dodge/hit/defeat | Heaven-Splitting Storm Edge | 07_combat matches → used in battle |

The master sheet uses `combined_variant_1` (one full body per form, no duplicate views). It is used for the profile image only; the separate parts are not used, because there are full animation frames for every move.
