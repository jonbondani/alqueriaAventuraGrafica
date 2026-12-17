"""Genera todo el arte y src/scenes/layout.ts:  python3 tools/build.py"""
import os, sys, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from paint import *; import escenas, objetos, personajes
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); A=ROOT+'/public/assets'
BG,HS,IT,OB=[f'{A}/{d}' for d in('backgrounds','hotspots','items','objects')]
for d in(BG,HS,IT,OB): os.makedirs(d,exist_ok=True)
def bg(name,fn,*a):
    p,m=fn(*a); u=None
    if m.get('sky'):
        u=sky(400,225,m['sky'],horizon=150)
        if m['sky']=='night': moon(u,*m.get('moon',(60,26,11)))
    x2(pixelize(p.flat(u),128)).save(f'{BG}/{name}.png')
    if m.get('fg') is not None:
        f=np.asarray(m['fg'].im.resize((400,225),Image.BOX)).copy(); f[...,3]=np.where(f[...,3]>=128,255,0); f[...,:3]=np.asarray(pixelize(Image.fromarray(f[...,:3]),24,0))
        x2(Image.fromarray(f,'RGBA')).save(f'{HS}/fg_{name.split("_")[0]}.png')
    return m
META={}
for n in('patio','biblioteca','almazara','torre','jardin'): META[n]=bg(n,getattr(escenas,n),False); bg(n+'_noche',getattr(escenas,n),True)
META['aposentos']=bg('aposentos',escenas.aposentos,False); bg('aposentos_abierto_noche',escenas.aposentos,True)
META['pozo']=bg('pozo',escenas.pozo); META['cripta']=bg('cripta',escenas.cripta,False); bg('cripta_abierta',escenas.cripta,True)
# máscaras de suelo pisable + nodos de la rejilla de 10 px que usa el A* del motor
NODES={}
for n,m in META.items():
    im=Image.new('L',(800,450),0); d=ImageDraw.Draw(im); d.polygon([(x*2,y*2) for x,y in m['walk']],fill=255)
    for h in m['holes']: d.polygon([(x*2,y*2) for x,y in h],fill=0)
    a=np.asarray(im); g=a[::10,::10]>0; lab=np.zeros(g.shape,int); best=[]; c=0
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
    NODES[n]=np.array([(x*10,y*10) for y,x in best]); im.convert('RGB').save(f'{BG}/{n}_bm.png')
def near(n,x,y):
    q=NODES[n]; i=((q[:,0]-x*2)**2+((q[:,1]-y*2)*1.4)**2).argmin(); return [int(q[i,0]),int(q[i,1])]
def rect(r): return dict(x=round(r[0]*2),y=round(r[1]*2),width=round((r[2]-r[0])*2),height=round((r[3]-r[1])*2))
SZ=objetos.make_sprites(HS); AZ=objetos.make_ambient(HS); personajes.isabel(IT); personajes.espectro(f'{HS}/espectro.png')
for n,f in objetos.ICONS.items(): objetos.icon(f,f'{OB}/{n}.png')
LAY=dict(sprites={},puertas={},zonas={},detalles={},ambiente={},centro={},fantasma={})
for n,m in META.items():
    LAY['centro'][n]=near(n,*m['centro'])
    LAY['zonas'][n]={k:dict(rect=rect(z['rect']),at=near(n,*z['at'])) for k,z in m['zonas'].items()}
    LAY['detalles'][n]={k:dict(rect=rect(z['rect']),at=near(n,*z['at'])) for k,z in m['det'].items()}
    am=[]
    for e in m['amb']:
        w,h,fr=(AZ.get(e['name']) or SZ[e['name']]); q=dict(file=e['name']+'.png',frames=fr,speed=e.get('speed',160),x=round(e['x']*2),y=round(e['y']*2))
        if 'to' in e: q['moveTo']=[e['to'][0]*2,e['to'][1]*2]; q['moveSpeed']=e.get('mv',40)*2
        for k in('show','hide'):
            if k in e: q[k]=e[k]
        am.append(q)
    if m.get('fg') is not None: am.append(dict(file=f'fg_{n}.png',frames=1,speed=1000,x=400,y=460))
    LAY['ambiente'][n]=am
    LAY['puertas'][n]={k:dict(rect=rect(z['rect']),at=near(n,*z['at'])) for k,z in m['puertas'].items()}
    for k,v in m['sprites'].items():
        if k not in SZ: continue
        w,h,fr=SZ[k]; e=dict(file=f'{k}.png',frames=fr,x=round(v[0]*2),y=round(v[1]*2),w=w*2,h=h*2)
        if len(v)>2: e['at']=near(n,*v[2])
        LAY['sprites'][k]=e
    if 'fantasma' in m: LAY['fantasma'][n]=[m['fantasma'][0]*2,m['fantasma'][1]*2]; LAY['fantasma'][n+'_at']=near(n,m['fantasma'][0]-26,m['fantasma'][1]+2)
for n,d in LAY['puertas'].items():
    c=LAY['centro'][n]
    def libre(q):
        for e in d.values():
            r=e['rect']; x0=min(r['x'],e['at'][0]-14)-12; y0=min(r['y'],e['at'][1]-10)-12; x1=max(r['x']+r['width'],e['at'][0]+14)+12; y1=max(r['y']+r['height'],e['at'][1]+10)+12
            if x0<=q[0]<=x1 and y0<=q[1]<=y1: return False
        return True
    assert libre(c),('centro dentro de una salida',n)
    for k,p in d.items():
        for f in(.3,.45,.6,.75,.9,1):
            q=NODES[n]; X,Y=p['at'][0]*(1-f)+c[0]*f,p['at'][1]*(1-f)+c[1]*f; i=((q[:,0]-X)**2+((q[:,1]-Y)*1.4)**2).argmin(); p['spawn']=[int(q[i,0]),int(q[i,1])]
            if libre(p['spawn']): break
        else: raise SystemExit(f'sin punto de llegada {n} {k}')
LAY['inicio']=near('patio',*META['patio']['inicio'])
# título, cinemáticas y plano (800x638)
def big(p,name,colors=128): x2(pixelize(p.flat(),colors)).save(f'{BG}/{name}.png')
big(objetos.exterior('night',True),'titulo'); big(objetos.exterior('night'),'cine_noche'); big(objetos.exterior('fire'),'cine_incendio'); big(objetos.exterior('dawn'),'cine_alba'); big(objetos.cine_marques(),'cine_marques')
big(objetos.cine_texto([('EL MISTERIO DE LA',14),('ALQUERÍA',40),('PERDIDA',30)]),'cine_logo'); big(objetos.cine_texto([('FIN',64)]),'cine_fin')
c=P(400,319,bg=(0,0,0)); pc,_=escenas.cripta(True); c.im.paste(pc.im,(0,47*4)); big(c,'cine_cripta')
mp,pins=objetos.mapa(); big(mp,'mapa'); LAY['mapa']={k:[v[0]*2,v[1]*2] for k,v in pins.items()}
open(ROOT+'/src/scenes/layout.ts','w').write('// Generado por tools/build.py a partir de los mismos datos con los que se pinta cada escenario. No editar a mano.\nexport const LAYOUT = '+json.dumps(LAY,indent=1,ensure_ascii=False,default=int)+' as const;\n')
print('ok',len(LAY['sprites']),'sprites')
