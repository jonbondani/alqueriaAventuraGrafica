"""Genera TODOS los recursos gráficos: python3 tools/build.py  (desde la raíz del proyecto)"""
import os, json, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from salas import *; import figuras
from PIL import Image, ImageDraw, ImageFont
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=R+'/public/assets'
BG,HS,IT,OB=[f'{A}/{d}' for d in('backgrounds','hotspots','items','objects')]
for d in(BG,HS,IT,OB): os.makedirs(d,exist_ok=True)
LAY={'salas':{},'sprites':{}}

def stars(h,w,seed=3,n=130):
    r=np.random.RandomState(seed); a=np.zeros((h,w),bool); a[r.randint(0,h,n),r.randint(0,w,n)]=True; return a
def night(img,hit,warm=None):
    L=img.max(2,keepdims=True); L=np.clip(L*.92,0,1)
    o=np.concatenate([np.clip(L*1.6-.85,0,1),np.clip(L*1.9-.62,0,1),np.clip(L*1.35,0,1)],2)
    if warm is not None: o=np.maximum(o*(1-warm),img*warm*1.1)
    return o
CFG={'patio':dict(i='KYWCRG',sky=1),'biblioteca':dict(i='KRYWC',warm=(22,78,30,95)),'aposentos':dict(i='KRMYWC'),
     'almazara':dict(i='KRYWC'),'torre':dict(i='KYWCBR',sky=1),'jardin':dict(i='KYWCGR',sky=1),'pozo':dict(i='KBMCW',solo=1),'cripta':dict(i='KBMCWY',solo=1)}
VX={}
def put_stars(a,hit,col=(255,255,255)):
    s=stars(*a.shape[:2])&(hit[...,0]<0)&(a.max(2)==0); a[s]=col
def sala(n,name=None,**kw):
    name=name or n; v=globals()[n](**kw); c=CFG[n]; img,hit=render(v); sky=hit[...,0]<0
    day=img.copy()
    if c.get('sky'): day[sky]=(0,.80,.80)
    save_bg(to_zx(day,c['i'],ban=('MC',)),f'{BG}/{name}.png')
    if not c.get('solo'):
        w=None
        if 'warm' in c:
            x,y,z,r=c['warm']; D=np.sqrt(((hit+.5-np.array((x,y,z)))**2).sum(2)); w=np.clip(1.25-(D/r)**2,0,1)[...,None]
        ni=night(img,hit,w); ni[sky]=0
        a=to_zx(ni,'KBMCW'+('RY' if w is not None else ''),ban=('MC','MW','GC'))
        if c.get('sky'): put_stars(a,hit)
        save_bg(a,f'{BG}/{name}_noche.png')
    VX[name]=(v,hit); return v
for n in CFG: sala(n)
sala('aposentos','aposentos_abierto',pared=True); sala('cripta','cripta_abierta',abierto=True)

FL={'torre':44}; NODES={}
def mask(n,extra=None,**k):
    v,hit=VX[n]; m=walkmask(v,hit,FL.get(n,F),extra,**k); m=up(m)[:450,:800]
    # El A* del motor camina por una rejilla de 10 px: nos quedamos con la mayor zona
    # conexa de nodos y borramos los recovecos aislados, para que todo sea alcanzable.
    g=m[::10,::10]>0; lab=np.zeros(g.shape,int); best=[]; c=0
    for y0,x0 in zip(*np.where(g)):
        if lab[y0,x0]: continue
        c+=1; st=[(y0,x0)]; lab[y0,x0]=c; comp=[]
        while st:
            y,x=st.pop(); comp.append((y,x))
            for dy in(-1,0,1):
                for dx in(-1,0,1):
                    yy,xx=y+dy,x+dx
                    if 0<=yy<g.shape[0] and 0<=xx<g.shape[1] and g[yy,xx] and not lab[yy,xx] and g[y,xx] and g[yy,x]: lab[yy,xx]=c; st.append((yy,xx))
        if len(comp)>len(best): best=comp
    keep=np.zeros_like(m,bool)
    for y,x in best: keep[max(0,y*10-7):y*10+8,max(0,x*10-7):x*10+8]=True
    m=np.where(keep,m,0).astype(np.uint8); NODES[n]=np.array([(x*10,y*10) for y,x in best])
    Image.fromarray(m).convert('RGB').save(f'{BG}/{n}_bm.png'); return m
for n in('patio','biblioteca','aposentos','almazara','torre','jardin','cripta'): mask(n)
mask('pozo',lambda X,Y:np.hypot(X-40,Y-40)>32)
def G(n,x,y,z=None):
    v=VX[n][0]; z=FL.get(n,F)+1 if z is None else z; return v.G(x,y,z)

# ── Objetos en escena (sprites con máscara) ──
def obj(name,sala_,pos,dims,build,ink,**kw):
    frames=build if isinstance(build,list) else [build]; ims=[]
    for b in frames:
        v=Vox(*dims,cx=64,cy=70); b(v); o,bb=sprite(v,ink,w=150,h=150,**kw); ims.append((o,bb))
    x0=min(b[0] for _,b in ims); y0=min(b[1] for _,b in ims); x1=max(b[2] for _,b in ims); y1=max(b[3] for _,b in ims)
    sh=np.zeros((y1-y0,(x1-x0)*len(ims),4),np.uint8)
    for i,(o,b) in enumerate(ims): sh[b[1]-y0:b[3]-y0, i*(x1-x0)+b[0]-x0:i*(x1-x0)+b[2]-x0]=o
    Image.fromarray(up(sh),'RGBA').save(f'{HS}/{name}.png')
    px,py=VX[sala_][0].P(*pos)
    LAY['sprites'][name]=dict(file=f'{name}.png',frames=len(ims),x=round((px-64+(x0+x1)/2)*S),y=round((py-70+y1)*S),w=(x1-x0)*S,h=(y1-y0)*S)
f1=F+1
def o_candil(v): v.cyl(6,6,4,0,3,GOLD); v.box(6,9,1,8,13,3,GOLD); v.box(2,5,2,4,7,7,GOLD); v.box(6,12,3,7,13,5,PLW)
def o_plano(v): v.box(0,0,0,12,16,1,PLW); v.box(0,0,0,12,2,3,PLW); v.box(0,14,0,12,16,3,PLW); v.paint(lambda X,Y,Z:(Z==0)&(Y>3)&(Y<13)&((X*3+Y*5)%7<2),(.1,.1,.1))
def cofre(op):
    def b(v):
        v.box(0,0,0,12,20,9,WOODL)
        v.paint(lambda X,Y,Z:((Y%9)<2),(.25,.12,.05))
        if op: v.box(1,1,5,11,19,9,0); v.box(0,0,9,3,20,17,GOLD); v.paint(lambda X,Y,Z:(Z>9)&((Y%9)<2),(.25,.12,.05))
        else: v.fn(lambda X,Y,Z:((X-6)**2+((Z-9)*1.1)**2<=36)&(Z>=9),GOLD); v.paint(lambda X,Y,Z:(Z>=9)&((Y%9)<2),(.25,.12,.05)); v.box(11,9,6,12,12,10,PLW)
    return b
def o_saco(v): v.box(0,0,0,14,30,3,PLW); v.paint(lambda X,Y,Z:((Y//3)%2==0),(.35,.35,.35)); v.box(1,1,3,13,8,6,PLW)
def retrato(lean):
    def b(v):
        v.box(0,0,0,2,18,24,GOLD); v.box(1,2,2,2,16,22,(.10,.08,.05)); 
        v.fn(lambda X,Y,Z:((Y-9)**2+(Z-15)**2<11)&(X>1)&(X<2),PLW); v.box(1,4,17,2,14,18,(.02,.02,.02)); v.box(1,6,18,2,12,21,(.02,.02,.02))
        v.fn(lambda X,Y,Z:(np.abs(Y-9)<(13-Z)*.55+1)&(Z<11)&(Z>3)&(X>1)&(X<2),(.6,.5,.2)); v.box(1,8,15,2,9,16,(.02,.02,.02)); v.box(1,10,15,2,11,16,(.02,.02,.02))
    return b
def o_llave(v): v.box(0,3,0,1,5,9,PLW); v.fn(lambda X,Y,Z:((Y-4)**2+(Z-11)**2<10)&((Y-4)**2+(Z-11)**2>2.5),PLW); v.box(0,5,0,1,8,2,PLW); v.box(0,5,3,1,7,5,PLW)
def o_hueco(v): v.box(0,0,0,1,24,20,GOLD); v.box(0,1,1,1,23,19,(.01,.01,.01))
def o_pacto(v): v.box(0,0,0,1,14,12,PLW); v.paint(lambda X,Y,Z:(Z%3==1)&(Y>1)&(Y<12),(.1,.1,.1)); v.box(0,5,0,1,9,3,(.5,.4,.4))
def o_cuerda(v): 
    for k in range(4): v.fn(lambda X,Y,Z,k=k:(((X-7)/6)**2+((Z-9+k)/(8))**2<1)&(((X-7)/3.4)**2+((Z-9+k)/(5.2))**2>1)&(Y>k)&(Y<k+1),GOLD if k%2 else WOODL)
def palanca(d):
    def b(v):
        v.box(4,4,0,12,12,3,PLW)
        for t in range(18): v.box(7,7+int(t*d/2),3+t,9,9+int(t*d/2),5+t,PLW)
        v.ball(8,8+9*d,21,3,PLW)
    return b
def gear(X,Y,Z,cx,cz,r): a=np.arctan2(Z-cz,X-cx); q=(X-cx)**2+(Z-cz)**2; return (q<(r+1.6*(np.sin(a*8)>0))**2)&(q>(r*.35)**2)
def o_engra_p(v): v.fn(lambda X,Y,Z:gear(X,Y,Z,9,9,7)&(Y<2),PLW)
def o_husillo_p(v): v.cyl(5,5,3.2,0,24,PLW); v.paint(lambda X,Y,Z:(Z+X//2+Y//2)%4<1,(.05,.05,.05))
def o_engranaje(v): v.fn(lambda X,Y,Z:gear(X,Z,Y,8,8,6)&(Z<3),PLW)
def o_husillo(v): v.fn(lambda X,Y,Z:((X-4)**2+(Z-3)**2<9),PLW); v.paint(lambda X,Y,Z:(Y+X//2)%4<1,(.05,.05,.05)); v.fn(lambda X,Y,Z:((X-4)**2+(Z-3)**2<15)&(Y>19),PLW)
def o_horn(v): v.box(0,0,0,1,16,18,(.9,.9,.9)); v.box(0,1,1,1,15,17,(.01,.01,.01))
def o_astro(v): v.fn(lambda X,Y,Z:((X-6)**2+(Z-8)**2<36)&(Y<2),GOLD); v.paint(lambda X,Y,Z:(((X-6)**2+(Z-8)**2<22)&((X-6)**2+(Z-8)**2>13))|((X==5)&(Z>4)),(.08,.06,0)); v.box(5,0,14,7,2,16,GOLD); v.box(4,0,0,8,2,3,GOLD)
def o_losa(v): v.box(0,0,0,20,3,30,PLW); v.paint(lambda X,Y,Z:(Y==2)&(((X-10)**2+(Z-18)**2<40)&((X-12)**2+(Z-18)**2>=30)),(.05,.05,.05)); v.paint(lambda X,Y,Z:(Y==2)&((X in(1,))|(Z%29==1)) if 0 else (Y==2)&((X==1)|(X==18)|(Z==2)|(Z==27)),(.1,.1,.1))
def o_soga(v): v.cyl(3,3,1.2,0,22,GOLD); v.paint(lambda X,Y,Z:(Z+X)%3==0,(.2,.15,0))
def agua(f):
    def b(v):
        for i in(0,1,3,4):
            for t in range(9):
                if (t+f*2+i)%4!=0: v.box(i*6,t//2,8-int(t*t*.11),i*6+2,t//2+1,10-int(t*t*.11),PLW)
    return b
def llama(f):
    def b(v):
        s=[0,.8,0,-.8][f]
        v.fn(lambda X,Y,Z:((X-4-s*Z/7)**2+(Y-4)**2<=(2.4*np.sin(np.clip((Z+1.5)/9,0,1)*np.pi)**.7)**2)&(Z<7+(f%2)),GOLD)
    return b
def o_atril(v): v.box(5,5,0,8,8,14,GOLD); v.cyl(6.5,6.5,5,0,2,GOLD); v.fn(lambda X,Y,Z:(X<13)&(Y<13)&(np.abs(Z-14-(13-Y)*.4)<1.2),GOLD)
def o_libro(v): v.box(0,0,0,11,14,4,PLW); v.paint(lambda X,Y,Z:(Z==3)&((X<1)|(X>9)|(Y<1)|(Y>12)),(.1,.1,.1)); v.paint(lambda X,Y,Z:(Z==3)&((X-5)**2+(Y-6.5)**2<7),(.1,.1,.1)); v.paint(lambda X,Y,Z:(Z in(1,2)) if 0 else ((Z==1)|(Z==2))&((X+Y)%2==0),(.2,.2,.2))
obj('candil','biblioteca',(17,78,F+13),(14,14,10),o_candil,'Y')
obj('plano','biblioteca',(40,90,f1),(14,18,5),o_plano,'W')
obj('cofre','biblioteca',(16,30,f1),(14,22,22),[cofre(0),cofre(1)],'Y')
obj('saco','biblioteca',(78,10,f1),(16,32,8),o_saco,'C')
obj('retrato','aposentos',(4,16,F+12),(3,20,26),retrato(0),'Y')
obj('retrato_suelo','aposentos',(6,20,f1),(3,20,26),retrato(1),'Y')
obj('llave','aposentos',(4,20,F+17),(3,12,18),o_llave,'W')
obj('hueco','aposentos',(4,46,F+7),(2,26,22),o_hueco,'Y')
obj('pacto','aposentos',(5,51,F+10),(2,16,14),o_pacto,'W')
obj('cuerda','almazara',(16,6,F+17),(16,6,20),o_cuerda,'Y')
obj('palanca','almazara',(74,40,f1),(22,30,28),[palanca(1),palanca(-0.6)],'R')
obj('engranaje_puesto','almazara',(90,21,F+14),(20,4,20),o_engra_p,'C')
obj('husillo_puesto','almazara',(72,12,F+14),(12,12,26),o_husillo_p,'C')
obj('engranaje','torre',(12,34,50),(18,18,4),o_engranaje,'C')
obj('hornacina','torre',(10,33,48),(2,18,20),o_horn,'W')
obj('astrolabio','torre',(34,39,55),(14,4,18),o_astro,'Y')
obj('husillo','pozo',(42,50,f1),(10,26,8),o_husillo,'C')
obj('losa','jardin',(67,8,f1),(22,4,32),o_losa,'W')
obj('soga','jardin',(32,71,F+3),(8,8,24),o_soga,'Y')
obj('agua','jardin',(24,8,F+6),(30,8,14),[agua(i) for i in range(4)],'C')
obj('atril','cripta',(80,78,f1),(16,16,24),o_atril,'Y')
obj('libro','cripta',(49,43,F+6),(13,16,6),o_libro,'Y')
obj('libro_atril','cripta',(81,78,F+19),(13,16,6),o_libro,'Y')
fl=[llama(i) for i in range(4)]
obj('llama1','cripta',(22,80,F+19),(9,9,10),fl,'Y'); obj('llama2','cripta',(84,26,F+19),(9,9,10),fl,'Y')
obj('llama3','biblioteca',(22,82,F+13),(9,9,10),fl,'Y')

# ── Iconos de inventario ──
def icon(name,build,ink,dims=(30,30,34)):
    v=Vox(*dims,cx=64,cy=70); build(v); o,_=sprite(v,ink,w=150,h=150); h,w=o.shape[:2]
    k=max(1,int(52//max(h,w))); Image.fromarray(up(o,k),'RGBA').save(f'{OB}/{name}.png')
def i_cuad(v): v.box(0,0,0,12,16,4,PLW); v.paint(lambda X,Y,Z:(Z==3)&(Y>3)&(Y<13)&(X%3==1)&(X<11),(.1,.1,.1)); v.paint(lambda X,Y,Z:(X<2),(.3,.3,.3))
def i_mech(v): v.box(0,0,0,6,8,12,PLW); v.paint(lambda X,Y,Z:Z==8,(.05,.05,.05)); v.fn(lambda X,Y,Z:((X-3)**2+(Y-4)**2<5)&(Z>12)&(Z<19-(X-3)**2),PLW)
def i_lit(v): o_candil(v); v.fn(lambda X,Y,Z:((X-6.5)**2+(Y-12.5)**2<4)&(Z>=5)&(Z<12),PLW)
def i_oil(v): o_candil(v); v.cyl(6,6,2.4,2,3,(.05,.05,.05)); v.box(5,5,2,7,7,8,PLW)
def i_frag(v): v.box(0,0,0,14,16,1,PLW); v.paint(lambda X,Y,Z:(X%3==1)&(Y>2)&(Y<13),(.1,.1,.1)); v.fn(lambda X,Y,Z:(X+Y*.7>19+((np.floor(X)*3)%4)),0)
def i_pacto(v): i_frag2(v); 
def i_frag2(v): v.box(0,0,0,16,16,1,PLW); v.paint(lambda X,Y,Z:(X%3==1)&(Y>2)&(Y<13)&(X<11),(.1,.1,.1)); v.cyl(13,8,2.6,0,3,(.8,.8,.8))
def i_llave(v): v.fn(lambda X,Y,Z:((Y-4)**2+(Z-14)**2<14)&((Y-4)**2+(Z-14)**2>3)&(X<2),PLW); v.box(0,3,0,2,5,11,PLW); v.box(0,5,0,2,8,2,PLW); v.box(0,5,3,2,8,5,PLW)
for n,b,c in(('cuaderno',i_cuad,'W'),('mechero',i_mech,'R'),('candil',o_candil,'Y'),('candil_aceite',i_oil,'Y'),('candil_encendido',i_lit,'Y'),('mapa',o_plano,'W'),('llave',i_llave,'W'),
  ('astrolabio',o_astro,'Y'),('cuerda',o_cuerda,'Y'),('engranaje',o_engranaje,'C'),('husillo',o_husillo,'C'),('fragmento1',i_frag,'W'),('fragmento2',i_frag,'C'),('pacto',i_frag2,'W'),('libro',o_libro,'Y')): icon(n,b,c)

figuras.isabel(IT); figuras.espectro(f'{HS}/espectro.png')

# ── Exterior de la alquería para título, cinemáticas y mapa ──
TW,TH=268,213
def exterior():
    v=Vox(150,150,70,cx=134,cy=62)
    X,Y=np.mgrid[0:150,0:150]; R_=np.hypot(X-75,Y-75)
    g=np.where(h2(X//2,Y//2)<.12,v.m((.10,.35,.05)),v.m((.42,.60,.12)))
    for z in range(3): v.g[:,:,z]=np.where(R_<74-z*-1+3*np.sin(np.arctan2(Y-75,X-75)*9),g,0)
    def casa(x0,y0,x1,y1,h,tej=RED):
        v.box(x0,y0,3,x1,y1,3+h,PLA); mx,my=x1-x0,y1-y0
        for k in range(min(mx,my)//2+1):
            z=3+h+k//2; v.box(x0-1+k,y0-1+k,z,x1+1-k,y1+1-k,z+1,tej if k%2 else CLAY)
    def win(x,y,z,s,lit=True,w=4,h=6):
        c=v.m(GOLD,True,'luz') if lit else v.m((.05,.04,.1))
        if s=='x': v.g[x-1,y:y+w,z:z+h]=c
        else: v.g[x:x+w,y-1,z:z+h]=c
    casa(44,44,70,106,20); casa(70,44,106,66,20); casa(84,82,108,106,14)
    v.box(106,40,3,126,62,50,STO); 
    v.paint(lambda X,Y,Z:(X>=106)&(Y<62)&(Z<50)&((Z%6==0)|((X+Y+(Z//6)*5)%11==0)),(.45,.40,.3))
    for a in range(0,20,5):
        for d in((106+a,40),(106+a,59),(106,40+a),(123,40+a)): v.box(d[0],d[1],50,d[0]+3,d[1]+3,54,STO)
    v.box(70,103,3,84,106,16,PLA); v.box(73,102,3,81,107,13,BLK); v.box(72,66,3,84,82,4,PLW); v.box(74,68,3,82,80,5,WAT)
    for y in(54,70,86): win(70,y,10,'x',y!=70)
    for x in(76,92): win(x,66,10,'y',x==92)
    win(114,62,34,'y'); win(126,48,20,'x',False); win(90,106,7,'y'); win(108,92,7,'x',False); win(50,106,10,'y',False)
    for i,(x,y) in enumerate(((24,60),(30,96),(60,124),(96,126),(128,84),(120,108),(84,16),(52,24))):
        v.cyl(x,y,1.8,3,11,WOOD); v.fn(lambda X,Y,Z:((X-x)**2+(Y-y)**2+((Z-15)*1.2)**2<=49)&((np.floor(X)*5+np.floor(Y)*3+np.floor(Z)*7)%5!=0),(.05,.42,.05))
    return v
E_=exterior()
eimg,ehit=render(E_,w=TW,h=TH); esky=ehit[...,0]<0
eem=np.zeros((TH,TW),bool); ok=~esky; P_=ehit[ok]; eem[ok]=np.isin(E_.g[P_[:,0],P_[:,1],P_[:,2]],list(E_.emit))
Yg,Xg=np.mgrid[0:TH,0:TW]
def luna(a,cx,cy,r,col=(1,1,.6)):
    m=((Xg-cx)**2+(Yg-cy)**2<r*r)&((Xg-cx-r*.55)**2+(Yg-cy+r*.25)**2>(r*.88)**2)&esky
    a[m]=col; return m
def big(a,path): Image.fromarray(up(a)[:638,:800]).save(path)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def text(a,s,cx,y,size,col,sh=(0,0,0),font=FB,o=1):
    f=ImageFont.truetype(font,size); im=Image.new('L',(a.shape[1],a.shape[0]),0); d=ImageDraw.Draw(im); w=d.textlength(s,font=f); d.text((cx-w/2,y),s,fill=255,font=f)
    m=np.asarray(im)>110; g=m.copy()
    for dy in range(-o,o+2):
        for dx in range(-o,o+2): g|=np.roll(np.roll(m,dy,0),dx,1)
    a[g]=sh; 
    ys=np.where(m.any(1))[0]; mid=(ys.min()+ys.max())//2
    c1,c2=col if isinstance(col[0],tuple) else (col,col)
    u=m.copy(); u[mid:]=False; a[u]=c1; a[m&~u]=c2
def noche(shift=None):
    n=night(eimg,ehit); n[eem]=(1,1,0); n[esky]=0; return n
def zxnight(n,moon):
    mm=luna(n,*moon); a=to_zx(n,'KBMCWY',ban=('MC','MW','GC')); s=stars(TH,TW,5,170)&esky&(a.max(2)==0); s[-40:]=False; a[s]=(255,255,255); return a
# título: la casa desplazada a la derecha
def shift(a,dx,dy,fill=0):
    o=np.full_like(a,fill); h,w=a.shape[:2]; ys=slice(max(0,dy),min(h,h+dy)); xs=slice(max(0,dx),min(w,w+dx))
    o[ys,xs]=a[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)]; return o
sv=(esky.copy(),)
T=shift(noche(),56,26); esky=shift(esky,56,26,True); t=zxnight(T,(34,96,15)); 
YB,YN=(255,255,0),(205,205,0); CB,CN=(0,255,255),(0,205,205)
text(t,'EL MISTERIO DE LA',134,5,15,((255,255,255),(205,205,205)))
text(t,'ALQUERÍA',134,20,42,(YB,(255,0,0)),o=2); text(t,'PERDIDA',134,58,30,(YB,(255,0,0)),o=2)
big(t,f'{BG}/titulo.png'); esky=sv[0]
# intro 1: noche; intro 2: incendio de 1487; final: amanecer
big(zxnight(shift(noche(),0,14) if 0 else noche(),(214,34,20)),f'{BG}/cine_noche.png')
r_=np.random.RandomState(2); fire=eimg.max(2)
im=np.zeros((TH,TW,3)); im[...,0]=np.clip(fire*1.25,0,1); im[...,1]=np.clip(fire*1.3-.55,0,1)
fl_=sum(np.maximum(0,1-np.abs(Xg-cx+3*np.sin(Yg*.35+cx))/(w_*np.clip((Yg-(b-hh))/hh,0.02,1)))*(Yg<b)*(Yg>b-hh) for cx,b,hh,w_ in[(x,y,h,wd) for x,y,h,wd in((96,118,62,13),(112,110,74,15),(132,102,82,16),(150,106,70,14),(168,112,66,13),(120,134,50,12),(144,138,54,12),(196,96,40,9))])
m=fl_>.12; im[m]=np.stack([np.ones(m.sum()),np.clip(fl_[m]*1.5-.15,0,1),np.clip(fl_[m]*1.6-1.1,0,1)],1)
sm=esky&~m; im[sm]=np.stack([np.clip((Yg[sm]-10)/170.,0,.75),0*Yg[sm],0*Yg[sm]],1)
big(to_zx(im,'KRYW'),f'{BG}/cine_incendio.png')
d=eimg.copy(); d[esky]=np.stack([np.clip(Yg[esky]/120.-.1,0,1),np.full(esky.sum(),.8),np.clip(1.0-Yg[esky]/110.,0,1)],1)
sun=((Xg-40)**2+(Yg-52)**2<400)&esky; d[sun]=(1,1,1); big(to_zx(d,'KRYWCG',ban=('CY','GC','GW')),f'{BG}/cine_alba.png')
# retrato del marqués con la sombra del pacto
def retr():
    v=Vox(40,40,40); a=np.zeros((TH,TW,3)); k=1
    im=Image.new('RGB',(TW*4,TH*4),(0,0,0)); D=ImageDraw.Draw(im); s=lambda p:[tuple(int(c*4) for c in q) for q in p]; el=lambda b,c:D.ellipse([int(t*4) for t in b],fill=c)
    D.rectangle([60*4,6*4,208*4,200*4],fill=(255,215,40)); D.rectangle([68*4,14*4,200*4,192*4],fill=(110,20,20))
    el((96,30,172,120),(150,30,20))
    D.polygon(s([(78,192),(88,142),(112,126),(156,126),(180,142),(190,192)]),fill=(45,20,60))
    D.polygon(s([(116,128),(152,128),(142,192),(126,192)]),fill=(20,8,30))
    el((104,112,164,138),(255,255,255)); el((114,110,154,128),(215,215,225))
    el((114,56,154,120),(245,190,130)); D.pieslice([134*4,56*4,156*4,120*4],-90,90,fill=(190,110,60))
    D.polygon(s([(108,62),(160,62),(160,88),(154,72),(114,72),(108,104)]),fill=(30,12,5)); D.polygon(s([(154,70),(162,64),(162,106),(152,98)]),fill=(30,12,5))
    for x in(123,141): el((x,80,x+8,86),(255,255,255)); el((x+3,80,x+7,86),(5,5,5)); D.line(s([(x-2,77),(x+10,75 if x<130 else 78)]),fill=(30,12,5),width=8)
    D.line(s([(135,84),(137,98),(132,99)]),fill=(150,70,40),width=6); D.polygon(s([(122,104),(134,101),(146,104),(134,107)]),fill=(30,12,5)); D.polygon(s([(129,110),(139,110),(134,124)]),fill=(30,12,5))
    el((84,44,184,66),(20,10,30)); D.rectangle([108*4,24*4,160*4,56*4],fill=(20,10,30)); D.rectangle([108*4,46*4,160*4,52*4],fill=(255,215,40))
    D.polygon(s([(158,46),(186,18),(196,24),(184,44),(164,54)]),fill=(255,255,255))
    D.polygon(s([(150,150),(180,140),(186,176),(156,184)]),fill=(255,255,235))
    for i in range(5): D.line(s([(156,155+i*5),(178,148+i*5)]),fill=(60,30,20),width=4)
    el((162,172,172,182),(230,20,20)); el((142,158,158,172),(245,190,130))
    return np.asarray(im.resize((TW,TH),Image.BOX)).astype(float)/255
big(to_zx(retr(),'KRYWM'),f'{BG}/cine_marques.png')
L=np.zeros((TH,TW,3),np.uint8); s_=stars(TH,TW,8,150); L[s_]=(205,205,205)
text(L,'EL MISTERIO DE LA',134,56,17,((255,255,255),(205,205,205))); text(L,'ALQUERÍA',134,76,46,(YB,(255,0,0)),o=2); text(L,'PERDIDA',134,120,34,(YB,(255,0,0)),o=2)
for i,c in enumerate(((255,0,0),(255,255,0),(0,255,0),(0,255,255))):
    for y in range(26): x=214+i*7-y//1+12; L[TH-34+y,x:x+7]=c
big(L,f'{BG}/cine_logo.png')
L=np.zeros((TH,TW,3),np.uint8); L[s_]=(205,205,205); text(L,'FIN',134,60,60,(YB,(0,255,255)),o=2); big(L,f'{BG}/cine_fin.png')
c=render(VX['cripta_abierta'][0],h=TH)[0]; v=VX['cripta_abierta'][0]; oc=v.cy; v.cy=oc+30; c,hh=render(v,h=TH); v.cy=oc; big(to_zx(c,'KBMCWY',ban=('MC',)),f'{BG}/cine_cripta.png')
# mapa: la alquería en tinta sobre pergamino
p=np.zeros((TH,TW,3)); p[:]=(1,1,.35); lum=eimg.max(2)
p[ehit[...,0]>=0]=np.stack([np.clip(lum*1.35,0,1)]*2+[np.clip(lum*1.35,0,1)*.1],2)[ehit[...,0]>=0]
p[eem]=(0,0,0); mp=to_zx(p,'KY',gain=2.0)
edge=np.zeros((TH,TW),bool)
for t in(3,5): edge[t,t:TW-t]=edge[TH-1-t,t:TW-t]=True; edge[t:TH-t,t]=edge[t:TH-t,TW-1-t]=True
mp[edge]=(0,0,0); big(mp,f'{BG}/mapa.png')
mg=lambda x,y,z=10:E_.G(x,y,z)
LAY['mapa']={'PATIO':mg(77,74,6),'BIBLIOTECA':mg(57,92,30),'APOSENTOS':mg(57,56,30),'ALMAZARA':mg(104,104,3),'TORRE':mg(116,51,56),'JARDIN':mg(96,122,4)}

# ── Coordenadas para scenes.ts ──
def rect(n,pts):   # rectángulo de pantalla que envuelve unos voxels
    q=[G(n,*p) for p in pts]; xs,ys=[a[0] for a in q],[a[1] for a in q]; return dict(x=min(xs),y=min(ys),width=max(xs)-min(xs),height=max(ys)-min(ys))
def bx(x0,y0,z0,x1,y1,z1): return [(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
def near(n,x,y):     # nodo de rejilla alcanzable más cercano a un voxel
    X,Y=G(n,x,y); return nearpx(n,X,Y)
def nearpx(n,X,Y):
    q=NODES[n]; i=((q[:,0]-X)**2+((q[:,1]-Y)*1.6)**2).argmin(); return [int(q[i,0]),int(q[i,1])]
def door_x(n,t): return dict(rect=rect(n,bx(0,t-9,f1,4,t+9,F+31)),at=near(n,11,t))
def door_y(n,t): return dict(rect=rect(n,bx(t-9,0,f1,t+9,4,F+31)),at=near(n,t,11))
def edge_x(n,t,N=104): return dict(rect=rect(n,bx(N-9,t-9,f1,N,t+9,f1+4)),at=near(n,N-9,t))
def edge_y(n,t,N=104,z=f1): return dict(rect=rect(n,bx(t-9,N-9,z,t+9,N,z+4)),at=near(n,t,N-9))
LAY['puertas']={
 'patio':{'biblioteca':door_x('patio',28),'aposentos':door_x('patio',78),'almazara':door_y('patio',28),'torre':door_y('patio',78),'jardin':edge_x('patio',52)},
 'biblioteca':{'patio':edge_x('biblioteca',28)},'aposentos':{'patio':edge_x('aposentos',76)},'almazara':{'patio':edge_y('almazara',28)},
 'torre':{'patio':edge_y('torre',32,80,45)},'jardin':{'patio':door_x('jardin',28),'cripta':dict(rect=rect('jardin',bx(68,0,f1,86,8,F+30)),at=near('jardin',77,15))},
 'pozo':{'jardin':dict(rect=rect('pozo',bx(24,22,f1,30,28,56)),at=near('pozo',30,32))},'cripta':{'jardin':door_y('cripta',18)}}
Z={}
def zona(n,k,b,at,**o): Z.setdefault(n,{})[k]=dict(rect=rect(n,bx(*b)),at=near(n,*at))
zona('patio','alberca',(40,36,f1,68,72,F+5),(76,54)); zona('patio','celosia',(10,44,f1,12,62,F+30),(20,53))
for g,b in(('granada',(48,20,61,33)),('luna',(74,47,87,60)),('olivo',(48,77,61,90)),('estrella',(22,47,35,60))): zona('patio','az_'+g,(b[0],b[1],F,b[2],b[3],F+1),((b[0]+b[2])/2,(b[1]+b[3])/2))
zona('biblioteca','estanteria1',(4,10,f1,11,50,F+35),(22,56)); zona('biblioteca','estanteria2',(10,4,f1,50,11,F+35),(48,30)); zona('biblioteca','ventana',(65,0,F+14,83,4,F+34),(70,16)); zona('biblioteca','mesa',(12,62,F+8,30,92,F+18),(38,76)); zona('biblioteca','libros',(33,18,f1,45,28,F+6),(48,32))
zona('aposentos','ventana',(19,0,F+8,41,4,F+32),(32,16)); zona('aposentos','cama',(58,4,f1,97,31,F+34),(76,40)); zona('aposentos','escritorio',(8,84,f1,22,100,F+14),(32,90)); zona('aposentos','pared',(0,44,f1,4,72,F+32),(12,58))
for g,t,z in(('luna',45,17),('granada',58,17),('estrella',45,4),('olivo',58,4)): zona('aposentos','az_'+g,(3,t,F+z,4,t+13,F+z+13),(13,58))
zona('almazara','molino',(14,14,f1,55,55,F+28),(62,44)); zona('almazara','prensa',(60,8,f1,94,26,F+38),(80,34)); zona('almazara','tinajas',(5,60,f1,19,89,F+18),(30,74)); zona('almazara','ventana',(0,78,F+20,4,90,F+34),(30,74))
zona('torre','estrella',(20,20,45,60,60,45),(52,52)); zona('torre','pedestal',(35,35,45,45,45,55),(50,42)); zona('torre','hito',(0,30,45,10,52,74),(16,42)); zona('torre','horizonte',(0,0,62,60,5,80),(52,14))
zona('jardin','fuente',(18,0,f1,56,20,F+27),(38,28)); zona('jardin','cano',(47,6,F+12,52,9,F+17),(50,27)); zona('jardin','pozo',(24,64,f1,44,84,F+27),(48,70)); zona('jardin','olivo',(74,70,f1,94,94,F+42),(70,90)); zona('jardin','mezquita',(60,0,F+28,94,9,F+40),(77,16))
zona('pozo','muro',(50,4,F+14,72,16,F+44),(52,28)); zona('cripta','sarcofago',(36,39,f1,74,61,F+18),(84,52)); zona('cripta','atril',(80,78,f1,94,92,F+20),(78,88)); zona('cripta','nichos',(0,40,f1,4,96,F+31),(16,66))
LAY['zonas']=Z
W2={'biblioteca':{'candil':(38,80),'plano':(52,92),'cofre':(36,42),'saco':(72,34),},'aposentos':{'retrato':(13,26),'retrato_suelo':(16,32),'llave':(14,26),'hueco':(13,58),'pacto':(13,58)},'almazara':{'cuerda':(58,32),'palanca':(70,52),'engranaje_puesto':(92,32),'husillo_puesto':(80,34)},'torre':{'engranaje':(18,42),'hornacina':(16,42),'astrolabio':(50,42)},'pozo':{'husillo':(40,62)},'jardin':{'losa':(77,18),'soga':(48,70)},'cripta':{'atril':(78,88),'libro':(84,52),'libro_atril':(78,88)}}
for n,d in W2.items():
    for k,p in d.items(): LAY['sprites'][k]['at']=near(n,*p)
LAY['inicio']=near('patio',78,86); LAY['centro']={n:near(n,*p) for n,p in dict(patio=(80,62),biblioteca=(64,60),aposentos=(58,58),almazara=(60,66),torre=(54,54),jardin=(60,40),pozo=(44,44),cripta=(60,80)).items()}
for n,d in LAY['puertas'].items():
    c=LAY['centro'][n]
    def libre(q):   # fuera de todas las zonas de salida de la sala (con margen)
        for e in d.values():
            r=e['rect']; x0=min(r['x'],e['at'][0]-14)-12; y0=min(r['y'],e['at'][1]-10)-12; x1=max(r['x']+r['width'],e['at'][0]+14)+12; y1=max(r['y']+r['height'],e['at'][1]+10)+12
            if x0<=q[0]<=x1 and y0<=q[1]<=y1: return False
        return True
    pass
    for k,p in d.items():
        for f in(.45,.6,.75,.9,1):
            p['spawn']=nearpx(n,p['at'][0]*(1-f)+c[0]*f,p['at'][1]*(1-f)+c[1]*f)
            if libre(p['spawn']): break
        else: raise SystemExit(f'sin spawn {n} {k}')
LAY['fantasma']={'patio':G('patio',20,20),'jardin':G('jardin',14,50),'almazara':G('almazara',92,60),'aposentos':G('aposentos',16,62),'cripta':near('cripta',82,44)}
open(R+'/src/scenes/layout.ts','w').write('// Generado por tools/build.py: coordenadas de pantalla calculadas desde los voxels. No editar a mano.\nexport const LAYOUT = '+json.dumps(LAY,indent=1,ensure_ascii=False,default=int)+' as const;\n')
print('ok',{k:len(v) for k,v in LAY.items() if hasattr(v,'__len__')})
