# Stap 1 van het licht: gebouw en inrichting samenvoegen, tafeltennistafels gelijk richten
# en verdelen, en elk vlak een eigen plek geven op de lichtkaart. Uitvoer in werk/.
import json,base64,gzip,os,numpy as np,math,struct
os.makedirs('werk',exist_ok=True)
from lampen import LAMP
d=json.load(gzip.open('gebouw.json.gz'));SK={'ruimtenamen'};DO={'deuren_oker','deuren_wit','deurkrukken'}
THIN={'speelvelden','zaalnaam','parkeerlijnen','tafeltennis_lijnen','naam_entree','deurkrukken'}
LOW={'gras':3,'asfalt':3,'pad':8,'daken':2,'dakranden':5,'parkeerlijnen':3,'speelvelden':10,'zaalnaam':10,'muurafdekking':4,'gevelhout':8,'baksteen':12,'isolatie':8}
P=[];Nn=[];FC=[];PN=[];col={};names=[];nf=0;planar=[]
for b in d['bodies']:
    n=b['id'].split('#')[1].split('[')[0]
    if n in SK: continue
    s=d['shapes'][b['shape']];f=lambda k,t:np.frombuffer(base64.b64decode(s[k]),t)
    ix=f('indices','<u4');p=f('positions','<f4').reshape(-1,3)[ix].reshape(-1,3,3).astype(float);q=f('normals','<f4').reshape(-1,3)[ix].reshape(-1,3,3)
    col[n]=b['color'];names.append(n)
    for F in s['faces']:
        a,c=F['first'],F['count'];
        # first/count in driehoeken
        idx=np.arange(a,a+c);tt=p[idx];g=np.cross(tt[:,1]-tt[:,0],tt[:,2]-tt[:,0])
        nm=n
        if n=='daken' and F['kind']=='plane' and g.sum(0)[2]<0: nm='plafond'
        if F['kind']=='plane': fid=np.full(c,nf);planar.append(1);nf+=1
        else: fid=nf+np.arange(c);planar+= [0]*c;nf+=c
        P.append(tt);Nn.append(q[idx]);FC.append(fid);PN+=[nm]*c
NB=sum(len(x) for x in P)
col['plafond']='#f3f3f0'
# lampen
LE=[]
for nm,area,kl,doel,L in LAMP:
    A=sum(w*h for _,_,w,h,_ in L)/1e6;Lr=doel*area/(.62*math.pi*A)
    for x,y,w,h,z in L: LE.append((x,y,z,w,h,*(Lr*k for k in kl)))
P=np.concatenate(P);Nn=np.concatenate(Nn);FC=np.concatenate(FC)
# vijf tafeltennistafels in dezelfde richting, gelijk verdeeld
from inrichting import data
Q,ninr,KL,TT=data();PN=np.array(PN,dtype=object);nb=nf
tt=np.isin(PN.astype(str),['tafeltennis_blad','tafeltennis_lijnen','tafeltennis_frame'])
cy=np.array([10730,15730,18230,20730,25730.])
ym=P[:,:,1].mean(1);wie=np.select([ym<13500,ym<16700,ym<19800,ym<23500],[0,1,2,3],4);XM=28360.
for k in range(5):
    m=tt&(wie==k);q=P[m].copy()
    if k==2:
        n=Nn[m].copy();x,y=q[...,0]-XM,q[...,1]-cy[k];q[...,0]=XM-y;q[...,1]=cy[k]+x;Nn[m]=np.stack([-n[...,1],n[...,0],n[...,2]],-1)
    q[...,1]+=TT[k]*1000-cy[k];P[m]=q
print('tafels',cy.round(),[(P[(PN=='tafeltennis_blad')&(wie==k)].reshape(-1,3).max(0)-P[(PN=='tafeltennis_blad')&(wie==k)].reshape(-1,3).min(0)).round().tolist() for k in range(5)])
P[PN=='zaalnaam']+=np.array([0,2150,0])
col.update(KL);GR=np.where(np.isin(PN.astype(str),['tafeltennis_blad','tafeltennis_lijnen','tafeltennis_frame','tafels','stoelen']),2,1)
PN=list(PN);X=[];XN=[];XF=[];XG=[]
for i,(p,t,n,pl) in enumerate(Q):
    c=len(t);X.append(t*1000);XN.append(n);XG+=[2 if i<ninr else 1]*c;PN+=[p]*c
    if pl: XF.append(np.full(c,nf));planar.append(1);nf+=1
    else: XF.append(nf+np.arange(c));planar+=[0]*c;nf+=c
P=np.concatenate([P]+X);Nn=np.concatenate([Nn]+XN);FC=np.concatenate([FC]+XF);GR=np.concatenate([GR,XG]);PN=np.array(PN,dtype=str);T=len(P)
THIN|={'veldlijn'};LOW.update({k:9 for k in KL});LOW.update(gras=4,asfalt=4)
CULL=np.load('verborgen.npy') if os.path.exists('verborgen.npy') else np.zeros(nf,bool)
CULL=np.concatenate([CULL,np.zeros(nf-len(CULL),bool)]);CULL[np.unique(FC[np.isin(PN,['speelvelden'])])]=True
order=np.argsort(FC,kind='stable');st=np.searchsorted(FC[order],np.arange(nf+1))
print(T,'tris',nf,'faces',len(LE),'lampen')
ch=[]
for f in range(nf):
    if CULL[f]: continue
    t=order[st[f]:st[f+1]];v=P[t].reshape(-1,3);e=np.cross(P[t][:,1]-P[t][:,0],P[t][:,2]-P[t][:,0]).sum(0);l=np.linalg.norm(e);n=e/l if l>0 else np.array([0,0,1.])
    if abs(n[2])>.9: u=np.array([1.,0,0]);u-=n*(n@u);u/=np.linalg.norm(u)
    else: u=np.array([-n[1],n[0],0]);u/=np.linalg.norm(u)
    w=np.cross(n,u);a=v@u;b=v@w;dn=LOW.get(PN[t[0]],16)
    if PN[t[0]]=='plafond': dn=12
    W=max(2,min(1000,math.ceil((a.max()-a.min())/1000*dn)+1));H=max(2,min(1000,math.ceil((b.max()-b.min())/1000*dn)+1))
    if not planar[f]: W=H=2
    ch.append([f,t,n,u,w,a.min(),a.max(),b.min(),b.max(),W,H])
ch.sort(key=lambda c:-c[10])
SW=2048;x=y=h=0
for c in ch:
    if x+c[9]+2>SW: x=0;y+=h;h=0
    c+= [x+1,y+1];x+=c[9]+2;h=max(h,c[10]+2)
SH=y+h;SH=(SH+63)//64*64;print('atlas',SW,SH,sum(c[9]*c[10] for c in ch))
UV=np.zeros((T,3,2))
for f,t,n,u,w,a0,a1,b0,b1,W,H,X,Y in ch:
    a=(P[t]@u-a0)/max(a1-a0,1e-6);b=(P[t]@w-b0)/max(b1-b0,1e-6)
    UV[t,:,0]=(X+.5+a*(W-1))/SW;UV[t,:,1]=(Y+.5+b*(H-1))/SH
lin=lambda h:[((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5)]
with open('werk/in.bin','wb') as o:
    o.write(struct.pack('<5i',T,len(ch),len(LE),SW,SH))
    alb=np.array([lin(col[n]) for n in PN],'f4')*.92;occ=np.where(np.isin(PN,list(THIN)),0,GR).astype('i4')
    o.write((P/1000).astype('<f4').tobytes());o.write(alb.astype('<f4').tobytes());o.write(occ.tobytes())
    tl=[]
    for f,t,n,u,w,a0,a1,b0,b1,W,H,X,Y in ch:
        o.write(struct.pack('<13f4i2i',*n,*u,*w,a0/1000,a1/1000,b0/1000,b1/1000,W,H,X,Y,len(tl),len(t)));tl+=list(t)
    o.write(np.array(tl,'<i4').tobytes())
    for L in LE: o.write(struct.pack('<8f',*(v/1000 for v in L[:5]),*L[5:]))
np.savez('werk/g.npz',P=P,N=Nn,UV=UV,GR=GR,PN=PN,FC=FC,K=CULL[FC],R=np.array([[c[0],c[9],c[10],c[11],c[12]] for c in ch]),S=[SW,SH]);json.dump(dict(col=col,LE=LE),open('werk/meta.json','w'))
