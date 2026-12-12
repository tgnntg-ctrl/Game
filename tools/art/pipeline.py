"""Render deterministic, joint-driven pixel sprites using Pillow."""
import argparse
import itertools
import json
import math
import random
from pathlib import Path
from portrait_rig import draw_yuta, draw_rika
from PIL import Image, ImageColor, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'public/assets'
REV = ROOT / 'art-review'
W, H, S = 192, 152, 8
ANCHOR = (96, 124)
POSES = {'idle': [0, 1], 'attack': [2, 3, 4], 'skill': [5, 6, 7]}
TIMES = {'idle': [430, 430], 'attack': [65, 95, 70], 'skill': [110, 170, 550]}
UNITS = json.loads((ROOT / 'src/data/units.json').read_text())
SIGNATURES = {
 'yuta-cut': ('curse-sword','#d8a7ff'), 'rika-claw': ('curse-claw','#ebc3ff'), 'rika-love': ('love-ray','#f0a1ff'),
 'seed': ('spark','#97e463'), 'ki-disc': ('disc','#ffdf75'), 'gravity': ('orbit','#ed9ddd'),
 'water-dragon': ('water','#57d8ff'), 'thunder-dash': ('lightning','#ffe167'), 'beast-slash': ('cross','#a7cbff'),
 'rock-punch': ('impact','#f2d083'), 'air-smash': ('shockwave','#71ffc1'), 'rubber': ('stretch','#ffdcc2'),
 'triple-slash': ('cross','#8dffa5'), 'flame-kick': ('fire','#ff954e'), 'storm': ('lightning','#ffe292'),
 'moon-slash': ('crescent','#7dd0ff'), 'ice-pillar': ('ice','#b2e4ff'), 'chidori': ('lightning','#92baff'),
 'kamui': ('vortex','#a49ce8'), 'fire-tiger': ('tiger','#ff853a'), 'blue-fire': ('fire','#629dff'),
 'black-fire': ('fire','#833373'), 'red-moon': ('moon','#ff6a80'), 'purple': ('vortex','#bb69ff'),
 'cleave': ('cross','#ff7885'), 'kamehameha': ('beam','#74dfff'), 'galick': ('beam','#ba78ff'),
 'final-flash': ('beam','#fff17e'), 'knife': ('cross','#f8e5ac'), 'time-gold': ('clock','#ffdf70'),
 'black-coffin': ('coffin','#a98bff'), 'shadow': ('portal','#bc8fff'), 'kurama': ('tiger','#ffd05f'),
 'susanoo': ('cross','#bc83ff')
}
FX = ['slash', 'spark', 'fire', 'lightning', 'shockwave', 'rune', 'ice', 'mist',
      'aura', 'portal', 'explosion', 'beam', 'evolution']
ELEMENTS = {'ไฟ':'#fb814e','น้ำ':'#6ad9ff','พืช':'#8feb9e','แสง':'#ffe183','มืด':'#cb92ff'}


def read_spec(unit):
    path = ROOT / 'tools/art/characters' / (unit['id'] + '.ts')
    return json.loads(path.read_text().removeprefix('export default ').split(' as const')[0])


def mix(a, b, t):
    return tuple(round(v+(w-v)*t) for v,w in zip(a,b))


def palette(c):
    base = ImageColor.getrgb(c)
    return [mix(base,(14,14,30),.59),mix(base,(33,24,45),.26),base,mix(base,(255,240,211),.46)]


class Painter:
    def __init__(self, size):
        self.image = Image.new('RGBA', (size[0]*S,size[1]*S))
        self.d = ImageDraw.Draw(self.image)

    def poly(self, pts, color):
        self.d.polygon([(round(x*S),round(y*S)) for x,y in pts], fill=tuple(color))

    def oval(self, center, rx, ry, color):
        x,y=center
        self.d.ellipse(tuple(round(v*S) for v in (x-rx,y-ry,x+rx,y+ry)),fill=tuple(color))

    def line(self, pts, color, width=1):
        self.d.line([(round(x*S),round(y*S)) for x,y in pts],fill=tuple(color),width=max(1,round(width*S)),joint='curve')

    def curve(self, a,b,c,d,color,width):
        pts=[]
        for i in range(25):
            t=i/24; s=1-t
            pts.append(tuple(s**3*a[j]+3*s*s*t*b[j]+3*s*t*t*c[j]+t**3*d[j] for j in (0,1)))
        self.line(pts,color,width)

    def capsule(self,a,b,w,col):
        self.line([a,b],col[1],w)
        self.oval(a,w/2,w/2,col[2]);self.oval(b,w/2,w/2,col[1])
        self.line([(a[0]-w*.2,a[1]-w*.19),(b[0]-w*.2,b[1]-w*.19)],col[3],max(.8,w*.23))


def finalize(p, colors, size, outline):
    small=p.image.resize(size,Image.Resampling.LANCZOS)
    pal=Image.new('P',(1,1))
    pal.putpalette([v for c in colors for v in c]+list(colors[-1])*(256-len(colors)))
    hard=small.getchannel('A').point(lambda n: 255 if n>=128 else 0)
    if not hard.getbbox():return Image.new('RGBA',size)
    rgb=small.convert('RGB').quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
    rgb.putalpha(hard)
    if not outline:return rgb
    rim=Image.new('RGBA',size,colors[0]+(255,))
    rim.putalpha(hard.filter(ImageFilter.MaxFilter(3)))
    rim.alpha_composite(rgb)
    return rim


def polar(p, dist, angle):
    t=math.radians(angle)
    return p[0]+math.cos(t)*dist,p[1]+math.sin(t)*dist


def draw_weapon(p, hand, angle, spec, metal, trim):
    names=['kunai','bow','lantern','katana','spear','shield','talon','crossbow','orb','scythe','axe','bell','fans','harp','book','greatsword','fork','hammer','chain','rifle','torch','rapier','banner','drum','chakram','recurve','lotus','crescent','lance','eclipse','sun']
    kind=spec['weapon']
    if kind=='fist':return
    aliases={'slingshot':'crossbow','dual':'katana','gauntlets':'hammer','knife':'kunai','disk':'chakram','fan':'fans'}
    index=names.index(aliases.get(kind,kind))
    length=(20+index%7*2)*spec['weaponScale']
    def v(x,y):
        out=polar(hand,x,angle)
        return polar(out,y,angle+90)
    def shape(points,c):p.poly([v(x,y) for x,y in points],c)
    def edge(points,c,w=1):p.line([v(x,y) for x,y in points],c,w)
    edge([(-8,0),(min(length,26),0)],metal[0],2.6)
    if kind=='dual':
        for offset in (-6,6):
            shape([(0,offset-2),(length*.78,offset-4),(length+3,offset),(length*.64,offset+2),(0,offset+2)],metal[2])
            edge([(0,offset-1),(length*.78,offset-3),(length+3,offset)],metal[3],1)
    elif kind=='slingshot':
        edge([(-3,0),(7,0),(14,-8)],trim[3],3)
        edge([(7,0),(14,8)],trim[2],3)
        edge([(14,-8),(11,0),(14,8)],metal[3])
    elif kind in ('bow','recurve','harp','crossbow'):
        span=length*.64
        p.curve(v(-7,-span),v(14,-span),v(14,span),v(-7,span),trim[2],3)
        edge([(-7,-span),(-12,0),(-7,span)],metal[3])
        if kind=='harp':
            for j in range(-3,4):edge([(-7,j*3),(7,j*2)],metal[2])
        else:edge([(-7,0),(length*.72,0),(length*.5,-3)],metal[3])
    elif kind in ('lantern','bell','orb','torch','lotus','sun','drum'):
        tip=v(length*.7,0)
        edge([(3,0),(length*.7,0)],trim[1],3)
        size=6+index%5
        if kind in ('sun','lotus'):
            for j in range(8):
                theta=j*45
                petal=polar(tip,size+4,theta)
                p.poly([polar(tip,size,theta-35),petal,polar(tip,size,theta+35)],trim[2])
        p.oval(tip,size,size*.96,metal[0]);p.oval((tip[0]-1,tip[1]-1),size-2,size-2,trim[2])
        p.oval((tip[0]-2,tip[1]-3),size*.43,size*.43,trim[3])
        if kind in ('lantern','drum','bell'):
            for j in (-3,0,3):edge([(length*.7-5,j),(length*.7+5,j)],metal[1])
    elif kind in ('shield','fans','book','banner','fan'):
        span=9+index%7
        shape([(1,-4),(5,-span),(length*.9,-span*.78),(length,0),(length*.76,span),(5,span*.72)],metal[1])
        shape([(5,-2),(7,-span+2),(length*.85,-span*.71),(length*.74,0),(7,span*.52)],trim[2])
        edge([(5,0),(length*.8,0)],trim[3],2)
        if kind in ('fans','fan'):
            for j in (-8,-4,4,8):edge([(2,0),(length*.71,j)],metal[2])
    elif kind in ('scythe','crescent','chakram','eclipse','chain','disk'):
        origin=v(length*.55,0)
        for j in range(2 if kind=='chain' else 1):
            radius=(11+index%5)-3*j
            angles=range(-145,211,12) if kind!='scythe' else range(-148,55,10)
            pts=[polar(origin,radius,angle+k) for k in angles]
            p.line(pts,metal[2],4);p.line([(x-1,y-1) for x,y in pts],trim[3],1.4)
            origin=v(length*.92,2)
    elif kind in ('hammer','axe','rifle','talon','fork','gauntlets'):
        span=7+index%5
        shape([(length*.45,-span),(length*.91,-span-2),(length*.94,span),(length*.6,span+1)],metal[1])
        shape([(length*.47,-span+1),(length*.91,-span-2),(length*.7,0),(length*.46,2)],trim[2])
        edge([(length*.55,-span+2),(length*.88,-span+1)],metal[3],2)
        if kind in ('talon','fork'):
            for j in (-span,0,span):shape([(length*.72,j-2),(length+5,j),(length*.77,j+2)],metal[3])
    else:
        span=2+index%6
        shape([(3,-span),(length*.78,-span),(length+2,0),(length*.72,span),(3,span)],metal[1])
        shape([(4,-span+.7),(length*.78,-span+.6),(length+1,0),(5,1)],metal[3])
        edge([(2,-span-3),(2,span+3)],trim[2],2)


def frame(spec, index, round_no=3):
    p=Painter((W,H))
    if spec['id'] in ('yuta','rika'):
        colors=(draw_yuta if spec['id']=='yuta' else draw_rika)(p,index)
        return finalize(p,colors,(W,H),True)
    ink=(17,16,31)
    skin,hair,cloth,trim,metal=[palette(c) for c in (spec['skin'],spec['hairColor'],spec['cloth'],spec['accent'],'#95a6bc')]
    x,y=ANCHOR
    aspect=spec['aspect'] if round_no>1 else 1
    height=spec['height'] if round_no>1 else 1
    w=9*aspect; h=height*47
    phase=[0,-1,0,2,0,-1,-3,-2][index]
    if round_no>=3:phase+=spec.get('lift',0)
    lunge=[0,0,-5,9,3,-3,5,1][index]
    sway=[0,1,4,-7,-3,4,-8,-4][index]
    joint=spec.get('poseOffsets',{}).get(str(index),{})
    lunge+=joint.get('lean',0)
    phase+=joint.get('rise',0)
    sway+=joint.get('follow',0)
    if round_no==1:lunge*=.45;sway*=.45
    hip=(x+spec['lean']*.4+lunge*.73,y-h*.53+phase)
    upper=(x+spec['lean']*.64+lunge,y-h+phase)
    hx,hy=upper[0]+lunge*.17,upper[1]-9.5*height
    hw=(10.1+spec['trim']*.47)*(.55+aspect*.45)*spec.get('head',1)
    hh=(12+spec['trim']%3)*height
    # Back pieces follow the chest with a delayed endpoint.
    garb=spec['garb']; hairkind=spec['hair']
    if spec['weapon']=='fist' and not spec['evolved'] and index in (2,3,4):
        sway+=(-1,0,3,-4,3,0,0,0)[index]
    if garb in ('cape','coat','robe','wing','mantle','poncho','scarf','haori','flameCape','cloud'):
        spread=spec.get('flow',1)*{'cape':23,'coat':16,'robe':13,'wing':28,'mantle':20,'poncho':19,'scarf':17,'haori':18,'flameCape':25,'cloud':19}[garb]
        end=(hip[0]-spread+sway, hip[1]+(25 if garb in ('cape','robe','coat','haori','flameCape','cloud') else 12)+spec.get('hem',0))
        root=(upper[0]-w*.6,upper[1]-2)
        p.poly([root,(root[0]-9,root[1]+6),end,(end[0]+12,end[1]-3),(hip[0]-1,hip[1]+8),(upper[0]+w,upper[1]+5)],cloth[0])
        p.curve(root,(root[0]-13,root[1]+8),(end[0]+8,end[1]+5),end,cloth[2],5)
        p.curve((root[0]-2,root[1]+1),(root[0]-15,root[1]+10),(end[0]+8,end[1]),end,trim[2],1.2)
    if hairkind in ('tail','braid','veil','swept','hood'):
        end=(hx-hw-13+sway,hy+hh+8+(7 if hairkind=='veil' else 0))
        p.curve((hx-3,hy-7),(hx-hw-17,hy-8),(end[0]+12,end[1]+1),end,hair[1],9)
        p.curve((hx-3,hy-9),(hx-hw-18,hy-9),(end[0]+12,end[1]-2),(end[0],end[1]-2),hair[3],2.2)
    stance=max(2,spec['stance']+joint.get('stance',0))
    for side in (-1,1):
        step=[0,0,-2,6,3,0,4,0][index] if side==1 else 0
        raise_leg=0
        if spec['id']=='sanji' and side==1 and index in (2,3,4,6):
            step+={2:6,3:25,4:10,6:24}[index]
            raise_leg={2:10,3:32,4:15,6:31}[index]
        if spec['id']=='luffy-gear5' and side==1:raise_leg=8 if index in (0,1,4,7) else 16
        foot=(x+side*stance+step,y-2+int(side==-1)*3-raise_leg)
        thigh=(hip[0]+side*w*.46,hip[1])
        knee=((thigh[0]+foot[0])/2+side*(3 if index==3 else 1.5),(thigh[1]+foot[1])/2)
        p.capsule(thigh,knee,6.4*aspect,cloth)
        p.capsule(knee,foot,5.2*aspect,metal)
        p.poly([(foot[0]-4,foot[1]-4),(foot[0]+3,foot[1]-4),(foot[0]+7,foot[1]+1),(foot[0]+7,foot[1]+3),(foot[0]-5,foot[1]+3)],cloth[0])
        p.line([(foot[0]-3,foot[1]),(foot[0]+4,foot[1])],trim[2],1.1)
    elbow_angles=[(154,37),(151,40),(180,-68),(158,-14),(145,27),(128,-106),(165,-39),(146,-58)]
    wrist_angles=[(95,-51),(89,-48),(98,-146),(139,-5),(101,-38),(221,-125),(221,-24),(212,-94)]
    hands=[]
    for j,side in enumerate((-1,1)):
        shoulder=(upper[0]+w*.91*side,upper[1]+3)
        elbow=polar(shoulder,(9+spec['trim']*.6)*height,elbow_angles[index][j]+joint.get('elbow',0)*(1 if j else -.65)+(spec.get('arm',0)*(1 if j==1 else -.4) if round_no>1 else 0))
        hand=polar(elbow,(9+spec['trim']*.65)*height,wrist_angles[index][j]+joint.get('wrist',0)*(1 if j else -.75))
        if j==1:hand=(hand[0],hand[1]+spec['reach']*.27)
        p.capsule(shoulder,elbow,6.8*aspect,cloth)
        p.capsule(elbow,hand,4.8*aspect,metal if garb=='armor' else cloth)
        p.oval(hand,2.8,3,skin[2])
        hands.append(hand)
    p.poly([(upper[0]-w,upper[1]),(upper[0]+w,upper[1]+1),(hip[0]+w*.79,hip[1]+4),(hip[0]-w*.87,hip[1]+5)],cloth[1])
    p.poly([(upper[0]-w,upper[1]),(upper[0]+w*.52,upper[1]+2),(hip[0]-w*.15,hip[1]+5),(hip[0]-w*.77,hip[1]+3)],cloth[2])
    p.poly([(upper[0]-w*.65,upper[1]+2),(upper[0]-1,upper[1]+1),(hip[0]+w*.39,hip[1]+3),(hip[0]-2,hip[1]+4)],trim[2])
    p.line([(upper[0]-w*.63,upper[1]+1),(hip[0]-1,hip[1]+3)],trim[3],1.25)
    p.line([(hip[0]-w*.86,hip[1]+1),(hip[0]+w*.79,hip[1]+1)],metal[0],3.6)
    p.oval((hip[0]+3,hip[1]+1),2.5,2.1,trim[3])
    if round_no>=3:
        # Different seams and armor panels retain legibility at battle scale.
        if garb in ('armor','mantle','wing'):
            for side in (-1,1):
                root=(upper[0]+side*w*.72,upper[1]+3)
                p.poly([(root[0]-5,root[1]-4),(root[0]+3,root[1]-5),(root[0]+side*7,root[1]),(root[0]+side*4,root[1]+5),(root[0]-4,root[1]+4)],metal[1])
                p.line([(root[0]-4,root[1]-3),(root[0]+3,root[1]-4)],trim[3],1.2)
        elif garb in ('kimono','robe','poncho','cape'):
            for k in range(3):
                x=hip[0]-5+k*3;y=hip[1]-6-k*1.3
                p.poly([(x,y-2),(x+1.8,y),(x,y+2),(x-1.8,y)],trim[2])
        elif garb in ('coat','tabard','split','sash'):
            for k in range(3):
                center=(upper[0]+1+(hip[0]-upper[0])*k*.23,upper[1]+7+k*4)
                p.oval(center,1.32,1.15,trim[3])
        else:
            end=(hip[0]-w-10+sway,hip[1]-2)
            p.curve((upper[0]-4,upper[1]+4),(upper[0]-13,upper[1]+2),(end[0]+8,end[1]-6),end,trim[2],3)
    if garb in ('kimono','split','sash','tabard','armor'):
        for side in (-1,1):
            end=(hip[0]+side*(w+spec['trim']*1.3),hip[1]+(11+spec['trim']*1.4))
            p.poly([(hip[0]+side*2,hip[1]+1),(hip[0]+side*w,hip[1]+1),end,(end[0]-side*7,end[1]+3)],cloth[2])
            p.line([(hip[0]+side*w,hip[1]+1),end],trim[2],1.2)
    if spec['id']=='naruto':
        p.poly([(upper[0]-w,upper[1]),(upper[0]+w,upper[1]),(upper[0]+w*.84,upper[1]+8),(upper[0]-w*.62,upper[1]+9)],metal[0])
        p.line([(upper[0]-w*.8,upper[1]+1),(upper[0]+w*.46,upper[1]+1)],metal[2],1.3)
        p.line([(upper[0],upper[1]+8),(hip[0],hip[1]-1)],metal[1],1.4)
    if garb in ('haori','flameCape','cloud','vest','gi','rope'):
        if garb=='haori':
            for a in range(3):
                for b in range(3):
                    xx=upper[0]-w+1+a*w*.45; yy=upper[1]+4+b*4
                    if (a+b)%2==0:p.poly([(xx,yy),(xx+3,yy),(xx+3,yy+3),(xx,yy+3)],cloth[0])
        if garb=='flameCape':
            for j in range(4):
                xx=hip[0]-5-j*4; yy=hip[1]+14+j*.7
                p.poly([(xx-2,yy),(xx-1,yy-5-j%2*3),(xx+3,yy-1),(xx+4,yy+3)],trim[3])
        if garb=='cloud':
            for xx,yy in [(upper[0]-1,upper[1]+7),(hip[0]-4,hip[1]-3)]:
                p.oval((xx,yy),4,2.4,trim[1]);p.oval((xx-1,yy-1),2,1.25,trim[2])
        if garb in ('vest','gi'):
            p.poly([(upper[0]-4,upper[1]+1),(upper[0],upper[1]+3),(hip[0]+2,hip[1]-2),(hip[0]-3,hip[1]-4)],skin[2] if garb=='vest' else metal[0])
        if garb=='rope':
            p.curve((hip[0]-10,hip[1]-1),(hip[0]-8,hip[1]-7),(hip[0]+11,hip[1]+3),(hip[0]+4,hip[1]+5),trim[1],3)
    p.oval((hx,hy),hw,hh,skin[2] if hairkind in ('bald','boar') else hair[1])
    p.oval((hx+2,hy+3),hw*.77,hh*.76,skin[1])
    p.oval((hx+1,hy+1.6),hw*.72,hh*.7,skin[2])
    p.oval((hx-3,hy+1.8),hw*.41,hh*.43,skin[3])
    p.oval((hx-hw*.65,hy+4),2.4,3.2,skin[2])
    p.poly([(hx-hw,hy-2),(hx-hw*.74,hy-hh*.76),(hx-2,hy-hh),(hx+hw*.82,hy-hh*.78),(hx+hw,hy),(hx+hw*.62,hy-3),(hx+2,hy+1),(hx+1,hy-5),(hx-hw*.55,hy+3)],hair[2])
    p.curve((hx-hw+2,hy-5),(hx-5,hy-hh-2),(hx+5,hy-hh+1),(hx+hw*.55,hy-5),hair[3],2)
    for j in range(spec['trim']%4+2):
        p.line([(hx-hw*.7+j*2.3,hy-hh*.56-j*.29),(hx-hw*.37+j*2.7,hy-hh*.84)],hair[1],1)
    if hairkind in ('spikes','crest','horns','crown'):
        count={'spikes':5,'crest':3,'horns':2,'crown':4}[hairkind]
        for j in range(count):
            px=hx-hw*.7+j*hw*1.4/max(1,count-1)
            tip=(max(4,px+(j-count/2)*3),max(4,hy-hh-(7+(j*5+spec['trim'])%9)))
            p.poly([(px-4,hy-hh*.58),tip,(px+4,hy-hh*.68)],trim[2] if hairkind in ('horns','crown') else hair[2])
            p.line([(px-3,hy-hh*.63),tip],trim[3] if hairkind in ('horns','crown') else hair[3],1.5)
    if hairkind in ('knots','hat','hood','veil'):
        if hairkind=='knots':
            for sign in (-1,1):
                p.oval((hx+sign*hw*.85,hy-hh*.65),5,5.7,hair[1])
                p.oval((hx+sign*hw*.85-1,hy-hh*.65-2),3.2,3.1,trim[2])
        elif hairkind=='hat':
            p.poly([(hx-hw-8,hy-3),(hx-4,hy-hh-8),(hx+4,hy-hh-8),(hx+hw+10,hy-3)],cloth[1])
            p.line([(hx-hw-7,hy-3),(hx-4,hy-hh-8),(hx+4,hy-hh-8)],trim[3],2)
        else:p.curve((hx-hw,hy+8),(hx-hw-9,hy-hh-5),(hx+hw+5,hy-hh-9),(hx+hw,hy+5),trim[2],3.5)
    for ex,ey in [(hx-2,hy+3),(hx+hw*.52,hy+2)]:
        p.line([(ex-2,ey-2),(ex+2,ey-2)],hair[0],1.35)
        p.oval((ex,ey),2.3,1.7,metal[3]);p.oval((ex+.55,ey),1.24,1.68,hair[0])
        p.oval((ex+.1,ey-.65),.64,.64,trim[3])
    p.line([(hx+1,hy+8),(hx+4,hy+8.3)],skin[0],.9)
    if hairkind in ('straw','bald','boar','blindfold','mask','splitHair'):
        if hairkind=='straw':
            p.oval((hx,hy-hh*.7),hw*.84,hh*.55,trim[2])
            p.oval((hx,hy-hh*.48),hw*1.5,3.5,trim[3])
            p.line([(hx-hw,hy-hh*.56),(hx+hw,hy-hh*.56)],cloth[1],2)
        elif hairkind=='bald':
            p.oval((hx,hy-4),hw*.88,hh*.58,skin[2])
            p.oval((hx-2,hy-6),hw*.58,hh*.35,skin[3])
            for i in (0,1,2):
                for j in (0,1):p.oval((hx-3+j*3,hy-7+i*2),.6,.6,skin[0])
        elif hairkind=='boar':
            for side in (-1,1):p.poly([(hx+side*8,hy-8),(hx+side*12,hy-16),(hx+side*3,hy-10)],hair[2])
            p.oval((hx+1,hy+3),hw*.98,hh*.69,hair[2])
            p.oval((hx+3,hy+5),5.2,3.1,skin[2]);p.oval((hx+1,hy+5),.7,1,ink);p.oval((hx+5,hy+5),.7,1,ink)
            for side in (-1,1):p.oval((hx+side*5,hy-1),1.55,1.4,trim[3])
        elif hairkind=='blindfold':
            p.poly([(hx-hw,hy-2),(hx+hw,hy-4),(hx+hw,hy+4),(hx-hw,hy+7)],metal[0])
            p.line([(hx-hw+1,hy-1),(hx+hw-1,hy-3)],metal[1],1.1)
        elif hairkind=='mask':
            p.poly([(hx-hw,hy+4),(hx+hw,hy+3),(hx+hw*.38,hy+hh),(hx-hw*.55,hy+hh)],metal[0])
            p.line([(hx-hw,hy-3),(hx+hw*.81,hy-7)],metal[1],3)
        else:
            p.poly([(hx+1,hy-hh),(hx+hw*.8,hy-hh*.75),(hx+hw,hy-2),(hx+2,hy-5)],cloth[3])
    if spec['trim']%3==0 and hairkind not in ('boar','blindfold','mask'):
        p.poly([(hx-hw*.7,hy+5),(hx+hw*.71,hy+6),(hx+hw*.33,hy+hh),(hx-hw*.31,hy+hh)],cloth[1])
        p.line([(hx-hw*.54,hy+6),(hx+hw*.56,hy+7)],trim[2],1.3)
    if spec['id']=='naruto':
        p.poly([(hx-hw,hy-6),(hx+hw*.85,hy-7),(hx+hw*.82,hy-1.4),(hx-hw*.88,hy-.7)],metal[0])
        p.poly([(hx-4,hy-6.4),(hx+6,hy-6.8),(hx+6,hy-2),(hx-4,hy-1.8)],metal[2])
        p.line([(hx-3,hy-5.7),(hx+5,hy-6.1)],metal[3],.95)
        p.line([(hx+1,hy-3),(hx-1,hy-4),(hx+1,hy-5),(hx+3,hy-4),(hx+2,hy-2.8)],metal[0],.85)
        for side in (-1,1):
            for mark in range(3):
                px=hx+side*hw*.65
                p.line([(px,hy+5.5+mark*1.55),(px+side*3.25,hy+4.6+mark*1.62)],skin[0],.86)
    angles=[-66,-63,-136,-14,31,-98,-35,-78]
    if round_no>1:
        angles[0]=angles[1]=spec.get('idleWeaponAngle',-66)
    if spec['id']=='naruto':
        if index in (3,5,6,7):
            point=polar(hands[1],5,-18)
            radius=9 if index in (3,6) else 6.4
            p.oval(point,radius,radius,trim[1]);p.oval((point[0]-1,point[1]-1),radius-1.6,radius-1.6,trim[2])
            for a in (10,142,260):
                p.curve(polar(point,radius*.79,a),polar(point,radius*.8,a+66),polar(point,radius*.55,a+118),polar(point,2,a+154),trim[3],1.1)
    else:
        draw_weapon(p,hands[1],angles[index]+spec['reach']*.72+joint.get('weapon',0),spec,metal,trim)
    if spec['evolved']:
        if spec['id']=='luffy-gear5':
            for cloud in range(5):
                xx=hx-23+cloud*7;yy=hy-13+(cloud%3)*3+sway*.3
                p.oval((xx,yy),6+cloud%2,3.6,trim[3])
                p.curve((xx-5,yy+2),(xx,yy-7),(xx+9,yy-4),(xx+7,yy+3),metal[2],1)
        if spec['id']=='goku-ui':
            for side in (-1,1):
                p.curve((hip[0]+side*20,hip[1]+14),(hx+side*28,hy+5),(hx+side*19,hy-9),(hx+side*21,hy-27),trim[2],2)
        if spec['id'] in ('sasuke-susanoo','jinwoo-monarch','naruto-kcm'):
            for k in range(3):
                p.curve((hx-14,hy+9),(hx-34-k*2,hy-5),(hx-19-k*5,hy-32),(hx-3-k*5,hy-28),trim[k],2+k*.3)
        p.curve((hx-15,hy-3),(hx-28,hy-21),(hx+15,hy-28),(hx+20,hy-7),trim[2],2)
        for a in (-148,-108,-69):
            pt=polar((hx,hy),24,a)
            p.poly([polar(pt,5,a),polar(pt,2,a+90),polar(pt,4,a+180),polar(pt,2,a-90)],trim[3])
    return finalize(p,[ink]+skin+hair+cloth+trim+metal,(W,H),True)


def dump(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')


def similarity(images):
    masks=[]
    for name,img in images.items():
        data=bytes(v//255 for v in img.getchannel('A').tobytes())
        mask=int.from_bytes(data,'little')
        masks.append((name,mask))
    pairs=[]
    for (a,ma),(b,mb) in itertools.combinations(masks,2):
        pairs.append(((ma&mb).bit_count()/(ma|mb).bit_count(),a,b))
    return sorted(pairs,reverse=True)


def make_contact(frames, round_no, zoom):
    cols=8
    per_page=12 if zoom==4 else len(UNITS)
    for n in range(0,len(UNITS),per_page):
        roster=UNITS[n:n+per_page]
        tile=W*zoom+8
        height=H*zoom+20
        im=Image.new('RGB',(cols*tile+8,len(roster)*height+42),'#101824')
        d=ImageDraw.Draw(im)
        d.text((10,8),f'KITSUNE GUARD / ROUND {round_no} / {zoom}X / {n+1}-{n+len(roster)}',fill='#f2bd8a')
        for i,u in enumerate(roster):
            y=34+i*height
            for k,frame in enumerate(frames[u['id']]):
                x=k*tile+7
                d.rectangle((x,y,x+W*zoom,y+H*zoom),fill='#1c2939')
                d.line((x+2,y+ANCHOR[1]*zoom,x+W*zoom-2,y+ANCHOR[1]*zoom),fill='#324552')
                scaled=frame.resize((W*zoom,H*zoom),Image.Resampling.NEAREST)
                im.paste(scaled,(x,y),scaled)
                label=['I1','I2','A1','A2','A3','S1','S2','S3'][k]
                d.text((x+4,y+H*zoom+1),f"{u['id']}  {label}" if k==0 else label,fill='#d4c8b8')
        im.save(REV / f'round-{round_no}-{zoom}x-{n//per_page+1}.png')


def render_fx(kind,index,element):
    side=96
    center=(48,48)
    t=index/7
    p=Painter((side,side))
    ink,deep,solid,light=palette(element)
    colors=[ink,deep,solid,light,(255,245,212)]
    rng=random.Random(177+FX.index(kind)*101)
    def rays(count,radius,width):
        for i in range(count):
            a=i*360/count
            start=polar(center,radius*.45,a)
            end=polar(center,radius,a)
            p.line([start,end],solid,width)
            p.line([start,polar(center,radius*.83,a)],light,width*.47)
    if kind in ('slash','shockwave','rune','aura','portal','explosion','evolution'):
        radius=12+t*29 if kind!='rune' else 38
        sweep=int(85+105*t) if kind=='slash' else 360
        pts=[polar(center,radius,a+index*(9 if kind=='rune' else 5)-75) for a in range(0,sweep+1,4)]
        p.line(pts,deep,max(1,5*(1-t)))
        p.line(pts,solid,2.4)
        p.line(pts[:max(3,len(pts)//2)],light,1.1)
        if kind in ('rune','portal','aura','evolution'):
            p.line([polar(center,radius-6,a) for a in range(0,361,6)],deep,1.6)
            for a in range(15,360,30):
                turn=a+index*9
                pt=polar(center,radius-3,turn)
                p.poly([polar(pt,3,turn+b) for b in (0,90,180,270)],light if a%60==15 else solid)
        if kind=='explosion':
            p.oval((48,52),radius*.65,radius*.22,ink)
            if index<5:rays(11,radius,2.6)
        if kind=='evolution':rays(8,radius,1.5)
    elif kind=='lightning':
        pts=[(7,52)]+[(16+i*10,48+rng.randint(-14,14)+math.sin((i+index)*1.31)*6+index*.55) for i in range(7)]+[(91,43)]
        p.line(pts,deep,7);p.line(pts,solid,4);p.line(pts,light,1.4)
        for i in (2,4,6):p.line([pts[i],polar(pts[i],13,-65),polar(pts[i],23,-79)],solid,1.4)
    elif kind=='beam':
        width=3+14*math.sin(math.pi*(index+1)/9)
        tip=44+index*.8
        p.poly([(2,48),(17,48-width),(94,tip-width*.52),(94,tip+width*.52),(17,48+width)],deep)
        p.line([(3,48),(92,tip)],solid,width)
        p.line([(5,48),(92,tip)],light,width*.33)
    elif kind=='mist':
        for i in range(13):
            a=rng.randrange(360); radius=rng.uniform(6,37)*(.4+.6*t)
            x,y=polar(center,radius,a+index*7)
            p.oval((x,y),3+i%5,2+i%4,deep if i%2 else solid)
    elif kind in ('fire','ice'):
        for i in range(8):
            a=225+i*41
            x,y=polar(center,4+t*(15+i*2),a)
            r=5+i%3
            p.poly([(x-r,y+3),(x-1,y-r*2),(x+r,y-2),(x+2,y+r)],deep)
            p.poly([(x-r+1,y+2),(x-1,y-r),(x+3,y-2),(x+1,y+2)],light if i%2 else solid)
    else:rays(8,9+t*32,3.1-t*1.9)
    return finalize(p,colors,(side,side),False)


def render_signature(kind,index,color):
    if kind in FX:
        return render_fx(kind,index,color)
    p=Painter((96,96))
    ink,deep,solid,light=palette(color)
    t=(index+1)/8
    center=(48,48)
    if kind=='love-ray':
        width=3+17*math.sin(t*math.pi*.93)
        p.poly([(2,48),(18,48-width),(93,45-width*.43),(95,55+width*.5),(19,47+width)],deep)
        p.line([(7,48),(94,48)],solid,width*.72)
        p.line([(10,48),(94,48)],light,width*.28)
        for k in range(3):
            offset=(t*27+k*12)%27
            p.curve((9+offset,45-width*.8),(23+offset,31-width*.63),(33+offset,68+width*.7),(50+offset,51+width*.6),solid,2.4)
        for k in range(9):
            x=14+(k*19+index*5)%75;y=48+(-1)**k*(11+(k*11+index*3)%17)
            p.poly([(x-3,y),(x,y-2),(x+4,y),(x,y+1)],light)
    elif kind in ('curse-sword','curse-claw'):
        n=3 if kind=='curse-claw' else 2
        for k in range(n):
            r=17+t*28-k*(5 if kind=='curse-sword' else 9)
            cx=42+k*5;cy=50+k*2
            angle=-97+index*6+k*(13 if kind=='curse-claw' else 6)
            pts=[polar((cx,cy),r,a+angle) for a in range(0,163-k*13,3)]
            p.line(pts,deep,max(2,7-index*.44))
            p.line(pts[len(pts)//6:],solid,max(1.4,4-index*.23))
            p.line(pts[len(pts)//3:],light,1.55)
            if kind=='curse-sword':p.line([(x-2,y+4) for x,y in pts[8::2]],deep,1.1)
        for k in range(8):
            x,y=polar(center,12+t*(24+k%3*6),index*5+k*41)
            p.poly([(x-2,y),(x+1,y-1.7),(x+3,y),(x,y+2)],light if k%2 else solid)
    elif kind in ('water','cross','crescent','disc','vortex','orbit','clock','moon'):
        count={'water':2,'cross':3,'crescent':1,'disc':2,'vortex':3,'orbit':3,'clock':2,'moon':2}[kind]
        for k in range(count):
            radius=11+t*27+k*5 if kind not in ('disc','clock','moon') else 27+k*7+t*3
            start=index*12+k*50
            span=360 if kind in ('disc','clock','moon') else 126+k*32
            pts=[polar(center,radius-a*.052 if kind=='vortex' else radius,start+a) for a in range(0,span+1,4)]
            p.line(pts,deep,5);p.line(pts,solid,2.9);p.line(pts[len(pts)//3:],light,1.5)
            if kind=='water':
                head=pts[-1]
                p.poly([polar(head,7,start+span+55),polar(head,12,start+span+120),polar(head,5,start+span+260),polar(head,5,start+span)],light)
            elif kind=='clock':
                for a in range(0,360,30):p.line([polar(center,radius-3,a),polar(center,radius,a)],light,1.5)
                p.line([polar(center,12,-90),center,polar(center,20,index*23)],light,2)
            elif kind=='moon':
                p.oval(center,radius*.77,radius*.77,deep)
                p.curve((31,45),(41,36),(53,36),(64,45),light,2)
                p.curve((31,45),(41,54),(52,55),(64,45),light,2);p.oval((48,46),3+t,3+t,solid)
        if kind=='cross':
            for flip in (-1,1):
                p.line([(12,48+flip*(28-index)),(48,46),(86,48-flip*(28-index))],light,1.4)
    elif kind in ('stretch','impact','tiger','coffin'):
        if kind=='coffin':
            x=29-index; r=67+index; y=21-index*.6
            p.poly([(x,y+8),(r-8,y),(r,77),(x,84)],ink)
            p.line([(x,y+8),(r-8,y),(r,77),(x,84),(x,y+8)],solid,2)
            for k in range(4):
                xx=x+4+k*9;p.line([(xx,28),(xx+4,77)],light if k%2 else deep,1.4)
        elif kind=='stretch':
            p.curve((4,59),(32,61),(69-index*2,34),(62+index*3,43),solid,5)
            p.oval((62+index*3,43),8,6,light)
        else:
            radius=8+index*3
            p.poly([polar(center,radius*(1 if a%2==0 else .55),a*30) for a in range(12)],solid)
            p.poly([polar(center,radius*.6*(1 if a%2==0 else .61),a*45+10) for a in range(8)],light)
            if kind=='tiger':
                p.poly([(23,38),(30+index,14),(43,35),(54,34),(71+index,14),(75,44),(67,65),(46,64)],solid)
                p.line([(28,46),(45,52),(61,45),(73,48)],light,3)
    return finalize(p,[ink,deep,solid,light],(96,96),False)


def build(round_no, effects=True, contacts=True):
    REV.mkdir(exist_ok=True)
    sprites=OUT/'sprites';sprites.mkdir(parents=True,exist_ok=True)
    jobs={u['id']:read_spec(u) for u in UNITS}
    frames={key:[frame(spec,i,round_no) for i in range(8)] for key,spec in jobs.items()}
    atlas={}
    for key,items in frames.items():
        atlas[key]={}
        for name,indices in POSES.items():
            filename=f'{key}-{name}.png'
            sheet=Image.new('RGBA',(W*len(indices),H))
            for i,k in enumerate(indices):sheet.paste(items[k],(i*W,0))
            sheet.save(sprites/filename)
            atlas[key][name]={'image':filename,'frameWidth':W,'frameHeight':H,'anchor':ANCHOR,'durations':TIMES[name],'count':len(indices)}
    dump(sprites/'atlas.json',atlas)
    rika={}
    for name,indices in POSES.items():
        filename=f'rika-{name}.png'
        sheet=Image.new('RGBA',(W*len(indices),H))
        for i,k in enumerate(indices):sheet.paste(frame({'id':'rika'},k,round_no),(i*W,0))
        sheet.save(sprites/filename)
        rika[name]={'image':filename,'frameWidth':W,'frameHeight':H,'anchor':ANCHOR,'durations':TIMES[name],'count':len(indices)}
    dump(sprites/'companions.json',{'rika':rika})
    if contacts:
        for zoom in (1,4):make_contact(frames,round_no,zoom)
    pairs=similarity({k:v[0] for k,v in frames.items()})
    if contacts:dump(REV/f'round-{round_no}-iou.json',pairs[:35])
    print(f'Round {round_no}: max idle IoU {pairs[0][0]:.3f}; {sum(p[0]>=.6 for p in pairs)} pairs at or above 0.6')
    if not effects:return
    fxdir=OUT/'fx'
    fxdir.mkdir(parents=True,exist_ok=True)
    effects_atlas={}
    for j,(element,color) in enumerate(ELEMENTS.items()):
        sheet=Image.new('RGBA',(96*8,96*len(FX)))
        for row,kind in enumerate(FX):
            for index in range(8):sheet.paste(render_fx(kind,index,color),(index*96,row*96))
        filename=f'element-{j}.png'
        sheet.save(fxdir/filename)
        effects_atlas[element]={'image':filename,'frameSize':96,'count':8,'rows':dict(zip(FX,range(len(FX))))}
    dump(fxdir/'atlas.json',effects_atlas)
    custom=Image.new('RGBA',(96*8,96*len(SIGNATURES)))
    for row,(name,(kind,color)) in enumerate(SIGNATURES.items()):
        for index in range(8):
            custom.paste(render_signature(kind,index,color),(index*96,row*96))
    custom.save(fxdir/'signatures.png')
    dump(fxdir/'signatures.json',{'image':'signatures.png','frameSize':96,'count':8,'rows':dict(zip(SIGNATURES,range(len(SIGNATURES))))})



if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--round',type=int,default=3)
    parser.add_argument('--sprites-only',action='store_true')
    parser.add_argument('--no-contact',action='store_true')
    args=parser.parse_args()
    build(args.round,not args.sprites_only,not args.no_contact)
