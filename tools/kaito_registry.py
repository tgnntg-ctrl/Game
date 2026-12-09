import json,re,sys
p,mf=sys.argv[1],sys.argv[2];s=open(p,encoding='utf-8').read();m=json.load(open(mf))
forms=[]
for k in ['base','evo','max']:
    M=m['forms'][k]
    an={n:{kk:a[kk] for kk in ['src','fw','fh','ax','ay','frames','fps','loop','impact'] if kk in a} for n,a in M['anims'].items()}
    vf={n:{kk:a[kk] for kk in ['src','fw','fh','ax','ay','frames']} for n,a in M['vfx'].items()}
    F={'base':'art/kaito/','charHeight':M['charHeight'],'battleHeight':32,'anims':an,'vfx':vf,'profile':M['profile'],'cutin':M['cutin'],'focusY':.35,'faces':M['faces'],'face':M.get('face'),'icons':M['icons'],
       'vfxUse':{'hit':'slash' if k!='evo' else 'cross','ult':'burst'},
       'battleAnims':['idle','fidget','attack','skill','skill2']+(['run','dodge','defeat','victory'] if M['combat_costume_matches'] else [])}
    if M['combat_costume_matches']: F['hurtFrame']=['hit',3]
    forms.append(F)
i=s.index("registerChar({id:'kaito'");a=s.index(' forms:[',i)+len(' forms:');b=s.index('});\n',a)
s=s[:a]+json.dumps(forms,separators=(',',':'))+s[b:]
open(p,'w',encoding='utf-8').write(s);print('ok')
