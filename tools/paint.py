"""Mini kit de pintura para fondos y sprites estilo aventura VGA.
Se pinta a 4x con degradados y sombras suaves, se reduce a 400x225,
se limita la paleta con tramado ordenado y se amplía x2 sin suavizar."""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.0
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def R(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def mix(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
class P:
    def __init__(s,w,h,ss=4,bg=None):
        s.w,s.h,s.ss=w,h,ss; s.im=Image.new('RGBA',(w*ss,h*ss),(0,0,0,0) if bg is None else tuple(bg)+(255,))
    def K(s,pts): return [(x*s.ss,y*s.ss) for x,y in pts]
    def mask(s,pts=None,ell=None,line=None,width=1,blur=0):
        m=Image.new('L',s.im.size,0); d=ImageDraw.Draw(m); k=s.ss
        if pts is not None: d.polygon(s.K(pts),fill=255)
        if ell is not None:
            cx,cy,rx,ry=ell; d.ellipse([(cx-rx)*k,(cy-ry)*k,(cx+rx)*k,(cy+ry)*k],fill=255)
        if line is not None: s._line(d,line,255,width)
        if blur: m=m.filter(ImageFilter.GaussianBlur(blur*k))
        return m
    def _line(s,d,pts,fill,width):
        k=s.ss; q=s.K(pts); w=max(1,int(round(width*k))); d.line(q,fill=fill,width=w,joint='curve')
        if w>2:
            for x,y in q: d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=fill)
    def put(s,m,col,a=255):
        if a<255: m=m.point(lambda v:v*a//255)
        lay=Image.new('RGBA',s.im.size,tuple(col)+(255,)); lay.putalpha(m); s.im=Image.alpha_composite(s.im,lay)
    def poly(s,pts,col,a=255,blur=0):
        if a==255 and not blur: ImageDraw.Draw(s.im).polygon(s.K(pts),fill=tuple(col)+(255,))
        else: s.put(s.mask(pts,blur=blur),col,a)
    def rect(s,x0,y0,x1,y1,col,a=255,blur=0): s.poly(R(x0,y0,x1,y1),col,a,blur)
    def ell(s,cx,cy,rx,ry,col,a=255,blur=0):
        if a==255 and not blur: k=s.ss; ImageDraw.Draw(s.im).ellipse([(cx-rx)*k,(cy-ry)*k,(cx+rx)*k,(cy+ry)*k],fill=tuple(col)+(255,))
        else: s.put(s.mask(ell=(cx,cy,rx,ry),blur=blur),col,a)
    def line(s,pts,col,w=1,a=255,blur=0):
        if a==255 and not blur: s._line(ImageDraw.Draw(s.im),pts,tuple(col)+(255,),w)
        else: s.put(s.mask(line=pts,width=w,blur=blur),col,a)
    def lines(s,segs,col,w=.5,a=255,clip=None):
        m=Image.new('L',s.im.size,0); d=ImageDraw.Draw(m)
        for g in segs: d.line(s.K(g),fill=255,width=max(1,int(round(w*s.ss))))
        if clip is not None:
            from PIL import ImageChops; m=ImageChops.multiply(m,s.mask(clip))
        s.put(m,col,a)
    def grad(s,pts,c0,c1,horizontal=False,a=255,ell=None):
        m=s.mask(pts,ell=ell); W,H=s.im.size
        if ell: pts=[(ell[0]-ell[2],ell[1]-ell[3]),(ell[0]+ell[2],ell[1]+ell[3])]
        v=[q[0] if horizontal else q[1] for q in pts]; a0,a1=min(v)*s.ss,max(v)*s.ss; n=W if horizontal else H
        t=np.clip((np.arange(n)-a0)/max(1,a1-a0),0,1)[:,None]
        col=(np.array(c0)[None]*(1-t)+np.array(c1)[None]*t).astype(np.uint8)
        g=Image.fromarray(col.reshape((1,n,3) if horizontal else (n,1,3))).resize((W,H)).convert('RGBA')
        if a<255: m=m.point(lambda v:v*a//255)
        g.putalpha(m); s.im=Image.alpha_composite(s.im,g)
    def noise(s,pts,amt=14,cell=1,seed=0,ell=None):
        m=np.asarray(s.mask(pts,ell=ell)).astype(np.float32)/255; r=np.random.RandomState(seed); c=cell*s.ss
        n=r.rand(s.im.size[1]//c+1,s.im.size[0]//c+1).astype(np.float32)
        n=np.repeat(np.repeat(n,c,0),c,1)[:s.im.size[1],:s.im.size[0]]
        a=np.asarray(s.im).astype(np.float32); a[...,:3]+=(m*(n-.5)*2*amt)[...,None]; s.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
    def bricks(s,x0,y0,x1,y1,bw,bh,col,a=90,w=.5,clip=None):
        g=[]; j=0; y=y0
        while y<=y1:
            g.append([(x0,y),(x1,y)]); x=x0+(bw/2 if j%2 else 0)
            while x<x1:
                if y+bh<=y1+.1: g.append([(x,y),(x,min(y1,y+bh))])
                x+=bw
            y+=bh; j+=1
        s.lines(g,col,w,a,clip)
    def grade(s,mult,add=(0,0,0)):
        a=np.asarray(s.im).astype(np.float32); a[...,:3]=a[...,:3]*np.array(mult)+np.array(add); s.im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
    def vignette(s,amt=.35):
        W,H=s.im.size; y,x=np.mgrid[0:H,0:W]; d=((x/W-.5)**2+(y/H-.5)**2)*2
        a=np.asarray(s.im).astype(np.float32); a[...,:3]*=(1-amt*np.clip(d,0,1))[...,None]; s.im=Image.fromarray(a.astype(np.uint8),'RGBA')
    def text(s,txt,cx,y,size,c0,c1,outline=(20,10,10),ow=1.2):
        f=ImageFont.truetype(FONT,int(size*s.ss)); m=Image.new('L',s.im.size,0); d=ImageDraw.Draw(m); w=d.textlength(txt,font=f)
        d.text((cx*s.ss-w/2,y*s.ss),txt,fill=255,font=f); bb=m.getbbox()
        k=int(ow*s.ss)*2+1; s.put(m.filter(ImageFilter.MaxFilter(k)),outline)
        H=s.im.size[1]; t=np.clip((np.arange(H)-bb[1])/max(1,bb[3]-bb[1]),0,1)[:,None]
        g=Image.fromarray((np.array(c0)[None]*(1-t)+np.array(c1)[None]*t).astype(np.uint8).reshape(H,1,3)).resize(s.im.size).convert('RGBA'); g.putalpha(m); s.im=Image.alpha_composite(s.im,g)
    def flat(s,under=None):
        im=s.im if under is None else Image.alpha_composite(under.im,s.im)
        return im.resize((s.w,s.h),Image.LANCZOS)
def pixelize(im,colors=96,dith=9):
    rgb=im.convert('RGB'); a=np.asarray(rgb).astype(np.float32); h,w=a.shape[:2]
    a+=((np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]-.5)*dith)[...,None]
    pal=rgb.quantize(colors,method=Image.MEDIANCUT)
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).quantize(palette=pal,dither=Image.NONE).convert('RGB')
def x2(im,k=2): return im.resize((im.width*k,im.height*k),Image.NEAREST)
def sprite(p,colors=20,outline=(26,18,30),ghost=False):
    """Reduce un lienzo a sprite de pixel art: alfa duro, paleta corta y contorno oscuro."""
    im=p.im.resize((p.w,p.h),Image.BOX); a=np.asarray(im).copy(); al=a[...,3]>=110
    rgb=a[...,:3].copy(); rgb[~al]=rgb[al].mean(0) if al.any() else 0
    q=np.asarray(Image.fromarray(rgb).quantize(colors,method=Image.MEDIANCUT).convert('RGB'))
    o=np.zeros_like(a); o[al,:3]=q[al]; o[al,3]=255
    if outline is not None:
        e=np.zeros_like(al)
        e[1:]|=al[:-1]; e[:-1]|=al[1:]; e[:,1:]|=al[:,:-1]; e[:,:-1]|=al[:,1:]; e&=~al
        o[e,:3]=outline; o[e,3]=255
    if ghost:
        y,x=np.mgrid[0:p.h,0:p.w]; fade=np.clip((p.h-3-y)/(p.h*.38),0,1); keep=fade>BAYER[y%4,x%4]*.98
        o[...,3]=np.where((o[...,3]>0)&keep,np.where(e if outline is not None else False,150,205),0)
    return o
def sheet(frames,path,k=2):
    Image.fromarray(np.concatenate(frames,1),'RGBA').resize((frames[0].shape[1]*len(frames)*k,frames[0].shape[0]*k),Image.NEAREST).save(path)
def arch(cx,base,w,h,horse=1.12,n=28,grow=0):
    r=w/2*horse; cy=base-h+r; phi=math.asin(min(1,(w/2)/r)); r2=r+grow; pts=[(cx-w/2-grow,base)]
    for i in range(n+1):
        t=-(math.pi-phi)+(2*(math.pi-phi))*i/n; pts.append((cx+r2*math.sin(t),cy-r2*math.cos(t)))
    return pts+[(cx+w/2+grow,base)]
def voussoirs(p,cx,base,w,h,th=5,c0=(178,52,40),c1=(240,230,208),n=13,horse=1.12):
    r=w/2*horse; cy=base-h+r; phi=math.asin(min(1,(w/2)/r)); A=math.pi-phi
    for i in range(n):
        t0=-A+2*A*i/n; t1=-A+2*A*(i+1)/n; tm=(t0+t1)/2
        q=[(cx+rr*math.sin(t),cy-rr*math.cos(t)) for rr,t in((r,t0),(r+th,t0),(r+th,tm),(r+th,t1),(r,t1),(r,tm))]
        p.poly(q,c0 if i%2==0 else c1)
def floor(p,y0,y1,xl0,xr0,xl1,xr1,n,rows,cA,cB,joint,seed=0,jit=8,ja=120):
    import random; r=random.Random(seed); ys=[y0+(y1-y0)*(k/rows)**1.5 for k in range(rows+1)]
    def X(i,y):
        t=(y-y0)/(y1-y0); l=xl0+(xl1-xl0)*t; rr=xr0+(xr1-xr0)*t; return l+(rr-l)*i/n
    for k in range(rows):
        for i in range(n):
            c=cA if (i+k)%2==0 else cB; j=r.randint(-jit,jit)
            p.poly([(X(i,ys[k]),ys[k]),(X(i+1,ys[k]),ys[k]),(X(i+1,ys[k+1]),ys[k+1]),(X(i,ys[k+1]),ys[k+1])],tuple(max(0,min(255,v+j)) for v in c))
    p.lines([[(X(i,y0),y0),(X(i,y1),y1)] for i in range(n+1)]+[[(X(0,y),y),(X(n,y),y)] for y in ys],joint,.5,ja)
TILE=(236,232,220)
def glyph(p,name,cx,cy,s,sy=None):
    sy=sy or s; E=lambda dx,dy,rx,ry,c:p.ell(cx+dx*s,cy+dy*sy,rx*s,ry*sy,c); Q=lambda pts,c:p.poly([(cx+x*s,cy+y*sy) for x,y in pts],c)
    if name=='granada': E(0,.12,.62,.6,(196,40,36)); Q([(-.28,-.4),(-.3,-.9),(0,-.6),(.3,-.9),(.28,-.4)],(196,40,36)); E(-.2,0,.16,.16,(244,140,110))
    elif name=='luna': E(-.05,0,.75,.75,(36,70,156)); E(.3,-.08,.62,.62,TILE)
    elif name=='olivo': Q([(-.1,.1),(.1,.1),(.14,.85),(-.14,.85)],(110,70,40)); E(0,-.2,.72,.5,(60,132,64)); E(-.25,-.3,.2,.14,(110,170,90))
    else:
        for rot in(0,math.pi/4): Q([(.8*math.cos(rot+i*math.pi/2),.8*math.sin(rot+i*math.pi/2)) for i in range(4)],(214,150,30) if rot==0 else (200,60,40))
        E(0,0,.22,.22,TILE)
def sky(w,h,mode='day',seed=1,horizon=None):
    p=P(w,h); H=horizon or h
    c={'day':((84,156,220),(196,226,240)),'night':((6,8,34),(34,40,96)),'fire':((40,6,10),(214,84,24)),'dawn':((92,130,200),(255,196,130))}[mode]
    p.grad(R(0,0,w,H),*c); p.rect(0,H,w,h,c[1]); r=np.random.RandomState(seed)
    if mode=='night':
        for _ in range(int(w*H/260)):
            x,y=r.rand()*w,r.rand()*H*.9; b=int(140+r.rand()*115); p.rect(x,y,x+.6,y+.6,(b,b,min(255,b+20)))
    else:
        for _ in range(5):
            x,y=r.rand()*w,r.rand()*H*.5; cc=(255,255,255) if mode=='day' else ((255,170,90) if mode=='fire' else (255,224,190))
            for i in range(4): p.ell(x+i*9-r.rand()*6,y+r.rand()*3,10+r.rand()*8,3+r.rand()*2,cc,150 if mode!='fire' else 60,blur=1.5)
    return p
def moon(p,cx,cy,r,night=None):
    from PIL import ImageChops
    p.ell(cx,cy,r*2.4,r*2.4,(150,170,255),40,blur=r)
    p.put(ImageChops.subtract(p.mask(ell=(cx,cy,r,r)),p.mask(ell=(cx+r*.5,cy-r*.12,r*.88,r*.88))),(250,246,214))

def soft(p,step=44):
    """Sprite translúcido (humo, polvo, niebla): conserva el alfa por niveles"""
    a=np.asarray(p.im.resize((p.w,p.h),Image.BOX)).copy(); a[...,3]=(a[...,3]//step)*step; return a
