#!/usr/bin/env python3
"""Character Asset Pipeline: validate every art/<id>/pack.json and bundle them into art/packs.js.

Usage:  python3 -I tools/build_packs.py            (from repo root)
        python3 -I tools/build_packs.py --check    (validate only, exit 1 on errors)

The game loads art/packs.js before the core script, so a new character = new folder + pack.json
+ re-run this tool. No core game logic edits. Spec: docs/CHARACTER_ASSET_SPEC.md
"""
import json, os, sys, glob
try:
    from PIL import Image
except ImportError:
    Image = None
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(ROOT, 'art')
RAR = {'R','E','L','M','S','Z'}; ELS = {'fire','ice','nature','light','dark','storm'}
ROLES = {'dps','fighter','ranged','assassin','tank','heal','mage'}; FX = {'slash','orb','nova','pillar','beam','eclipse','lightning','meteor','heal','multi','dragon','domain','beast'}
# V7 (docs/spec/07): required = idle(4+), attack(3+), skill(4+), ultimate(4+). Legacy packs name skill 'skill2' and the
# ultimate 'skill'; V7 packs use 'skill' + 'ult'. Cancelled sheets (walk/run/dash/hit/guard/death/victory/...) are never required.
MIN_FR = {'idle': 4, 'attack': 3, 'skill': 4, 'ult': 4}
CANCELLED = {'walk','run','dash','jump','hit','hurt','guard','death','defeat','victory','dodge','knockback','return'}
def v7_roles(an):
    return ({'idle':'idle','attack':'attack','skill':'skill','ult':'ult'} if 'ult' in an
            else {'idle':'idle','attack':'attack','skill':'skill2','ult':'skill'})
REQ_POINTS = ['hitbox','hit','weapon','cast']
KOPS_OK = {'dash','pose','hit','proj','aoe','status','detonate','shield','heal','buff','energy','cdm','stack','gravity','timeslow','clone','transform','stop','shake','fx','text','sfx','vfx'}
TRIG_OK = {'start','hit','crit','kill','hurt','dodge','lowhp'}

def check_tl(errs, pid, name, tl):
    if not isinstance(tl, dict) or not isinstance(tl.get('steps'), list): err(errs, pid, f'combat.{name}: needs "steps" list'); return
    for i, s in enumerate(tl['steps']):
        if s.get('op') not in KOPS_OK: err(errs, pid, f'combat.{name}.steps[{i}]: unknown op "{s.get("op")}"')
        at = s.get('at', 0)
        if isinstance(at, str) and not at.startswith('impact'): err(errs, pid, f'combat.{name}.steps[{i}]: "at" must be seconds or "impact[+s]"')

def check_combat(errs, pid, c):
    for k in ('basic', 'skill'):
        if k in c: check_tl(errs, pid, k, c[k])
    ev = c.get('basic', {}).get('every')
    if ev and ev.get('tl') not in c: err(errs, pid, f'combat.basic.every.tl "{ev.get("tl")}" not defined')
    if ev: check_tl(errs, pid, ev['tl'], c[ev['tl']])
    u = c.get('ult')
    if u is not None:
        if not isinstance(u, list) or len(u) != 3: err(errs, pid, 'combat.ult must list 3 timelines (one per form)')
        else:
            for i, t in enumerate(u): check_tl(errs, pid, f'ult[{i}]', t)
    for i, tr in enumerate((c.get('passive') or {}).get('triggers', [])):
        if tr.get('on') not in TRIG_OK: err(errs, pid, f'combat.passive.triggers[{i}].on must be one of {sorted(TRIG_OK)}')
        check_tl(errs, pid, f'passive[{i}]', {'steps': tr.get('steps')})

def err(errs, pid, msg): errs.append(f'[{pid}] {msg}')

def check_img(errs, pid, path, fw=None, fh=None, frames=None):
    if not os.path.isfile(path): err(errs, pid, f'missing file {os.path.relpath(path, ROOT)}'); return
    if Image is None or fw is None: return
    with Image.open(path) as im:
        if im.mode not in ('RGBA','LA','P'): err(errs, pid, f'{os.path.basename(path)}: needs transparency (RGBA PNG), got {im.mode}')
        if im.height != fh: err(errs, pid, f'{os.path.basename(path)}: height {im.height} != fh {fh}')
        if frames and im.width != fw*frames: err(errs, pid, f'{os.path.basename(path)}: width {im.width} != fw*frames {fw*frames}')

def validate(p, d, errs):
    pid = p.get('id','?')
    if pid != os.path.basename(d): err(errs, pid, 'id must equal folder name')
    for k in ['id','name','rarity','element','role','forms','special','passive']:
        if k not in p: err(errs, pid, f'missing field "{k}"')
    if p.get('rarity') not in RAR: err(errs, pid, f'rarity must be one of {sorted(RAR)}')
    if p.get('element') not in ELS: err(errs, pid, f'element must be one of {sorted(ELS)}')
    if p.get('role') not in ROLES: err(errs, pid, f'role must be one of {sorted(ROLES)}')
    fs = p.get('forms', [])
    if len(fs) != 3: err(errs, pid, 'forms must have exactly 3 entries (BASE, EVO, MAX)')
    for i, f in enumerate(fs):
        u = f.get('ult', {})
        if u.get('fx') not in FX: err(errs, pid, f'forms[{i}].ult.fx must be one of {sorted(FX)}')
    if p.get('special', {}).get('fx') not in FX: err(errs, pid, 'special.fx invalid')
    if 'combat' in p: check_combat(errs, pid, p['combat'])
    pts = p.get('points', {})
    for k in REQ_POINTS:
        if k not in pts: err(errs, pid, f'points.{k} missing (see spec: anchor-relative source pixels)')
    art = p.get('art', {}); base = os.path.join(ROOT, art.get('base', f'art/{pid}/'))
    for i, F in enumerate(art.get('forms', [])):
        an = F.get('anims', {})
        for role, a in v7_roles(an).items():
            if a not in an:
                if role in ('idle', 'attack') or (role == 'ult' and 'skill' not in an): err(errs, pid, f'form {i}: required V7 anim "{role}" (file key "{a}") missing')
            elif an[a].get('frames', 0) < MIN_FR[role]: err(errs, pid, f'form {i}: {role} has {an[a].get("frames")} frames, V7 minimum {MIN_FR[role]}')
        for a, A in an.items():
            check_img(errs, pid, os.path.join(base, A['src']), A.get('fw'), A.get('fh'), A.get('frames'))
            if not (0 <= A.get('ax', -1) <= A.get('fw', 0) and 0 <= A.get('ay', -1) <= A.get('fh', 0)): err(errs, pid, f'form {i} {a}: anchor outside frame')
        for k, V in F.get('vfx', {}).items(): check_img(errs, pid, os.path.join(base, V['src']), V.get('fw'), V.get('fh'), V.get('frames'))
        for k in ('profile','face','cutin'):
            if F.get(k): check_img(errs, pid, os.path.join(base, F[k]))
    sm = (p.get('summon') or {}).get('art')
    if sm: check_img(errs, pid, os.path.join(base, sm))

def main():
    errs, packs = [], []
    for fn in sorted(glob.glob(os.path.join(ART, '*', 'pack.json'))):
        d = os.path.dirname(fn); p = json.load(open(fn, encoding='utf-8'))
        if p.get('formsFile'):
            p.setdefault('art', {})['forms'] = json.load(open(os.path.join(d, p.pop('formsFile')), encoding='utf-8'))
            p['art'].setdefault('base', os.path.relpath(d, ROOT).replace(os.sep, '/') + '/')
        p.pop('$schema', None)
        validate(p, d, errs); packs.append(p)
    for e in errs: print('ERROR', e)
    print(f'{len(packs)} pack(s), {len(errs)} error(s)')
    if '--check' in sys.argv: sys.exit(1 if errs else 0)
    if errs: sys.exit(1)
    out = '/* GENERATED by tools/build_packs.py from art/<id>/pack.json - do not edit by hand */\nwindow.CHAR_PACKS=' + json.dumps(packs, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(os.path.join(ART, 'packs.js'), 'w', encoding='utf-8').write(out)
    print('wrote art/packs.js')

if __name__ == '__main__': main()
