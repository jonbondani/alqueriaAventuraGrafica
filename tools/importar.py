"""Convierte el arte original (tools/arte/) en los recursos del juego.
   python3 tools/importar.py
fondos.png      rejilla 2x3: patio, biblioteca / jardín, almazara / torre, cripta
personajes.png  Isabel (quieta + 2 pasos, de perfil) y el Espectro, con fondo transparente"""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from paint import P
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=ROOT+'/public/assets'; SRC=os.path.dirname(os.path.abspath(__file__))+'/arte'
BG,HS,IT=A+'/backgrounds',A+'/hotspots',A+'/items'
# ── Fondos ──
g=Image.open(SRC+'/fondos.png').convert('RGB'); cw,ch=g.width//2,g.height//3
CELL={'patio':(0,0),'biblioteca':(1,0),'jardin':(0,1),'almazara':(1,1),'torre':(0,2),'cripta':(1,2)}
def cell(n,size=(800,450)):
    c,r=CELL[n]; return g.crop((c*cw,r*ch,(c+1)*cw,(r+1)*ch)).resize(size,Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2))
def night(im):
    a=np.asarray(im).astype(np.float32); n=a*np.array([.40,.50,.86])+np.array([4,6,26])
    warm=np.clip((a[...,0]-175)/60,0,1)*(a[...,0]>a[...,2]*1.35)*np.clip((a[...,1]-120)/60,0,1)   # faroles y velas siguen encendidos
    w=np.asarray(Image.fromarray((warm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)/255
    return Image.fromarray(np.clip(n*(1-w[...,None]*.85)+a*w[...,None]*.85,0,255).astype(np.uint8))
def dusk(im):
    a=np.asarray(im).astype(np.float32); y=np.linspace(1,0,a.shape[0])[:,None,None]
    return Image.fromarray(np.clip(a*np.array([1.28,1.0,.80])+np.array([70,26,0])*y**1.5+np.array([18,6,0]),0,255).astype(np.uint8))
def save(im,name): im.save(f'{BG}/{name}.jpg',quality=92)
IM={n:cell(n) for n in CELL}
for n in('patio','biblioteca','jardin','almazara'): save(IM[n],n); save(night(IM[n]),n+'_noche')
save(dusk(IM['torre']),'torre'); save(IM['torre'],'torre_noche'); save(IM['cripta'],'cripta')
# ── Suelo pisable ──
WALK={'patio':[(200,380),(580,374),(580,420),(790,420),(790,447),(10,447),(10,412),(200,412)],
 'biblioteca':[(10,400),(165,400),(165,427),(790,427),(790,447),(10,447)],
 'jardin':[(178,386),(668,386),(668,406),(790,406),(790,447),(10,447),(10,406),(178,406)],
 'almazara':[(215,396),(700,396),(700,429),(790,429),(790,447),(215,447)],
 'torre':[(295,394),(790,394),(790,447),(10,447),(10,422),(295,422)],
 'cripta':[(100,394),(760,394),(760,447),(100,447)]}
for n,q in WALK.items():
    m=Image.new('RGB',(800,450),(0,0,0)); ImageDraw.Draw(m).polygon(q,fill=(255,255,255)); m.save(f'{BG}/{n}_bm.png')
# ── Personajes ──
rgba=np.asarray(Image.open(SRC+'/personajes.png').convert('RGBA')).copy(); bgm=rgba[...,3]<40
cols=np.where((~bgm).sum(0)>3)[0]; runs=[]; s=cols[0]; p=cols[0]
for c in cols[1:]:
    if c-p>40: runs.append((s,p)); s=c
    p=c
runs.append((s,p)); assert len(runs)==4,runs
def blob(x0,x1):
    sub=rgba[:,x0:x1+1]; ys=np.where(sub[...,3].sum(1)>0)[0]; return Image.fromarray(sub[ys[0]:ys[-1]+1],'RGBA')
idle,w1,w2,ghost=[blob(*r) for r in runs]
k=200/idle.height; FW,FH=132,206
def fit(im,dy=0,k=k,W=FW,H=FH):
    im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); c=Image.new('RGBA',(W,H),(0,0,0,0)); c.paste(im,((W-im.width)//2,H-2-im.height+dy)); return c
def sheet(frames,path):
    c=Image.new('RGBA',(frames[0].width*len(frames),frames[0].height),(0,0,0,0))
    for i,f in enumerate(frames): c.paste(f,(i*f.width,0))
    c.save(path)
flip=lambda fs:[f.transpose(Image.FLIP_LEFT_RIGHT) for f in fs]
I=fit(idle); walk=[fit(w1),fit(w1,-2),I,fit(w2),fit(w2,-2),I]; talk=[I,fit(idle,-1),I,fit(idle,-2),fit(idle,-1),I]
S=lambda n,fr:sheet(fr,f'{IT}/isabel_{n}.png')
for n in('r','d','u','push','pull','pick','open','close'): S(n,[I])
S('l',flip([I])); S('wr',walk); S('wd',walk); S('wu',walk); S('wl',flip(walk)); S('tr',talk); S('td',talk); S('tu',talk); S('tl',flip(talk)); S('give',[I]*6); S('cool',[I]*6)
gk=222/ghost.height; gf=[]
for dy in(0,-2,-4,-2):
    f=fit(ghost,dy,gk,150,230); q=np.asarray(f).copy(); q[...,3]=(q[...,3]*.84).astype(np.uint8); gf.append(Image.fromarray(q,'RGBA'))
sheet(gf,f'{HS}/espectro.png')
# ── Título y cinemáticas (800x638) a partir de los mismos fondos ──
def cover(n,ox=.5,fn=None):
    im=cell(n,(1134,638)); x=int((1134-800)*ox); im=im.crop((x,0,x+800,638)); return fn(im) if fn else im
def titled(im,lines,dark=.0):
    p=P(800,638,1); a=np.asarray(im).astype(np.float32)*(1-dark); p.im=Image.fromarray(a.astype(np.uint8)).convert('RGBA'); y=lines[0][2]
    for t,sz,_ in lines: p.text(t,400,y,sz,(255,236,150),(214,120,44),ow=3 if sz>40 else 2); y+=sz*1.16
    return p.im.convert('RGB')
red=lambda im:Image.fromarray(np.clip(np.asarray(im).astype(np.float32)*np.array([1.25,.55,.35])+np.array([40,0,0]),0,255).astype(np.uint8))
save(titled(cover('torre',.2),[('EL MISTERIO DE LA',30,26),('ALQUERÍA',84,0),('PERDIDA',60,0)]),'titulo')
save(cover('torre',.2),'cine_noche'); save(cover('patio',.5,red),'cine_incendio'); save(cover('cripta',.2),'cine_marques'); save(cover('cripta',.8),'cine_cripta'); save(cover('patio',.4),'cine_alba')
save(titled(cover('jardin',.5,night),[('EL MISTERIO DE LA',30,220),('ALQUERÍA',84,0),('PERDIDA',60,0)],.35),'cine_logo'); save(titled(cover('jardin',.5,night),[('FIN',130,230)],.35),'cine_fin')
print('ok',FW,FH,[im.size for im in(idle,w1,w2,ghost)])
# ── Pequeños sprites superpuestos e iconos de inventario ──
import objetos
from paint import sprite, sheet as psheet, arch, glyph, TILE
for n in('hueco','pacto','candil','engranaje'):
    w,h,fs=objetos.SPR[n]; p=P(w,h,8); fs[0](p); psheet([sprite(p,colors=24)],f'{HS}/{n}.png')
for n in('granada','luna','olivo','estrella'):
    p=P(20,20,8); p.rect(0,0,20,20,(40,80,150)); p.rect(1.4,1.4,18.6,18.6,TILE); glyph(p,n,10,10,7); psheet([sprite(p,colors=12,outline=None)],f'{HS}/az_{n}.png')
p=P(60,96,8); p.poly(arch(30,96,54,94,1.0),(70,60,56)); p.grad(arch(30,96,48,90,1.0),(6,5,12),(30,24,34))
for i in range(7): p.rect(10+i*1.6,96-4-i*5,50-i*1.6,96-i*5,(84-i*9,74-i*8,78-i*8))
psheet([sprite(p,colors=20,outline=None)],f'{HS}/pasadizo.png')
for n,f in objetos.ICONS.items(): objetos.icon(f,f'{A}/objects/{n}.png')
for n in('pajaro','murcielago','luciernagas','polvo'):
    w,h,k,f=objetos.AMB[n]; fr=[]
    for i in range(k):
        p=P(w,h,8); f(p,i); fr.append(objetos.soft(p) if n in objetos.SOFT else sprite(p,colors=12,outline=None))
    psheet(fr,f'{HS}/{n}.png')
