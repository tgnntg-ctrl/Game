#!/usr/bin/env python3
"""Asset Request Manifest for the external art team.
Writes docs/ASSET_REQUESTS.json (machine-readable) and docs/ASSET_REQUESTS.md (for people).
Edit the REQ list below, then run:  python3 -I tools/gen_requests.py
Status values: REQUESTED, IN_PROGRESS, DELIVERED, APPROVED, REJECTED."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STYLE = ("high-quality 2D pixel art, crisp hard pixel edges, limited palette, premium anime fantasy, "
         "original design, no text, no watermark, no logos")
FIELDS = ['id','filename','category','description','resolution','aspect','frames','layout','background',
          'transparency','pivot','anchor','layer','blend','duration','usage','prompt','priority','acceptance','status']

def A(id, filename, category, description, resolution, aspect, frames, layout, background, transparency,
      pivot, anchor, layer, blend, duration, usage, prompt, priority, acceptance, status='REQUESTED'):
    return dict(zip(FIELDS, [id, filename, category, description, resolution, aspect, frames, layout, background,
                             transparency, pivot, anchor, layer, blend, duration, usage, prompt + ', ' + STYLE,
                             priority, acceptance, status]))

CHAR_OK = 'Matches the approved Character Master: face, hair, outfit, weapon shape and grip unchanged; correct anatomy; passes tools/build_packs.py'
VFX_OK = 'Reads on a dark battlefield at 1x and on a phone; no black matte; frames loop or end cleanly; bright core and soft falloff'
UI_OK = 'Scales cleanly as 9-slice (corners never stretch); readable at 50% size; consistent with the gold/deep-purple palette'

REQ = [
 # ---------------- P1: vertical slice ----------------
 A('CHR-KAITO-SUMMON','art/kaito/summon.png','character / summon artwork',
   'Kaito full-body hero pose for the summon reveal: katana drawn, wind and lightning swirling, cape and hair in motion',
   '720x960','3:4',1,'single image','none','RGBA transparent','feet centre (360,940)','feet centre','cinematic, above backdrop','normal','reveal 3-4 s',
   'Summon reveal (Rare Reveal, collection replay)',
   'full-body heroic pose of Kaito, a young wandering swordsman with silver-white spiky hair and a blue-white outfit, drawing a katana, wind spirals and thin cyan lightning around him, dynamic low angle, facing right',
   'P1', CHAR_OK),
 A('CHR-ROOK-SUMMON','art/rook/summon.png','character / summon artwork',
   'Rook full-body pose: miner boy with head lamp raising his big hammer, rock shards and dust bursting',
   '720x960','3:4',1,'single image','none','RGBA transparent','feet centre (360,940)','feet centre','cinematic, above backdrop','normal','reveal 3-4 s',
   'Summon reveal',
   'full-body pose of Rook, a cheerful young miner with a head lamp, red-brown hair, green overalls, raising a heavy stone hammer, cracked rock shards and dust flying, facing right',
   'P1', CHAR_OK),
 A('BG-DOJO-L0','art/bg/dojo/l0_far.png','background / parallax','Lantern Dojo far layer: night sky, distant mountains, moon','1920x1080','16:9',1,'single','opaque','none','top-left','top-left','BG far (scroll 0.1)','normal','static',
   'Battle background, world 1','night sky over distant misty mountains and a pale moon, Japanese-inspired fantasy, deep purple and navy tones','P1','Seamless horizontally; no characters; matches dojo lighting'),
 A('BG-DOJO-L1','art/bg/dojo/l1_mid.png','background / parallax','Dojo hall interior with paper screens, wooden balconies and stairs','1920x1080','16:9',1,'single','transparent top','RGBA','top-left','top-left','BG mid (scroll 0.4)','normal','static',
   'Battle background, world 1','interior of a grand wooden training dojo at night, glowing paper sliding doors, a central staircase, hanging red lanterns, warm amber light, empty floor for combat','P1','Floor line at y=720 (2/3 height); clear centre for units'),
 A('BG-DOJO-L2','art/bg/dojo/l2_floor.png','background / parallax','Polished wooden floor with reflections','1920x360','16:3',1,'single','opaque','none','top-left','top-left','battle ground','normal','static',
   'Battle floor, world 1','polished dark wooden dojo floor planks with soft lantern reflections, perspective toward the viewer','P1','Tiles horizontally; low contrast under units'),
 A('BG-DOJO-L3','art/bg/dojo/l3_front.png','background / parallax','Foreground pillars and a lantern edge, out of focus','1920x1080','16:9',1,'single','transparent','RGBA','top-left','top-left','foreground (scroll 1.3)','normal','static',
   'Battle foreground, world 1','dark wooden pillar silhouettes at left and right edges with one hanging lantern, slightly blurred, framing the scene','P1','Covers at most 12% of width on each side; centre fully transparent'),
 A('UI-FRAME-WINDOW','art/ui/frames/window_9s.png','ui / frame','Ornamental window frame, double gold border, corner filigree','192x192 (slice 48)','1:1',1,'9-slice','transparent centre','RGBA','top-left','top-left','UI','normal','static',
   'All modal windows','ornate fantasy game window frame, double antique-gold border with engraved corner filigree and small gem studs, deep purple inner bevel, empty centre','P1',UI_OK),
 A('UI-BTN-SET','art/ui/buttons/btn_{primary,secondary,danger}_{idle,press}.png','ui / button','Gold-trimmed game buttons in 3 colours, idle + pressed','240x72 each (slice 24)','10:3',6,'6 files, 9-slice','transparent','RGBA','centre','centre','UI','normal','press 80 ms',
   'All buttons','set of fantasy game buttons, rounded rectangle with gold trim and inner bevel, primary crimson, secondary arcane blue, danger dark red, idle and pressed states','P1',UI_OK),
 A('UI-RARITY-FRAMES','art/ui/rarity/card_{R,E,L,M,S,Z}.png','ui / rarity','Character card frames per rarity: blue, purple, gold, crimson, cosmic, celestial','256x320 each','4:5',6,'6 files','transparent centre','RGBA','top-left','top-left','UI card overlay','normal','static (engine animates glow)',
   'Hero grid, summon results, collection','set of six collectible card frames for an RPG: rare blue steel, epic purple arcane runes, legendary gold with laurels, mythic crimson with flames, secret dark cosmic with cracks of starlight, divine celestial white-gold with halos; empty centre','P1','Each tier distinct in shape, not only colour; centre window identical across tiers'),
 A('VFX-WIND-SLASH','art/vfx/wind_slash.png','vfx / sheet','Crescent wind slash with streak lines (Kaito basic)','8 x 256x128','2:1',8,'horizontal strip','transparent','RGBA, black-free','centre','centre','VFX above units','additive','0.35 s',
   'Kaito basic attack impact','sprite sheet of a crescent wind blade slash, cyan-white core with fading air streaks, 8 frames from spawn to dissipate, on transparent background','P1',VFX_OK),
 A('VFX-IMPACT-SPARK','art/vfx/impact_spark.png','vfx / sheet','Generic hit spark burst, white core','6 x 128x128','1:1',6,'horizontal strip','transparent','RGBA','centre','centre','VFX above units','additive','0.2 s',
   'Every hit (tinted by element)','sprite sheet of a sharp white impact spark star burst with flying pixel debris, 6 frames, greyscale so it can be tinted','P1',VFX_OK),
 A('VFX-SHOCKWAVE','art/vfx/shockwave_ring.png','vfx / texture','Ground shockwave ring, greyscale','512x256','2:1',1,'single','transparent','RGBA','centre','centre','VFX ground','additive','scaled by engine 0.4 s',
   'Crits, ultimates, landings','top-down perspective ground shockwave ring with dust, greyscale on transparent background','P1',VFX_OK),
 A('VFX-MAGIC-CIRCLE','art/vfx/magic_circle.png','vfx / texture','Rotating summon / cast circle with runes, greyscale','1024x1024','1:1',1,'single','transparent','RGBA','centre','centre','VFX ground / summon','additive','rotated by engine',
   'Cast aura, summon portal, evolution','intricate original magic circle with concentric rings, geometric runes and star points, greyscale line art on transparent background','P1',VFX_OK),
 A('ENM-DOJO-SET','art/enemies/dojo_{grunt,archer,brute}.png','enemy / sprite','Three dojo enemies: masked trainee, bow ninja, heavy brute; idle 4 + attack 4 + hit 2','cells 96x96','1:1',10,'strip per enemy','transparent','RGBA','feet centre','feet centre','units','normal','attack 0.4 s',
   'World 1 waves','three original enemy fighters for a dojo stage: masked trainee with wooden sword, hooded archer, big armoured brute with club, facing left, idle attack and hit frames','P1','Readable silhouette at 48 px; facing left; consistent lighting with heroes'),
 A('BOSS-DOJO','art/enemies/boss_dojo_master.png','boss / sprite','Dojo Master boss: tall armoured swordmaster with oni mask, idle 6, attack 6, special 8, phase-2 aura idle 6','cells 192x192','1:1',26,'strip per anim','transparent','RGBA','feet centre','feet centre','units','normal','special 1.0 s',
   'World 1 boss, phase transition','original boss swordmaster in dark lacquered armour with a red oni mask and a long nodachi, intimidating stance, facing left, plus a phase-two version wreathed in crimson aura','P1','Distinct phase-2 look; telegraph pose readable before special'),
 A('CIN-REVEAL-BG-SET','art/cinematics/reveal_bg_{L,M,S,Z}.png','cinematic / background','Reveal backdrops: golden beams, crimson vortex, cosmic crack, celestial palace','1920x1080 each','16:9',4,'4 files','opaque','none','centre','centre','cinematic backdrop','normal','static (engine adds motion)',
   'Rare reveal cinematic per rarity','four dramatic backdrops for a gacha reveal: golden light beams from above; crimson energy vortex; dark cosmic void with a glowing dimensional crack; celestial white-gold palace with halos and starfield','P1','No characters; centre kept darker for the hero cut-out'),
 # ---------------- P2 ----------------
 A('ICN-ELEMENTS','art/ui/icons/el_{fire,ice,nature,light,dark,storm}.png','ui / icon','Six element icons','64x64 each','1:1',6,'6 files','transparent','RGBA','centre','centre','UI','normal','static',
   'Cards, detail, filters','set of six element badge icons: flame, ice crystal, leaf, sun, crescent shadow, lightning bolt, gem-like with gold rim','P2',UI_OK),
 A('ICN-SKILLS-KAITO','art/kaito/skill_{basic,special,ult0,ult1,ult2}.png','ui / skill icon','Kaito skill icons','96x96 each','1:1',5,'5 files','transparent','RGBA','centre','centre','UI','normal','static',
   'Fighter detail, HUD cooldowns','five square skill icons for a wind swordsman: quick wind cut, quick-draw slash, tempest edge, twin gale, heaven-splitting storm','P2',UI_OK),
 A('ICN-SKILLS-ROOK','art/rook/skill_{basic,special,ult0,ult1,ult2}.png','ui / skill icon','Rook skill icons','96x96 each','1:1',5,'5 files','transparent','RGBA','centre','centre','UI','normal','static',
   'Fighter detail, HUD cooldowns','five square skill icons for an earth hammer fighter: hammer smash, block breaker, earthquake slam, molten obsidian eruption, crystal meteor smash','P2',UI_OK),
 A('CHR-KAITO-SHINY','art/kaito/<form>_<anim>_shiny.png','character / shiny','Dedicated shiny palette for all Kaito sheets (optional; engine palette-shift is the fallback)','same as source','same',0,'same as source sheets','transparent','RGBA','same as source','same as source','units','normal','same',
   'Shiny units','recolour of the approved Kaito sheets in a gold and violet shiny palette; pixel-identical shapes','P2','Shapes pixel-identical to the master; only colours change'),
 A('VFX-ELEMENT-SET','art/vfx/{fire_burst,ice_shatter,leaf_storm,holy_ring,shadow_burst,thunder_chain}.png','vfx / sheet','One signature impact per element','8 x 256x256 each','1:1',8,'strip per file','transparent','RGBA','centre','centre','VFX above units','additive','0.5 s',
   'Element hits, specials','six sprite sheets of elemental impacts: fire burst, ice shatter, swirling leaves, holy light ring, shadow burst, chain lightning; 8 frames each','P2',VFX_OK),
 A('PET-SET-1','art/pets/{id}.png','pet / sprite','Eight pets in idle 4 frames + egg sprites (shake, crack)','cells 64x64','1:1',4,'strip per pet','transparent','RGBA','feet centre','feet centre','units','normal','idle 0.6 s',
   'Pets window, battle companion','eight cute original fantasy pets in pixel art, each with a 4-frame idle bob, plus a matching egg with shake and crack frames','P2','Readable at 32 px'),
 # ---------------- P3 ----------------
 A('BG-WORLDS-2-6','art/bg/{sakura,shrine,bamboo,snow,castle}/l{0..3}.png','background / parallax','Parallax sets for worlds 2-6: Sakura Forest, Moonlit Shrine, Bamboo Forest, Snow Mountain, Demon Castle','1920x1080 per layer','16:9',20,'4 layers x 5 worlds','mixed','RGBA for L1-L3','top-left','top-left','BG','normal','static',
   'Worlds 2-6','four-layer parallax environment sets (far, mid, floor, foreground) for: sakura forest at dusk, moonlit shrine, bamboo forest in fog, snowy mountain pass, demon castle courtyard','P3','Same floor line and layer rules as the dojo set'),
 A('ITEM-GEAR-SET','art/items/{weapon,armor,accessory,relic}_{R,E,L,M}.png','item / icon','Gear icons per slot and rarity','96x96 each','1:1',16,'16 files','transparent','RGBA','centre','centre','UI','normal','static',
   'Gear, inventory, loot','sixteen RPG equipment icons: weapon, armour, accessory, relic, each in rare, epic, legendary and mythic quality with rising ornament','P3',UI_OK),
]

# ---------------- representative roster (one per tier) — see design/roster/*.json ----------------
ROSTER = [
 ('MIREI','mirei','E','young frost archer girl with long pale-blue hair, white and navy hooded hunter coat with fur trim, crystal longbow, cool determined eyes','ice-blue crescent arrows, ricochet arcs, frost shards','#bff0ff'),
 ('SEREN','seren','L','gentle priestess with long golden-white hair, white and gold robes with layered sashes, tall staff topped by a floating halo ring','golden halo rings, light pillars, feather motes','#ffe14d'),
 ('VEX','vex','M','lean hooded reaper youth with dark violet cloak, crimson eyes, long curved scythe with violet edge, shadowy tattered hem','violet shadow slashes, crimson soul wisps, shadow clones','#c03aff'),
 ('OBORO','oboro','S','mysterious forest summoner woman with long moss-green hair, layered green and black robes with mushroom-shaped ornaments, grimoire, a small orange fox spirit at her side','glowing lime spores, poison mist, gravity spore well, fox spirit','#b8ff6a'),
 ('NULL','null','Z','silent young swordsman with stark white hair, black long coat with white lining, red eyes, a thin black blade with a white edge; aura of frozen time','monochrome time-stop shards, inverted colours, delayed white slash lines, clock-face rings','#ff2a4a'),
]
for code, cid, tier, desc, fxdesc, col in ROSTER:
    pr = 'P2' if tier in ('E','L') else 'P2'
    REQ += [
     A(f'CHR-{code}-MASTER', f'art/{cid}/master_turnaround.png', 'character / master',
       f'{cid} Character Master: front, side, back and 3/4 view, three forms (base, evo, max) side by side', '3072x1536', '2:1', 1, '3 forms x 4 views grid', 'plain flat grey', 'none (reference sheet)',
       'n/a', 'n/a', 'reference only', 'normal', 'n/a', 'Locks the design for every later asset of this character',
       f'original character design sheet, {desc}; front, side, back and three-quarter views; three evolution forms side by side with rising ornament and aura; consistent proportions, clean pixel-art rendering, neutral pose', pr,
       'Approved by art lead before any other asset of this character is produced; becomes the Character Master'),
     A(f'CHR-{code}-SHEETS', f'art/{cid}/{{base,evo,max}}_{{idle,attack,skill,skill2,hit,victory,defeat}}.png', 'character / sprite sheet',
       f'{cid} battle animations per form, facing right', 'cell height 110-160 px', 'per cell', 0, 'one horizontal strip per animation: idle 6-8, attack 6-8, skill 8-10, skill2 6-8, hit 3-4, victory 6-8, defeat 6-8', 'transparent', 'RGBA',
       'feet centre on ground line', 'feet centre (ax, ay per cell)', 'units', 'normal', 'attack 0.45-0.6 s, skill 0.6-1.0 s',
       'Battle, preview, evolution', f'pixel-art sprite sheet of {desc}, facing right, side view battle pose, frames in one horizontal row with equal cell size, on transparent background; matches the approved Character Master exactly', pr, CHAR_OK),
     A(f'CHR-{code}-PORTRAITS', f'art/{cid}/{{base,evo,max}}_{{profile,face,cutin}}.png', 'character / portrait',
       f'{cid} profile (full body), face (square) and ultimate cut-in (bust) per form', 'profile 300x400, face 144x144, cutin 360x360', 'mixed', 9, '9 files', 'transparent', 'RGBA', 'feet / centre', 'feet / centre', 'UI, cinematic', 'normal', 'static',
       'Heroes grid, detail, cut-in', f'{desc}; full-body portrait, square face portrait, and dramatic bust for an ultimate cut-in, each on transparent background', pr, CHAR_OK),
     A(f'CHR-{code}-SUMMON', f'art/{cid}/summon.png', 'character / summon artwork',
       f'{cid} reveal artwork for the {tier}-tier summon cinematic', '720x960', '3:4', 1, 'single image', 'none', 'RGBA transparent', 'feet centre (360,940)', 'feet centre', 'cinematic', 'normal', 'reveal 3-7 s',
       'Summon reveal', f'heroic full-body splash pose of {desc}, surrounded by {fxdesc}, dynamic angle, facing right', pr, CHAR_OK),
     A(f'VFX-{code}-SIGNATURE', f'art/{cid}/{{base,evo,max}}_vfx_{{basic,skill,ult}}.png', 'vfx / sheet',
       f'{cid} signature effects: {fxdesc}', '8-12 frames, cells 192-320 px', 'per cell', 10, 'one strip per effect per form', 'transparent', 'RGBA, black-free', 'centre', 'centre', 'VFX above units', 'additive', 'basic 0.3 s, skill 0.5 s, ult 1.0-1.5 s',
       'Combat VFX for this character only', f'pixel-art VFX sprite sheet: {fxdesc}, main colour {col}, bright core with soft falloff, 8-12 frames from spawn to dissipate, on transparent background', pr, VFX_OK),
    ]

def main():
    os.makedirs(os.path.join(ROOT, 'docs'), exist_ok=True)
    with open(os.path.join(ROOT, 'docs', 'ASSET_REQUESTS.json'), 'w', encoding='utf-8') as f:
        json.dump({'style': STYLE, 'fields': FIELDS, 'assets': REQ}, f, ensure_ascii=False, indent=1)
    L = ['# Asset Request Manifest (for Gemini / external art team)', '', 'Generated by `tools/gen_requests.py`; edit there, not here.', '',
         '**How to use with Gemini:** generate each character MASTER first, get it approved, then attach the approved master as the reference image for every SHEETS / PORTRAITS / SUMMON / VFX prompt of that character. Ask for transparent PNG; if the tool returns a background, remove it before delivery. Deliver files under the exact filename; run `python3 -I tools/build_packs.py --check`.', '',
         'Every prompt ends with the shared style line:', '', f'> {STYLE}', '',
         'Approved masters (`art/kaito/`, `art/rook/`) must not be redrawn or overwritten.', '',
         '| Priority | ID | File | Category | Status |', '|---|---|---|---|---|']
    for a in REQ: L.append(f"| {a['priority']} | {a['id']} | `{a['filename']}` | {a['category']} | {a['status']} |")
    for pr in ('P1', 'P2', 'P3'):
        L += ['', f'## {pr}', '']
        for a in [x for x in REQ if x['priority'] == pr]:
            L += [f"### {a['id']} — {a['description']}", '']
            for k in FIELDS[1:]:
                if k in ('description',): continue
                L.append(f"- **{k}**: {a[k]}")
            L.append('')
    with open(os.path.join(ROOT, 'docs', 'ASSET_REQUESTS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print(len(REQ), 'requests written')

if __name__ == '__main__':
    main()
