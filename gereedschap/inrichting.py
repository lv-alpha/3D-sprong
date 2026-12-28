# Meubels, voorraad, banken, afzettingen, veldlijnen en lantaarns, in meters.
# Dit vult het gebouw aan; niets hiervan staat op de bouwtekening.
import numpy as np,math,random
random.seed(4)
Q=[] # (deel, driehoeken Nx3x3 in m, normalen, vlaknummer-per-driehoek of None)
KL={'meubelhout':'#b98a55','rek':'#a9b0b6','spiegel':'#dfe6ea','karton':'#b3895a','koffer':'#26282c','wit_goed':'#f1f1ee','plant':'#4d7a34','pot':'#e9e4da','afzetting':'#1b4d9b','goud':'#d9a93a','fles_groen':'#2f5d3a','fles_bruin':'#6b3d1c','piano':'#17120f','kussen':'#c4572e','prikbord':'#b78a58','papier':'#f4f1e6','papier_geel':'#f0cf55','papier_blauw':'#7fb0dc','kunst_a':'#d8663a','kunst_b':'#2d6c86','kunst_c':'#e2b84a','ketel':'#d9dcde','koper':'#b06a3c','krat':'#c23b2a','lantaarn':'#33373b','jas_a':'#33506e','jas_b':'#8a3b32','jas_c':'#5c6b4a','veldlijn':'#f3ead8'}
def box(p,x0,y0,z0,x1,y1,z1):
    v=lambda a,b,c:((x0,x1)[a],(y0,y1)[b],(z0,z1)[c])
    for q,n in [(((0,0,0),(0,1,0),(1,1,0),(1,0,0)),(0,0,-1)),(((0,0,1),(1,0,1),(1,1,1),(0,1,1)),(0,0,1)),(((0,0,0),(1,0,0),(1,0,1),(0,0,1)),(0,-1,0)),(((1,1,0),(0,1,0),(0,1,1),(1,1,1)),(0,1,0)),(((0,1,0),(0,0,0),(0,0,1),(0,1,1)),(-1,0,0)),(((1,0,0),(1,1,0),(1,1,1),(1,0,1)),(1,0,0))]:
        a,b,c,d=[v(*i) for i in q];Q.append((p,np.array([[a,b,c],[a,c,d]]),np.tile(np.array(n,float),(2,3,1)),True))
def rond(p,x,y,prof,n=12):
    # omwentelingslichaam: prof = [(r,z),...] van onder naar boven
    T=[];N=[]
    for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
        l=math.hypot(z1-z0,r0-r1) or 1;nr,nz=(z1-z0)/l,(r0-r1)/l
        for k in range(n):
            a,b=2*math.pi*k/n,2*math.pi*(k+1)/n;q=lambda r,t,z:(x+r*math.cos(t),y+r*math.sin(t),z);m=lambda t:(nr*math.cos(t),nr*math.sin(t),nz)
            if r0>1e-6 and True: T.append([q(r0,a,z0),q(r0,b,z0),q(r1,b,z1)]);N.append([m(a),m(b),m(b)])
            if r1>1e-6: T.append([q(r0,a,z0),q(r1,b,z1),q(r1,a,z1)]);N.append([m(a),m(b),m(a)])
    Q.append((p,np.array(T),np.array(N),False))
cyl=lambda p,x,y,z0,z1,r,n=12:rond(p,x,y,[(0,z0),(r,z0),(r,z1),(0,z1)],n)
def bank(x0,y0,x1,y1,z=.45):
    box('meubelhout',x0,y0,z-.04,x1,y1,z);lx=x1-x0>y1-y0;L=max(x1-x0,y1-y0);n=max(2,round(L/1.1)+1)
    for i in range(n):
        t=.12+(L-.24)*i/(n-1)
        if lx: box('rek',x0+t-.02,y0+.05,0,x0+t+.02,y1-.05,z-.04)
        else: box('rek',x0+.05,y0+t-.02,0,x1-.05,y0+t+.02,z-.04)
def haken(as_,w,a,b,s):
    # plank met haken op 1,7 m; s = kant waarop hij hangt
    q=(lambda u0,u1,d0,d1,z0,z1,p:box(p,u0,min(w+s*d0,w+s*d1),z0,u1,max(w+s*d0,w+s*d1),z1)) if as_=='x' else (lambda u0,u1,d0,d1,z0,z1,p:box(p,min(w+s*d0,w+s*d1),u0,z0,max(w+s*d0,w+s*d1),u1,z1))
    q(a,b,.005,.03,1.62,1.74,'meubelhout');n=int((b-a)/.3)
    for i in range(n+1):
        t=a+.1+(b-a-.2)*i/n;q(t-.012,t+.012,.03,.1,1.65,1.675,'rek')
        if i%3==1:
            u=(t,w+s*.13) if as_=='x' else (w+s*.13,t);rond(random.choice(['jas_a','jas_b','jas_c']),*u,[(0,.88),(.125,.9),(.115,1.2),(.1,1.45),(.06,1.58),(.02,1.64)],14)
        if i%7==3: q(t-.17,t+.17,.06,.3,.45,.68,random.choice(['jas_a','krat','koffer']))
def kast(x0,y0,x1,y1,h=1.9,n=4,z=0,vul='karton',dicht=.8):
    lx=x1-x0>y1-y0;L=max(x1-x0,y1-y0);m=max(2,math.ceil(L/1.3)+1)
    for i in range(m):
        t=(L-.04)*i/(m-1)
        for e in(0,1):
            if lx: yy=(y0,y1-.04)[e];box('rek',x0+t,yy,z,x0+t+.04,yy+.04,z+h)
            else: xx=(x0,x1-.04)[e];box('rek',xx,y0+t,z,xx+.04,y0+t+.04,z+h)
    for k in range(n):
        zz=z+.1+(h-.14)*k/(n-1);box('rek',x0,y0,zz,x1,y1,zz+.03);
        if k==n-1: continue
        t=.08
        while t<L-.35:
            w=random.uniform(.24,.62);hh=random.uniform(.16,.36)
            if t+w>L-.06: break
            if random.random()<dicht:
                p=random.choice({'karton':['karton','karton','wit_goed'],'muziek':['koffer','koffer','karton','koffer','rek'],'schoon':['wit_goed','krat','papier_blauw'],'keuken':['karton','krat','wit_goed','fles_groen']}[vul]);d=.05
                if lx: box(p,x0+t,y0+d,zz+.03,x0+t+w,y1-d,zz+.03+hh)
                else: box(p,x0+d,y0+t,zz+.03,x1-d,y0+t+w,zz+.03+hh)
            t+=w+random.uniform(.03,.1)
def plant(x,y,h=1.5,z=0):
    rond('pot',x,y,[(0,z),(.15,z),(.2,z+.34),(.17,z+.34),(.17,z+.3),(0,z+.3)],14)
    T=[];N=[]
    for i in range(46):
        a=random.random()*6.283;e=random.uniform(.5,1.45);l=h*random.uniform(.45,.8);b=random.uniform(.03,.055);c,s=math.cos(a),math.sin(a)
        p=[np.array([x+.03*c,y+.03*s,z+.3+random.random()*.12])]
        for k in(1,2,3): f=k/3;p.append(p[0]+np.array([c*l*math.cos(e)*f*(1+.35*f),s*l*math.cos(e)*f*(1+.35*f),l*(math.sin(e)*f-.32*f*f)]))
        o=np.array([-s,c,0]);w=[.35*b,b,b*.95,.05*b];n=np.array([c*-.5,s*-.5,.8])
        for k in range(3):
            A,B,C,D=p[k]-o*w[k],p[k]+o*w[k],p[k+1]+o*w[k+1],p[k+1]-o*w[k+1]
            for tr in([A,B,C],[A,C,D]):
                T.append(tr);N.append([n]*3);T.append(tr[::-1]);N.append([-n]*3)
    Q.append(('plant',np.array(T),np.array(N),False))
# kleedruimte heren
bank(38.22,8.5,38.62,12.75);haken('y',38.64,8.6,12.7,-1);bank(36.0,12.8,38.1,13.18);haken('x',13.2,36.1,38.1,-1);box('spiegel',35.735,11.2,1.0,35.75,12.3,1.95)
# kleedruimte dames
bank(30.5,2.95,33.9,3.33);haken('x',2.92,30.6,33.8,1);bank(29.9,3.5,30.28,5.4);haken('y',29.88,3.55,5.35,1);box('spiegel',32.1,5.925,1.0,33.4,5.94,1.95)
# opslag muziek, tweede opslag, tussenvloer, kasten
kast(15.4,10.72,20.4,11.12,2.0,4,0,'muziek');kast(15.3,13.86,22.6,14.26,2.1,4,0,'muziek')
for i in range(3):
    x=20.4+i*.75
    for k in range(5): box('koffer',x,11.45,.42+k*.09,x+.45,11.9,.45+k*.09)
    for a in(0,.42):
        for b in(0,.42): box('rek',x+a,11.45+b,0,x+a+.025,11.45+b+.025,.42)
    box('koffer',x,11.42,.8,x+.45,11.45,1.15)
kast(1.2,13.82,9.4,14.2,1.15,3,2.4,'karton',.7)
kast(24.38,.95,24.76,2.35,1.9,4,0,'karton');kast(20.36,8.42,20.72,9.36,1.9,4,0,'schoon');rond('krat',19.2,9.1,[(0,0),(.13,0),(.16,.3),(.145,.3),(.13,.05),(0,.05)])
cyl('meubelhout',19.12,9.3,0,1.4,.013,6)
# onder de tussenvloer: piano en instrumentkisten
box('piano',2.0,13.72,.08,3.5,14.18,1.28);box('piano',2.0,13.45,.6,3.5,13.72,.7);box('papier',2.08,13.47,.7,3.42,13.6,.715);box('piano',2.02,13.46,0,2.1,13.7,.6);box('piano',3.4,13.46,0,3.48,13.7,.6);box('piano',2.4,12.85,.42,3.1,13.2,.48);
for a in(2.42,3.04):
    for b in(12.87,13.14): box('piano',a,b,0,a+.04,b+.04,.42)
box('koffer',5.0,13.5,0,6.1,14.15,.95);box('koffer',6.2,13.55,0,7.0,14.15,.7);box('koffer',5.1,13.6,.95,5.9,14.1,1.35)
# berging sportzaal
kast(36.14,24.75,36.52,27.9,2.0,4,0,'karton')
for y in(26.7,27.35):
    for d in(0,.13): box('afzetting',34.1,y+d,.18,35.62,y+d+.03,1.55)
    box('rek',34.2,y-.2,.05,34.26,y+.36,.1);box('rek',35.46,y-.2,.05,35.52,y+.36,.1);box('rek',34.8,y+.05,.1,34.86,y+.11,1.2)
for k in range(6): box('afzetting',33.86+k*.045,24.35+2.05,.02,33.88+k*.045,24.35+3.5,.75)
# keuken en voorraad
box('wit_goed',33.82,23.55,0,35.0,24.1,2.05);box('rek',34.4,23.54,.1,34.42,23.55,1.95)
for k in range(3): box('krat',35.3,23.7,k*.29,35.75,24.08,k*.29+.27)
box('koffer',35.1,21.85,.91,35.55,22.2,1.32);box('rek',35.16,21.83,1.0,35.49,21.85,1.12);cyl('rek',35.95,22.05,.91,1.1,.15,16);cyl('rek',36.3,22.05,.91,1.05,.12,16)
for k in range(9): cyl('wit_goed',36.95,22.03,.91+k*.022,.925+k*.022,.13,16)
# kantine
for z in(1.3,1.68):
    box('meubelhout',35.0,21.33,z,37.2,21.53,z+.03);x=35.08
    while x<37.1: r=random.uniform(.032,.042);h=random.uniform(.2,.29);p=random.choice(['fles_groen','fles_bruin','kunst_c','fles_groen','papier_blauw']);rond(p,x,21.43,[(0,z+.03),(r,z+.03),(r,z+.03+h*.6),(r*.38,z+.03+h*.78),(r*.38,z+.03+h),(0,z+.03+h)],8);x+=r*2+random.uniform(.015,.06)
for x in(35.9,36.12,36.34): cyl('goud',x,20.02,1.11,1.42,.02,8);box('goud',x-.012,19.93,1.38,x+.012,20.02,1.41);box('piano',x-.018,20.0,1.42,x+.018,20.04,1.55)
box('meubelhout',35.75,13.34,0,36.75,13.66,.5);box('meubelhout',35.75,13.34,.5,36.75,13.36,1.9);box('meubelhout',35.75,13.36,1.88,36.75,13.66,1.9)
for a in(35.75,36.73): box('meubelhout',a,13.36,.5,a+.02,13.66,1.88)
for z in(.95,1.4): box('rek',35.77,13.36,z,36.73,13.64,z+.015)
for z in(.5,.965,1.415):
    for x in np.arange(35.88,36.7,.19): h=random.uniform(.18,.33);rond('goud',x,13.5,[(0,z),(.05,z),(.045,z+.03),(.012,z+.05),(.014,z+h*.5),(.055,z+h*.7),(.065,z+h),(0,z+h)],10)
for i,p in enumerate(['kunst_a','kunst_b','kunst_c']): x=37.0+i*.55;box('piano',x,13.325,1.35,x+.45,13.345,1.95);box(p,x+.03,13.345,1.38,x+.42,13.35,1.92)
plant(34.05,20.75,1.5);plant(38.3,19.25,1.2)
for x,y in[(34.75,18.0),(34.75,16.35),(37.8,17.8),(37.8,16.15),(37.8,14.5)]: cyl('kunst_c',x,y,.75,.83,.035,10);box('papier',x+.1,y-.05,.75,x+.11,y+.06,.9)
# foyer
plant(22.2,1.15,1.5);plant(16.1,1.05,1.7);box('koffer',14.86,2.2,.91,15.25,2.6,1.3);cyl('wit_goed',15.08,3.0,.91,1.0,.06,12)
for k in range(3): cyl('wit_goed',15.05+.0,3.25+k*.12,.91,1.0,.04,10)
box('kussen',17.3,4.72,.14,19.4,5.42,.42);box('kussen',17.3,5.2,.42,19.4,5.42,.82);box('kussen',17.1,4.72,.14,17.3,5.42,.6);box('kussen',19.4,4.72,.14,19.6,5.42,.6)
for x,y in[(19.0,1.75),(20.65,1.75)]: cyl('pot',x,y,.75,.87,.04,10);cyl('plant',x,y,.87,.97,.05,8)
# hal
bank(28.0,7.42,29.35,7.82);plant(23.45,5.5,1.6);plant(20.98+.35,7.5,1.3)
box('prikbord',27.95,6.06,1.05,29.3,6.09,1.95)if False else None
box('prikbord',23.2,5.13,1.05,23.75,5.15,1.85) if False else None
box('prikbord',30.24,5.2+.95,1.05,30.27,5.2+.96,1.06) if False else None
# prikbord in de gang bij de kleedruimtes, op de noordwand
box('meubelhout',31.75,7.87,.98,33.35,7.895,1.98);box('prikbord',31.79,7.862,1.02,33.31,7.87,1.94)
for i in range(11): x=31.85+(i%6)*.24;z=1.1+(i//6)*.42;w,h=random.choice([(.15,.21),(.21,.3),(.2,.15)]);box(random.choice(['papier','papier_geel','papier_blauw','kunst_a']),x,7.857,z,x+w,7.862,z+h)
# techniek
rond('ketel',36.62,3.35,[(0,0),(.3,.04),(.32,.1),(.32,1.55),(.25,1.7),(0,1.74)],18);box('wit_goed',37.35,2.93,.5,38.05,3.16,1.9)
for i,x in enumerate((36.5,36.62,36.74)): cyl('koper',x,3.02,1.5 if i==1 else .3,3.0,.018,8)
box('koper',36.5,2.99,2.6,38.5,3.03,2.64);box('koper',36.5,2.99,2.75,38.5,3.03,2.79)
# sportzaal: banken, afzettingen en scorebord
TT=[10.45,14.36,18.27,22.18,26.09]
bank(23.42,9.2,23.75,14.6);bank(23.42,17.0,23.75,22.4)
for a,b in zip(TT,TT[1:]):
    y=(a+b)/2
    for x in(25.35,27.75): box('afzetting',x,y-.012,.04,x+2.33,y+.012,.73);box('rek',x+.1,y-.16,0,x+.13,y+.16,.03);box('rek',x+2.2,y-.16,0,x+2.23,y+.16,.03)
box('koffer',26.6,28.2,3.0,29.8,28.26,4.1);box('papier_geel',26.9,28.19,3.5,27.9,28.2,3.95);box('papier_geel',28.5,28.19,3.5,29.5,28.2,3.95)
n_inr=len(Q)
# vast: veldlijnen voor vijf tafels en lantaarns buiten
Y=[8.55]+[(a+b)/2 for a,b in zip(TT,TT[1:])]+[27.99]
for y in Y: box('veldlijn',23.9,y-.02,.0,33.0,y+.02,.003)
for x in(23.9,33.0): box('veldlijn',x-.02,Y[0]-.02,0,x+.02,Y[-1]+.02,.003)
for x,y in[(50.0,1.0),(47.6,16.0),(42.0,30.0)]:
    cyl('lantaarn',x,y,-.05,4.2,.05,10);box('lantaarn',x-.5,y-.12,4.2,x+.06,y+.12,4.28)
def data(): return Q,n_inr,KL,TT
