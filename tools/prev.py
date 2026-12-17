import sys; from salas import *
from PIL import Image
CFG={'patio':dict(i='KYWCRG',sky=1),'biblioteca':dict(i='KRYWC'),'aposentos':dict(i='KRMYWC'),'almazara':dict(i='KRYWC'),'torre':dict(i='KYWCBR',sky=1),'jardin':dict(i='KYWCGR',sky=1),'pozo':dict(i='KBMCW'),'cripta':dict(i='KBMCWY')}
ims=[]
for n in sys.argv[1:]:
    v=globals()[n](); img,hit=render(v)
    if CFG[n].get('sky'): img[hit[...,0]<0]=(.0,.72,.85)
    ims.append(up(to_zx(img,CFG[n]['i']),3))
Image.fromarray(np.concatenate([np.concatenate(ims[i:i+2],1) for i in range(0,len(ims),2)],0)).save('/tmp/p.png')
