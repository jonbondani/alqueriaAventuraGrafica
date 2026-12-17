"""Los ocho escenarios, pintados en vista lateral con fuga central (400x225 nativos)."""
import math, random
from paint import *
BX0,BX1,BY0,BY1=44,356,22,150
WALK=[(52,160),(348,160),(388,218),(12,218)]
LDOOR=[(8,210),(8,86),(30,90),(30,172)]; RDOOR=[(400-x,y) for x,y in LDOOR]
def M(**k):
    k.setdefault('walk',WALK); k.setdefault('holes',[]); k.setdefault('zonas',{}); k.setdefault('puertas',{}); k.setdefault('sprites',{}); return k
def ldoor(to): return {to:dict(rect=(8,86,30,210),at=(32,192))}
def rdoor(to): return {to:dict(rect=(370,86,392,210),at=(368,192))}
def bdoor(to,cx): return {to:dict(rect=(cx-15,82,cx+15,150),at=(cx,162))}
def shell(p,w0,w1,side,ceil,seed=0,tex=10):
    p.poly([(0,0),(400,0),(BX1,BY0),(BX0,BY0)],ceil); p.grad(R(BX0,BY0,BX1,BY1),w0,w1)
    L=[(0,0),(BX0,BY0),(BX0,BY1),(0,225)]; Rr=[(400-x,y) for x,y in L]
    p.grad(L,mix(side,(0,0,0),.25),side,horizontal=True); p.grad(Rr,side,mix(side,(0,0,0),.25),horizontal=True)
    p.noise(R(0,0,400,BY1+76),tex,1,seed); p.lines([[(BX0,BY0),(BX0,BY1)],[(BX1,BY0),(BX1,BY1)],[(BX0,BY0),(BX1,BY0)]],(0,0,0),.8,70)
def contact(p,a=80): p.poly([(BX0,BY1-1),(BX1,BY1-1),(BX1+4,BY1+7),(BX0-4,BY1+7)],(0,0,0),a,blur=2.5)
def sidedoor(p,left,frame,inside,glow=None):
    f=lambda q:q if left else [(400-x,y) for x,y in q]
    p.poly(f([(5,214),(5,81),(33,86),(33,170)]),frame); p.poly(f(LDOOR),inside)
    if glow: p.grad(f(LDOOR),glow,mix(glow,inside,.6),a=200)
def window(p,x0,y0,x1,y1,light,frame=(84,52,30),lattice=True,arched=True):
    pts=arch((x0+x1)/2,y1,x1-x0,y1-y0,1.0) if arched else R(x0,y0,x1,y1)
    p.poly(arch((x0+x1)/2,y1+2,x1-x0+5,y1-y0+4,1.0) if arched else R(x0-2,y0-2,x1+2,y1+2),frame); p.grad(pts,light,mix(light,(255,255,255),.35))
    if lattice:
        g=[]; n=int((x1-x0)/4)
        for i in range(-n*3,n*3): g+=[[(x0+i*4,y0),(x0+i*4+(y1-y0),y1)],[(x0+i*4,y1),(x0+i*4+(y1-y0),y0)]]
        m=p.mask(pts); lm=Image.new('L',p.im.size,0); d=ImageDraw.Draw(lm)
        for s in g: d.line(p.K(s),fill=255,width=3)
        from PIL import ImageChops; p.put(ImageChops.multiply(m,lm),frame)
def pot(p,x,y,s=1,flowers=(214,50,60)):
    r=random.Random(int(x)); p.ell(x,y+1,7*s,1.8*s,(0,0,0),70,blur=1)
    p.poly([(x-5*s,y-9*s),(x+5*s,y-9*s),(x+3.6*s,y),(x-3.6*s,y)],(186,96,56)); p.rect(x-5.6*s,y-10.4*s,x+5.6*s,y-8.6*s,(206,116,70))
    for _ in range(9):
        dx,dy=r.uniform(-7,7)*s,r.uniform(-17,-9)*s; p.ell(x+dx,y+dy,3.4*s,2.6*s,(52+r.randint(0,30),120+r.randint(0,40),50))
    for _ in range(5): p.ell(x+r.uniform(-6,6)*s,y+r.uniform(-17,-11)*s,1.2*s,1.2*s,flowers)
def books(p,x0,y0,x1,y1,rows,seed):
    r=random.Random(seed); cols=[(150,40,36),(40,80,120),(60,110,70),(190,150,60),(110,60,110),(170,100,50),(90,50,30),(200,190,160)]
    p.rect(x0-3,y0-3,x1+3,y1,(96,58,30)); p.rect(x0,y0,x1,y1,(40,24,16)); h=(y1-y0)/rows
    for k in range(rows):
        yb=y0+(k+1)*h-1.6; x=x0+1
        while x<x1-2:
            w=r.uniform(1.8,3.6); bh=h*r.uniform(.55,.84)
            if r.random()<.1: x+=w*1.5; continue
            c=r.choice(cols); c=tuple(max(0,v-r.randint(0,30)) for v in c); p.rect(x,yb-bh,min(x1-1,x+w),yb,c)
            if r.random()<.4: p.rect(x,yb-bh*.7,min(x1-1,x+w),yb-bh*.62,(220,190,100))
            x+=w+.3
        p.rect(x0-3,yb,x1+3,yb+1.8,(120,74,40))
def tree_cypress(p,x,y,h): p.grad([(x,y-h),(x+5,y-h*.5),(x+4,y),(x-4,y),(x-5,y-h*.5)],(30,70,46),(18,46,34)); p.noise([(x-5,y-h),(x+5,y-h),(x+5,y),(x-5,y)],12,1,int(x))

def patio(night=False):
    p=P(400,225); r=random.Random(1)
    for x,h in((66,44),(84,36),(318,40),(336,48)): tree_cypress(p,x,50,h)
    p.grad(R(178,8,226,60),(222,198,156),(180,150,112),horizontal=True); p.bricks(178,8,226,60,9,5,(120,94,70),80)
    for x in range(178,226,12): p.rect(x,2,x+7,9,(206,182,142))
    p.rect(198,26,205,40,(30,22,26))
    p.grad(R(BX0,48,BX1,BY1),(246,238,216),(224,206,174)); p.noise(R(BX0,48,BX1,BY1),8,2,3)
    for side in(0,1):
        f=lambda q:q if side==0 else [(400-x,y) for x,y in q]
        p.grad(f([(0,18),(BX0,44),(BX0,BY1),(0,225)]),(214,196,160),(232,216,184),horizontal=True); p.poly(f([(0,10),(BX0+2,38),(BX0+2,47),(0,22)]),(186,84,52))
    p.rect(BX0,38,BX1,48,(196,92,56))
    for x in range(BX0,BX1,5): p.ell(x+2.5,48,2.6,2.2,(170,70,44))
    p.rect(BX0,48,BX1,56,(0,0,0),60,blur=2)
    p.rect(BX0,126,BX1,BY1,(44,92,158)); g=[]
    for x in range(BX0-30,BX1,6): g+=[[(x,126),(x+24,150)],[(x+24,126),(x,150)]]
    p.lines(g,(232,228,214),.6,200); p.rect(BX0,124.6,BX1,126.4,(226,178,60)); p.rect(BX0,148.6,BX1,150,(30,60,110))
    for cx in(110,200,290):
        p.grad(arch(cx,150,34,74),(14,12,20),(58,42,34)); voussoirs(p,cx,150,34,74)
        for i in range(4): p.rect(cx-14+i*2,150-4-i*3.2,cx+14-i*2,150-i*3.2,(70+i*10,54+i*8,44+i*6))
    window(p,146,78,164,106,(30,22,20)); window(p,236,78,254,106,(30,22,20))
    sidedoor(p,True,(120,70,40),(24,16,14)); sidedoor(p,False,(206,188,150),(60,120,60),glow=(140,200,120))
    floor(p,150,225,BX0,BX1,-14,414,12,5,(202,122,78),(184,104,64),(120,64,40),1)
    for x in(64,155,245,338): pot(p,x,159,1.45)
    p.poly([(BX0,150),(140,150),(70,225),(0,225)],(60,30,40),70,blur=4); contact(p,60)
    p.poly([(132,204),(268,204),(272,214),(128,214)],(0,0,0),70,blur=2)
    p.poly([(146,176),(254,176),(266,202),(134,202)],(238,230,210)); p.grad([(152,179),(248,179),(258,198),(142,198)],(96,196,208),(40,120,170))
    p.lines([[(160+i*18,183+i%3*4),(172+i*18,183+i%3*4)] for i in range(5)],(255,255,255),.6,150)
    p.rect(134,202,266,209,(196,184,156)); p.lines([[(134+i*6,202),(134+i*6,209)] for i in range(23)],(44,92,158),.6,160)
    T={'granada':(80,170),'luna':(320,170),'olivo':(66,206),'estrella':(334,206)}
    for n,(cx,cy) in T.items():
        p.poly([(cx-12,cy-4.6),(cx+12,cy-4.6),(cx+14,cy+4.6),(cx-14,cy+4.6)],(40,80,150)); p.poly([(cx-10.6,cy-3.8),(cx+10.6,cy-3.8),(cx+12.2,cy+3.8),(cx-12.2,cy+3.8)],TILE); glyph(p,n,cx,cy,5,2.9)
    if night: p.grade((.34,.44,.80),(4,6,22)); p.poly([(120,150),(300,150),(360,225),(90,225)],(150,180,255),34,blur=6)
    z={'alberca':dict(rect=(136,177,264,208),at=(200,214)),'celosia':dict(rect=(146,78,164,106),at=(155,162))}
    for n,(cx,cy) in T.items(): z['az_'+n]=dict(rect=(cx-12,cy-5,cx+12,cy+5),at=(cx,cy))
    d={}; d.update(ldoor('biblioteca')); d.update(bdoor('aposentos',110)); d.update(bdoor('torre',200)); d.update(bdoor('almazara',290)); d.update(rdoor('jardin'))
    return p,M(sky='night' if night else 'day',holes=[[(130,172),(270,172),(274,212),(126,212)]],zonas=z,puertas=d,centro=(155,172),inicio=(200,216))

def biblioteca(night=False):
    p=P(400,225); shell(p,(198,150,92),(150,104,62),(128,88,52),(70,46,30),2)
    p.rect(BX0,118,BX1,BY1,(110,68,38)); p.lines([[(x,118),(x,150)] for x in range(BX0,BX1,13)],(70,40,22),.6,150); p.rect(BX0,116.6,BX1,118.6,(150,96,52))
    books(p,62,40,172,150,5,5); books(p,202,40,288,150,5,9)
    window(p,304,46,340,104,(40,60,120) if night else (170,214,240)); 
    p.rect(296,126,352,130,(140,88,46)); p.rect(299,130,303,150,(104,62,32)); p.rect(345,130,349,150,(104,62,32)); p.rect(300,130,348,134,(90,54,28))
    p.rect(330,122,342,126,(150,40,36)); p.rect(332,119.4,344,122,(60,100,70))
    floor(p,150,225,BX0,BX1,-20,420,10,5,(150,92,52),(134,80,44),(84,48,26),4)
    p.poly([(120,176),(290,176),(310,214),(100,214)],(140,36,40)); p.poly([(128,180),(282,180),(298,210),(112,210)],(176,60,50))
    p.lines([[(128+i*14,180),(112+i*16.9,210)] for i in range(1,11)],(226,186,90),.6,170); p.poly([(190,188),(220,188),(226,202),(184,202)],(226,186,90))
    for i,(x,y,c) in enumerate(((98,157,(150,40,36)),(110,159,(40,80,120)),(104,154,(190,150,60)),(120,156,(110,60,110)))): p.poly([(x,y-2),(x+11,y-2.6+i%2),(x+12,y+1),(x+1,y+1.6)],c); p.line([(x+1,y+1.2),(x+12,y+.6)],(230,220,190),.6)
    sidedoor(p,False,(104,62,32),(210,170,110) if not night else (20,30,70),glow=None if night else (250,226,170)); contact(p)
    if night:
        p.grade((.30,.36,.66),(4,4,16)); p.poly([(308,60),(336,60),(250,225),(150,225)],(150,180,255),46,blur=5); window(p,304,46,340,104,(60,80,150))
    else: p.poly([(308,60),(336,60),(280,225),(170,225)],(255,236,170),50,blur=5)
    z={'estanteria1':dict(rect=(60,38,174,150),at=(140,163)),'estanteria2':dict(rect=(200,38,290,150),at=(245,163)),'ventana':dict(rect=(304,46,340,104),at=(322,165)),'mesa':dict(rect=(296,118,352,150),at=(312,165)),'libros':dict(rect=(96,150,134,162),at=(116,166))}
    s={'candil':(312,126,(312,165)),'plano':(238,176,(236,184)),'cofre':(186,157,(186,166))}
    return p,M(zonas=z,puertas=rdoor('patio'),sprites=s,centro=(200,190))

AZ={'luna':(206,74),'granada':(228,74),'estrella':(206,96),'olivo':(228,96)}
def aposentos(night=False):
    p=P(400,225); shell(p,(120,44,70),(84,28,52),(70,24,44),(40,16,28),3)
    g=[]
    for x in range(BX0-110,BX1,10): g+=[[(x,BY0),(x+96,118)],[(x+96,BY0),(x,118)]]
    m=p.mask(R(BX0,BY0,BX1,118)); lm=Image.new('L',p.im.size,0); d=ImageDraw.Draw(lm)
    for sg in g: d.line(p.K(sg),fill=255,width=2)
    from PIL import ImageChops; p.put(ImageChops.multiply(m,lm),(190,120,90),70)
    p.rect(BX0,26,BX1,34,(60,24,30)); p.lines([[(x,26),(x+4,34)] for x in range(BX0,BX1,6)],(214,170,70),.8,220)
    p.rect(BX0,118,BX1,BY1,(92,52,30)); p.lines([[(x,118),(x,150)] for x in range(BX0,BX1,16)],(56,30,18),.6,160); p.rect(BX0,116.6,BX1,118.8,(140,90,46))
    window(p,58,48,90,108,(30,44,110) if night else (176,214,236),lattice=False); p.lines([[(74,48),(74,108)],[(58,80),(90,80)]],(84,52,30),1.4)
    p.rect(56,128,104,132,(134,84,44)); p.rect(59,132,63,150,(96,58,30)); p.rect(97,132,101,150,(96,58,30)); p.rect(66,124,74,128,(230,224,200)); p.rect(88,121,92,128,(40,40,60)); p.line([(90,121),(96,112)],(240,240,240),.8)
    p.rect(130,62,150,66,(60,24,30),120)   # sombra de la alcayata
    # cama con dosel
    p.rect(266,58,352,66,(150,36,44)); p.lines([[(x,66),(x+3,72),(x+6,66)] for x in range(266,350,6)],(214,170,70),.8,230)
    for x in(268,348): p.rect(x-1.6,66,x+1.6,150,(110,66,34))
    p.grad(R(270,66,290,128),(150,36,44),(100,22,34)); p.rect(272,96,348,128,(96,56,30)); p.grad(R(270,124,350,150),(176,46,52),(120,28,40)); p.rect(274,116,300,126,(240,232,214)); p.lines([[(270,136),(350,136)]],(214,170,70),.8,200)
    floor(p,150,225,BX0,BX1,-20,420,10,5,(136,84,50),(120,72,42),(70,40,24),6)
    p.poly([(140,180),(300,180),(318,212),(122,212)],(96,30,60)); p.poly([(148,184),(292,184),(306,208),(134,208)],(130,48,84)); p.lines([[(148+i*18,184),(134+i*21.5,208)] for i in range(1,8)],(214,170,70),.6,150)
    sidedoor(p,True,(96,58,30),(206,188,150) if not night else (16,24,60),glow=None if night else (250,236,200)); contact(p)
    if night:
        p.grade((.30,.36,.70),(4,4,18)); window(p,58,48,90,108,(70,92,170),lattice=False); moon(p,80,64,5); p.lines([[(74,48),(74,108)],[(58,80),(90,80)]],(30,22,30),1.4)
        p.poly([(60,52),(88,52),(250,70),(250,122),(196,122),(196,70)],(160,190,255),40,blur=4)
        for n,(x,y) in AZ.items():
            p.rect(x,y,x+20,y+20,(40,80,150)); p.rect(x+1.4,y+1.4,x+18.6,y+18.6,TILE); glyph(p,n,x+10,y+10,7)
        p.ell(226,95,34,30,(170,200,255),26,blur=8)
    z={'ventana':dict(rect=(56,46,92,110),at=(76,164)),'escritorio':dict(rect=(56,118,104,150),at=(86,164)),'cama':dict(rect=(264,58,352,150),at=(306,166)),'pared':dict(rect=(200,70,252,120),at=(226,163))}
    for n,(x,y) in AZ.items(): z['az_'+n]=dict(rect=(x+1,y+1,x+19,y+19),at=(226,163))
    s={'retrato':(140,112,(142,163)),'retrato_suelo':(150,160,(166,166)),'llave':(140,92,(142,163)),'hueco':(227,118,(226,163)),'pacto':(227,110,(226,163))}
    return p,M(zonas=z,puertas=ldoor('patio'),sprites=s,centro=(190,192))

def almazara(night=False):
    p=P(400,225); shell(p,(196,170,130),(150,124,92),(124,100,74),(62,44,30),4,14); p.bricks(BX0,BY0,BX1,BY1,22,9,(96,74,52),50)
    for i in range(9):
        x=i*50; p.poly([(x,0),(x+12,0),(200+(x+12-200)*.78,BY0),(200+(x-200)*.78,BY0)],(92,58,32))
    window(p,206,40,226,58,(40,60,120) if night else (176,214,236),lattice=False,arched=False)
    # tinajas
    for x,y,rx,ry in((70,128,11,20),(94,130,12,20),(116,133,9.6,17)):
        p.ell(x,y+ry,rx,2.4,(0,0,0),90,blur=1); p.grad(None,(214,128,76),(120,60,36),horizontal=True,ell=(x,y,rx,ry)); p.rect(x-rx*.42,y-ry-3,x+rx*.42,y-ry+3,(150,80,48)); p.ell(x,y-ry-3,rx*.55,1.6,(96,48,30)); p.ell(x-rx*.4,y-ry*.3,1.6,5,(244,180,130),120)
    p.line([(140,82),(140,90)],(60,60,66),1.4); p.line([(140,82),(144,82)],(60,60,66),1.4)
    # molino
    p.rect(203,58,207,118,(104,66,36)); p.ell(205,150,40,7,(0,0,0),80,blur=2)
    p.grad(R(167,138,243,151),(180,170,150),(120,110,96)); p.ell(205,151,38,5,(120,110,96)); p.ell(205,138,38,7,(206,196,172)); p.ell(205,138,31,5.2,(150,138,116))
    p.rect(176,110,238,114,(124,80,44)); p.grad(None,(226,218,198),(150,142,124),ell=(205,120,15,19)); p.ell(205,120,3.2,4,(96,60,34)); p.ell(199,112,4,8,(246,240,224),90)
    # prensa
    for x in(276,340): p.grad(R(x,48,x+8,150),(150,96,52),(104,62,32),horizontal=True)
    p.grad(R(268,54,356,67),(140,88,46),(100,60,30)); p.lines([[(268,60),(356,60)]],(70,40,22),.6,150)
    for k in range(5): p.ell(312,146-k*5,19-k*.4,3.6,(206,176,96) if k%2 else (176,146,76))
    p.rect(292,116,332,122,(124,80,44)); p.ell(312,150,24,4,(120,110,96))
    floor(p,150,225,BX0,BX1,-20,420,9,5,(170,156,132),(154,140,118),(96,84,66),7)
    p.ell(150,200,30,6,(110,96,60),70,blur=3)
    sidedoor(p,True,(104,62,32),(206,188,150) if not night else (16,24,60),glow=None if night else (250,236,200)); contact(p)
    if night: p.grade((.30,.38,.68),(4,4,16)); p.poly([(207,44),(225,44),(170,225),(60,225)],(150,180,255),44,blur=5)
    else: p.poly([(207,44),(225,44),(190,225),(80,225)],(255,240,190),44,blur=5)
    z={'tinajas':dict(rect=(58,104,126,152),at=(96,163)),'molino':dict(rect=(166,58,244,152),at=(205,164)),'prensa':dict(rect=(268,48,356,152),at=(312,164)),'ventana':dict(rect=(204,38,228,60),at=(160,170))}
    s={'cuerda':(141,112,(141,163)),'palanca':(258,153,(254,164)),'engranaje_puesto':(280,104,(300,164)),'husillo_puesto':(312,117,(312,164))}
    return p,M(zonas=z,puertas=ldoor('patio'),sprites=s,centro=(200,190))

def torre(night=False):
    p=P(400,225)
    p.grad(R(0,74,400,84),(70,130,190),(110,170,200)); p.poly([(0,96),(60,80),(130,90),(210,78),(300,92),(400,80),(400,130),(0,130)],(120,150,104))
    p.poly([(0,112),(90,98),(180,108),(280,96),(400,108),(400,130),(0,130)],(96,128,70)); r=random.Random(5)
    for _ in range(90):
        x,y=r.uniform(0,400),r.uniform(100,126); p.ell(x,y,1.6,1,(60,96,50))
    p.grad(R(0,112,400,BY1),(206,190,158),(170,152,122))
    for x in range(-10,400,52): p.grad(R(x,92,x+27,113),(214,198,166),(190,172,140))
    p.bricks(0,92,400,BY1,18,7,(120,100,76),70); 
    for x in range(-10,400,52): p.rect(x+27,91,x+52,112,(0,0,0),0)
    # garita de la escalera (izquierda) con hornacina
    p.grad(R(38,52,94,BY1),(222,206,172),(184,164,130)); p.bricks(38,52,94,BY1,14,7,(120,100,76),60); p.poly([(32,54),(66,40),(100,54)],(186,84,52)); p.lines([[(36+i*6,54),(66,41)] for i in range(11)],(130,52,34),.5,140)
    p.poly(arch(66,130,22,36,1.0),(22,16,20)); p.rect(53,130,79,133,(150,130,100))
    # pedestal
    p.ell(200,152,12,2.6,(0,0,0),80,blur=1); p.rect(192,148,208,152,(160,140,110)); p.grad(R(195,130,205,148),(226,214,190),(170,150,120),horizontal=True); p.rect(191,127,209,131,(196,60,44)); p.ell(200,127,5,1.3,(60,40,30))
    floor(p,150,225,0,400,-60,460,11,5,(196,182,154),(180,166,138),(116,100,78),8)
    p.poly([(400,56),(364,70),(364,BY1),(400,225)],(176,158,126)); p.bricks(364,60,400,225,12,7,(110,92,70),60); sidedoor(p,False,(120,100,76),(26,18,18)); p.lines([[(372,150+i*6),(392,170+i*7)] for i in range(6)],(90,74,56),.8,200)
    cx,cy=200,188; m=p.mask(ell=(cx,cy,64,18)); m2=p.mask(ell=(cx,cy,60,16.4)); from PIL import ImageChops; p.put(ImageChops.subtract(m,m2),(44,84,160))
    for i in range(8):
        a=i*math.pi/4; b=a+math.pi/8; c=a-math.pi/8
        p.poly([(cx+54*math.cos(a),cy+14.6*math.sin(a)),(cx+20*math.cos(b),cy+5.4*math.sin(b)),(cx,cy),(cx+20*math.cos(c),cy+5.4*math.sin(c))],(214,160,50) if i%2 else (190,70,48),220)
    p.ell(cx,cy,7,2,(236,226,200)); p.poly([(0,150),(400,150),(400,157),(0,157)],(0,0,0),60,blur=2.5)
    if night: p.grade((.30,.40,.78),(4,6,22)); p.ell(200,188,90,24,(150,180,255),30,blur=8)
    z={'horizonte':dict(rect=(100,40,362,90),at=(250,163)),'hito':dict(rect=(38,40,94,150),at=(70,163)),'estrella':dict(rect=(140,172,260,204),at=(200,208)),'pedestal':dict(rect=(190,126,210,153),at=(200,162))}
    s={'engranaje':(66,130,(70,163)),'astrolabio':(200,127,(200,162))}
    return p,M(sky='night' if night else 'day',walk=[(8,160),(360,160),(388,218),(8,218)],zonas=z,puertas=rdoor('patio'),sprites=s,centro=(240,170),moon=(300,40,13))

def jardin(night=False):
    p=P(400,225); r=random.Random(7)
    p.poly([(0,110),(80,84),(170,100),(250,82),(400,100),(400,150),(0,150)],(110,140,96))
    p.grad([(44,150),(44,72),(60,62),(80,70),(100,58),(168,58),(182,68),(204,64),(218,80),(246,74),(250,150)],(240,228,196),(206,186,150)); p.noise(R(44,56,250,150),10,2,2)
    p.bricks(44,100,250,150,20,8,(150,128,96),40); p.grad(R(344,74,400,150),(232,218,186),(200,180,146))
    # fuente de cinco caños
    p.rect(74,68,166,134,(44,92,158)); p.rect(78,72,162,132,(244,238,220)); p.poly([(70,68),(120,56),(170,68)],(186,84,52))
    g=[]
    for x in range(78,162,7): g+=[[(x,72),(x,100)]]
    p.lines(g+[[(78,79+i*7),(162,79+i*7)] for i in range(3)],(44,92,158),.6,150)
    for i in range(5): p.ell(92+i*14,108,2.6,2.6,(150,110,50)); p.ell(92+i*14,108,1.2,1.2,(40,30,20))
    p.grad(R(70,134,170,152),(206,196,172),(150,138,116)); p.ell(120,134,49,4.4,(220,210,188)); p.ell(120,134.6,45,3.2,(80,170,200))
    # mezquita
    p.grad(R(246,26,344,150),(250,238,204),(214,194,156)); p.noise(R(246,26,344,150),8,2,9); p.rect(242,20,348,30,(186,84,52))
    for x in range(242,348,5): p.ell(x+2.5,30,2.6,2,(160,66,42))
    for cx in(262,295,328): p.poly(arch(cx,62,14,22),(226,208,170)); voussoirs(p,cx,62,14,22,2.4,n=9)
    p.grad(arch(295,150,42,76),(12,10,18),(44,34,40)); voussoirs(p,295,150,42,76,6)
    for i in range(5): p.rect(278+i*1.5,150-3-i*3,312-i*1.5,150-i*3,(60-i*8,50-i*7,56-i*7))
    # suelo
    p.grad(R(0,150,400,225),(104,150,66),(70,112,46)); p.noise(R(0,150,400,225),20,1,11)
    p.poly([(0,196),(60,182),(180,168),(270,156),(320,156),(250,178),(90,204),(0,225)],(196,166,116),230,blur=2); p.noise([(0,196),(60,182),(180,168),(270,156),(320,156),(250,178),(90,204),(0,225)],12,1,12)
    for _ in range(46):
        x,y=r.uniform(0,400),r.uniform(156,224); p.line([(x,y),(x+r.uniform(-1.5,1.5),y-r.uniform(2,5))],(60+r.randint(0,40),130,50),.7)
    for _ in range(14):
        x,y=r.uniform(0,400),r.uniform(160,222); p.ell(x,y,1,1,r.choice([(240,220,80),(230,90,90),(250,250,250)]))
    p.poly([(0,34),(BX0,58),(BX0,BY1),(0,225)],(214,196,160)); p.poly([(0,26),(BX0+2,50),(BX0+2,59),(0,36)],(186,84,52)); sidedoor(p,True,(150,130,100),(170,96,60),glow=(226,150,96))
    # olivo
    p.ell(372,152,22,4,(0,0,0),80,blur=2); p.poly([(362,152),(366,128),(360,108),(370,92),(378,108),(376,128),(384,152)],(104,76,50)); p.line([(368,150),(370,112)],(64,44,30),1.2); p.ell(371,124,3,5,(40,26,20))
    for _ in range(40):
        a=r.uniform(0,6.28); d=r.uniform(0,1); x,y=372+34*d*math.cos(a),74+26*d*math.sin(a); c=r.choice([(96,128,84),(120,150,100),(74,104,70),(140,166,120)]); p.ell(x,y,7,5,c)
    p.poly([(44,150),(400,150),(400,157),(44,157)],(0,0,0),60,blur=2.5)
    if night: p.grade((.30,.42,.78),(4,6,22)); p.poly([(100,150),(330,150),(380,225),(60,225)],(150,180,255),30,blur=6)
    z={'fuente':dict(rect=(70,56,170,152),at=(120,163)),'pozo':dict(rect=(96,158,146,200),at=(160,198)),'olivo':dict(rect=(340,48,400,154),at=(352,166)),'mezquita':dict(rect=(246,20,344,70),at=(295,164))}
    s={'losa':(295,151,(295,164)),'soga':(121,198.6,(160,198)),'pozo_brocal':(121,198),'agua':(120,134)}
    d=ldoor('patio'); d.update({'cripta':dict(rect=(280,84,310,150),at=(295,162))})
    return p,M(sky='night' if night else 'day',holes=[[(92,186),(150,186),(152,202),(90,202)]],zonas=z,puertas=d,sprites=s,centro=(210,190),moon=(210,34,12))

def pozo():
    p=P(400,225,bg=(0,0,0)); r=random.Random(3)
    p.grad(R(96,0,200,190),(20,16,36),(96,84,128),horizontal=True); p.grad(R(200,0,304,190),(96,84,128),(20,16,36),horizontal=True)
    g=[]
    for k,y in enumerate(range(0,190,11)):
        g.append([(96,y),(304,y)])
        for i in range(9): x=200+104*math.sin((i-4+(k%2)*.5)*.36); g.append([(x,y),(x,y+11)])
    p.lines(g,(14,10,26),.8,170); p.noise(R(96,0,304,190),14,2,5)
    p.ell(200,10,70,50,(190,210,255),50,blur=14)
    p.grad(None,(84,78,116),(44,40,70),ell=(200,188,108,30)); p.noise(None,16,2,6,ell=(200,188,108,30))
    for _ in range(26):
        a=r.uniform(0,6.28); d=r.uniform(.2,.95); p.ell(200+100*d*math.cos(a),188+26*d*math.sin(a),r.uniform(1.5,4),r.uniform(.8,1.6),(60,56,90) if r.random()<.5 else (110,104,140))
    p.line([(187,0),(186,172)],(170,130,70),2); p.lines([[(186,y),(188,y+2)] for y in range(0,170,4)],(100,70,36),.5,200); p.ell(187,174,5,2,(150,112,60))
    p.text('1689',262,92,7,(30,24,44),(30,24,44),outline=(110,100,140),ow=.2)
    z={'muro':dict(rect=(236,70,296,130),at=(250,184))}
    wk=[(200+92*math.cos(i*math.pi/8),190+21*math.sin(i*math.pi/8)) for i in range(16)]
    return p,M(walk=wk,zonas=z,puertas={'jardin':dict(rect=(181,30,193,176),at=(190,182))},sprites={'husillo':(254,196,(238,196))},centro=(200,196))

def cripta(abierta=False):
    p=P(400,225); shell(p,(84,62,120),(50,36,84),(40,28,68),(18,12,34),6,12); p.bricks(BX0,BY0,BX1,BY1,24,10,(26,16,50),80)
    for cx in(96,200,304):
        p.grad(arch(cx,134,38,68,1.0),(10,6,22),(34,24,58)); p.poly(arch(cx,134,38,68,1.0,grow=3),(0,0,0),0)
        p.lines([list(arch(cx,134,38,68,1.0,grow=1.6))],(140,120,180),1.2,220); p.rect(cx-11,96,cx+11,130,(110,98,140)); p.lines([[(cx-7,104+i*5),(cx+7,104+i*5)] for i in range(4)],(60,50,90),.6,200); glyph(p,'luna',cx,100,3)
        p.rect(cx-21,134,cx+21,137,(120,106,150))
    for x in(150,250): p.grad(R(x-5,BY0,x+5,BY1),(150,140,180),(90,80,124),horizontal=True); p.rect(x-8,BY0,x+8,BY0+6,(160,150,190)); p.rect(x-8,BY1-6,x+8,BY1,(130,120,160))
    for x in(124,276):
        p.ell(x,96,22,22,(255,170,80),60,blur=9); p.rect(x-.9,98,x+.9,150,(206,166,60)); p.ell(x,150,5,1.6,(170,130,40)); p.rect(x-3,95,x+3,98,(226,186,70)); p.rect(x-1,90,x+1,95,(240,236,220))
    floor(p,150,225,BX0,BX1,-20,420,9,5,(78,70,118),(64,58,102),(30,24,56),9)
    sidedoor(p,True,(110,98,140),(40,60,90),glow=(150,190,220)); p.lines([[(9,208-i*9),(30,172-i*6)] for i in range(1,9)],(30,40,66),.8,220); contact(p,110)
    p.poly([(128,172),(272,172),(278,182),(122,182)],(0,0,0),90,blur=2.5)
    p.poly([(140,158),(260,158),(268,170),(132,170)],(140,130,170)); p.rect(132,170,268,176,(96,86,130))
    if abierta: p.grad([(158,92),(242,92),(248,128),(152,128)],(214,206,232),(150,140,180)); p.lines([[(158,92),(242,92),(248,128),(152,128),(158,92)]],(90,80,120),.8)
    p.grad(R(150,138,250,162),(190,180,212),(128,118,160)); 
    for i in range(5): p.poly(arch(162+i*19,160,11,16,1.0),(108,98,142)); p.poly(arch(162+i*19,160,7,12,1.0),(150,90,150))
    if abierta: p.poly([(150,138),(250,138),(244,128),(156,128)],(170,160,196)); p.poly([(154,137),(246,137),(241,130),(159,130)],(8,6,16))
    else:
        p.poly([(150,138),(250,138),(244,126),(156,126)],(222,214,238)); p.rect(147,136,253,141,(204,196,224)); p.ell(200,131,30,3.4,(196,188,216)); p.ell(180,130.6,5,2.2,(232,226,244))
    p.poly([(BX0,196),(BX1+30,196),(400,225),(0,225)],(170,170,220),22,blur=8); p.vignette(.3)
    z={'nichos':dict(rect=(74,64,118,134),at=(96,163)),'sarcofago':dict(rect=(146,122,254,176),at=(200,186))}
    s={'atril':(326,190,(306,192)),'libro_atril':(326,166.5,(306,192)),'libro':(204,137,(200,186)),'llama1':(124,91),'llama2':(276,91)}
    return p,M(holes=[[(126,152),(274,152),(280,180),(120,180)]],zonas=z,puertas=ldoor('jardin'),sprites=s,centro=(110,194),fantasma=(276,190))
