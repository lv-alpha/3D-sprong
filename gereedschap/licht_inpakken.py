# Stap 3 van het licht: ruis dempen, lichtkaarten opslaan en het model wegschrijven naar bron/.
# Met het woord "licht" erachter ook de vier lichtkaarten, anders alleen model.json.
import numpy as np,json,base64,cv2
g=dict(np.load('werk/g.npz'));W,H=map(int,g['S']);m=json.load(open('werk/meta.json'))
P=g['P'];N=g['N'];UV=g['UV'];PN=g['PN'];K=g['K']
DF=set(np.unique(g['FC'][np.isin(PN,['deuren_oker','deuren_wit','deurkrukken'])]).tolist())
def kaart(naam,o,a0):
    rgb=o[...,a0:a0+3].copy();v=(o[...,3]>0)
    # per vlak: ongeldig opvullen, ruis dempen
    for f,w,h,x,y in g['R']:
        a=rgb[y:y+h,x:x+w];k=v[y:y+h,x:x+w].astype('f4')
        if k.sum()==0: a[:]=0.02;continue
        if w>4 or h>4:
            for _ in range(2):
                n=np.zeros_like(a);q=np.zeros_like(k)[...,None]
                pa=np.pad(a,((2,2),(2,2),(0,0)));pk=np.pad(k,2);la=np.log(a.sum(2)+.02);pl=np.log(pa.sum(2)+.02)
                for dy in range(-2,3):
                    for dx in range(-2,3):
                        b=pa[2+dy:2+dy+h,2+dx:2+dx+w];z=pk[2+dy:2+dy+h,2+dx:2+dx+w]*np.exp(-(dx*dx+dy*dy)/3-((pl[2+dy:2+dy+h,2+dx:2+dx+w]-la)/.22)**2)
                        n+=b*z[...,None];q+=z[...,None]
                a[:]=np.where((k[...,None]>0),n/np.maximum(q,1e-6),a)
        k=k.copy()
        for _ in range(400):
            if k.min()>0: break
            s=cv2.blur(a*k[...,None],(3,3),borderType=cv2.BORDER_CONSTANT).reshape(h,w,3);t=cv2.blur(k,(3,3),borderType=cv2.BORDER_CONSTANT).reshape(h,w);nw=(k==0)&(t>1e-6)
            a[nw]=s[nw]/t[nw][:,None];k[nw]=1
        if f in DF and a0==0:
            l=a.mean(2,keepdims=True);a[:]=np.where(l<.75,a/np.maximum(l,.02)*(.5+l*.33),a);a[l[...,0]<.06]=.5
        X0,X1,Y0,Y1=x-1,x+w+1,y-1,y+h+1
        rgb[Y0:Y1,X0:X1]=np.pad(a,((1,1),(1,1),(0,0)),mode='edge')[:rgb[Y0:Y1,X0:X1].shape[0],:rgb[Y0:Y1,X0:X1].shape[1]]
    R=6.;e=np.clip(rgb/R,0,1);e=np.where(e<=.0031308,e*12.92,1.055*e**(1/2.4)-.055)
    e=np.clip(e*255+np.random.default_rng(1).uniform(0,1,e.shape),0,255).astype('u1')
    cv2.imwrite(f'../bron/{naam}.webp',e[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,84 if 'vol' in naam else 80])


from concurrent.futures import ProcessPoolExecutor
def taak(q): naam,b,a0=q;kaart(naam,np.memmap(b,'<f4','r',shape=(H,W,7)),a0)
import sys
if 'licht' in sys.argv:
    with ProcessPoolExecutor(2) as x: list(x.map(taak,[('vol_dag','werk/uit0.bin',0),('vol_lamp','werk/uit0.bin',4),('leeg_dag','werk/uit1.bin',0),('leeg_lamp','werk/uit1.bin',4)]))
b64=lambda a:base64.b64encode(a.tobytes()).decode()
Q=np.array([20000,17000,0])
def pk(t): return dict(p=b64(np.round(P[t].reshape(-1,3)-Q).astype('<i2')),l=b64(np.round(UV[t].reshape(-1,2)*65535).astype('<u2')),n=b64(np.round(N[t].reshape(-1,3)*127).astype('i1')))
out=dict(parts=[],doors=[],lampen=m['LE'])
D=['deuren_oker','deuren_wit','deurkrukken']
for n in dict.fromkeys(PN):
    if n in D: continue
    t=np.where((PN==n)&~K)[0]
    if len(t): out['parts'].append(dict(n=str(n),c=m["col"][n],g=int(g['GR'][t[0]]),m=pk(t)))
def comps(ix):
    ids={};par={i:i for i in ix}
    def f(a):
        while par[a]!=a: a=par[a]
        return a
    for i in ix:
        for q in P[i]:
            q=tuple(np.round(q).astype(int))
            if q in ids: par[f(i)]=f(ids[q])
            else: ids[q]=i
    r={}
    for i in ix: r.setdefault(f(i),[]).append(i)
    return [np.array(x) for x in r.values()]
doors=[]
for n in D[:2]:
    for t in comps(np.where(PN==n)[0]):
        q=P[t].reshape(-1,3);doors.append(dict(t=t,n=n,lo=q.min(0),hi=q.max(0),h=[]))
for t in comps(np.where(PN==D[2])[0]):
    c=P[t].mean((0,1));min(doors,key=lambda e:np.linalg.norm(np.maximum(0,np.maximum(e['lo']-c,c-e['hi']))))['h'].append(t)
for e in doors: e['a']=0 if e['hi'][0]-e['lo'][0]>e['hi'][1]-e['lo'][1] else 1
for e in doors:
    a=e['a'];hi=any(q is not e and q['a']==a and abs(q['lo'][1-a]-e['lo'][1-a])<5 and abs(q['hi'][a]-e['lo'][a])<40 for q in doors)
    h=[0,0];h[a]=float(e['hi' if hi else 'lo'][a]);h[1-a]=float((e['lo'][1-a]+e['hi'][1-a])/2)
    out['doors'].append(dict(n=e['n'],c=m['col'][e['n']],a=a,hi=bool(hi),h=h,lo=e['lo'].tolist(),up=e['hi'].tolist(),glass=bool(abs(e['lo'][1]-2620)<3 or abs(e['lo'][1]-5030)<3),m=pk(e['t']),k=pk(np.concatenate(e['h'])) if e['h'] else None))
assert len(doors)==43
s=json.dumps(out);assert '<' not in s;open('../bron/model.json','w').write(s)
import os;print(len(s),[os.path.getsize('../bron/'+n+'.webp')//1024 for n in('vol_dag','vol_lamp','leeg_dag','leeg_lamp')],(~K).sum())
