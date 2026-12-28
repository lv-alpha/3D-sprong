# Loopt de hele demowandeling na: duur, hoogste draaisnelheid, botsingen, en of de schakelaars werken.
from browser import page
with page() as g:
    print(g.evaluate('''()=>{const W=WANDEL;W.demoStart();let t=0,mx=0,at='',G=[],H=[];
     while(!(W.demo.pauze)&&t<900){const y0=W.gier();W.demoStap(1/30);W.deurloop(1/30);t+=1/30;const v=Math.abs(W.gier()-y0)*30;if(v>mx){mx=v;at=W.demo.i+' '+W.demo.fase}
      const q=W.pos.clone();W.duw(q);const d=Math.hypot(q.x-W.pos.x,q.z-W.pos.z);if(d>.06)G.push(W.demo.i+':'+d.toFixed(2));if(W.demo.fase=='loop'&&!H[W.demo.i])H[W.demo.i]=+t.toFixed(0)}
     return {min:t/60,graden_per_s:mx*57.3,at,botst:[...new Set(G)].slice(0,10),i:W.demo.i,H:H.join(' ')}}'''))
    # schakelaars: botsing verdwijnt mee, beeld verandert
    print(g.evaluate('''()=>{const W=WANDEL,out={};W.demoSpring(0);const test=(n,x,y)=>{const a=W.pos.clone();const r=[];for(const w of[true,false,true]){W.schakel(n,w);a.set(x,0,-y);const q=a.clone();W.duw(q);r.push(+Math.hypot(q.x-a.x,q.z-a.z).toFixed(2))}out[n]=r};test('ork',6.8,6.2);test('mens',36.2,20.32);test('inr',28.36,18.27);W.schakel('nacht',true);W.schakel('nacht',false);return out}'''))
    print(g.evaluate("()=>{const i=WANDEL.R.info;WANDEL.demoSpring(21);for(let k=0;k<9;k++)WANDEL.merk(.1);WANDEL.teken();return [i.render.triangles,i.render.calls,i.memory.geometries,i.memory.textures]}"))
