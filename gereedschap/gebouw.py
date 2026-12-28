# Beschrijft het hele gebouw in millimeters (x oost, y noord, z omhoog) en schrijft per
# onderdeel een bestand in onderdelen/. Claude 3D Builds maakt daar gebouw.json.gz van.
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'onderdelen','')
n=lambda v:('%.1f'%v).rstrip('0').rstrip('.')+' mm' if abs(v)>1e-9 else '0'
def R(x0,y0,x1,y1,c=0): return ('r',x0,y0,x1,y1,c)
def C(x,y,d): return ('c',x,y,d)
def T(x,y,w,h,a,c=0): return ('t',x,y,w,h,a,c)
def POLY(p): return ('p',p)
def TXT(s,x,y,h,font='bold'): return ('x',s,x,y,h,font)
def shp(s):
  k=s[0]
  if k=='r':
    _,a,b,c,d,r=s; e=f', corner: {n(r)}' if r else ''
    return f'rect({n(c-a)}, {n(d-b)}, center: [{n((a+c)/2)}, {n((b+d)/2)}]{e})'
  if k=='c': return f'circle(d: {n(s[3])}, center: [{n(s[1])}, {n(s[2])}])'
  if k=='t': return f'rect({n(s[3])}, {n(s[4])}, center: [{n(s[1])}, {n(s[2])}], turn: {s[5]} deg'+(f', corner: {n(s[6])}' if s[6] else '')+')'
  if k=='p': return 'polygon(['+', '.join(f'[{n(x)}, {n(y)}]' for x,y in s[1])+'])'
  if k=='x': return f'text("{s[1]}", height: {n(s[4])}, font: {s[5]}, at: [{n(s[2])}, {n(s[3])}], align: center)'
  if k=='raw': return s[1]
class Part:
  def __init__(s,f,title,color,mat,made='bought'):
    s.f=f;s.t=title;s.c=color;s.m=mat;s.made=made;s.L=[];s.params=[]
  def add(s,name,why,ax,a,b,shapes): s.L.append(('a',name,why,ax,a,b,shapes)); return s
  def cut(s,name,why,ax,a,b,shapes): s.L.append(('c',name,why,ax,a,b,shapes)); return s
  def write(s):
    o=['partdown 3',f'part "{s.t}" {{',f'  material {s.m}',f'  color "{s.c}"',f'  {s.made}']
    o+=['  '+p for p in s.params]
    for k,name,why,ax,a,b,sh in s.L:
      if not sh: continue
      pl={'z':'xy','x':'yz','y':'xz'}[ax]
      base={'z':a,'x':a,'y':-b}[ax]
      if k=='c': base={'z':b,'x':b,'y':-a}[ax]
      p=pl if abs(base)<1e-9 else f'{pl}({n(base)})'
      o+=['',f'  // {why}',f'  sketch {name}_vorm on {p} {{']
      for i,q in enumerate(sh): o.append(f'    v{i} = {shp(q)}')
      o.append('  }')
      o.append(f'  {name} = '+('extrude' if k=='a' else 'cut')+f'({name}_vorm, '+('' if k=='a' else 'depth: ')+f'{n(b-a)})')
    o+=['  frame basis = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])','}','']
    open(OUT+s.f+'.part.txt','w').write('\n'.join(o)); parts.append(s.f)
parts=[]
BR='"Brick" (density: 1800 kg/m3)';WD='"Timber" (density: 550 kg/m3)';PL='"Lime-sand stone" (density: 1750 kg/m3)';INS='"PIR insulation" (density: 32 kg/m3)'
AL='"6061-T6"';ST='"1018 steel"';CO='"Concrete" (density: 2400 kg/m3)';LAM='"Laminated board" (density: 700 kg/m3)';AS='"Asphalt" (density: 2300 kg/m3)'
def off(d): return (d,3420+.414214*d),(3420+.414214*d,d)
def band(d0,d1,ytop,ybreak=None):
  a,b=off(d0);c,d=off(d1)
  return [(d0,ytop),a,b,(3990,d0),(3990,d1),d,c,(d1,ytop)]
# ---- openings x0,y0,x1,y1,z0,z1
O=[]
def hor(y0,y1,z0,z1,*r): O.extend((a,y0,b,y1,z0,z1) for a,b in r)
def ver(x0,x1,z0,z1,*r): O.extend((x0,a,x1,b,z0,z1) for a,b in r)
ver(14370,14770,0,2200,(11550,13200),(8746,10396),(5830,7536)); ver(14370,14770,1000,2200,(3466,4950))
hor(28270,28670,0,2200,(31380,32280))
hor(7890,8290,0,2200,(24960,25960),(28460,29460),(26760,27660),(30560,31460))
ver(33350,33750,0,2200,(24586,26236)); ver(33350,33750,0,2500,(13340,21500),(10011,13190))
ver(33350,33750,3950,5065,(10110,26320))
W=[(24234,25246),(20956,21968),(17656,18646),(14356,15379),(11110,12100)]
ver(22970,23370,3950,5065,*W)
hor(8040,8260,0,2150,(19410,20260),(21850,22730)); hor(9785,9905,0,2150,(21080,21780),(22150,22850))
ver(20820,20940,0,2150,(6100,7750)); hor(5430,5560,0,2900,(15860,20830)); hor(5430,5560,0,2150,(21520,22400))
ver(22976,23096,0,2150,(1210,2035)); hor(4990,5120,0,2150,(23820,24700),(25640,27400)); ver(25320,25440,0,2150,(3240,4840))
hor(2520,2890,0,2950,(25440,27600)); hor(2520,2890,2450,3250,(27700,38670))
ver(30276,30396,0,2150,(6100,7700)); hor(5940,6060,0,2150,(28735,29590),(30657,31510))
hor(4250,4370,0,2150,(27900,28600),(28900,29650)); ver(34200,34320,0,2150,(5050,5750),(4040,4740),(3000,3700))
ver(35660,35780,0,2150,(9810,10670)); hor(7940,8060,0,2150,(35870,36550),(36780,37500),(37800,38500))
hor(13205,13325,0,2150,(33900,35510)); hor(24130,24250,0,2150,(37224,38070))
ver(38660,39060,0,3115,(13340,19680)); ver(38660,39060,0,2200,(20395,21450),(4295,5215))
def bb(s): 
  if s[0]=='r': return s[1:5]
  xs=[p[0] for p in s[1]];ys=[p[1] for p in s[1]]; return min(xs),min(ys),max(xs),max(ys)
def openings(p):
  groups={}
  for o in O:
    for k,_,_,ax,a,b,sh in list(p.L):
      if k!='a': continue
      if any(s[0]=='r' and min(s[3],o[2])-max(s[1],o[0])>5 and min(s[4],o[3])-max(s[2],o[1])>5 for s in sh) and min(b,o[5])-max(a,o[4])>5:
        groups.setdefault((o[4],o[5]),[]).append(R(*o[:4])); break
  for i,((z0,z1),sh) in enumerate(sorted(groups.items())):
    p.cut(f'opening_{i+1}',f'Deuren en ramen van {z0} tot {z1} mm hoogte, volgens de plattegrond en gevels','z',z0,z1,sh)
  return p
# ---- WALLS
p=Part('baksteen','Baksteen gevels','#cdbd98',BR,'made by "bricklaying"')
p.add('muziekzaal','Buitenblad van de muziekzaal, met de schuine hoek','z',0,4200,[POLY([(0,14830),(0,3420),(3420,0),(3990,0),(3990,110),off(110)[1],off(110)[0],(110,14720),(14760,14720),(14760,14830)]),R(14650,0,14760,14730),R(14310,0,14660,110)])
p.add('sportzaal','Buitenblad van de sportzaal','z',0,5150,[R(22980,7900,33740,8010),R(22980,28550,33740,28660),R(22980,8000,23090,28560),R(33630,8000,33740,28560)])
p.add('opslag','Noordgevel van de muziekopslag','z',0,3250,[R(14760,14360,22980,14470)])
p.add('oostmuur','Hoge oostmuur die voorbij de voorgevel doorloopt','z',0,3260,[R(38940,2080+10,39050,10060),R(38670,2090,39050,2530)])
p.add('oostmuur_kop','Bovenste deel van de oostmuur, boven het lage dak uit','z',3250,4150,[R(38670,2090,39050,10060)])
openings(p).write()
p=Part('gevelhout','Horizontale houten gevelbekleding','#7a4e20',WD,'made by saw')
p.add('gevel','Houten bekleding rond kantine, entree en kleedruimte','z',0,3250,[R(22370,480,25136,520),R(25096,480,25136,2530),R(25096,2530,38670,2570),R(39010,10060,39050,28340),R(33740,28300,39050,28340)])
openings(p)
p.add('deur','Verborgen deur in de houten oostgevel','x',39012,39045,[R(20410,10,21435,2190)])
J=[z for z in range(200,3250,200)]
p.cut('groeven_zuid','Schaduwlijnen van de horizontale planken','y',470,490,[R(22300,z,25200,z+22) for z in J])
p.cut('groeven_entree','Schaduwlijnen naast en onder de bovenramen','y',2520,2540,[R(25140,z,38670,z+22) for z in J])
p.cut('groeven_west','Schaduwlijnen op de zijkant van de entreehoek','x',25126,25146,[R(400,z,2525,z+22) for z in J])
p.cut('groeven_oost','Schaduwlijnen op de oostgevel','x',39036,39060,[R(10060,z,28400,z+22) for z in J])
p.cut('groeven_noord','Schaduwlijnen op de noordgevel','y',28330,28350,[R(33740,z,39100,z+22) for z in J])
p.write()
p=Part('isolatie','Isolatie in de gevels','#e3bd2b',INS,'made by cut')
p.add('muziekzaal','Isolatie aan de binnenzijde van de bestaande muren en in de nieuwe schuine gevel','z',0,4200,[R(380,5420,560,14450),R(380,14250,14380,14450),R(14200,13250,14380,14450),POLY(band(110,300,5420)),R(14460,110,14650,2090)])
p.add('lage_gevels','Isolatie achter de houten bekleding','z',0,3250,[R(22370,520,25096,730),R(24886,520,25096,2530),R(25136,2570,38670,2760),R(38790,10060,39010,28300),R(33740,28110,39010,28300)])
openings(p).write()
p=Part('binnenwanden','Binnenwanden en binnenbladen','#efefec',PL,'made by "bricklaying"')
p.add('sportzaal','Binnenblad van de sportzaal','z',0,5150,[R(23090,8010,23360,28550),R(33360,8010,33630,28550),R(23090,8010,33630,8280),R(23090,28280,33630,28550)])
p.add('muziekzaal','Binnenblad en voorzetwand van de muziekzaal','z',0,4200,[R(110,14450,14650,14720),R(110,5420,380,14720),R(14380,2090,14650,14720),R(14380,110,14460,2100),R(560,14230,14200,14250),R(560,5420,580,14250),R(14180,13250,14200,14250),POLY(band(300,320,5420))])
L=[R(14760,14250,22980,14360),R(14760,11140,22980,11250),R(14760,8050,22980,8250),R(18760,8250,18980,9510),R(18980,9410,20790,9510),R(20780,8250,20980,11140),R(20980,9795,22980,9895),R(21930,9895,22030,11140),
R(20830,5550,20930,8050),R(14760,5440,23086,5550),R(22986,830,23086,5550),R(22370,730,24886,830),R(24786,830,24886,2530),R(23086,2530,25096,2570),R(23086,2570,25136,2760),R(23086,2760,38670,2880),
R(23086,5000,27655,5110),R(24786,2880,24886,5000),R(25330,2880,25430,5000),R(27655,2880,27755,6050),R(27755,5950,38670,6050),R(29755,2880,29855,5950),R(27755,4260,29755,4360),R(28700,2880,28800,4260),
R(34210,2880,34310,5950),R(34310,4846,36110,4946),R(34310,3834,36110,3934),R(36110,2880,36210,5950),
R(35670,6050,35770,13315),R(35770,7950,38670,8050),R(36600,6050,36700,7950),R(37610,6050,37710,7950),R(33740,13215,38670,13315),
R(33740,21540,37664,21640),R(33740,24140,38670,24240),R(36590,24240,36690,27990),R(30286,6050,30386,7900),
R(38670,2530,38940,10060),R(38670,10060,38790,28110),R(33740,27990,38790,28110)]
p.add('lage_bouw','Wanden van de lage bouw, opgemeten uit de plattegrond','z',0,3250,L)
openings(p).write()
# ---- FLOORS / SITE
low=[(14760,14470),(14760,480),(25136,480),(25136,2530),(38670,2530),(38670,2090),(39050,2090),(39050,28340),(33740,28340),(33740,7900),(22980,7900),(22980,14470)]
mus=[(0,14830),(0,3420),(3420,0),(14760,0),(14760,14830)]
p=Part('vloeren','Vloeren','#6c7b8d',CO,'made by cast')
p.add('vloer','Begane grond met blauwgrijze afwerking','z',-250,0,[POLY(low),POLY(mus)]).write()
p=Part('sportvloer','Houten sportvloer','#c08e3e',WD,'made by saw')
p.add('vloer','Bestaande houten vloer van de sportzaal','z',-250,0,[R(22980,7900,33740,28660)]).write()
p=Part('gras','Gras','#6f7850','"Soil" (density: 1500 kg/m3)','made by "landscaping"')
bld=mus
p.add('gras','Grasvelden rond het gebouw. Contour geschat uit het 3D-beeld','z',-350,-60,[POLY([(-9000,-6500),(38850,-6500),(38850,-1500),(13000,-1500),(14300,0),(3420,0),(0,3420),(-7000,3420)]),POLY([(22900,28660),(33740,28660),(33740,28340),(39050,28340),(39050,29150),(31300,29150),(31300,39200),(23000,38700)]),POLY([(48600,2600),(50500,2600),(49300,34500),(48300,36800),(47000,38500),(44500,40300),(40900,40400),(41000,35400),(42200,33800),(48600,33800)])]).write()
p=Part('asfalt','Rijbaan en parkeren','#4a1a18',AS,'made by "paving"')
p.add('asfalt','Donkerrode verharding met parkeerplaats. Contour geschat uit het 3D-beeld','z',-350,-50,[POLY([(38850,-5600),(49150,-5600),(51100,-2400),(50500,2600),(48600,2600),(48600,33800),(42200,33800),(41000,35400),(40900,40400),(36360,40000),(36360,39200),(31300,39200),(31300,29150),(39050,29150),(39050,2090),(38670,2090),(38670,-1500),(38850,-1500)])]).write()
p=Part('pad','Stoep','#a2a2a2',CO,'made by "paving"')
p.add('stoep','Grijze stoep langs de glaspui en de entree','z',-350,-20,[POLY([(13000,-1500),(38670,-1500),(38670,2530),(25136,2530),(25136,480),(14760,480),(14760,0),(14300,0)])]).write()
ln=[R(43950,2600,44030,33800),R(48500,2600,48580,33800)]+[R(44000,2600+2400*i-(40 if i else 0),48540,2600+2400*i+40) for i in range(13)]+[R(44000,33720,48540,33800)]
ln+=[R(38900,-1640,48850,-1560)]+[R(x-40,-5560,x+40,-1600) for x in (41350,43850,46350)]+[R(48770,-5560,48850,-1600)]
ln+=[R(36200,29200,36280,39150)]+[R(31340,y-40,36240,y+40) for y in (29240,31700,34150,36600,39100)]
p=Part('parkeerlijnen','Belijning parkeervakken','#c9c4bd','"Road paint" (density: 1500 kg/m3)','made by coat')
p.add('lijnen','Dertien vakken langs de rijbaan, vier aan de noordzijde en vier aan de zuidzijde','z',-50,-42,ln).write()
# ---- FRAMES
def grid_(xs,zs,z0,z1,x0,x1):
  return [R(a,z0,b,z1) for a,b in xs]+[R(x0,a,x1,b) for a,b in zs]
def v(c,w=60): return (c-w/2,c+w/2)
def cells(xs,zs):
  xs=sorted(xs);zs=sorted(zs);return [R(xs[i][1],zs[j][1],xs[i+1][0],zs[j+1][0]) for i in range(len(xs)-1) for j in range(len(zs)-1)]
p=Part('kozijnen','Kozijnen en glaspuien','#dfe2e4','"PVC" (density: 1400 kg/m3)','made by saw then weld')
q=Part('panelen','Geisoleerde gevelpanelen','#aeb2b6','"Sandwich panel" (density: 120 kg/m3)','bought')
mx=[(3990,4060),v(5690),v(7380,200),v(9130),v(10880,200),(12490,12550),(14250,14310)]
rail=[v(3345),(4140,4200)]
p.add('glaspui_muziek','Kunststof glaspui van de muziekzaal met drie stroken','y',40,110,[R(a,0,b,4200) for a,b in mx]+[R(3990,z0,14310,z1) for z0,z1 in [(2420,2480),(3315,3375),(4140,4200)]]+[R(3990,z0,12550,z1) for z0,z1 in [(0,60),(910,970)]])
q.add('muziek','Dichte panelen onder en boven het heldere glas','y',60,90,cells(mx[:6],[(0,60),(910,970)])+cells(mx,[(2420,2480),(3315,3375),(4140,4200)])+[R(12560,10,13395,2410),R(13405,10,14240,2410)])
ox=[(14760,14820),v(16490),v(18190),v(19930),v(21590),(22310,22370)]
p.add('glaspui_foyer','Glaspui van de ruimte aan de stoep','y',640,700,[R(a,0,b,3250) for a,b in ox]+[R(14760,a,22370,b) for a,b in [(0,60),(910,970),(2460,2520),(3190,3250)]])
p.add('bovenramen','Bovenramen boven de houten voorgevel','y',2600,2660,[R(a,2450,b,3250) for a,b in [(27700,27760),v(28390),v(30090),v(31790),v(33490),v(35190),v(36890),(38610,38670)]]+[R(27700,2450,38670,2510),R(27700,3190,38670,3250)])
p.add('entree','Kozijn van de entree','y',2600,2680,[R(25440,0,25510,2950),R(27530,0,27600,2950),R(25440,2380,27600,2470),R(25440,2880,27600,2950)])
p.add('naambord','Bord boven de entree','y',2630,2660,[R(25510,2460,27530,2890)])
p.add('raam_zuid','Ramen tussen sportzaal en hal','y',8100,8160,sum([[R(a,0,a+60,2200),R(a+940,0,a+1000,2200),R(a,0,a+1000,60),R(a,2140,a+1000,2200)] for a in (24960,28460)],[]))
ky=[(13340,13400),v(14870),v(16490,160),v(18100),(19620,19680)]; kz=[(0,60),v(765),v(1615),v(2360),(3055,3115)]
p.add('pui_kantine','Pui van de kantine aan de parkeerplaats','x',38850,38920,[R(a,0,b,3115) for a,b in ky]+[R(13340,a,19680,b) for a,b in kz])
q.add('kantine','Dichte strook boven de kantinepui','x',38870,38900,cells(ky,kz[-2:]))
cy=[(10110,10170),v(12236),v(13256,200),v(15517),v(16537,200),v(18815),v(19800,200),v(22096),v(23115,200),v(25377),(26260,26320)]
p.add('lichtstrook_oost','Hoge ramenstrook van de sportzaal','x',33600,33660,[R(a,3950,b,5065) for a,b in cy]+[R(10110,3950,26320,4010),R(10110,5005,26320,5065)])
p.add('hoge_ramen_west','Hoge ramen aan de westzijde. Hoogte gelijk gehouden aan de oostzijde','x',23060,23120,sum([[R(a,3950,a+60,5065),R(b-60,3950,b,5065),R(a,3950,b,4010),R(a,5005,b,5065)] for a,b in W],[]))
gy=[(10011,10071),v(11600),(13130,13190)]
p.add('pui_gang','Glaswand tussen sportzaal en gang','x',33500,33560,[R(a,0,b,2500) for a,b in gy]+[R(10011,a,13190,b) for a,b in [(0,60),v(1050),(2440,2500)]])
p.write();q.write()
p=Part('schuifpuien','Houten schuifpuien kantine','#6a3a24',WD,'made by saw')
sy=[(13340,13420),v(14810,90),v(16500,140),v(18200,90),v(19710,140),(21420,21500)]
p.add('pui','Schuifpuien tussen kantine en sportzaal','x',33480,33570,[R(a,0,b,2500) for a,b in sy]+[R(13340,0,21500,70),R(13340,2420,21500,2500)]).write()
p=Part('kolommen','Zwarte stalen kolommen','#1c1c1e',ST,'made by saw')
p.add('rond','Ronde kolommen langs de voorgevel','z',0,3250,[C(x,2450,140) for x in (18190,21590,28390,31790,35190,38490)])
p.add('spanten','Kolommen onder de verlengde spanten in de muziekzaal','z',0,4200,[POLY([(x-75,130),(x+75,130),(x+75,150),(x+10,150),(x+10,310),(x+75,310),(x+75,330),(x-75,330),(x-75,310),(x-10,310),(x-10,150),(x-75,150)]) for x in (7380,10880)])
p.write()
# ---- DOORS
def dh(y,*r,t=50): return ('y',y,y+t,r)
ok=Part('deuren_oker','Okergele deuren','#b8821a',WD,'made by saw')
dbl_v=[(14540,11550,13200),(14540,8746,10396),(14540,5830,7536),(33480,24586,26236)]
ok.add('zaaldeuren','Dubbele deuren naar de zalen','z',10,2190,sum([[R(x,a+10,x+50,(a+b)/2-5),R(x,(a+b)/2+5,x+50,b-10)] for x,a,b in dbl_v],[]))
ok.add('gangdeuren','Dubbele deuren in de gangen','z',10,2140,sum([[R(x,a+10,x+50,(a+b)/2-5),R(x,(a+b)/2+5,x+50,b-10)] for x,a,b in [(20855,6100,7750),(30311,6100,7700),(25355,3240,4840)]],[])+[R(33910,13240,34700,13290),R(34710,13240,35500,13290)])
ok.add('techniekdeur','Buitendeur van de techniekruimte','x',38960,39010,[R(4305,10,5205,2190)])
def leaf(a,b,zt): return ('raw',f'rect({n(b-a)}, {n(zt-10)}, center: [{n((a+b)/2)}, {n((zt+10)/2)}]) - rect({n(b-a-280)}, {n(zt-500)}, center: [{n((a+b)/2)}, {n(zt/2+90)}])')
ok.add('entreedeuren','Dubbele glazen entreedeuren','y',2620,2670,[leaf(25520,26515,2370),leaf(26525,27520,2370)])
ok.add('tochtdeuren','Dubbele glazen deuren van het portaal naar de hal','y',5030,5080,[leaf(25650,26515,2140),leaf(26525,27390,2140)])
ok.write()
w=Part('deuren_wit','Witte binnendeuren','#d9dadb',WD,'made by saw')
w.add('horizontaal','Enkele deuren in de lage bouw','z',10,2140,[R(a+10,y,b-10,y+45) for y,a,b in [(8120,19410,20260),(8120,21850,22730),(9820,21080,21780),(9820,22150,22850),(5475,21520,22400),(5035,23820,24700),(5980,28735,29590),(5980,30657,31510),(4290,27900,28600),(4290,28900,29650),(7980,35870,36550),(7980,36780,37500),(7980,37800,38500),(24170,37224,38070)]])
w.add('verticaal','Enkele deuren in de dwarswanden','z',10,2140,[R(x,a+10,x+45,b-10) for x,a,b in [(23015,1210,2035),(34240,5050,5750),(34240,4040,4740),(34240,3000,3700),(35700,9810,10670)]])
w.add('zaal','Deuren van de hal naar de sportzaal en de nooduitgang','z',10,2190,[R(a+10,y,b-10,y+50) for y,a,b in [(8100,26760,27660),(8100,30560,31460),(28480,31380,32280)]])
w.write()
h=Part('deurkrukken','Deurkrukken','#2a2a2c',ST)
hs=[]
for y,t,b in [(8120,45,20180),(8120,45,22650),(5475,45,22320),(5035,45,24620),(5980,45,29510),(5980,45,31430),(24170,45,37304),(8100,50,27580),(8100,50,31380),(28480,50,31460)]:
  hs+=[R(b-60,y-45,b+60,y-0.0),R(b-60,y+t,b+60,y+t+45)]
for x,a,b in dbl_v+[(20855,6100,7750),(30311,6100,7700)]:
  m=(a+b)/2; hs+=[R(x-45,m-160,x,m-40),R(x+50,m-160,x+95,m-40)]
hs+=[R(39010,4360,39045,4480)]
h.add('krukken','Krukken op 1050 mm hoogte','z',1040,1065,hs).write()
# ---- letters
p=Part('naam_entree','Naam boven de entree','#2a2a2c',AL,'made by laser')
p.add('letters','Naam van het gebouw boven de entree, zoals op de zuidgevel','y',2610,2630,[TXT('DE DRIESPRONG',26520,2590,180)]).write()
# ---- mezzanine
p=Part('tussenvloer','Tussenvloer voor opslag','#c79a35',WD,'made by saw')
p.add('vloer','Houten opslagvloer, bovenkant op 2400 mm, met trapgat','z',2240,2400,[('raw',shp(R(580,12640,14180,14230))+' - '+shp(R(10995,13380,13093,14300)))]).write()
p=Part('tussenvloer_wit','Randbalk, borstwering en trap','#e8e8e4',WD,'made by saw')
p.add('kolommen','Kolommen onder de randbalk. Schatting voor 5 kN/m2, te berekenen door een constructeur','z',0,2160,[R(x-75,12495,x+75,12645) for x in (660,3880,7380,10880)])
p.add('randbalk','Balk 140 x 240 mm langs de voorrand. Schatting voor 5 kN/m2, te berekenen door een constructeur','z',2160,2400,[R(580,12500,14180,12640)])
p.add('borstwering','Gesloten borstwering, 1100 mm boven de vloer','z',2400,3500,[R(580,12580,14180,12640)])
SX=13093;GO=190;RI=200
nose=lambda x:RI+(SX-x)*RI/GO
bo=[POLY([(SX,0),(SX,200),(10995,2400),(10995,2078),(12969,0)])]
p.add('trapbomen','Schuine boom aan de open zijde van de trap','y',13385,13410,bo)
p.add('trapbomen_muur','Schuine boom langs de muur','y',14200,14225,bo)
p.add('treden','Elf treden, aantrede 190 mm en optrede 200 mm','y',13410,14200,[R(SX-GO*i-40,RI*i-35,SX-GO*(i-1),RI*i) for i in range(1,12)])
p.add('stootborden','Dichte stootborden tussen de treden','y',13410,14200,[R(SX-GO*(i-1)-40,RI*(i-1),SX-GO*(i-1)-20,RI*i-35) for i in range(1,12)])
p.write()
p=Part('leuningen','Leuningen trap en trapgat','#8d959c',ST,'made by saw then weld')
p.add('staanders','Staanders rond het trapgat, bedoeld om vallen tegen te gaan. Niet op de tekening','z',2400,3500,[R(x,13335,x+40,13395 if x==11000 else 13375) for x in (11000,11690,12380,13100)]+[R(13100,14185,13140,14225)])
def bars(a,b,k): g=(b-a-12*k)/(k+1); return [a+g+j*(g+12) for j in range(k)]
sx=bars(11040,11690,6)+bars(11730,12380,6)+bars(12420,13100,6)
p.add('spijlen','Verticale spijlen met minder dan 100 mm tussenruimte','z',2480,3460,[R(x,13349,x+12,13361) for x in sx]+[R(13114,y,13126,y+12) for y in bars(13375,14185,8)])
hr=lambda :[R(11020,13340,13120,13370),R(13105,13350,13135,14200)]
p.add('onderregel','Onderregel van het hek','z',2440,2480,hr())
p.add('bovenregel','Bovenregel op 1100 mm boven de vloer','z',3460,3500,hr())
p.add('trapleuning','Schuine leuning aan de open zijde, 900 mm boven de treden','y',13382,13415,[POLY([(SX+20,nose(SX+20)+860),(SX+20,nose(SX+20)+900),(11003,nose(11003)+900),(11003,nose(11003)+860)])])
p.add('trapspijlen','Spijlen onder de trapleuning, minder dan 100 mm uit elkaar','y',13389,13401,[POLY([(x,nose(x)),(x+12,nose(x+12)),(x+12,nose(x+12)+880),(x,nose(x)+880)]) for x in bars(11003,SX,22)])
p.add('trappaal','Paal aan de voet van de trap','z',0,1120,[R(13096,13350,13136,13400)])
p.write()
print('gaps',(650-72)/7,(680-72)/7,(810-96)/9,(2090-264)/23)
# ---- FURNITURE
tt=[(28360,25730,0),(28360,20730,0),(28360,15730,0),(28360,10730,0),(28620,18230,1)]
def tr(c,rects):
  x,y,t=c;o=[]
  for a,b,cx,d in rects: o.append(R(x+a,y+b,x+cx,y+d) if not t else R(x-d,y+a,x-b,y+cx))
  return o
p=Part('tafeltennis_blad','Tafeltennistafels','#1376c8',LAM)
p.add('bladen','Vijf wedstrijdtafels van 2740 bij 1525 mm, bovenkant op 760 mm','z',735,760,sum([tr(t,[(-1370,-762.5,1370,762.5)]) for t in tt],[])).write()
p=Part('tafeltennis_lijnen','Belijning tafels','#f7f7f7','"Paint" (density: 1200 kg/m3)','made by coat')
p.add('lijnen','Witte randen en middenlijn','z',760,763,sum([tr(t,[(-1370,-762.5,1370,-742.5),(-1370,742.5,1370,762.5),(-1370,-762.5,-1350,762.5),(1350,-762.5,1370,762.5),(-1370,-4,-15,4),(15,-4,1370,4)]) for t in tt],[])).write()
p=Part('tafeltennis_frame','Onderstellen en netten','#6d7681',ST)
p.add('poten','Poten van de onderstellen','z',0,700,sum([tr(t,[(sx*a-25,sy*560-25,sx*a+25,sy*560+25) for sx in(-1,1) for sy in (-1,1) for a in (280,980)]) for t in tt],[]))
p.add('regels','Regels onder het blad','z',690,735,sum([tr(t,[(s*630-400,k*560-25,s*630+400,k*560+25) for s in(-1,1) for k in(-1,1)]+[(s*980-25,-560,s*980+25,560) for s in(-1,1)]) for t in tt],[]))
p.add('netpalen','Netklemmen, het net steekt 152 mm uit','z',735,912,sum([tr(t,[(-15,-915,15,-762.5),(-15,762.5,15,915)]) for t in tt],[]))
p.add('netten','Netten','z',763,912,sum([tr(t,[(-6,-770,6,770)]) for t in tt],[]))
p.write()
p=Part('speelvelden','Speelvelden op de vloer','#f3ead8','"Paint" (density: 1200 kg/m3)','made by coat')
def box(x0,y0,x1,y1,w=50): return [R(x0,y0,x1,y0+w),R(x0,y1-w,x1,y1),R(x0,y0,x0+w,y1),R(x1-w,y0,x1,y1)]
p.add('eredivisie','Speelveld eredivisie van 6 bij 12 meter','z',0,3,box(25640,12200,31640,24200))
p.add('landelijk','Grenzen van de vier velden landelijke klasse, 4,5 meter diep','z',0,3,[R(23380,y-20,33340,y+20) for y in (8500,12980,13490,17990,18480,22970,23490,27960)])
p.write()
# tables & chairs
KT=[(34775,18010,'h',1),(34775,16370,'h',1),(37840,17810,'h',-1),(37840,16170,'h',-1),(37840,14520,'h',-1),(18990,1700,'v',1),(20640,1700,'v',1)]
tops=[];legs=[];ch=[]
for x,y,o,s in KT:
  if o=='h':
    tops.append(R(x-795,y-400,x+795,y+400)); legs+=[R(x+a*740-30,y+b*345-30,x+a*740+30,y+b*345+30) for a in(-1,1) for b in(-1,1)]
    off_=-s*180
    for dx in (-270,270): ch+=[(x+dx+off_,y+560,0,1),(x+dx+off_,y-560,0,-1)]
    ch.append((x+s*930,y,s,0))
  else:
    tops.append(R(x-400,y-795,x+400,y+795)); legs+=[R(x+a*345-30,y+b*740-30,x+a*345+30,y+b*740+30) for a in(-1,1) for b in(-1,1)]
    for dy in (-300,240): ch+=[(x+560,y+dy,1,0),(x-560,y+dy,-1,0)]
    ch.append((x,y+930,0,1))
p=Part('tafels','Tafelbladen','#d3a35c',WD)
p.add('bladen','Kantinetafels en foyertafels van 1590 bij 800 mm','z',715,750,tops).write()
p=Part('stoelen','Stoelen en tafelpoten','#1f2124',ST)
p.add('tafelpoten','Poten onder de tafels','z',0,715,legs)
p.add('stoelpoten','Poten van vijfendertig stoelen','z',0,440,[R(x+a*175-14,y+b*175-14,x+a*175+14,y+b*175+14) for x,y,_,_ in ch for a in(-1,1) for b in(-1,1)])
p.add('zittingen','Zittingen op 470 mm','z',440,470,[R(x-205,y-205,x+205,y+205,40) for x,y,_,_ in ch])
p.add('rugleuningen','Rugleuningen aan de buitenkant','z',460,850,[R(x+dx*190-(15 if dx else 195),y+dy*190-(15 if dy else 195),x+dx*190+(15 if dx else 195),y+dy*190+(15 if dy else 195)) for x,y,dx,dy in ch])
p.write()
p=Part('bar_rood','Rode bar','#d3141a',LAM,'made by saw')
p.add('blad','Bar in L-vorm met voorpaneel','z',1050,1110,[R(34995,19834,37590,20219),R(37170,20219,37590,20813)])
p.add('front','Voorpaneel aan de zaalzijde','z',0,1055,[R(34995,19880,37545,19930),R(37495,19930,37545,20813)]).write()
p=Part('bar_zwart','Achterbar en krukken','#202225',LAM,'made by saw')
p.add('achterkast','Lage achterkast achter de bar','z',0,900,[R(34995,20700,36970,21100)])
S=[(35467,19520),(36115,19520),(36752,19520),(37389,19520)]
p.add('voet','Voeten van de barkrukken','z',0,20,[C(x,y,380) for x,y in S])
p.add('buis','Buizen van de barkrukken','z',10,750,[C(x,y,50) for x,y in S])
p.add('zit','Zittingen van de barkrukken','z',740,790,[C(x,y,360) for x,y in S]).write()
p=Part('keukenblokken','Keukenblokken en stellingen','#f2f2f0',LAM,'made by saw')
p.add('kasten','Onderkasten in keuken en foyer','z',0,870,[R(33740,21640,37300,22230),R(14770,1300,15360,5390)])
p.add('koelkasten','Twee hoge koelkasten in de keuken','z',860,1900,[R(33740,21640,34330,22230),R(34340,21640,34930,22230)])
for i,z in enumerate((150,650,1150,1650)):
  p.add(f'plank_{i+1}',f'Plank {i+1} van de voorraadstelling','z',z,z+30,[R(38070,24900,38660,27980),R(37090,27530,38080,27980)])
p.add('staanders','Staanders van de stelling','z',0,1900,[R(a,b,a+40,b+40) for a,b in [(38070,24900),(38620,24900),(38620,27940),(37090,27530),(37090,27940),(38070,27530)]]).write()
p=Part('werkbladen','Werkbladen met spoelbakken','#77797c',LAM,'made by saw')
p.add('bladen','Grijze werkbladen','z',870,910,[R(34940,21640,37320,22250),R(14770,1280,15380,5390)])
p.cut('bakken','Spoelbakken in keuken en foyer','z',880,910,[R(36000,21800,36330,22100,30),R(36370,21800,36700,22100,30),R(14900,2450,15250,2780,30),R(14900,2820,15250,3150,30)]).write()
# sanitary
sn=Part('sanitair','Sanitair','#fbfbfb','"Ceramic" (density: 2300 kg/m3)')
TO=[(21440,11140,0,-1),(22451,11140,0,-1),(28197,2880,0,1),(29277,2880,0,1),(24175,2880,0,1)]
sn.add('voeten','Voeten van de toiletten','z',0,380,[R(x-110,min(y,y+s*560),x+110,max(y,y+s*560),60) for x,y,_,s in TO])
sn.add('potten','Potten en zittingen','z',370,430,[('raw',f'slot(from: [{n(x)}, {n(y+s*330)}], to: [{n(x)}, {n(y+s*490)}], width: 360 mm)') for x,y,_,s in TO])
sn.add('reservoirs','Reservoirs','z',360,800,[R(x-190,min(y,y+s*180),x+190,max(y,y+s*180),20) for x,y,_,s in TO])
WB=[R(20980,8450,21400,8950,40),R(23086,4230,23500,4730,40),R(27755,5200,28170,5700,40)]
sn.add('wastafels','Wastafels op 850 mm','z',720,850,WB)
sn.cut('kommen','Kommen van de wastafels','z',760,850,[R(21060,8520,21340,8880,60),R(23166,4300,23440,4660,60),R(27835,5270,28110,5630,60)])
sn.add('douchebakken','Lage douchevloeren in zes douches','z',0,25,[R(35190,y,36100,y+850,20) for y in (4980,3960,2900)]+[R(x,6060,x+820,6970,20) for x in (35775,36745,37780)])
sn.write()
p=Part('kranen','Douches en kranen','#8d959c','"304 stainless"')
sh=[(36080,5400,-1,0),(36080,4390,-1,0),(36080,3340,-1,0),(36185,6080,0,1),(37155,6080,0,1),(38190,6080,0,1)]
p.add('stangen','Douchestangen','z',900,2110,[C(x,y,28) for x,y,_,_ in sh])
p.add('armen','Douchearmen','z',2090,2115,[R(x-14+min(0,a*330),y-14+min(0,b*330),x+14+max(0,a*330),y+14+max(0,b*330)) for x,y,a,b in sh])
p.add('koppen','Douchekoppen','z',2070,2095,[C(x+a*320,y+b*320,200) for x,y,a,b in sh])
p.add('kranen','Kranen op de wastafels en spoelbakken','z',850,1010,[C(21030,8700,30),C(23136,4480,30),C(27805,5450,30)])
p.add('keukenkranen','Kranen boven de spoelbakken','z',910,1130,[C(36350,21740,30),C(14850,2800,30)])
p.write()
# misc
p=Part('harmonicawand','Harmonicawand','#d9c49a',WD,'made by saw')
z=[(16135,5940),(17069,5520),(18003,5940),(18936,5520),(19870,5940),(20780,5520)]
p.add('wand','Vouwwand tussen gang en foyer, half geopend zoals getekend','z',20,2880,[('raw','stroke(['+', '.join(f'[{n(a)}, {n(b)}]' for a,b in z)+'], width: 60 mm)')]).write()
p=Part('garderobe','Garderobe','#c89a55',WD,'made by saw')
p.add('planken','Kapstokplanken in de twee garderobes','z',1650,1780,[R(15100,8020,18500,8050),R(33300,6050,35500,6080)])
p.add('hoedenplank','Bovenplanken','z',1780,1810,[R(15100,7770,18500,8050),R(33300,6050,35500,6330)])
p.add('haken','Haken voor jassen','z',1680,1700,[R(15200+300*i,7930,15220+300*i,8025) for i in range(11)]+[R(33400+300*i,6075,33420+300*i,6170) for i in range(7)]).write()
p=Part('luchtunits','Units voor klimaat (KGH)','#8f8a85',ST)
p.add('plafondunits','Units onder het plafond, plaats volgens de plattegrond, hoogte geschat','z',2780,3230,[R(14983,11737,17310,13090),R(15620,3663,17290,4763),R(34370,25500,35760,27830),R(34000,22350,36320,23650)])
p.add('techniekunit','Unit op de vloer van de techniekruimte','z',100,1500,[R(36510,4000,38080,5100)])
p.add('sokkel','Sokkel onder de unit','z',0,110,[R(36560,4050,38030,5050)]).write()
p=Part('ruimtenamen','Ruimtenamen op de vloer','#ffffff','"Vinyl film" (density: 1300 kg/m3)','made by cut')
N=[('muziek oefenruimte',7300,7800,650),('opslag muziek',20050,12400,360),('opslag muziek',17000,9900,300),('gang',18000,6900,380),('hal',25300,6600,380),('sportzaal',28360,23300+150,0),('foyer',17600,3300,0),('kantine FTTC',36250,13700,0),('kleedruimte heren',37220,11600,210),('kleedruimte dames',32030,4300,300),('techniek',37450,3250,280),('portaal',26540,3850,280),('keuken',37500,22900,230),('berging',35150,25000,300),('voorraad',37360,25600,190),('gang',32300,6850,330)]
p.add('namen','Namen van de ruimten zoals in de plattegrond','z',0,6,[TXT(*a) for a in N if a[3]]+[TXT('kantine FTTC',35330,14300,260),TXT('bar',36100,20420,200)])
p.write()
p=Part('zaalnaam','Zaalnaam op de sportvloer','#fff6e4','"Paint" (density: 1200 kg/m3)','made by coat')
p.add('naam','Naam van de sportzaal, tussen de velden','z',0,5,[TXT('sportzaal',28360,13900,600)]).write()
nroof=len(parts)
# ---- ROOFS
WH='#f1f1ee';GR='#858585'
mp='polygon(['+', '.join(f'[{n(x)}, {n(y)}]' for x,y in mus)+'])'
sp=shp(R(22980,7900,33740,28660))
p=Part('dakranden','Witte boeidelen','#f4f4f1',LAM,'made by saw')
p.add('muziekzaal','Boeideel rond het dak van de muziekzaal','z',4200,5000,[('raw',f'offset({mp}, 60 mm) - offset({mp}, -60 mm)')])
p.add('sportzaal','Boeideel rond het dak van de sportzaal','z',5150,5950,[('raw',f'offset({sp}, 60 mm) - offset({sp}, -60 mm)')])
p.add('luifel','Boeideel langs de voorgevel, schuin terug naast de entree','z',3250,3950,[POLY([(14760,130),(28500,130),(30500,2150),(38670,2150),(38670,2270),(30450,2270),(28450,250),(14760,250)])])
p.add('lage_randen','Boeidelen van het lage dak aan de noord- en oostzijde','z',3250,3950,[R(14760,14350,22980,14530),R(33740,28300,39130,28420),R(39010,10060,39130,28420)]).write()
p=Part('daken','Geisoleerde daken','#858585','"Bitumen on insulation" (density: 120 kg/m3)','made by layup')
p.add('muziekzaal','Dak van de muziekzaal','z',4200,4930,[('raw',f'offset({mp}, -60 mm)')])
p.add('sportzaal','Dak van de sportzaal','z',5150,5880,[('raw',f'offset({sp}, -60 mm)')])
p.add('laag','Laag dak met luifel boven de entree','z',3250,3890,[POLY([(14760,250),(28450,250),(30450,2270),(38670,2270),(38670,10060),(39010,10060),(39010,28300),(33740,28300),(33740,7900),(22980,7900),(22980,14350),(14760,14350)])]).write()
p=Part('muurafdekking','Afdekkap oostmuur','#6b6d70',AL,'made by bend')
p.add('kap','Kap op de hoge oostmuur','z',4150,4200,[R(38640,2060,39080,10090)]).write()
roofs=['dakranden','daken']
o=['partdown 3','assembly "Gebouw met sportzaal en muziekruimte" {']
o.append('  param daken_erop: count = 0 in 0..1 "Daken (0 = eraf, 1 = erop)"')
for q in parts:
  o.append(f'  use {q} = part("{q}.part"'+(', copies: daken_erop' if q in roofs else '')+')')
for q in parts:
  if q=='vloeren': o.append('  joint j_vloeren = fixed(world, vloeren.basis, same_way: true)')
  else: o.append(f'  joint j_{q} = fixed(vloeren.basis, {q}.basis, same_way: true)')
o.append('}');open(OUT+'main.asm.txt','w').write('\n'.join(o)+'\n')
print(len(parts))
