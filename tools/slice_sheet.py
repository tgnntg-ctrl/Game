import sys,json
from PIL import Image
from collections import deque
name=sys.argv[1]
im=Image.open(f'sheets/{name}.png').convert('RGB');W,H=im.size
P={'idle':(104,211,[(542,671),(673,801),(803,932),(934,1062),(1064,1193),(1195,1323)]),
   'fid':(267,374,[(542,671),(673,801),(803,932),(934,1062)]),
   'atk':(430,537,[(21,186),(188,354),(356,522),(524,690),(692,858),(860,1026)]),
   'skl':(593,717,[(21,182),(184,345),(347,508),(510,671),(673,834),(836,997),(999,1160),(1162,1323)]),
   'front':(104,362,[(24,240)])}
def d2(a,b):return sum((a[i]-b[i])**2 for i in range(3))
def cut(x0,x1,y0,y1):
    c=im.crop((x0,y0,x1,y1)).convert('RGBA');w,h=c.size;px=c.load()
    from collections import Counter
    edge=[px[x,y][:3] for x in range(w) for y in (0,1,2,h-1,h-2)]+[px[x,y][:3] for y in range(h) for x in (0,1,2,w-1,w-2)]
    base=[col for col,n in Counter(edge).most_common(40)]
    def nb(p):return min(d2(p,b) for b in base)
    seen=bytearray(w*h);q=deque()
    for x in range(w):q.append((x,0,None));q.append((x,h-1,None))
    for y in range(h):q.append((0,y,None));q.append((w-1,y,None))
    while q:
        x,y,pr=q.popleft()
        if x<0 or y<0 or x>=w or y>=h or seen[y*w+x]:continue
        p=px[x,y][:3];m=nb(p)
        if not(m<10**2 or (pr is not None and d2(p,pr)<6**2 and m<22**2)):continue
        seen[y*w+x]=1;px[x,y]=(0,0,0,0)
        q.extend(((x+1,y,p),(x-1,y,p),(x,y+1,p),(x,y-1,p)))
    return c
frames=[];meta={}
for st,(y0,y1,boxes) in P.items():
    for i,(x0,x1) in enumerate(boxes):
        c=cut(x0+1,x1,y0+1,y1)
        bb=c.getbbox()
        if not bb:continue
        c=c.crop(bb);w,h=c.size;px=c.load()
        # feet anchor: lowest rows opaque pixels centre
        foot=h-1
        xs=[x for y in range(max(0,h-12),h) for x in range(w) if px[x,y][3]>0]
        cx=sorted(xs)[len(xs)//2] if xs else w//2
        frames.append((st,i,c,cx,foot))
CW,CH=220,170;AX,AY=90,160
cells=[f for f in frames if f[0]!='front']
strip=Image.new('RGBA',(CW*len(cells),CH),(0,0,0,0))
idx={}
for k,(st,i,c,cx,foot) in enumerate(cells):
    ox=k*CW+AX-cx;oy=AY-foot
    strip.alpha_composite(c,(max(k*CW,ox),max(0,oy)),(max(0,k*CW-ox),max(0,-oy)))
    idx.setdefault(st,[]).append(k)
fr=[f for f in frames if f[0]=='front'][0][2]
# pad front to 50:58 aspect
fw,fh=fr.size;tw=max(fw,int(fh*50/58));th=int(tw*58/50)
fimg=Image.new('RGBA',(tw,th),(0,0,0,0));fimg.alpha_composite(fr,((tw-fw)//2,th-fh))
strip.save(f'sheets/{name}_strip.png',optimize=True);fimg.save(f'sheets/{name}_front.png',optimize=True)
idle0=[f for f in frames if f[0]=='idle'][0][2]
meta={'idx':idx,'cw':CW,'ch':CH,'ax':AX,'ay':AY,'charH':idle0.size[1]}
json.dump(meta,open(f'sheets/{name}_meta.json','w'));print(name,meta,strip.size,fimg.size)
