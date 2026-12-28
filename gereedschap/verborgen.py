# Zoekt vlakken die je nooit ziet, zoals de binnenkant van muren, en bewaart ze in verborgen.npy.
# Alleen nodig als gebouw.json.gz is veranderd: de volgorde van de vlakken schuift dan op.
import os,subprocess,numpy as np
if os.path.exists('verborgen.npy'): os.remove('verborgen.npy')
subprocess.run(['python3','licht_voorbereiden.py'],check=True);subprocess.run(['werk/licht','16','1'],check=True)
g=np.load('werk/g.npz');W,H=map(int,g['S']);o=np.memmap('werk/uit1.bin','<f4','r',shape=(H,W,7));FC=g['FC'];P=g['P'];c=np.zeros(FC.max()+1,bool)
# gerekend zonder inrichting, anders telt een muur achter een kast ook als onzichtbaar
meubel=set(np.unique(FC[g['GR']==2]).tolist())
for f,w,h,x,y in g['R']:
    if f not in meubel: c[f]=o[y:y+h,x:x+w,3].mean()<.004
u=(P[:,:,2].max(1)<-40)&(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0])[:,2]<0);c[FC[u]]=True
from inrichting import data
k=sum(1 if q[3] else len(q[1]) for q in data()[0]);c=c[:len(c)-k]
np.save('verborgen.npy',c);print(c.sum(),'van',len(c),'vlakken zijn onzichtbaar')
