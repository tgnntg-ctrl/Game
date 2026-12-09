# Character Asset Spec — KAITO Project

Standard for character art delivered by the external art team. A character that meets this spec
goes into the game **without any edit to core game logic**:

```
art/<id>/pack.json        ← data (name, rarity, skills, points, VFX colours)
art/<id>/forms.json       ← sprite sheet table (sizes, frames, anchors)
art/<id>/*.png            ← images
python3 -I tools/build_packs.py   ← validate + bundle to art/packs.js
```

Approved Character Masters (`art/kaito/`, `art/rook/`) are **read-only**. New versions are delivered
as new files, which go through review before any replacement.

---

## 1. Folder & naming convention

| Pattern | Meaning | Example |
|---|---|---|
| `art/<id>/` | one folder per character; `<id>` = lowercase a–z, 0–9 | `art/kaito/` |
| `<form>_<anim>.png` | horizontal sprite strip, one row | `base_idle.png`, `evo_attack.png` |
| `<form>_vfx_<key>.png` | character-specific VFX strip | `max_vfx_slash.png` |
| `<form>_profile.png` | full-body portrait (transparent) | `base_profile.png` |
| `<form>_face.png` | square face portrait for small slots | `evo_face.png` |
| `<form>_faces.png` | expression sheet, square cells | `max_faces.png` |
| `<form>_cutin.png` | ultimate cut-in bust | `base_cutin.png` |
| `summon.png` | summon reveal artwork (one per character) | `summon.png` |
| `<file>_shiny.png` | dedicated shiny variant of any file above (optional) | `base_idle_shiny.png` |

`<form>` is one of `base` (form 1), `evo` (form 2), `max` (form 3). All 3 forms are required.

## 2. Image standards

| Asset | Size | Frames | Background | Notes |
|---|---|---|---|---|
| Battle sprite strip | cell height 64–160 px; width per cell fits the pose | idle 4–8, attack 4–8, skill 6–12 | transparent RGBA | Strip width = `fw × frames`, exactly. No padding between cells. |
| Profile | 100–400 px tall | 1 | transparent | Full body, facing right, feet at bottom edge |
| Face | 96×96 or 144×144 | 1 | transparent | Head + shoulders |
| Cut-in | ≈360×360 | 1 | transparent | Bust, dramatic angle, used during ultimates |
| Summon artwork | 720×960 (3:4) | 1 | transparent | Hero pose, used by the rarity reveal cinematic |
| VFX strip | any | 6–12 | transparent, black-free | Drawn with additive blend; keep bright on dark |

* Pixel art: hard edges, no anti-aliased halo against transparency, no JPEG.
* Facing: every sprite faces **right**. The engine mirrors enemies.
* Light: top-left key light, consistent across forms.

## 3. Animations

Required per form: `idle`, `attack`, `skill`. Optional: `skill2`, `run`, `dash`, `fidget`, `hit`,
`guard`, `dodge`, `victory`, `defeat`, `evolve`.

The engine adds code motion on top (dash-in, strike, return, squash, afterimage, hit stop,
camera shake), so 4–8 frames per action are enough.

Per animation in `forms.json`:

```json
"attack": {"src":"base_attack.png","fw":228,"fh":111,"ax":121,"ay":103,"frames":8,"fps":14,"loop":false,"impact":4}
```

| Field | Meaning |
|---|---|
| `fw`,`fh` | cell size in px |
| `ax`,`ay` | **anchor / pivot**: the pixel between the feet on the ground line, inside the cell |
| `frames`,`fps`,`loop` | playback |
| `impact` | frame index where damage lands (attack / skill). Damage and hit VFX fire on this frame. |

## 4. Points (hitbox, weapon, VFX spawn)

`pack.json → points` are offsets **from the anchor**, in source pixels of the idle sheet, with the
character facing right (x+ forward, y− up). The engine scales and mirrors them.

| Point | Type | Used for |
|---|---|---|
| `hitbox` | `[x, y, w, h]` | body rectangle, target centre |
| `hit` | `[x, y]` | where incoming hits / damage numbers spawn |
| `weapon` | `[x, y]` | weapon tip, for slash trails and strike sparks |
| `cast` | `[x, y]` | foot of the cast circle / aura |
| `ult` | `[x, y]` | ultimate charge origin (optional) |

## 5. pack.json

```jsonc
{
 "id": "kaito", "name": "Kaito",
 "rarity": "R|E|L|M|S|Z", "element": "fire|ice|nature|light|dark|storm",
 "role": "dps|fighter|ranged|assassin|tank|heal|mage", "position": "front|back",
 "weapon": "katana", "dmgType": "phy|mag",
 "tagline": "...", "basic": {"name":"...","desc":"..."}, "skill": {"name":"...","desc":"..."},
 "special": {"n":"Quick Draw","fx":"slash","tg":"one","m":1.4,"cd":6},
 "passive": {"n":"Wind Step","m":{"dodge":0.1,"spdP":0.1}},
 "quotes": ["...","...","..."],
 "look": { "...": "fallback colours" },
 "forms": [ {"title":"...","ult":{"n":"...","fx":"slash","tg":"one","m":2.2,"c":"#bff6ff"}}, {...}, {...} ],
 "vfx": {"signature": ["#form1","#form2","#form3"], "style": "wind"},
 "points": { "hitbox":[-24,-118,48,118], "hit":[0,-62], "weapon":[46,-70], "cast":[0,0], "ult":[0,-70] },
 "summon": {"art": "summon.png" | null, "bg": ["#dark","#accent"]},
 "shiny": {"hue": 200, "sat": 1.3},
 "formsFile": "forms.json"
}
```

* `vfx.signature`: each form's colour, used by the engine for impacts and cast auras.
* `summon.art`: until it is delivered, the reveal falls back to `base_profile.png`. `summon.bg`
  colours the reveal backdrop.
* `shiny`: until dedicated `*_shiny.png` files exist, shiny units use an engine palette shift
  (hue/saturation) plus sparkles. Shiny odds are 1/64 per pull.

## 6. Validation

`tools/build_packs.py` rejects a pack when:

* a required field or enum is wrong;
* there are not exactly 3 forms;
* a required point or required animation is missing;
* an image is missing, not RGBA, or its size ≠ `fw×frames` by `fh`;
* an anchor lies outside its cell.

Run with `--check` in CI. After a pack passes, open `index.html#dev` and check the character in:

1. Heroes → DETAIL / VIEW (all 3 forms);
2. a battle (dash, impact frame, VFX position);
3. a summon reveal.
