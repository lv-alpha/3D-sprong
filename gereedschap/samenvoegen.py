# Voegt pagina, 3D-bibliotheek, model, route en licht samen tot een los bestand: index.html in de hoofdmap.
import base64
s=open('../bron/index.html').read()
n="<script type=\"module\">\nimport * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js';"
assert s.count(n)==1
t=open('werk/drie.min.js').read();m=open('../bron/model.json').read();rt=open('../bron/route.json').read();W={k:'data:image/webp;base64,'+base64.b64encode(open(f'../bron/{k}.webp','rb').read()).decode() for k in('vol_dag','vol_lamp','leeg_dag','leeg_lamp')};assert '</script' not in t.lower() and '<' not in m
b="const json=n=>fetch(n).then(r=>{if(!r.ok)throw r.status;return r.json()});";assert s.count(b)==1
u=s.replace(n,'<script>'+t+'</script>\n<script type="application/json" id="model.json">'+m+'</script>\n<script type="application/json" id="route.json">'+rt+'</script>\n<script>').replace(b,"const json=async n=>JSON.parse($(n).textContent);")
for k in W: assert u.count(f"{k}:'{k}.webp'")==1;u=u.replace(f"{k}:'{k}.webp'",f"{k}:'{W[k]}'")
open('../index.html','w').write(u)
print('index.html:',len(u.encode())//1024,'kB')
