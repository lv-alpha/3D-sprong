# De demowandeling: per stop de naam, de uitleg, tussenpunten (x,y in m), kijkpunten en duur in seconden.
# Zoekt een pad met dezelfde botsingen als het lopen en stopt als het door een raam zou gaan.
import json,sys
from browser import page
S=[
("Welkom bij De Driesprong","We beginnen bij de hoofdingang aan de zuidzijde, onder de luifel. De demowandeling gaat langs alle ruimtes.",[(26.5,-4.6),(26.5,-1.4)],[(26.5,8)],3.5),
("Portaal","Dubbele glazen deuren houden de warmte binnen. Hiernaast zit de meterkast.",[(26.5,3.8)],[(26.5,9)],1),
("Hal","Het hart van het gebouw: links naar de muziek, rechtdoor naar de sportzaal en rechts naar de kleedruimtes.",[(25.7,6.1)],[(21,6.9),(30.3,7.0),(27.2,8.2)],6),
("Sportzaal","200 m² met een houten sportvloer en vijf tafeltennistafels. De hoge ramen geven daglicht zonder in de weg te zitten.",[(27.2,8.95),(24.7,8.95)],[(29,20),(33.6,13.5),(26.5,27)],8),
("Berging sportzaal","Berging van 10,8 m² naast de sportzaal, met een dubbele deur naar de zaal.",[(32.3,9.1),(32.35,24.9),(33.95,25.15)],[(35.2,27.2),(36.4,25.6)],3),
("Gang bij de kleedruimtes","Vanuit de sportzaal kom je door de deur in de gang met de garderobe. Rechts zijn de kleedruimtes, om de hoek de kantine.",[(32.35,24.8),(32.3,9.3),(31.01,9.0),(31.01,7.1),(31.3,6.95)],[(35.6,7.1)],2.5),
("Kantine FTTC","Ongeveer 40 m², met schuifpuien naar de sportzaal en een grote glaspui naar buiten.",[(34.7,7.3),(34.7,12.2),(34.7,13.95)],[(36.6,20.5),(39,16),(33.6,18)],7),
("Bar","De rode bar met krukken, met de keuken erachter.",[(36.25,14.6),(36.3,18.45)],[(36.25,21.5)],3),
("Keuken","Keuken achter de bar, met werkblad en spoelbak.",[(38.15,20.3),(38.2,21.9)],[(34.6,22.75)],3),
("Voorraad keuken","Opslag voor de keuken, 7,4 m².",[(37.65,23.0),(37.65,24.3)],[(37.65,28)],2.5),
("Kleedruimte heren","Kleedruimte van 14,8 m² met drie douches.",[(37.65,22.9),(38.2,21.6),(38.15,20.3),(36.3,18.5),(36.25,14.4),(34.7,13.9),(34.7,12.2),(34.85,10.24),(36.0,10.24)],[(38.5,12.6),(38.4,8.4)],3.5),
("Douches heren","Drie aparte douches, direct naast de kleedruimte.",[(37.1,8.55)],[(37.12,6)],2.5),
("Kleedruimte dames","Kleedruimte van 13,1 m², ook met drie douches.",[(36.6,9.9),(36,10.24),(34.7,10.24),(34.7,7.3),(31.08,6.9),(31.08,5.6)],[(33.8,3.4),(30.2,3.3)],3.5),
("Douches dames","Ook hier drie aparte douches.",[(33.45,4.39)],[(36.1,4.39)],2.5),
("Toiletten","Toiletten met voorruimte, tussen de hal en de kleedruimte.",[(31.08,5.4),(31.08,6.9),(29.16,6.9),(29.16,5.75)],[(28.25,3.3),(29.25,3.3)],2.5),
("Ruim toilet","Groter toilet met wastafel, vlak bij de entree.",[(29.16,6.9),(24.26,6.2),(24.26,4.8)],[(24.1,3)],2.3),
("Toiletten bij de muziek","Twee toiletten met een voorruimte.",[(24.26,6.3),(22.3,7.2),(22.3,8.45)],[(21.9,11.2)],2.3),
("Foyer","Ongeveer 36 m² met zitplaatsen en een glaspui aan de stoep.",[(22.3,7.2),(21.95,6.2),(21.95,5.1)],[(18.5,1),(15,3.6)],5),
("Kast","Kleine bergkast naast de foyer.",[(22.3,3.0),(22.5,1.62)],[(24.7,1.62)],2),
("Gang bij de muziekruimte","De vouwwand kan open, zodat gang en foyer een ruimte worden.",[(22.3,3.0),(21.95,5.2),(21.95,6.3),(20.3,7.0)],[(14.6,6.6)],3),
("Werkkast","Kleine werkkast van 2,1 m² voor schoonmaakspullen.",[(19.83,7.55)],[(19.95,9.4)],2),
("Muziekruimte","De grootste ruimte, ongeveer 190 m². Hier past een harmonieorkest van 60 muzikanten, al zit het dan wel dicht op elkaar.",[(15.4,6.7),(13.75,6.7)],[(6,8),(4,2.5),(8,12)],8),
("Voor het orkest","Vanaf de zuidkant kijk je de muzikanten aan. Achter je zitten de schuine gevel en de grote glaspui.",[(13.6,2.6),(10.6,1.35)],[(5,8),(8,9.5)],6),
("Opslag muziek","Opslag van 14,9 m² voor instrumenten, met dubbele deuren naar de zaal.",[(13.6,2.6),(13.65,9.57),(14.95,9.57)],[(18.5,10.6)],2.5),
("Tweede opslag muziek","Nog eens 24,7 m² opslag, ook met dubbele deuren.",[(13.65,9.8),(13.65,12.3),(15.0,12.35)],[(21,13)],2.5),
("Tussenvloer voor opslag","Extra opslag boven in de muziekruimte. Let op: de vrije hoogte is hier maar 1,80 m.",[(13.8,12.2),(13.8,13.75),(12.6,13.8),(11.2,13.8),(10.4,13.4),(8.4,13.3)],[(2,13.3),(5,5),(11,4)],7),
("Naar buiten","Terug door de gang, de hal en het portaal, en dan buitenom naar de techniekruimte.",[(10.4,13.4),(11.2,13.8),(12.6,13.8),(13.8,13.75),(13.8,12.2),(13.65,6.7),(15.4,6.7),(19.6,6.95),(22.2,6.8),(26.2,6.2),(26.5,3.8),(26.5,-.3),(30,-.5)],[(42,-1)],.6),
("Techniek","De laatste ruimte, ongeveer 8 m², voor de klimaatinstallatie. De ingang zit buiten, aan de kant van de parkeerplaats.",[(40.4,.5),(40.7,4.75),(38.62,4.75)],[(36.9,3.1),(36.7,5.7)],3.5),
("Terug bij de hoofdingang","Dit was de wandeling door De Driesprong. Kies Opnieuw of Zelf lopen om verder te kijken.",[(40.7,4.75),(40.4,.5),(30,-.5),(26.5,-3.6)],[(26.5,8)],4)]
JS='''(S)=>{const W=WANDEL,V=W.pos,out=[];
const vrij=(x,z,y,m)=>{const g=W.grond(x,z,y+.43);if(g<y-.45)return null;const p=V.clone().set(x,g,z);const q=p.clone();W.duw(q);if(Math.hypot(q.x-x,q.z-z)>.02)return null;return g};
let cur=[S[0][2][0][0],-S[0][2][0][1],-.05];cur[2]=W.grond(cur[0],cur[1],1);
const G=.1;
for(const st of S){let pts=[cur.slice()];for(const t of st[2]){const tx=t[0],tz=-t[1];if(Math.hypot(tx-cur[0],tz-cur[1])<.05)continue;
 const K=(i,j)=>i+','+j,open=[[0,0,0]],best=new Map([[K(0,0),{c:0,y:cur[2],p:null}]]),done=new Set(),ti=Math.round((tx-cur[0])/G),tj=Math.round((tz-cur[1])/G);let ok=false;const cl=new Map();
 const straf=(x,z,y)=>{let s=0;for(const[a,b]of[[.22,0],[-.22,0],[0,.22],[0,-.22]])if(vrij(x+a,z+b,y)==null)s+=.5;return s};
 while(open.length){let m=0;for(let i=1;i<open.length;i++)if(open[i][2]<open[m][2])m=i;const[i,j]=open[m];open[m]=open[open.length-1];open.pop();const k=K(i,j);if(done.has(k))continue;done.add(k);if(i==ti&&j==tj){ok=true;break}if(done.size>60000)break;const n=best.get(k);
  for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){const I=i+a,J=j+b,q=K(I,J);if(done.has(q))continue;const x=cur[0]+I*G,z=cur[1]+J*G,g=vrij(x,z,n.y);if(g==null)continue;const c=n.c+Math.hypot(a,b)*(1+straf(x,z,g)),o=best.get(q);if(!o||c<o.c){best.set(q,{c,y:g,p:k});open.push([I,J,c+Math.hypot(ti-I,tj-J)])}}}
 if(!ok)return st[0]+' geen route naar '+t+' van '+cur;
 let r=[],k=K(ti,tj);while(k){const n=best.get(k),[i,j]=k.split(',').map(Number);r.push([cur[0]+i*G,cur[1]+j*G,n.y]);k=n.p}r.reverse();pts.push(...r.slice(1));cur=r[r.length-1].slice()}
 for(let n=0;n<120;n++)for(let i=1;i<pts.length-1;i++){const a=pts[i-1],b=pts[i],c=pts[i+1],x=(a[0]+2*b[0]+c[0])/4,z=(a[1]+2*b[1]+c[1])/4,g=vrij(x,z,b[2]);if(g!=null&&Math.abs(g-b[2])<.25&&!(n<60&&[[.18,0],[-.18,0],[0,.18],[0,-.18]].some(q=>vrij(x+q[0],z+q[1],g)==null&&vrij(b[0]+q[0],b[1]+q[1],b[2])!=null)))pts[i]=[x,z,g]}
 // hoogte vloeiend maken voor de trap
 for(let n=0;n<4;n++)for(let i=1;i<pts.length-1;i++)pts[i][2]=(pts[i-1][2]+pts[i][2]*2+pts[i+1][2])/4;
 out.push(pts)}
return out}'''
with page(True) as g:
    r=g.evaluate(JS,S)
    if isinstance(r,str): print(r);sys.exit(1)
import math
# controle: de route mag geen enkel raam of schuifpui kruisen
G=[('y',.075,3.99,14.31),('y',.67,14.76,22.37),('y',2.63,27.7,38.67),('y',8.13,24.96,25.96),('y',8.13,28.46,29.46),('x',38.885,13.34,19.68),('x',33.53,10.011,13.19),('x',33.525,13.34,21.5),('x',23.09,8,28.5),('x',14.57,3.466,4.95)]
for st,p in zip(S,r):
    for q,w in zip(p,p[1:]):
        A=(q[0],-q[1]);B=(w[0],-w[1])
        for ax,pl,lo,hi in G:
            i=0 if ax=='x' else 1
            if (A[i]-pl)*(B[i]-pl)<=0 and A[i]!=B[i]:
                t=(pl-A[i])/(B[i]-A[i]);o=A[1-i]+t*(B[1-i]-A[1-i])
                if lo<o<hi: print('RAAM',st[0],ax,pl,round(o,2));sys.exit(1)
print('geen ramen gekruist')
R=[];L=0;T=0
for s,p in zip(S,r):
    d=sum(math.dist(a[:2],b[:2]) for a,b in zip(p,p[1:]));L+=d;T+=d/1.5+s[4]+1
    e=(p[-1][0],-p[-1][1])
    R.append(dict(p=[[round(v,3) for v in q] for q in p],k=[round(math.atan2(-(x-e[0]),y-e[1]),4) for x,y in s[3]],d=s[4],o={'Tussen':-.16,'Ruim t':-.36,'Toilet':-.3,'Douche':-.16,'Welkom':.05,'Terug ':.05,'Kast':-.22,'Werkka':-.24,'Techni':-.12,'Keuken':-.14,'Naar b':0,'Portaa':0,'Hal':-.03,'Sportz':-.05,'Bar':-.06}.get(s[0][:6],-.09)))
a,b=r[0][0],r[0][12];R[0]['g']=math.atan2(-(b[0]-a[0]),-(b[1]-a[1]))
json.dump(R,open('../bron/route.json','w'),separators=(',',':'));print('lengte',round(L),'m, duur',round(T/60,1),'min',len(S))
h=open('../bron/index.html').read();i=h.index('/*STOPS*/');j=h.index('\n',i);h=h[:i]+'/*STOPS*/'+json.dumps([s[:2] for s in S],ensure_ascii=False)+';'+h[j:];open('../bron/index.html','w').write(h)
