"""Construcción en voxels de las 8 salas de la alquería (1 casilla = 8 voxels)."""
import numpy as np
from zx import *
F=3                                   # capa superior del suelo
PLA=(.98,.93,.62); PLW=(1,1,.95); STO=(.78,.74,.60); DRK=(.30,.24,.16); WOOD=(.62,.30,.10); WOODL=(.85,.50,.18)
RED=(.85,.20,.12); WAT=(.10,.85,.95); GRN=(.15,.62,.12); GRNL=(.35,.85,.20); IRON=(.45,.45,.50); BLK=(.02,.02,.02)
CYA=(.15,.80,.85); BLU=(.10,.15,.75); GOLD=(1,.85,.15); CLAY=(.80,.36,.16)

def h2(a,b): return ((a*73856093)^(b*19349663))%997/997.

def floor(v,fn):
    nx,ny,_=v.n; X,Y=np.mgrid[0:nx,0:ny]; ids=fn(v,X,Y)
    for z in range(F+1): v.g[:,:,z]=ids
def slabs(a,b,t=16,j=(.35,.30,.2)):
    def f(v,X,Y):
        A,B,J=v.m(a),v.m(b),v.m(j)
        r=np.where(((X//t)+(Y//t))%2==0,A,B); return np.where((X%t==0)|(Y%t==0),J,r)
    return f
def zellige(a,b,c,t=8):
    def f(v,X,Y):
        A,B,C=v.m(a),v.m(b),v.m(c); x=X%t-t//2+.5; y=Y%t-t//2+.5
        s=np.abs(x)+np.abs(y)<t*.42; d=(np.abs(x)<1.1)|(np.abs(y)<1.1)
        return np.where(s,B,np.where(d,C,A))
    return f

def wall(v,side,hgt,c,c2=None,band=None,th=4,ruin=0,joint=True):
    """side 'x' = muro trasero izquierdo (x=0), 'y' = muro trasero derecho (y=0)"""
    nx,ny,nz=v.n; n=ny if side=='x' else nx
    for t in range(n):
        top=F+1+hgt-(int(ruin*(.5+.5*np.sin(t*.13+1.7))*(1+.5*np.sin(t*.41))+ruin*.35*h2(t//3,7)) if ruin else 0)
        s=np.s_[0:th,t,F+1:top] if side=='x' else np.s_[t,0:th,F+1:top]
        v.g[s]=v.m(c)
        if c2:
            for z in range(F+1,min(top,F+1+12)):
                if side=='x': v.g[0:th,t,z]=v.m(c2)
                else: v.g[t,0:th,z]=v.m(c2)
        if joint:
            J=v.m(tuple(k*.62 for k in c))
            for z in range(F+1,top):
                r=z//6
                if (z%6==0 or (t+r*7)%14==0) and h2(t//5,r)<.42:
                    if side=='x': v.g[0:th,t,z]=J
                    else: v.g[t,0:th,z]=J
        if band:
            B1,B2=band
            for z in range(F+13,F+17):
                k=v.m(B1) if (t+z)%4<2 else v.m(B2)
                if side=='x': v.g[0:th,t,z]=k
                else: v.g[t,0:th,z]=k

def arch(v,side,t0,hw=7,zc=21,r=9,th=4,ring=(RED,PLW),door=None,fill=BLK):
    """Arco de herradura con dovelas alternas"""
    nx,ny,nz=v.n
    def uv(X,Y): return (Y-t0 if side=='x' else X-t0),(X if side=='x' else Y)
    inside=lambda X,Y,Z:(((np.abs(uv(X,Y)[0])<hw)&(Z>F+1)&(Z<F+zc))|((uv(X,Y)[0]**2+(Z-F-zc)**2<r*r)&(Z>F+zc-r*.62)))&(uv(X,Y)[1]<th)
    if ring:
        a,b=v.m(ring[0]),v.m(ring[1])
        for i,c in((0,a),(1,b)):
            def rg(X,Y,Z,i=i):
                d,_=uv(X,Y); zz=Z-F-zc; rr=d*d+zz*zz
                return (rr<(r+4)**2)&(zz>-r*.45)&(np.floor((np.arctan2(zz,d)+9)/(np.pi/11)).astype(int)%2==i)
            nx_,ny_,nz_=v.n
            X,Y,Z=np.meshgrid(np.arange(nx_)+.5,np.arange(ny_)+.5,np.arange(nz_)+.5,indexing='ij',sparse=True)
            M=np.broadcast_to(rg(X,Y,Z)&(uv(X,Y)[1]<th),v.g.shape)&(v.g>0); v.g[M]=c
    v.fn(inside,0)
    back=lambda X,Y,Z: inside(X,Y,Z)&(uv(X,Y)[1]<1)
    v.fn(back,v.m(fill,False,'hueco'))
    if door: v.fn(lambda X,Y,Z: inside(X,Y,Z)&(uv(X,Y)[1]<th-1),door)
    sh=v.m(STO)
    if side=='x': v.g[0:th,int(t0-hw):int(t0+hw),F]=sh
    else: v.g[int(t0-hw):int(t0+hw),0:th,F]=sh

def window(v,side,t0,hw,z0,z1,c,bars=WOOD,th=4,emit=True):
    k=v.m(c,emit,'ventana'); b=v.m(bars)
    for t in range(t0-hw,t0+hw):
        for z in range(z0,z1):
            if z>z1-hw and (t-t0+.5)**2+(z-(z1-hw))**2>hw*hw: continue
            m=b if ((t-t0)%5==0 or (z-z0)%6==0) else k
            if side=='x': v.g[0:th,t,z]=0; v.g[0:2,t,z]=m
            else: v.g[t,0:th,z]=0; v.g[t,0:2,z]=m

def column(v,x,y,z1,c=PLW,r=2.2):
    v.cyl(x,y,r,F+1,z1,c); v.cyl(x,y,r+1.6,F+1,F+4,STO); v.cyl(x,y,r+1.8,z1-3,z1,STO)
def pot(v,x,y,s=1.0,plant=GRNL):
    v.cyl(x,y,4*s,F+1,F+1+6*s,CLAY)
    v.fn(lambda X,Y,Z:((X-x)**2+(Y-y)**2+((Z-F-11*s)*.8)**2<=(6*s)**2)&((np.floor(X)*5+np.floor(Y)*3+np.floor(Z)*7)%4!=0),plant)
def mouth(v,side,t0,hw=9,c=STO):
    """Umbral de salida en los bordes delanteros"""
    nx,ny,_=v.n; k=v.m(c); d=v.m((.5,.45,.3))
    for i in range(8):
        for t in range(t0-hw,t0+hw):
            m=k if (i//2+0)%2==0 else d
            if side=='x+': v.g[nx-1-i,t,F]=m
            else: v.g[t,ny-1-i,F]=m
GLYPH={ # símbolos de los azulejos 9x9
'granada':["...#.#...","....#....","..#####..",".##...##.",".#.#.#.#.",".#..#..#.",".##.#.##.","..#####..","........."],
'luna':   ["...####..","..###....",".###.....",".##......",".##......",".###.....","..###....","...####..","........."],
'olivo':  ["...###...",".#######.","#########",".#######.","...###...","....#....","....#....","...###...","........."],
'estrella':["....#....","....#....",".#.###.#.","..#####..","#########","..#####..",".#.###.#.","....#....","....#...."]}
def tile_wall(v,side,t0,z0,g,ink,pap=PLW,th=4):
    a,b,k=v.m(ink),v.m(pap),v.m(BLU)
    for i in range(13):
        for j in range(13):
            c=k if i in(0,12) or j in(0,12) else (a if 2<=i<11 and 2<=j<11 and GLYPH[g][j-2][i-2]=='#' else b)
            t=t0+(12-i if side=='x' else i); z=z0+12-j
            if side=='x': v.g[0:th,t,z]=c
            else: v.g[t,0:th,z]=c
def tile_floor(v,x0,y0,g,ink,pap=PLW):
    a,b,k=v.m(ink),v.m(pap),v.m(BLU)
    for i in range(13):
        for j in range(13):
            c=k if i in(0,12) or j in(0,12) else (a if 2<=i<11 and 2<=j<11 and GLYPH[g][j-2][i-2]=='#' else b)
            v.g[x0+i,y0+j,F]=c

# ───────────────────────── SALAS ─────────────────────────
def patio():
    v=Vox(104,104,48); floor(v,zellige((.98,.90,.45),CYA,PLW))
    for s in 'xy': wall(v,s,38,PLA,(.2,.75,.8),(BLU,PLW))
    for s in 'xy':
        for t in (28,78): arch(v,s,t)
    # alero de tejas
    for s in 'xy':
        for t in range(104):
            k=v.m(RED if t%4<2 else CLAY)
            for d in range(7):
                z=F+39-d//2
                if s=='x': v.g[d,t,z:z+2]=k
                else: v.g[t,d,z:z+2]=k
    # alberca
    v.box(40,36,F+1,68,72,F+5,PLW); v.box(43,39,F+1,65,69,F+5,0); v.box(43,39,F+1,65,69,F+3,WAT)
    v.paint(lambda X,Y,Z:(Z==F+2)&(X>=43)&(X<65)&(Y>=39)&(Y<69)&((X+2*Y)%11<2),PLW)
    tile_floor(v,48,20,'granada',RED); tile_floor(v,74,47,'luna',BLU); tile_floor(v,48,77,'olivo',GRN); tile_floor(v,22,47,'estrella',RED)
    pot(v,12,12,1.2); pot(v,53,9); pot(v,9,96,1.0); pot(v,96,9,1.0)
    # celosía de madera (escondite), contra el muro izquierdo
    for y in range(44,62):
        for z in range(F+1,F+30):
            if (y+z)%4==0 or (y-z)%4==0 or y in(44,61) or z==F+29: v.g[10:12,y,z]=v.m(WOOD)
    mouth(v,'x+',52)
    return v

def biblioteca():
    v=Vox(104,104,48); floor(v,slabs((.80,.10,.02),(.74,.06,.02),13,(.05,0,0)))
    wall(v,'x',40,(.85,.62,.25),(.5,.22,.08)); wall(v,'y',40,(.85,.62,.25),(.5,.22,.08))
    rng=np.random.RandomState(4)
    def shelf(side,a,b):
        for t in range(a,b):
            for z in range(F+1,F+35):
                lev=(z-F-1)%8
                for d in range(4,11):
                    c=WOOD if (lev==0 or t in(a,b-1) or (t-a)%22==21) else None
                    if c is None:
                        bk=h2(t//2,(z-F-1)//8+side.__hash__()%7)
                        hgt=4+int(bk*4)
                        if lev<=hgt and bk>.12 and d<9: c=[RED,(.95,.8,.3),(.55,.2,.08),(.9,.6,.2)][int(bk*97)%4]
                        elif d<5: c=(.12,.05,.02)
                    if c is not None:
                        if side=='x': v.g[d,t,z]=v.m(c)
                        else: v.g[t,d,z]=v.m(c)
    shelf('x',10,52); shelf('y',8,50)
    window(v,'y',74,9,F+14,F+34,(.45,.95,1.0))
    # mesa de estudio
    v.box(12,62,F+11,30,92,F+13,WOODL)
    for x,y in((13,63),(28,63),(13,90),(28,90)): v.box(x,y,F+1,x+2,y+2,F+11,WOOD)
    v.box(16,66,F+13,22,73,F+16,RED); v.box(17,67,F+16,23,72,F+18,(.95,.8,.3)); 
    # alfombra
    v.paint(lambda X,Y,Z:(Z==F)&(X>44)&(X<84)&(Y>40)&(Y<80),RED)
    v.paint(lambda X,Y,Z:(Z==F)&(X>47)&(X<81)&(Y>43)&(Y<77)&(((X-64)%8<2)|((Y-60)%8<2)),GOLD)
    v.paint(lambda X,Y,Z:(Z==F)&(np.abs(X-64)+np.abs(Y-60)<11),(.5,.08,.05))
    # montón de libros caídos
    for i,(x,y) in enumerate(((36,18),(39,22),(33,24),(60,22))): v.box(x,y,F+1,x+6,y+4,F+3+i%2,[RED,GOLD,WOODL,RED][i])
    mouth(v,'x+',28)
    return v

def aposentos(pared=False):
    v=Vox(104,104,48); floor(v,slabs((.80,.02,.78),(.74,.02,.72),13,(.05,0,.05)))
    wall(v,'x',40,(.95,.55,.45),(.45,.12,.2)); wall(v,'y',40,(.95,.55,.45),(.45,.12,.2))
    for t in range(104):   # artesonado / friso
        for z in range(F+35,F+41):
            c=GOLD if (t+z)%6<2 else (.4,.12,.1)
            v.g[0:5,t,z]=v.m(c); v.g[t,0:5,z]=v.m(c)
    window(v,'y',30,11,F+8,F+32,(.45,.95,1.0))
    # retrato del marqués: marco (el cuadro es un sprite)
    # cama con dosel
    v.box(58,5,F+1,96,30,F+8,WOOD); v.box(59,6,F+8,95,29,F+12,RED); v.box(60,7,F+12,67,28,F+15,PLW)
    v.box(58,4,F+1,60,30,F+20,WOOD)
    for x,y in((58,5),(58,28),(94,5),(94,28)): v.box(x,y,F+1,x+2,y+2,F+33,WOODL)
    v.box(57,4,F+31,97,31,F+34,RED); v.paint(lambda X,Y,Z:(Z>=F+31)&(Z<F+34)&(X>=57)&(X<97)&(Y>=4)&(Y<31)&((X+Y)%6<2),GOLD)
    # escritorio
    v.box(8,84,F+10,22,100,F+12,WOODL)
    for x,y in((8,84),(20,84),(8,98),(20,98)): v.box(x,y,F+1,x+2,y+2,F+10,WOOD)
    v.box(11,87,F+12,15,92,F+14,PLW)
    v.paint(lambda X,Y,Z:(Z==F)&(X>36)&(X<80)&(Y>44)&(Y<74),(.5,.08,.2))
    v.paint(lambda X,Y,Z:(Z==F)&(X>38)&(X<78)&(Y>46)&(Y<72)&((X+Y)%9<2),GOLD)
    if pared:
        v.box(0,44,F+1,4,72,F+32,(.35,.1,.15))
        tile_wall(v,'x',45,F+17,'luna',BLU); tile_wall(v,'x',58,F+17,'granada',RED)
        tile_wall(v,'x',45,F+4,'estrella',RED); tile_wall(v,'x',58,F+4,'olivo',GRN)
    mouth(v,'x+',76)
    return v

def almazara():
    v=Vox(104,104,48); floor(v,slabs((.80,.80,.76),(.76,.76,.72),12,(.05,.05,.05)))
    wall(v,'x',40,(.90,.72,.40),(.55,.35,.15)); wall(v,'y',40,(.90,.72,.40),(.55,.35,.15))
    window(v,'x',84,6,F+20,F+34,(.45,.95,1.0))
    # vigas de madera adosadas
    for t in (4,50,98):
        v.box(0,t,F+1,6,t+4,F+40,WOOD); v.box(t,0,F+1,t+4,6,F+40,WOOD)
    # alfarje: piedra de moler
    v.cyl(34,34,21,F+1,F+6,STO); v.cyl(34,34,18,F+6,F+8,(.5,.45,.3)); v.cyl(34,34,2,F+1,F+34,WOOD)
    v.fn(lambda X,Y,Z:((X-34)**2+(Z-F-17)**2<=10**2)&(Y>38)&(Y<46),(.88,.84,.70))
    v.fn(lambda X,Y,Z:((X-34)**2+(Z-F-17)**2<=3**2)&(Y>34)&(Y<49),WOOD)
    # prensa de viga: dos guías y quintal
    v.box(62,8,F+1,92,26,F+5,STO); v.cyl(77,17,8,F+5,F+7,(.5,.45,.3))
    for x in(62,88): v.box(x,14,F+1,x+4,20,F+36,WOODL)
    v.box(60,13,F+32,94,21,F+38,WOOD)
    for k in range(3): v.cyl(77,17,7,F+7+k*3,F+9+k*3,(.55,.6,.15))
    # tinajas de aceite
    for (x,y,r) in((12,66,6.5),(12,82,6.5),(24,95,6)):
        v.fn(lambda X,Y,Z:((X-x)**2+(Y-y)**2<=(r*np.sin(np.clip((Z-F+2)/20,0,1)*np.pi)**.6)**2)&(Z>F+1)&(Z<F+17),CLAY)
        v.cyl(x,y,3,F+15,F+18,(.6,.22,.08))
    mouth(v,'y+',28)
    return v

def torre():
    N=80; v=Vox(N,N,76,cy=77); 
    for z in range(0,44): # cuerpo de la torre
        for t in range(N):
            c=v.m(STO if not((z%7==0) or (t+(z//7)*9)%18==0) else (.45,.40,.30)); v.g[N-4:N,t,z]=c; v.g[t,N-4:N,z]=c
    k=v.m
    X,Y=np.mgrid[0:N,0:N]; A,B,J=k((.92,.86,.62)),k((.80,.74,.52)),k((.4,.36,.25))
    r=np.where(((X//10)+(Y//10))%2==0,A,B); r=np.where((X%10==0)|(Y%10==0),J,r); 
    R=np.hypot(X-40,Y-40); ang=np.arctan2(Y-40,X-40)
    star=(R<24)&(R>21); r=np.where(star,k(BLU),r)
    r=np.where((R<21)&(np.abs(((ang/(np.pi/4))+.5)%1-.5)<.07),k(GOLD),r)
    v.g[:,:,44]=r
    G=44
    for t in range(N):                       # almenas
        m=(t//10)%2==0
        hb=22 if m else 14; hf=4 if m else 2
        c=k(STO if t%5 else (.45,.40,.30))
        v.g[0:5,t,G+1:G+hb]=c; v.g[t,0:5,G+1:G+hb]=c
        if not 22<=t<42: v.g[t,N-3:N,G+1:G+hf]=c
        v.g[N-3:N,t,G+1:G+hf]=c
    v.G0=G
    v.cyl(40,40,3.2,G+1,G+10,(.95,.15,.1)); v.cyl(40,40,5,G+1,G+3,STO); v.cyl(40,40,4.6,G+9,G+11,(.95,.15,.1))
    for i in range(10): v.g[22:42,N-1-i,G]=k((.05,.05,.05) if i%4<2 else PLW)
    # hito con hornacina (muro x)
    v.box(0,30,G+1,10,52,G+30,(.92,.86,.62)); v.box(0,29,G+27,11,53,G+31,RED)
    return v
def torre_pos(): return 44

def jardin(losa=True):
    v=Vox(104,104,48)
    def gf(v,X,Y):
        a,b,c=v.m((.02,.80,.02)),v.m((.02,.74,.02)),v.m((.82,.80,.05))
        n=(np.sin(X*.21+Y*.13)+np.sin(Y*.27-X*.09)+np.sin(X*.7)*np.sin(Y*.6)*.8)
        r=np.where(n>.5,b,a); p=np.abs(Y-28-6*np.sin(X*.07))<6; p|=(np.abs(X-76-3*np.sin(Y*.1))<6)&(Y<40)
        return np.where(p,c,r)
    floor(v,gf)
    wall(v,'x',26,PLA,None,None,ruin=9); wall(v,'y',34,STO,None,None,ruin=6)
    arch(v,'x',28,zc=15,r=8,hw=6)
    # fuente de cinco caños en el muro derecho
    v.box(20,0,F+1,54,6,F+25,PLW); v.box(18,0,F+23,56,7,F+27,RED)
    for i in range(5):
        x=24+i*6; v.box(x,6,F+13,x+3,8,F+16,IRON)
    v.box(18,6,F+1,56,20,F+7,STO); v.box(21,8,F+1,53,17,F+7,0); v.box(21,8,F+1,53,17,F+5,WAT)
    v.paint(lambda X,Y,Z:(Y<6)&(X>=20)&(X<54)&(Z>=F+17)&(Z<F+22)&((X+Z)%4<2),CYA)
    # mezquita arruinada: portada con arco
    v.box(62,0,F+1,92,8,F+38,(.95,.88,.60)); v.box(60,0,F+36,94,9,F+40,RED)
    arch(v,'y',77,hw=8,zc=19,r=10,th=8)
    # pozo seco
    v.cyl(34,74,10,F+1,F+9,STO); v.cyl(34,74,7,F+1,F+9,0); v.cyl(34,74,7,F-1,F+1,BLK)
    v.paint(lambda X,Y,Z:((X-34)**2+(Y-74)**2<=100)&(Z>F)&(Z<F+9)&((Z-F)%4==0),(.45,.4,.3))
    for y in(65,82): v.box(33,y,F+1,36,y+2,F+26,WOOD)
    v.box(33,64,F+24,36,85,F+27,WOODL); v.cyl(34.5,74,3,F+21,F+24,IRON)
    # olivo hueco
    x,y=84,80
    v.fn(lambda X,Y,Z:((X-x+np.sin(Z*.3)*1.5)**2+(Y-y)**2<=(5.5-.10*(Z-F))**2)&(Z>F+1)&(Z<F+20),WOOD)
    v.fn(lambda X,Y,Z:((X-x)**2+(Y-y)**2<=12)&(Z>F+2)&(Z<F+13)&(X+Y>x+y-1),0)
    for dx,dy,dz,r in((-8,0,26,9),(6,-6,28,9),(2,8,25,9),(0,0,33,9)):
        v.fn(lambda X,Y,Z:((X-x-dx)**2+(Y-y-dy)**2+((Z-F-dz)*1.3)**2<=r*r)&((np.floor(X)*5+np.floor(Y)*3+np.floor(Z)*7)%5!=0),(.03,.42,.03))
    # maleza
    rng=np.random.RandomState(9)
    for _ in range(60):
        a,b=rng.randint(6,100,2)
        if abs(b-28)<13 or (abs(a-76)<13 and b<48) or (a-34)**2+(b-74)**2<300 or (b<26) : continue
        v.box(a,b,F+1,a+1,b+1,F+2+rng.randint(1,4),GRNL)
    return v

def pozo():
    N=80; v=Vox(N,N,64,cy=H-4-N)
    X,Y=np.mgrid[0:N,0:N]; R=np.hypot(X-40,Y-40)
    f=np.where((X//9+Y//9)%2==0,v.m((.04,.04,.80)),v.m((.04,.04,.74))); f=np.where(h2(X//3,Y//3)<.15,v.m((.02,.02,.2)),f)
    for z in range(F+1): v.g[:,:,z]=np.where(R<39,f,0)
    for z in range(F+1,60):
        ring=(R<40)&(R>35)&(X+Y<74)
        ang=(np.arctan2(Y-40,X-40)*40).astype(int); row=z//6
        c=np.where((z%6==0)|((ang+row*6)%12==0),v.m((.04,0,.05)),np.where(h2(ang//12,row)<.3,v.m((.55,.02,.6)),v.m((.84,.02,.86))))
        v.g[:,:,z]=np.where(ring,c,v.g[:,:,z])
    v.box(26,24,F+1,28,26,60,GOLD)         # soga
    v.box(44,14,F+1,52,18,F+3,(.8,.8,.9)); 
    return v

def cripta(abierto=False):
    v=Vox(104,104,48); floor(v,slabs((.03,.03,.82),(.03,.03,.76),13,(0,0,.08)))
    wall(v,'x',40,(.84,.04,.86),(.4,.02,.45)); wall(v,'y',40,(.84,.04,.86),(.4,.02,.45))
    for t in(20,52,84): arch(v,'x',t,hw=8,zc=20,r=10,ring=((1,1,1),(.45,.02,.5)),fill=(0,0,.05))
    for t in(52,86): arch(v,'y',t,hw=8,zc=20,r=10,ring=((1,1,1),(.45,.02,.5)),fill=(0,0,.05))
    arch(v,'y',18,hw=7,zc=20,r=9,ring=((1,1,1),(.45,.02,.5)),fill=BLK)
    for t in(36,68): column(v,9,t,F+40,(.7,.7,1)); 
    for t in(36,69): column(v,t,9,F+40,(.7,.7,1))
    # estrado y sarcófago
    v.box(30,34,F+1,80,66,F+3,(.5,.5,.95)); v.box(38,41,F+3,72,59,F+13,(.85,.85,1))
    v.paint(lambda X,Y,Z:(Z>F+4)&(Z<F+11)&(Y==58)&(X>=38)&(X<72)&((X-38)%8<2),(.9,.3,.9))
    v.paint(lambda X,Y,Z:(Z>F+4)&(Z<F+11)&(X==71)&(Y>=41)&(Y<59)&((Y-41)%6<2),(.9,.3,.9))
    if abierto:
        v.box(41,44,F+6,69,56,F+13,0); v.box(41,44,F+5,69,56,F+6,BLK)
        v.box(40,34,F+3,74,39,F+16,(.7,.7,1))
    else:
        v.box(36,39,F+13,74,61,F+16,(.95,.95,1)); v.box(44,47,F+16,66,53,F+18,(.6,.6,.95))
    # candelabros
    for x,y in((26,84),(88,30)):
        v.cyl(x,y,1.2,F+1,F+18,GOLD); v.cyl(x,y,3.5,F+1,F+3,GOLD); v.cyl(x,y,3,F+17,F+19,GOLD)
    return v
