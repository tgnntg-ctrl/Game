"""Validate runtime sprite/FX manifests, palette cleanup and canonical silhouettes."""
import sys
from pipeline import ANCHOR, ELEMENTS, FX, POSES, OUT, UNITS, Image, json, similarity

problems=[]
def check(test,message):
    if not test:problems.append(message)

sprite_dir=OUT/'sprites'
atlas=json.loads((sprite_dir/'atlas.json').read_text())
check(set(atlas)=={u['id'] for u in UNITS},'Sprite roster and unit data differ')
checks={(state,index):{} for state,frames in POSES.items() for index in range(len(frames))}
total=0
for key,poses in atlas.items():
    check(set(poses)==set(POSES),f'{key}: missing state')
    for state,meta in poses.items():
        label=f'{key} {state}'
        w,h,c=meta['frameWidth'],meta['frameHeight'],meta['count']
        check(w>=48 and h>=72,f'{label}: frame smaller than 48×72')
        check(c==len(POSES[state]) and len(meta['durations'])==c and min(meta['durations'])>0,f'{label}: incorrect frame count or duration')
        ax,ay=meta['anchor']
        check(0<=ax<w and 0<=ay<h and (ax,ay)==ANCHOR,f'{label}: inconsistent foot anchor')
        rgba=Image.open(sprite_dir/meta['image'])
        check(rgba.format=='PNG' and rgba.mode=='RGBA' and rgba.size==(w*c,h),f'{label}: PNG dimensions or format mismatch')
        sequence=[]
        for index in range(c):
            f=rgba.crop((index*w,0,(index+1)*w,h)).convert('RGBA')
            tag=f'{label} {index+1}'
            box=f.getbbox()
            check(bool(box),f'{tag}: empty frame')
            if box:
                x,y,r,b=box
                check(x>0 and y>0 and r<w and b<h,f'{tag}: artwork touches frame border')
            colors={pixel[:3] for pixel in f.get_flattened_data() if pixel[3]}
            check(16<=len(colors)<=24,f'{tag}: visible palette {len(colors)} outside 16–24')
            check(set(f.getchannel('A').tobytes())<={0,255},f'{tag}: intermediate alpha')
            sequence.append(f.tobytes())
            if (state,index) in checks:checks[state,index][key]=f
            total+=1
        check(len(set(sequence))==c,f'{label}: repeated frame')
for (state,index),frames in checks.items():
    pairs=similarity(frames)
    peak,a,b=pairs[0]
    print(f'{state}[{index}] foot-aligned alpha IoU: {peak:.4f} ({a} / {b})')
    for value,a,b in pairs:
        check(value<.6,f'{state}[{index}] {a} / {b}: silhouette IoU {value:.4f}')
fx_dir=OUT/'fx'
manifest=json.loads((fx_dir/'atlas.json').read_text())
check(set(manifest)==set(ELEMENTS),'FX element list differs')
for element,m in manifest.items():
    side,count=m['frameSize'],m['count']
    img=Image.open(fx_dir/m['image'])
    check(6<=count<=10 and img.size==(side*count,side*len(FX)) and img.mode=='RGBA',f'{element}: FX atlas size')
    check(m['rows']==dict(zip(FX,range(len(FX)))),f'{element}: FX row map')
    for name,row in m['rows'].items():
        frames=[img.crop((i*side,row*side,(i+1)*side,(row+1)*side)) for i in range(count)]
        check(all(frame.getbbox() for frame in frames),f'{element} {name}: empty FX frame')
        check(len({f.tobytes() for f in frames})==count,f'{element} {name}: repeated FX frame')
custom=json.loads((fx_dir/'signatures.json').read_text())
image=Image.open(fx_dir/custom['image'])
side,count=custom['frameSize'],custom['count']
check(image.size==(side*count,side*len(custom['rows'])) and image.mode=='RGBA','Signature atlas size')
for name,row in custom['rows'].items():
    frames=[image.crop((i*side,row*side,(i+1)*side,(row+1)*side)) for i in range(count)]
    check(all(frame.getbbox() for frame in frames),f'{name}: empty signature frame')
    check(len({frame.tobytes() for frame in frames})==count,f'{name}: repeated signature frame')
if problems:
    print('\n'.join(problems),file=sys.stderr)
    sys.exit(1)
print(f'PASS: {len(atlas)} units, {total} frames, {len(FX)} effects × {len(manifest)} elements × 8 frames, {len(custom["rows"])} signature effects.')
