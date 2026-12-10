#!/usr/bin/env python3
"""Representative roster designs (data-only, awaiting art from the external team).
Edit the DESIGNS below, then run:  python3 -I tools/build_design.py
Writes design/roster/<id>.json and art/design_roster.js (loaded only by the #dev Character Preview).
These characters are NOT in the summon pool and NOT playable until their art pack passes tools/build_packs.py.
Status values: DESIGN (kit tested in preview with placeholder art), ART_REQUESTED, ART_DELIVERED, SHIPPED."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def hit(at, m, **k): return dict(at=at, op='hit', m=m, **k)
def fx(at, k, col, **o): return dict(at=at, op='fx', k=k, col=col, **o)
DESIGNS = [
 dict(id='mirei', name='Mirei', rarity='E', element='ice', role='ranged', position='back', weapon='bow', status='DESIGN',
  identity='Frost archer. Arrows ricochet between enemies and stack Chill marks; a 3rd mark on the same target freezes it. Her skill is a piercing lance; ultimates rain delayed arrow volleys.',
  presentation='Epic: layered frost trails, signature ricochet arcs, small ice burst on each bounce.',
  look=dict(hs='long', skin='#f6dcc8', hair='#cfe8ff', c1='#2a4a7a', c2='#e8f4ff', eye='#5ab8ff', pants='#1e2a44'),
  forms=['Frost Scout', 'Glacier Huntress', 'Aurora Sovereign'],
  ults=['Hail Volley', 'Frozen Requiem', 'Aurora Cascade'], special='Glacier Lance', passive='Cold Precision',
  combat=dict(energy=dict(basic=22, crit=6),
   basic=dict(target='front', dur=0.45, steps=[dict(at=0.15, op='proj', m=0.7, spd=650, ric=2, ricM=0.6, col='#bff0ff', st=dict(k='mark', max=3, t=5, c='#bff0ff'))]),
   skill=dict(target='front', dur=0.5, steps=[dict(at=0.18, op='proj', k='blade', m=1.2, spd=1100, pierce=True, col='#5ab8ff', st=dict(k='slow', t=2, v=0.5)), dict(at=0.6, op='detonate', k='mark', m=0.3, col='#bff0ff')]),
   ult=[dict(target='front', dur=1.0, steps=[dict(at=0.3, op='aoe', m=0.5, delay=0.0), dict(at=0.55, op='aoe', m=0.5), dict(at=0.8, op='aoe', m=0.5, st=dict(k='slow', t=2, v=0.5)), fx(0.3, 'pillar', '#bff0ff'), fx(0.8, 'quake', '#bff0ff')]),
        dict(target='front', dur=1.1, steps=[dict(at=0.3, op='aoe', m=1.2, st=dict(k='freeze', t=1.2)), fx(0.3, 'burst', '#bff0ff', r=90, parts=24), dict(at=0.35, op='detonate', k='mark', m=0.4, chain=90, col='#bff0ff')]),
        dict(target='front', dur=1.3, steps=[dict(op='timeslow', t=1.5, v=0.5), dict(at=0.2, op='proj', m=0.6, spd=700, ric=4, col='#9ad8ff'), dict(at=0.5, op='proj', m=0.6, spd=700, ric=4, col='#ffffff'), dict(at=0.9, op='aoe', m=1.3, st=dict(k='freeze', t=1.5)), fx(0.9, 'pillar', '#9ad8ff')])],
   passive=dict(col='#bff0ff', triggers=[dict(on='crit', cd=2, label='SHATTER', steps=[dict(op='status', tg='cur', k='freeze', t=0.6)])]))),
 dict(id='seren', name='Seren', rarity='L', element='light', role='heal', position='back', weapon='staff', status='DESIGN',
  identity='Sanctum priestess. Heals the weakest ally, shields the team, shortens allies\' skill cooldowns and calls delayed holy pillars on enemies. Team value, not damage.',
  presentation='Legend: exclusive ultimate cut-in, halo weapon trail, golden impact rings, light shafts.',
  look=dict(hs='long', skin='#f8e0cc', hair='#fff2b0', c1='#f4f4ff', c2='#ffd34d', eye='#ffcc33', pants='#c8c0e0'),
  forms=['Acolyte of Dawn', 'Sanctum Oracle', 'Seraph of the Eighth Light'],
  ults=['Dawn Chorus', 'Sanctuary', 'Eighth Light Judgement'], special='Halo Ward', passive='Grace',
  combat=dict(energy=dict(basic=24),
   basic=dict(target='front', dur=0.45, steps=[dict(at=0.15, op='proj', m=0.6, spd=600, col='#ffe9a0'), dict(at=0.15, op='heal', tg='ally', m=0.25)]),
   skill=dict(target='team', dur=0.5, steps=[dict(op='shield', tg='team', m=0.5), dict(op='cdm', tg='team', v=1.5), fx(0, 'burst', '#ffe9a0', on='self', r=60)]),
   ult=[dict(target='team', dur=1.0, steps=[dict(at=0.3, op='heal', tg='team', m=1.2), fx(0.3, 'flash', '#fff6c0', v=0.25)]),
        dict(target='team', dur=1.0, steps=[dict(at=0.3, op='heal', tg='team', m=1.0), dict(at=0.3, op='shield', tg='team', m=0.8), dict(at=0.4, op='buff', tg='team', k='atkP', v=0.2, t=6, label='SANCTUARY')]),
        dict(target='all', dur=1.4, steps=[dict(at=0.2, op='heal', tg='team', m=1.2), dict(at=0.2, op='energy', tg='team', v=20), dict(at=0.6, op='hit', tg='all', m=1.1, st=dict(k='stun', t=0.5)), fx(0.6, 'pillar', '#ffe14d'), dict(at=0.7, op='buff', tg='team', k='critP', v=0.15, t=6, label='JUDGEMENT')])],
   passive=dict(col='#ffe9a0', triggers=[dict(on='start', label='GRACE', target='team', steps=[dict(op='shield', tg='team', m=0.3)])]))),
 dict(id='vex', name='Vex', rarity='M', element='dark', role='assassin', position='front', weapon='scythe', status='DESIGN',
  identity='Shadow reaper. Hunts the back line, bleeds targets, gains Shadow stacks on every kill that power his scythe, drains enemy energy and executes the wounded. Leaves shadow clones on ultimate.',
  presentation='Mythic: animated dark aura, multi-stage ultimate timeline (vanish → clones → reap), screen dimming.',
  look=dict(hs='hood', skin='#e8d0c0', hair='#2a1a3a', c1='#1a1024', c2='#c03aff', eye='#ff3b5c', pants='#140c1c'),
  forms=['Night Stalker', 'Umbral Reaper', 'Eclipse Harvester'],
  ults=['Thousand Shadows', 'Umbral Harvest', 'Eclipse of Souls'], special='Soul Hook', passive='Reaper\'s Hunger',
  combat=dict(energy=dict(basic=22, kill=20),
   basic=dict(target='back', dur=0.45, steps=[dict(op='dash', dur=0.1, hold=0.24, back=0.14), hit('impact', 0.6, n=2, gap=0.08, useStack='soul', stackV=0.12, st=dict(k='bleed', t=3, v=0.18)), fx('impact', 'slash', '#c03aff')]),
   skill=dict(target='lowest', dur=0.5, steps=[dict(op='dash', dur=0.08, hold=0.3, back=0.14), hit('impact', 1.0, execute=0.12, useStack='soul', stackV=0.12), dict(at='impact', op='energy', tg='all', v=-15), fx('impact', 'cross', '#c03aff')]),
   ult=[dict(target='all', dur=1.0, steps=[dict(op='clone', t=1.0, iv=0.2, m=0.25, target='random', col='#c03aff'), hit(0.9, 0.6, tg='all', st=dict(k='bleed', t=4, v=0.2))]),
        dict(target='all', dur=1.2, steps=[dict(op='clone', t=1.2, iv=0.18, m=0.25, target='lowest', col='#c03aff'), hit(1.0, 0.8, tg='all', execute=0.15), dict(at=1.0, op='energy', tg='all', v=-25)]),
        dict(target='all', dur=1.5, steps=[dict(op='fx', k='flash', col='#000000', v=0.5), dict(op='timeslow', t=1.2, v=0.4), dict(at=0.1, op='clone', t=1.3, iv=0.15, m=0.3, target='lowest', col='#ff3b5c'), hit(1.3, 1.2, tg='all', execute=0.2, useStack='soul', stackV=0.12), fx(1.3, 'cross', '#ff3b5c'), dict(at=1.3, op='shake', v=10)])],
   passive=dict(col='#c03aff', triggers=[dict(on='kill', label='+SOUL', target='self', steps=[dict(op='stack', k='soul', max=10)]), dict(on='lowhp', below=0.3, once=True, label='VANISH', target='self', steps=[dict(op='shield', tg='self', hp=0.25)])]))),
 dict(id='oboro', name='Oboro', rarity='S', element='nature', role='mage', position='back', weapon='book', status='DESIGN',
  identity='Mist-forest summoner. Spreads poison, pulls enemies into a spore gravity well and summons a fox spirit that keeps biting. Poisoned enemies explode in chains when her spores detonate.',
  presentation='Secret: exclusive summon cinematic, screen distortion, spore particles, character-specific aura and fox spirit layer.',
  look=dict(hs='long', skin='#f0d8c4', hair='#3a8a5a', c1='#1a3a2a', c2='#b8ff6a', eye='#d8ff4a', pants='#14281c'),
  forms=['Mist Wanderer', 'Spore Matriarch', 'Sovereign of the Hidden Grove'],
  ults=['Spore Bloom', 'Hidden Grove', 'Grove Eternal'], special='Fox Spirit', passive='Mycelium',
  combat=dict(energy=dict(basic=22),
   basic=dict(target='front', dur=0.45, steps=[dict(at=0.15, op='proj', m=0.5, spd=500, col='#b8ff6a', st=dict(k='poison', t=4, v=0.2)), dict(at=0.15, op='status', tg='cur', k='mark', max=5, t=6, c='#b8ff6a')]),
   skill=dict(target='front', dur=0.5, steps=[dict(op='clone', t=3.0, iv=0.5, m=0.35, col='#ffb04a'), dict(op='text', v='FOX SPIRIT', col='#ffb04a')]),
   ult=[dict(target='front', dur=1.2, steps=[dict(at=0.1, op='gravity', t=1.2, r=110, m=0.2, col='#b8ff6a'), dict(at=1.2, op='detonate', k='mark', m=0.35, chain=100, col='#b8ff6a')]),
        dict(target='front', dur=1.3, steps=[dict(at=0.1, op='gravity', t=1.4, r=120, m=0.25, col='#b8ff6a'), dict(at=0.2, op='status', tg='all', k='poison', t=5, v=0.3), dict(at=1.4, op='detonate', k='mark', m=0.4, chain=110, col='#d8ff4a'), dict(at=1.4, op='shake', v=8)]),
        dict(target='front', dur=1.6, steps=[dict(op='timeslow', t=1.6, v=0.4), dict(at=0.1, op='gravity', t=1.5, r=140, m=0.3, col='#d8ff4a'), dict(at=0.1, op='clone', t=1.5, iv=0.3, m=0.4, col='#ffb04a'), dict(at=0.3, op='status', tg='all', k='poison', t=6, v=0.35), dict(at=1.6, op='detonate', k='mark', m=0.5, chain=130, col='#d8ff4a'), dict(at=1.6, op='stop', s=0.08), dict(at=1.6, op='shake', v=12)])],
   passive=dict(col='#b8ff6a', triggers=[dict(on='hit', chance=0.25, cd=0.8, target='front', steps=[dict(op='status', tg='cur', k='mark', max=5, t=6, c='#b8ff6a')])]))),
 dict(id='null', name='NULL', rarity='Z', element='dark', role='dps', position='front', weapon='sword', status='DESIGN',
  identity='The zero-point swordsman who cuts time. Builds Paradox stacks with every hit, freezes the battlefield in time, transforms into a void form and lands delayed "already-happened" slashes that chain across all enemies. Manipulates ally cooldowns.',
  presentation='ZERO: battlefield overlay (time-stop), monochrome inversion, exclusive transformation sequence, delayed slash lines appearing before impact, unique reveal.',
  look=dict(hs='wild', skin='#f0e0d8', hair='#ffffff', c1='#0a0a10', c2='#ffffff', eye='#ff2a4a', pants='#000000', add=['cape']),
  forms=['Zero Point', 'Null Paradox', 'Absolute Zero'],
  ults=['Zero Second', 'Paradox Edge', 'Absolute Zero'], special='Before Cut', passive='Paradox',
  combat=dict(energy=dict(basic=20, crit=10),
   basic=dict(target='front', dur=0.4, steps=[dict(op='dash', dur=0.07, hold=0.22, back=0.12), hit('impact', 0.5, n=2, gap=0.06, useStack='px', stackV=0.05), dict(at='impact', op='stack', k='px', max=20), fx('impact', 'slash', '#ffffff')]),
   skill=dict(target='all', dur=0.5, steps=[fx(0, 'cross', '#ff2a4a'), hit(0.6, 0.7, tg='all', useStack='px', stackV=0.05), dict(at=0.6, op='cdm', tg='team', v=1)]),
   ult=[dict(target='all', dur=1.2, steps=[dict(op='timeslow', t=1.5, v=0.15), hit(0.3, 0.4, tg='all', n=5, gap=0.12, useStack='px', stackV=0.05), fx(0.3, 'cross', '#ffffff'), dict(at=1.0, op='shake', v=8)]),
        dict(target='all', dur=1.3, steps=[dict(op='transform', t=8, atkP=0.3, spdP=0.2, col='#ff2a4a', label='NULL FORM'), dict(op='timeslow', t=1.5, v=0.15), hit(0.4, 0.5, tg='all', n=5, gap=0.1, useStack='px', stackV=0.05), dict(at=1.0, op='cdm', tg='team', v=2)]),
        dict(target='all', dur=1.8, steps=[dict(op='fx', k='flash', col='#ffffff', v=0.6), dict(op='timeslow', t=2.0, v=0.05), dict(op='transform', t=10, atkP=0.4, spdP=0.3, col='#ffffff', label='ABSOLUTE'), fx(0.2, 'cross', '#ffffff'), fx(0.5, 'cross', '#ff2a4a'), fx(0.8, 'cross', '#ffffff'), hit(1.4, 0.45, tg='all', n=7, gap=0.05, execute=0.2, useStack='px', stackV=0.05), dict(at=1.4, op='stop', s=0.1), dict(at=1.45, op='shake', v=14), dict(at=1.5, op='stack', k='px', reset=True)])],
   passive=dict(col='#ff2a4a', triggers=[dict(on='crit', cd=1, label='PARADOX', target='self', steps=[dict(op='stack', k='px', max=20, v=2)]), dict(on='start', label='ZERO', target='team', steps=[dict(op='cdm', tg='team', v=2)])]))),
]
def main():
    os.makedirs(os.path.join(ROOT, 'design', 'roster'), exist_ok=True)
    for d in DESIGNS:
        with open(os.path.join(ROOT, 'design', 'roster', d['id'] + '.json'), 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, 'art', 'design_roster.js'), 'w', encoding='utf-8') as f:
        f.write('/* generated by tools/build_design.py: representative designs, #dev preview only, placeholder art */\nwindow.DESIGN_ROSTER=' + json.dumps(DESIGNS, ensure_ascii=False) + ';\n')
    print(len(DESIGNS), 'designs written')
if __name__ == '__main__': main()
