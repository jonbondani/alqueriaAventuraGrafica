"""Mini motor de voxels + conversor a ZX Spectrum para 'El Misterio de la Alquería Perdida'.

Proyección: la misma dimétrica 2:1 de main.zxbas
    screenX = (gridX - gridY) * 8 + offX      screenY = (gridX + gridY) * 4 + offY
Aquí 1 casilla = 8 voxels, así que 1 voxel = 1 píxel Spectrum.
Cada celda de 8x8 acaba con solo 2 colores (TINTA y PAPEL) y un mismo BRILLO.
"""
import numpy as np
from PIL import Image

W, H, S = 268, 150, 3            # lienzo en píxeles Spectrum y factor de ampliación
PAL = {'K':(0,0,0),'B':(0,0,1),'R':(1,0,0),'M':(1,0,1),'G':(0,1,0),'C':(0,1,1),'Y':(1,1,0),'W':(1,1,1)}
BAYER = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0+1/32

class Vox:
    """Rejilla de materiales. mat 0 = vacío. colors[i] = rgb 0..1"""
    def __init__(s, nx, ny, nz, cx=None, cy=None):
        s.n=(nx,ny,nz); s.g=np.zeros((nx,ny,nz),np.uint8); s.colors=[(0,0,0)]; s.ids={}
        s.emit=set()
        s.cx = cx if cx is not None else W//2-(nx-ny)//2
        s.cy = cy if cy is not None else H-3-(nx+ny)//2
    def m(s, rgb, emit=False, tag=''):
        k=(rgb,emit,tag)
        if k not in s.ids:
            s.ids[k]=len(s.colors); s.colors.append(rgb)
            if emit: s.emit.add(s.ids[k])
        return s.ids[k]
    def P(s, x,y,z=0):           # voxel -> píxel Spectrum
        return (s.cx+(x-y), s.cy+(x+y)/2-z)
    def G(s, x,y,z=0):           # voxel -> píxel de juego (800x450)
        a,b=s.P(x,y,z); return [round(a*S), round(b*S)]
    def box(s,x0,y0,z0,x1,y1,z1,c):
        nx,ny,nz=s.n
        s.g[max(0,x0):min(nx,x1),max(0,y0):min(ny,y1),max(0,z0):min(nz,z1)] = c if isinstance(c,int) else s.m(c)
    def fn(s, f, c):             # f(x,y,z)->bool (coordenadas al centro del voxel)
        nx,ny,nz=s.n
        X,Y,Z=np.meshgrid(np.arange(nx)+.5,np.arange(ny)+.5,np.arange(nz)+.5,indexing='ij',sparse=True)
        M=np.broadcast_to(f(X,Y,Z),s.g.shape)
        s.g[M]= c if isinstance(c,int) else s.m(c)
    def paint(s, f, c):          # repinta solo lo que ya existe
        nx,ny,nz=s.n
        X,Y,Z=np.meshgrid(np.arange(nx),np.arange(ny),np.arange(nz),indexing='ij',sparse=True)
        M=np.broadcast_to(f(X,Y,Z),s.g.shape)&(s.g>0)
        s.g[M]= c if isinstance(c,int) else s.m(c)
    def cyl(s,x,y,r,z0,z1,c): s.fn(lambda X,Y,Z:((X-x)**2+(Y-y)**2<=r*r)&(Z>z0)&(Z<z1),c)
    def ball(s,x,y,z,r,c,sz=1.0): s.fn(lambda X,Y,Z:(X-x)**2+(Y-y)**2+((Z-z)/sz)**2<=r*r,c)

def cast(v, w=W, h=H):
    nx,ny,nz=v.n
    py,px=np.mgrid[0:h,0:w]
    u=px-v.cx; q=py-v.cy
    hit=np.full((h,w,3),-1,int); todo=np.ones((h,w),bool)
    for k in range(nz-1,-1,-1):
        for half in (1,0):       # dos submuestras por paso para no perder caras
            s2=2*(q+k)+half
            x=np.floor_divide(s2+u,2); y=np.floor_divide(s2-u,2)
            ok=todo&(x>=0)&(x<nx)&(y>=0)&(y<ny)
            if not ok.any(): continue
            yy,xx=np.where(ok)
            f=v.g[x[yy,xx],y[yy,xx],k]>0
            yy,xx=yy[f],xx[f]
            hit[yy,xx]=np.stack([x[yy,xx],y[yy,xx],np.full(len(yy),k)],1)
            todo[yy,xx]=False
    return hit

def occ(v,p):
    nx,ny,nz=v.n
    x,y,z=p[...,0],p[...,1],p[...,2]
    ok=(x>=0)&(x<nx)&(y>=0)&(y<ny)&(z>=0)&(z<nz)
    r=np.zeros(x.shape,bool)
    r[ok]=v.g[x[ok],y[ok],z[ok]]>0
    return r

def render(v, sun=(0.62,0.40,0.80), amb=.34, sunp=.80, lights=(), faces=(1.0,.92,.74), w=W, h=H, edges=True):
    """Devuelve (rgb, hit). sun=None para interiores iluminados solo por 'lights' [(x,y,z,rgb,radio)]"""
    hit=cast(v,w,h); ok=hit[...,0]>=0
    P=hit[ok]; n=len(P)
    col=np.array(v.colors,float)[v.g[P[:,0],P[:,1],P[:,2]]]
    e=lambda d: ~occ(v,P+np.array(d))
    top=e((0,0,1)); right=e((1,0,0))&~top; left=e((0,1,0))&~top&~right
    par=((hit[...,0]+hit[...,1]+np.mgrid[0:h,0:w][1])%2)[ok]
    both=e((1,0,0))&e((0,1,0))&~top
    right=np.where(both,par==0,right); left=np.where(both,par==1,left)
    N=np.zeros((n,3)); N[top]=(0,0,1); N[right]=(1,0,0); N[left]=(0,1,0)
    fl=np.where(top,faces[0],np.where(left,faces[1],faces[2]))
    L=np.ones((n,3))*amb*fl[:,None]
    org=P+.5+N*1.01
    def shadow(d,dist):
        sh=np.zeros(n,bool); steps=int(np.max(dist)) if np.ndim(dist) else int(dist)
        for t in range(2,steps,2):
            q=np.floor(org+d*t).astype(int)
            sh|=occ(v,q)&(t<dist-1)
        return sh
    if sun is not None:
        d=np.array(sun,float); d/=np.linalg.norm(d)
        lam=np.clip(N@d,0,1)
        L+=(sunp*fl*(.35+.65*lam)*~shadow(d,110))[:,None]
    for (x,y,z,rgb,rad) in lights:
        D=np.array((x,y,z),float)-org; r=np.linalg.norm(D,axis=1)+1e-6; D/=r[:,None]
        lam=np.clip((N*D).sum(1),0,1)*.75+.25
        a=np.clip(1-(r/rad)**2,0,1)
        L+=np.outer(a*lam*~shadow(D,np.minimum(r,rad)),rgb)
    em=np.isin(v.g[P[:,0],P[:,1],P[:,2]],list(v.emit)) if v.emit else np.zeros(n,bool)
    L[em]=1.0
    img=np.zeros((h,w,3)); img[ok]=np.clip(col*L,0,1)
    if edges:                    # contornos: salto de profundidad o de cara
        dep=np.where(ok,hit.sum(2),-999)
        E=np.zeros((h,w),bool)
        E[:,1:]|=(dep[:,1:]-dep[:,:-1])<-7; E[:,:-1]|=(dep[:,:-1]-dep[:,1:])<-7
        E[1:]|=(dep[1:]-dep[:-1])<-7; E[:-1]|=(dep[:-1]-dep[1:])<-7
        img[E&ok]*=.12
    return img,hit

GOOD={'KB','KR','KM','KG','KC','KY','KW','BC','BM','BW','RY','RW','RM','MW','GY','GC','GW','CW','YW','MC','CY'}
def to_zx(img, inks='KBRMGCYW', brights=(0,1), noise=.006, dither=.80, gain=1.55, ban=()):
    """Convierte a 2 colores por celda 8x8 eligiendo la mejor pareja TINTA/PAPEL."""
    h,w,_=img.shape; H8,W8=-(-h//8)*8,-(-w//8)*8
    I=np.pad(img,((0,H8-h),(0,W8-w),(0,0)),mode='edge')
    cells=I.reshape(H8//8,8,W8//8,8,3).transpose(0,2,1,3,4).reshape(-1,64,3)
    pairs=[]
    for b in brights:
        lv=1.0 if b else .80
        cs=[np.array(PAL[c],float)*lv for c in inks]
        for i in range(len(cs)):
            for j in range(i+1,len(cs)):
                n=''.join(sorted(inks[i]+inks[j],key='KBRMGCYW'.index))
                if n in GOOD and n not in ban: pairs.append((cs[i],cs[j]))
    wgt=np.array([.9,1.2,.7]); best=np.full(len(cells),1e9); bi=np.zeros(len(cells),int); T=[]
    for k,(a,c) in enumerate(pairs):
        d=(c-a)*wgt; t=np.clip((((cells-a)*wgt)@d)/(d@d),0,1); T.append(t)
        e=((((a+(c-a)*t[...,None])-cells)*wgt)**2).sum(2)+noise*(d@d)*4*t*(1-t)*4
        e=e.mean(1); m=e<best; best[m]=e[m]; bi[m]=k
    B=np.tile(BAYER,(2,2)).reshape(64); B=.5+(B-.5)*dither
    out=np.zeros_like(cells)
    for k,(a,c) in enumerate(pairs):
        m=bi==k
        if m.any(): out[m]=np.where(((T[k][m]-.5)*gain+.5>B)[...,None],c,a)
    O=out.reshape(H8//8,W8//8,8,8,3).transpose(0,2,1,3,4).reshape(H8,W8,3)[:h,:w]
    return (O*255+.5).astype(np.uint8)

def up(a,s=S): return np.repeat(np.repeat(a,s,0),s,1)
def save_bg(a,path,gw=800,gh=450): Image.fromarray(up(a)[:gh,:gw]).save(path)

def sprite(v, ink, inks=None, bright=True, w=96, h=96, **kw):
    """Objeto con MÁSCARA: un color de tinta sobre negro, contorno negro. Devuelve (rgba, bbox, hit)"""
    img,hit=render(v,w=w,h=h,**kw); ok=hit[...,0]>=0
    lum=img.max(2); lv=255 if bright else 205
    th=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]
    on=(lum>.18+.62*th)&ok
    o=np.zeros((h,w,4),np.uint8)
    o[ok,3]=255
    g=ok.copy()
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)): g|=np.roll(np.roll(ok,dy,0),dx,1)
    o[g,3]=255
    o[on,:3]=(np.array(PAL[ink])*lv).astype(np.uint8)
    ys,xs=np.where(g); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    return o[bb[1]:bb[3],bb[0]:bb[2]],bb

def walkmask(v,hit,floor,extra=None,clear=5,body=(9,24)):
    """Suelo pisable: libre de obstáculos, visible y sin nada que debiera tapar a Isabel."""
    nx,ny,nz=v.n
    solid=(v.g[:,:,floor+1:floor+20]>0).any(2)
    base=v.g[:,:,floor]>0
    bad=solid|~base
    for _ in range(clear):
        b=bad.copy(); b[1:]|=bad[:-1]; b[:-1]|=bad[1:]; b[:,1:]|=bad[:,:-1]; b[:,:-1]|=bad[:,1:]
        b[0]=b[-1]=True; b[:,0]=b[:,-1]=True; bad=b
    if extra is not None: bad|=extra(*np.mgrid[0:nx,0:ny])
    h,w=hit.shape[:2]; out=np.zeros((h,w),np.uint8)
    D=np.where(hit[...,0]>=0,hit[...,0]+hit[...,1],-999); Z=hit[...,2]
    for x,y in zip(*np.where(~bad)):
        sx=v.cx+x-y; sy=v.cy+(x+y)//2-floor-1
        if not(0<=sx<w and 0<=sy<h): continue
        hx=hit[sy,sx]
        if hx[0]<0 or hx[2]!=floor: continue
        s=np.s_[max(0,sy-body[1]):sy, max(0,sx-body[0]//2):sx+body[0]//2+1]
        if ((D[s]>x+y+6)&(Z[s]>floor)).any(): continue
        out[sy,sx]=255; 
        if sx+1<w: out[sy,sx+1]=255
    return out
