"""Draw the original pixel landscape used on the title screen."""
import math
import random
from PIL import Image, ImageDraw

random.seed(9218)
W, H = 640, 360
im = Image.new('RGB', (W,H))
d = ImageDraw.Draw(im)
def blend(a,b,t):
    return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def line(pts, color, width=1):
    d.line(pts, fill=color, width=width)
def rect(x,y,w,h,c):
    d.rectangle((int(x),int(y),int(x+w),int(y+h)),fill=c)
def poly(pts,c):
    d.polygon(pts, fill=c)
for y in range(H):
    f=min(y/215,1)
    c=blend((17,25,42),(141,79,78),f**1.25)
    rect(0,y,W,0,c)
for x,y in [(random.randrange(W),random.randrange(125)) for _ in range(120)]:
    rect(x,y,random.choices([0,1,2],[6,3,1])[0],0,random.choice(['#546176','#857484','#b29995','#d7abab']))
cx,cy,r=491,119,66
for y in range(cy-r-27,cy+r+33):
    for x in range(cx-r-28,cx+r+28):
        a=math.hypot(x-cx,y-cy)
        if a>r+27:continue
        old=im.getpixel((x,y))
        if a<=r:
            moon=blend((255,217,158),(220,118,100),max(0,(y-cy+50)/135))
            if (y>cy+29 and y%8 in (0,1)) or (random.random()<.035):
                moon=blend(moon,(177,107,102),.37)
            im.putpixel((x,y),moon)
        else:
            im.putpixel((x,y),blend(old,(240,139,114),.29*(1-(a-r)/28)**2))
# Clouds use stepped clusters and thin tails.
for i in range(105):
    x=random.randrange(-45,W);y=random.randrange(61,210)
    if y<113 and random.random()<.67:continue
    w=random.randrange(15,115);c=blend(im.getpixel((max(0,x),y)),(198,119,115),random.uniform(.08,.36))
    rect(x,y,w,1,c);rect(x+w*.28,y-2,w*.56,1,c);rect(x+w*.65,y+2,w*.38,0,c)
# Layered ridges and foothills.
for j,(y,c,am) in enumerate([(204,'#584653',57),(230,'#413a4f',57),(254,'#303447',44),(279,'#252e3c',30),(310,'#1a2a34',23)]):
    pts=[]
    off=random.random()*40
    for x in range(0,W+8,4):
        v=abs(math.sin(x*.009+off))*.63+abs(math.sin(x*.025-off))*.28+random.random()*.06
        pts.append((x,int(y-am*v)))
    poly(pts+[(W,H),(0,H)],c)
    for x,h in pts[::3]:
        if random.random()<.44:poly([(x-4,h+4),(x,h-4-random.randrange(8)),(x+4,h+4)],c)
# River and stone path.
poly([(0,287),(78,271),(190,279),(254,253),(294,256),(206,294),(102,296),(0,326)],'#385064')
for i in range(130):
    x=random.randrange(0,245);y=random.randrange(255,326)
    if im.getpixel((x,y))==(56,80,100):rect(x,y,random.randrange(3,17),0,random.choice(['#4c6879','#5d6c80','#3d536a']))
poly([(317,360),(441,285),(466,275),(532,266),(554,278),(494,296),(455,360)],'#4b444b')
for i in range(90):
    x=random.randrange(318,555);y=random.randrange(264,360)
    if im.getpixel((x,y))==(75,68,75):rect(x,y,random.randrange(2,9),0,random.choice(['#595058','#6a5358','#352f3c']))
# Shrine gate at the bend.
for x in [467,539]:
    rect(x-5,190,17,109,'#1e2534');rect(x-3,192,11,99,'#612d3b');rect(x-2,192,4,98,'#9b4d4d')
    rect(x-8,283,20,16,'#283341');rect(x-5,282,14,4,'#57515a')
rect(451,218,114,8,'#562c38');rect(451,218,114,3,'#af5751')
poly([(436,181),(462,189),(548,189),(575,179),(572,188),(550,199),(462,200),(440,190)],'#212532')
poly([(434,177),(461,185),(550,185),(576,175),(575,180),(552,190),(461,191),(435,182)],'#bd675a')
rect(466,196,78,3,'#b05a52');rect(501,194,13,27,'#251e31');rect(504,198,7,15,'#ab6e56')
for x,y in [(455,263),(563,254),(593,292),(406,310)]:
    rect(x-3,y-14,9,22,'#252b37');rect(x-1,y-12,5,8,'#ffc589');rect(x-2,y-15,7,2,'#ac7660')
    for dx,dy in [(3,-16),(-6,-10),(7,-9),(-4,-16)]:
        rect(x+dx,y+dy,1,1,'#d78564')
# Foreground trees and cherry blossoms.
for baseX,baseY,s in [(623,334,1.25),(326,305,.6),(11,356,1.4),(589,346,.7),(-12,253,.8)]:
    trunk= '#202331' if s>1 else '#2a2a3a'
    line([(baseX,baseY),(int(baseX-8*s),int(baseY-70*s)),(int(baseX+10*s),int(baseY-135*s))],trunk,int(8*s))
    for i in range(11):
        x=int(baseX+random.uniform(-56,61)*s)
        y=int(baseY-random.uniform(83,155)*s)
        line([(baseX,int(baseY-62*s)),(int((baseX+x)/2),y+16),(x,y)],trunk,max(2,int(4*s)))
        for q in range(27):
            a=random.random()*6.283;l=random.random()**.55
            dx=int(math.cos(a)*l*26*s);dy=int(math.sin(a)*l*13*s)
            c=random.choice(['#492f44','#674154','#805063','#9b6371','#b5757b','#c88987'])
            rect(x+dx,y+dy,random.randrange(2,7)*s,random.randrange(1,4)*s,c)
for i in range(55):
    x=random.randrange(255,640);y=random.randrange(60,338)
    rect(x,y,random.choice([0,1,2]),0,random.choice(['#ae6974','#c38589','#dc9088']))
im.save('public/art/moon-shrine.png', optimize=True)
