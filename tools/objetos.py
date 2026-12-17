"""Objetos de escena, iconos de inventario, título, cinemáticas y plano."""
import math, random
from paint import *
GOLD,GOLDs=(226,186,70),(160,120,40); WOOD,WOODs=(140,88,46),(96,58,30); STONE,STONEs=(206,196,176),(140,130,112); PAPER=(240,230,200); IRON=(120,124,136)
def marques(p,x,y,w,h):
    """Retrato del Marqués de Çela dentro del rectángulo dado"""
    X=lambda u:x+u*w; Y=lambda v:y+v*h; E=lambda u,v,ru,rv,c:p.ell(X(u),Y(v),ru*w,rv*h,c); Q=lambda pts,c:p.poly([(X(u),Y(v)) for u,v in pts],c)
    p.grad(R(x,y,x+w,y+h),(90,34,30),(40,16,20)); E(.5,.42,.36,.3,(120,44,34))
    Q([(.08,1),(.16,.72),(.36,.62),(.64,.62),(.84,.72),(.92,1)],(36,24,48)); Q([(.4,.64),(.6,.64),(.56,1),(.44,1)],(20,12,28))
    E(.5,.63,.25,.075,(244,244,236)); E(.5,.645,.17,.04,(200,200,210))
    E(.5,.43,.17,.2,(232,184,140)); Q([(.5,.24),(.68,.3),(.68,.6),(.5,.64)],(196,140,104))
    Q([(.3,.3),(.7,.3),(.72,.5),(.66,.38),(.34,.38),(.28,.56)],(30,16,10))
    for u in(.42,.58): E(u,.42,.03,.02,(250,250,250)); E(u,.42,.016,.02,(10,10,10)); p.line([(X(u-.05),Y(.385)),(X(u+.05),Y(.375 if u<.5 else .395))],(30,16,10),max(.5,w*.012))
    Q([(.4,.52),(.5,.5),(.6,.52),(.5,.54)],(30,16,10)); Q([(.46,.56),(.54,.56),(.5,.62)],(30,16,10))
    E(.5,.27,.36,.045,(22,14,30)); Q([(.3,.1),(.7,.1),(.72,.27),(.28,.27)],(22,14,30)); Q([(.29,.21),(.71,.21),(.72,.25),(.28,.25)],GOLD)
    Q([(.66,.2),(.9,.04),(.95,.1),(.72,.26)],(244,244,236))
def frame(p,x0,y0,x1,y1,t=2): p.rect(x0,y0,x1,y1,GOLDs); p.rect(x0+.5,y0+.5,x1-.5,y1-.5,GOLD); p.rect(x0+t-.4,y0+t-.4,x1-t+.4,y1-t+.4,GOLDs)
def o_candil(p,lit=0,oil=0,ox=1,oy=3,k=1):
    c=lambda x,y:(ox+x*k,oy+y*k)
    p.poly([c(1,4),c(9,4),(c(11,3)[0],c(11,3)[1]),c(12,5),c(8,8),c(2,8)],GOLD); p.poly([c(2,6.4),c(9,6.4),c(8,8),c(2,8)],GOLDs); p.ell(*c(5,4),3.4*k,1.2*k,(60,40,20) if not oil else (120,96,30))
    p.line([c(1.4,5),c(-.4,3),c(1,1.6)],GOLDs,1.1*k); p.rect(c(3,8)[0],c(3,8)[1],c(7,9)[0],c(7,9)[1],GOLDs); p.ell(*c(11.6,3.4),.8*k,.8*k,PAPER)
    if lit: p.ell(*c(11.6,1),2.4*k,3*k,(255,170,60),120,blur=.6*k); p.poly([c(10.6,3),c(11.6,-1.6),c(12.6,3)],(255,214,90)); p.ell(*c(11.6,2.2),.6*k,1*k,(255,250,220))
def o_plano(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k); p.poly([c(3,1),c(21,1),c(19,9),c(1,9)],PAPER); p.poly([c(3,1),c(6,1),c(4,9),c(1,9)],(206,190,150)); p.poly([c(18,1),c(21,1),c(19,9),c(16,9)],(206,190,150))
    p.lines([[c(8,3),c(15,3),c(14,7),c(7,7),c(8,3)],[c(10,4.4),c(12.6,4.4)],[c(11,3),c(10.6,7)]],(120,70,40),.5*k)
def o_cofre(p,op):
    p.ell(17,24.6,16,1.6,(0,0,0),80); p.grad(R(2,12,32,24),(150,96,52),(96,58,30)); 
    for x in(2,15.4,29): p.rect(x,12,x+3,24,IRON)
    if op:
        p.poly([(2,12),(32,12),(30,1),(4,1)],(110,66,34)); p.poly([(4,11),(30,11),(28.6,2.4),(5.4,2.4)],(60,36,22)); p.rect(3,10.6,31,13,(40,24,16)); p.rect(8,10,26,12,(226,196,90),150)
    else:
        p.grad(None,(170,112,60),(110,66,34),ell=(17,12,15,6.4)); p.rect(2,12,32,14,WOODs)
        for x in(2,15.4,29): p.poly([(x,12),(x+3,12),(x+2.8,6.2),(x+.2,6.2)],IRON)
        p.rect(15,13,19,18,GOLD); p.ell(17,15.6,.8,1,(30,20,10))
def o_retrato(p): frame(p,1,1,25,33); marques(p,3,3,20,28)
def o_retrato_suelo(p):
    p.poly([(2,24),(24,2),(28,6),(8,26)],(60,40,24)); p.poly([(3,24),(22,5),(25,8),(7,25)],GOLD); p.poly([(6,23),(21,8),(23,10),(8,24)],(90,34,30)); p.ell(14.5,16,3,3,(232,184,140)); p.ell(15,26,13,1.4,(0,0,0),70)
def o_llave(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k); p.line([c(3,0),c(3,2)],(60,50,50),.6*k); p.ell(*c(3,4),2.4*k,2.4*k,IRON); p.ell(*c(3,4),1*k,1*k,(60,30,40)); p.line([c(3,6),c(3,11.4)],IRON,1.2*k); p.line([c(3,11),c(5.2,11)],IRON,1*k); p.line([c(3,9),c(4.6,9)],IRON,1*k)
def o_hueco(p): p.rect(0,0,44,40,(40,80,150)); p.rect(2,2,42,38,(14,8,20)); p.poly([(2,2),(42,2),(38,8),(6,8)],(40,24,40)); p.poly([(6,32),(38,32),(42,38),(2,38)],(70,46,60)); p.poly([(2,2),(6,8),(6,32),(2,38)],(30,18,32))
def o_pacto(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k); p.poly([c(1,2),c(13,1),c(13,9),c(1,9)],PAPER); p.ell(*c(1.6,5.4),1.4*k,3.6*k,(214,200,160)); p.ell(*c(12.6,5),1.4*k,4*k,(214,200,160))
    p.lines([[c(4,3.4+i*1.6),c(10,3.2+i*1.6)] for i in range(3)],(90,60,40),.45*k); p.ell(*c(9.6,7.6),1.6*k,1.6*k,(190,36,40))
def o_cuerda(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k)
    for i in range(4): p.line([c(4-i*.3,2+i),c(2+i*.2,12),c(7,21-i),c(12-i*.2,12),c(10+i*.3,2+i)],(214,176,104) if i%2 else (170,130,70),1.5*k)
    p.rect(*c(5,1),*c(9,5),(150,110,60))
def o_palanca(p,st):
    p.ell(10,24.4,9,1.4,(0,0,0),80); p.poly([(3,24),(17,24),(15,19),(5,19)],IRON); p.rect(5,18,15,20,(84,88,100))
    e=(4,4) if st==0 else (17,6); p.line([(10,19),e],WOOD,2.2); p.ell(e[0],e[1],2.6,2.6,(196,44,40)); p.ell(e[0]-.8,e[1]-.8,.9,.9,(250,150,140))
def gear(p,cx,cy,r,c0=(196,150,70),c1=(130,92,40),n=10,sy=1):
    pts=[]
    for i in range(n*4):
        a=i*math.pi*2/(n*4); rr=r*(1 if (i//2)%2==0 else .78); pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)*sy))
    p.poly(pts,c0); p.ell(cx,cy,r*.6,r*.6*sy,c1); p.ell(cx,cy,r*.2,r*.2*sy,(30,20,14)); p.ell(cx-r*.3,cy-r*.3*sy,r*.2,r*.14*sy,(250,220,150),160)
def o_husillo_v(p):
    p.grad(R(3,0,7,50),(170,174,186),(84,88,100),horizontal=True); p.lines([[(3,i*3+1),(7,i*3+3)] for i in range(17)],(50,52,60),.6); p.rect(1,0,9,3,IRON); p.rect(1,46,9,50,(84,88,100))
def o_husillo_h(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k); p.poly([c(1,3),c(22,3),c(22,7),c(1,7)],(150,154,166)); p.poly([c(1,5.6),c(22,5.6),c(22,7),c(1,7)],(84,88,100)); p.lines([[c(2+i*2,3),c(3+i*2,7)] for i in range(10)],(50,52,60),.5*k); p.poly([c(21,1.6),c(25,1.6),c(25,8.4),c(21,8.4)],IRON)
def o_astrolabio(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k); p.ell(*c(7,3),1.6*k,1.6*k,GOLDs); p.ell(*c(7,10.6),6.4*k,6.4*k,GOLDs); p.ell(*c(7,10.6),5.6*k,5.6*k,GOLD); p.ell(*c(7,10.6),4*k,4*k,GOLDs); p.ell(*c(7,10.6),3.3*k,3.3*k,(240,214,120))
    p.line([c(3,13),c(11,8)],(110,74,30),.8*k); p.ell(*c(7,10.6),.8*k,.8*k,(60,40,20)); p.ell(*c(5,8),1.2*k,.8*k,(255,246,200),170)
def o_losa(p):
    a=arch(26,77,42,76); p.poly(a,(170,160,140)); p.grad(arch(26,77,39,73.6),(206,196,176),(160,150,130)); 
    from PIL import ImageChops
    p.put(ImageChops.subtract(p.mask(ell=(26,34,12,12)),p.mask(ell=(31,32,10.4,10.4))),(110,100,90)); p.lines([[(8,58),(44,58)],[(8,64),(44,64)],[(26,58),(26,77)]],(120,110,96),.6); p.noise(a,10,1,4)
    for y in(50,70): p.line([(4,y),(1,y+6)],(70,70,80),1.2); p.line([(48,y),(51,y+6)],(70,70,80),1.2)
def o_brocal(p):
    p.ell(27,47,26,3,(0,0,0),90); 
    for x in(8,44): p.grad(R(x,4,x+3.4,40),(150,96,52),(96,58,30),horizontal=True)
    p.rect(5,3,50,7,WOODs); p.rect(5,3,50,4.4,WOOD); p.ell(27,9,4,2.4,IRON); p.ell(27,9,1.4,1,(40,40,46))
    p.grad(R(4,32,50,46),(214,204,184),(130,120,104),horizontal=True); p.ell(27,46,23,3.6,(150,140,122)); p.ell(27,32,23,5,(226,216,196)); p.ell(27,32.4,18.6,3.6,(16,12,18)); p.bricks(4,34,50,46,9,4,(110,100,86),90)
def o_soga(p): p.line([(2,0),(2,14)],(196,156,90),1.4); p.lines([[(1.3,i*2),(2.7,i*2+1)] for i in range(7)],(110,80,40),.4)
def o_agua(p,f):
    for i in range(5):
        x=4+i*14; p.line([(x,0),(x+.6,8),(x+1.4,25)],(150,214,236),1.4); 
        for j in range(4): y=(j*7+f*1.8+i*2)%25; p.line([(x+.3+y*.04,y),(x+.4+y*.04,y+2)],(244,252,255),.8)
        p.ell(x+1.4,25,2.4+(f%2)*.8,.8,(244,252,255),200)
def o_atril(p): p.ell(11,29,8,1.2,(0,0,0),80); p.poly([(7,28),(15,28),(13.4,24),(8.6,24)],GOLDs); p.grad(R(9.6,8,12.4,25),GOLD,GOLDs,horizontal=True); p.poly([(1,9),(21,5),(21,7.4),(1,11.4)],GOLD); p.poly([(1,11.4),(21,7.4),(21,8.4),(1,12.4)],GOLDs)
def o_libro(p,k=1,ox=0,oy=0):
    c=lambda x,y:(ox+x*k,oy+y*k); p.poly([c(1,3),c(15,1),c(15,6),c(1,8)],(110,40,36)); p.poly([(c(1,8)[0],c(1,8)[1]-1.6*k),c(15,4.6),c(15,6),c(1,8)],PAPER); p.poly([c(1,3),c(15,1),c(15,2.6),c(1,4.6)],(150,60,48))
    from PIL import ImageChops
    p.ell(*c(8,2.7),1.6*k,.9*k,GOLD); p.ell(*c(8.7,2.5),1.3*k,.75*k,(150,60,48))
def o_libro_abierto(p): p.poly([(0,4),(8,2),(8,6.4),(0,8)],PAPER); p.poly([(8,2),(16,0),(16,4.6),(8,6.4)],(250,244,220)); p.lines([[(1.4,5+i*.9),(6.6,3.8+i*.9)] for i in range(3)]+[[(9.4,3+i*.9),(14.6,1.8+i*.9)] for i in range(3)],(90,60,40),.4); p.line([(8,2),(8,6.4)],(110,40,36),.8)
def o_llama(p,f): s=[0,.9,0,-.9][f]; p.ell(4,7,3.6,5,(255,150,40),110,blur=.6); p.poly([(1.6,11),(4+s,1+f%2),(6.4,11)],(255,190,70)); p.ell(4,9,1.6,2.4,(255,244,200)); p.ell(4,10.6,1,1.2,(120,160,255))
SPR={'candil':(14,12,[o_candil]),'plano':(22,10,[o_plano]),'cofre':(34,26,[lambda p:o_cofre(p,0),lambda p:o_cofre(p,1)]),'retrato':(26,34,[o_retrato]),'retrato_suelo':(30,28,[o_retrato_suelo]),
 'llave':(7,13,[o_llave]),'hueco':(44,40,[o_hueco]),'pacto':(14,10,[o_pacto]),'cuerda':(14,23,[o_cuerda]),'palanca':(20,26,[lambda p:o_palanca(p,0),lambda p:o_palanca(p,1)]),
 'engranaje_puesto':(16,16,[lambda p:gear(p,8,8,7.4)]),'husillo_puesto':(10,50,[o_husillo_v]),'engranaje':(16,10,[lambda p:gear(p,8,5,7.4,sy=.55)]),'astrolabio':(14,18,[o_astrolabio]),
 'husillo':(26,10,[o_husillo_h]),'losa':(52,78,[o_losa]),'pozo_brocal':(54,50,[o_brocal]),'soga':(4,14,[o_soga]),'agua':(64,27,[lambda p,i=i:o_agua(p,i) for i in range(4)]),
 'atril':(22,30,[o_atril]),'libro':(16,9,[o_libro]),'libro_atril':(16,8,[o_libro_abierto]),'llama1':(8,12,[lambda p,i=i:o_llama(p,i) for i in range(4)])}
SPR['llama2']=SPR['llama1']
# ───────── Animaciones de ambiente ─────────
def a_bandera(p,i):
    q=[(0,1+1.2*math.sin(i*1.57))]+[(x,2+1.6*math.sin(x*.55+i*1.57)*(x/15)) for x in range(1,16)]; p.poly(q+[(x,y+5.6-x*.12) for x,y in reversed(q)],(196,44,40)); p.ell(5,4.6+.8*math.sin(2.7+i*1.57),1.5,1.5,(244,220,110))
def a_pajaro(p,i): w=[-2.6,-.6,2.2,-.6][i]; p.line([(0,3+w),(4,3),(5,3.6),(6,3),(10,3+w)],(30,26,36),1.1); p.ell(5,3.4,1.5,1,(30,26,36))
def a_murcielago(p,i): w=[-2.4,0,2.4,0][i]; p.poly([(0,3+w),(3,2.4),(5,3.4),(6,1.6),(7,3.4),(9,2.4),(12,3+w),(9,4.6),(6,5.6),(3,4.6)],(24,16,34))
def a_chorro(p,i):
    p.line([(4,14),(4,4+i%2)],(214,240,250),1.2,230)
    for k,s in((-1,1),(1,1)): p.line([(4,4),(4+k*(2+i%2),3),(4+k*(3.4),8+i)],(180,226,244),.8,200)
    p.ell(4,13.4,2.6+(i%2)*.8,.8,(244,252,255),180)
def a_brillo(p,i):
    r=random.Random(i*7+1)
    for _ in range(9): x,y=r.uniform(8,88),r.uniform(2,17); p.line([(x,y),(x+r.uniform(4,9),y)],(255,255,255),.7,r.randint(90,190))
def a_gato(p,i):
    p.ell(9,6.4,7,3.4,(214,140,70)); p.ell(4,4.6,3,2.6,(226,156,84)); p.poly([(1.6,3),(2.4,.6),(3.8,2.6)],(214,140,70)); p.poly([(4.4,2.6),(5.8,.6),(6.4,3)],(214,140,70)); p.line([(2.6,4.8),(3.6,4.8)],(40,24,20),.5)
    for x in(8,11,13.6): p.line([(x,3.6),(x+.6,6)],(170,96,44),.8)
    t=[(16,7),(17.4,5.4),(17,3.6)] if i==1 else ([(16,7),(17.6,6.6),(18,5)] if i==3 else [(15,8),(17,8.4),(17.8,7.6)]); p.line(t,(196,120,60),1.2)
def a_canario(p,i): y=[0,-1][i]; p.ell(3,3.6+y,2,1.6,(250,220,60)); p.ell(4.4,2.2+y,1.2,1.2,(250,230,90)); p.poly([(5.4,2.2+y),(6,2.5+y),(5.4,2.8+y)],(230,120,40)); p.rect(4.5,1.9+y,4.9,2.3+y,(20,20,20))
def flames(p,i,w,h,n=3):
    r=random.Random(i*13+int(w))
    for c,sc in(((226,70,24),1),((255,160,40),.72),((255,236,140),.42)):
        for k in range(n):
            cx=w/2+(k-(n-1)/2)*w/(n+.6); hh=h*sc*r.uniform(.6,1); ww=w/(n*1.5)*sc
            p.poly([(cx-ww,h)]+[(cx+math.sin(t*1.7+i+k)*ww*.5*(1-t/6),h-hh*t/6) for t in range(1,7)]+[(cx+ww,h)],c,235)
def a_polvo(p,i):
    r=random.Random(5)
    for k in range(22): x,y=r.uniform(2,58),r.uniform(0,90); yy=(y+i*15*(.5+r.random()))%90; p.ell(x+2*math.sin(i+k),yy,.55,.55,(255,244,200),r.randint(90,200))
def a_velas(p,i):
    for k,x in enumerate((3,15,27,39)): s=[0,.5,0,-.5][(i+k)%4]; p.ell(x,4,2.6,3.4,(255,170,60),90,blur=.5); p.poly([(x-1,6.6),(x+s,1+(i+k)%2),(x+1,6.6)],(255,210,90)); p.ell(x,5.6,.5,.9,(255,250,220))
def a_velas3(p,i):
    for k,x in enumerate((3,10.5,18)): s=[0,.5,0,-.5][(i+k)%4]; p.ell(x,4,2.4,3.2,(255,170,60),90,blur=.5); p.poly([(x-1,6.6),(x+s,1+(i+k)%2),(x+1,6.6)],(255,210,90))
def a_pendulo(p,i): x=3+[-1.8,0,1.8,0][i]; p.line([(3,0),(x,11)],(190,150,60),.6); p.ell(x,11.6,1.8,1.8,(226,186,70))
def a_raton(p,i): p.ell(5,3,3.2,1.7,(120,112,116)); p.ell(1.6,2.6,1.5,1.2,(132,124,128)); p.ell(2.2,1.3,.8,.8,(170,140,140)); p.line([(8,3.2),(10,2.4+i%2)],(150,120,120),.5); p.rect(3+i%2,4.2,3.8+i%2,5,(90,84,88)); p.rect(6-i%2,4.2,6.8-i%2,5,(90,84,88)); p.rect(.8,2.4,1.2,2.8,(10,10,10))
def a_gota(p,i):
    if i<5: p.ell(2,2+i*5,.8,1.3,(200,224,255),230)
    else: p.line([(.4,25),(1.2,23.4)],(200,224,255),.5,220); p.line([(3.6,25),(2.8,23.4)],(200,224,255),.5,220)
def a_onda(p,i):
    from PIL import ImageChops
    rx=2+i*1.5; a=max(0,220-i*38); p.put(ImageChops.subtract(p.mask(ell=(10,3,rx,rx*.3)),p.mask(ell=(10,3,rx-.7,rx*.3-.35))),(200,224,255),a)
def a_ciguena(p,i):
    for k in range(9): p.line([(1+k*1.6,19-(k%3)*.6),(4+k*1.5,17+(k%2))],(110,80,50),.9)
    p.ell(8,13,4.4,3.2,(244,244,240)); p.poly([(3,12),(7,11),(8,15),(4,15.4)],(30,26,30)); h=[(12,5),(12.6,4.6),(13,5.4),(12.6,4.6)][i]
    p.line([(10,11.4),h],(244,244,240),1.5); p.ell(h[0],h[1]-.6,1.3,1.2,(244,244,240)); p.line([(h[0]+1,h[1]-.4),(h[0]+4.4,h[1]+(1 if i==2 else .2))],(214,60,40),.8); p.line([(7.6,16),(7.6,18)],(214,60,40),.6); p.line([(9,16),(9,18)],(214,60,40),.6)
def a_paloma(p,i): d=[0,1.6,0,0][i]; p.ell(4,3.4,2.8,1.9,(150,156,170)); p.ell(1.6+d*.2,2+d,1.2,1.2,(120,130,150)); p.line([(6.4,3.4),(8,2.6)],(110,116,130),.9); p.line([(3.6,5),(3.6,6)],(214,90,80),.4); p.line([(4.8,5),(4.8,6)],(214,90,80),.4)
def a_mariposa(p,i):
    w=2.6 if i==0 else 1; c=(250,160,40)
    p.poly([(3,3),(3-w,.6),(3-w,5.4)],c); p.poly([(3,3),(3+w,.6),(3+w,5.4)],c); p.line([(3,1.4),(3,4.8)],(30,20,20),.5)
def a_luciernagas(p,i):
    r=random.Random(9)
    for k in range(16):
        x,y=r.uniform(4,196),r.uniform(4,56)
        if (k+i)%3: p.ell(x+2*math.sin(i+k),y+math.cos(i*.9+k),.7,.7,(220,255,120),230); p.ell(x+2*math.sin(i+k),y+math.cos(i*.9+k),2.2,2.2,(200,255,100),50)
def a_niebla(p,i):
    r=random.Random(4)
    for _ in range(9): p.ell(r.uniform(20,180),r.uniform(8,16),r.uniform(18,36),r.uniform(3,6),(200,204,240),46,blur=4)
def a_ojos(p,i):
    if i not in(2,): p.ell(2,1.5,1,1,(255,220,90)); p.ell(6,1.5,1,1,(255,220,90))
def a_humo(p,i): p.line([(5+1.6*math.sin(t*.9+i*1.57)*(t/8),26-t*3.2) for t in range(9)],(210,206,230),1.1,110,blur=.5)
AMB={'bandera':(16,10,4,a_bandera),'pajaro':(10,7,4,a_pajaro),'murcielago':(12,7,4,a_murcielago),'chorro':(8,14,4,a_chorro),'brillo':(96,20,4,a_brillo),'gato':(19,10,4,a_gato),'canario':(7,6,2,a_canario),
 'fuego':(22,17,4,lambda p,i:flames(p,i,22,17,3)),'fuego_s':(8,11,4,lambda p,i:flames(p,i,8,11,1)),'polvo':(60,90,6,a_polvo),'velas':(42,8,4,a_velas),'fg_velas3':(21,8,4,a_velas3),'fg_vela':(6,8,4,lambda p,i:flames(p,i,6,8,1)),
 'pendulo':(6,14,4,a_pendulo),'raton':(11,6,2,a_raton),'gota':(4,26,6,a_gota),'onda':(20,6,6,a_onda),'ciguena':(18,20,4,a_ciguena),'paloma':(9,7,4,a_paloma),'mariposa':(6,6,2,a_mariposa),
 'luciernagas':(200,60,6,a_luciernagas),'niebla':(200,24,1,a_niebla),'ojos':(8,3,6,a_ojos),'humo':(10,27,4,a_humo)}
SOFT={'chorro','brillo','polvo','gota','onda','luciernagas','niebla','humo','agua'}
def make_ambient(out):
    L={}
    for n,(w,h,k,f) in AMB.items():
        fr=[]
        for i in range(k):
            p=P(w,h,8); f(p,i); fr.append(soft(p) if n in SOFT else sprite(p,colors=12,outline=None))
        sheet(fr,f'{out}/{n}.png'); L[n]=(w,h,k)
    return L
def make_sprites(out):
    L={}
    for n,(w,h,fs) in SPR.items():
        fr=[]
        for f in fs: p=P(w,h,8); f(p); fr.append(sprite(p,colors=24,outline=None if n in('agua','llama1','llama2','hueco','soga') else (26,18,30)))
        sheet(fr,f'{out}/{n}.png'); L[n]=(w,h,len(fs))
    return L
def icon(draw,out):
    p=P(26,26,8); draw(p); sheet([sprite(p,colors=24)],out)
def i_cuaderno(p): p.poly([(5,3),(21,3),(21,23),(5,23)],(60,90,70)); p.rect(5,3,8,23,(40,60,48)); p.rect(10,7,19,11,PAPER); p.lines([[(11,8.4),(18,8.4)],[(11,9.8),(16,9.8)]],(90,60,40),.5); p.rect(20,3,22,23,PAPER); p.line([(18,3),(18,26)],(190,40,40),1)
def i_mechero(p): p.grad(R(8,10,18,24),(210,214,226),(120,124,140),horizontal=True); p.rect(8,6,18,10,(150,154,166)); p.ell(11,7,2,2,(90,92,104)); p.poly([(13,6),(15.6,-1),(17,6)],(255,190,70)); p.ell(15.4,4.6,.8,1.4,(255,246,210))
ICONS={'cuaderno':i_cuaderno,'mechero':i_mechero,'candil':lambda p:o_candil(p,0,0,2,6,1.7),'candil_aceite':lambda p:o_candil(p,0,1,2,6,1.7),'candil_encendido':lambda p:o_candil(p,1,1,2,8,1.7),
 'mapa':lambda p:o_plano(p,1.1,1,7),'llave':lambda p:o_llave(p,1.9,7,1.6),'astrolabio':lambda p:o_astrolabio(p,1.4,3,1),'cuerda':lambda p:o_cuerda(p,1.05,5.6,1),'engranaje':lambda p:gear(p,13,13,11),
 'husillo':lambda p:o_husillo_h(p,.95,.6,8),'fragmento1':lambda p:hoja(p,PAPER),'fragmento2':lambda p:hoja(p,(226,214,176),1),'pacto':lambda p:o_pacto(p,1.7,1,4),'libro':lambda p:o_libro(p,1.5,1,6)}
def hoja(p,c,v=0):
    p.poly([(5,2),(20,3),(22,10),(20,23),(12,24),(6,22),(4,12)],c); p.lines([[(8,6+i*3),(18-(i+v)%3*2,6.4+i*3)] for i in range(6)],(90,60,40),.6)
    if v: p.ell(17,20,1.4,1.4,(40,70,150))

# ───────── Exterior de la alquería: título, cinemáticas ─────────
def exterior(mode,with_title=False):
    W,H=400,319; s=sky(W,H,mode,seed=4,horizon=230); p=P(W,H); r=random.Random(2)
    if mode=='night': moon(s,330,62,17)
    if mode=='dawn': s.ell(86,196,60,60,(255,240,190),150,blur=22); s.ell(86,200,17,17,(255,250,224))
    p.poly([(0,236),(70,214),(150,222),(230,206),(320,220),(400,208),(400,319),(0,319)],(96,120,92))
    p.grad([(0,262),(50,232),(120,204),(180,196),(300,196),(350,214),(400,240),(400,319),(0,319)],(120,150,80),(60,90,50)); p.noise(R(0,196,400,319),14,1,3)
    p.poly([(196,319),(214,270),(204,240),(226,214),(236,214),(222,240),(240,270),(250,319)],(206,180,130),230,blur=1.5)
    for x,h in((150,42),(162,34),(318,46)): p.grad([(x,198-h),(x+5,198-h*.5),(x+4,198),(x-4,198),(x-5,198-h*.5)],(30,70,46),(18,46,34))
    # edificios
    p.grad(R(172,150,250,198),(246,238,216),(214,196,164)); p.poly([(168,150),(254,150),(244,138),(178,138)],(190,86,54)); p.lines([[(170+i*6,150),(180+i*4.6,138)] for i in range(15)],(140,56,36),.5,160)
    p.grad(R(250,160,296,198),(236,226,200),(204,186,154)); p.poly([(248,160),(300,160),(294,151),(254,151)],(180,80,50))
    p.grad(R(292,112,318,198),(214,196,160),(176,154,120),horizontal=True); p.bricks(292,112,318,198,8,5,(120,96,72),80)
    for x in range(292,318,7): p.rect(x,106,x+4,113,(206,186,150))
    p.poly(arch(211,198,14,24),(30,20,24)); voussoirs(p,211,198,14,24,2.4,n=9)
    wins=[(184,164,1),(232,164,0),(262,172,1),(280,172,0),(302,130,1),(302,160,0)]; lit=(255,214,90) if mode in('night','fire') else (40,30,40)
    for x,y,l in wins: p.poly(arch(x+3,y+9,6,9,1.0),lit if l else (40,30,40))
    p.grad(R(140,186,172,198),(232,222,196),(200,182,150)); p.rect(138,184,174,187,(180,80,50))
    for _ in range(11):
        x,y=r.choice([(r.uniform(10,130),r.uniform(236,300)),(r.uniform(270,395),r.uniform(236,305))]); k=.6+(y-230)/90
        p.ell(x,y+1,9*k,2*k,(0,0,0),70,blur=1); p.poly([(x-1.4*k,y),(x-1*k,y-9*k),(x+1*k,y-9*k),(x+1.4*k,y)],(96,70,46))
        for _ in range(9): p.ell(x+r.uniform(-8,8)*k,y-r.uniform(8,19)*k,4.4*k,3.4*k,r.choice([(96,128,84),(120,150,100),(74,104,70)]))
    if mode=='night':
        p.grade((.26,.36,.72),(4,6,24))
        for x,y,l in wins:
            if l: p.poly(arch(x+3,y+9,6,9,1.0),(255,214,90)); p.ell(x+3,y+5,8,8,(255,200,90),50,blur=3)
        p.poly([(260,196),(400,206),(400,250),(240,230)],(150,180,255),26,blur=8)
    if mode=='fire':
        p.grade((1.0,.50,.34),(30,0,0))
        for cx,b,hh,w in((186,148,58,13),(206,142,74,16),(226,146,62,14),(244,150,50,12),(270,156,54,12),(304,110,46,10),(214,190,30,9)):
            for k,(c,sc) in enumerate((((230,60,20),1),((255,150,30),.72),((255,236,130),.42))):
                pts=[(cx-w*sc,b)]+[(cx+math.sin(i*1.9+cx)*w*sc*.5*(1-i/8),b-hh*sc*i/8) for i in range(1,9)]+[(cx+w*sc,b)]
                p.poly(pts,c,235,blur=.6)
        for _ in range(60): x,y=r.uniform(150,330),r.uniform(20,150); p.rect(x,y,x+.7,y+.7,(255,220,120))
        p.poly([(120,0),(400,0),(400,70),(330,40),(250,90),(190,50)],(20,8,10),140,blur=12)
    if mode=='dawn': p.grade((1.06,.98,.86),(8,2,0))
    out=P(W,H); out.im=Image.alpha_composite(s.im,p.im)
    if with_title:
        out.poly(R(0,0,400,104),(4,6,26),120,blur=14)
        out.text('EL MISTERIO DE LA',200,10,13,(250,244,220),(200,190,160)); out.text('ALQUERÍA',200,26,36,(255,236,140),(214,110,40),ow=1.6); out.text('PERDIDA',200,66,26,(255,236,140),(214,110,40),ow=1.6)
    return out
def cine_marques():
    p=P(400,319,bg=(14,8,12)); p.grad(R(0,0,400,319),(60,24,36),(16,8,14)); p.ell(200,150,170,150,(140,70,50),60,blur=40)
    frame(p,112,18,288,270,8); marques(p,124,30,152,228); p.poly(R(124,30,276,258),(0,0,0),40); p.ell(170,110,70,90,(255,220,160),34,blur=30)
    p.poly([(250,196),(292,186),(300,236),(258,246)],PAPER); p.lines([[(258,204+i*7),(288,197+i*7)] for i in range(4)],(90,60,40),1); p.ell(284,236,6,6,(190,36,40)); p.vignette(.5); return p
def cine_texto(lines,sub=None):
    p=sky(400,319,'night',seed=9); moon(p,200,70,24)
    y=120
    for t,sz in lines: p.text(t,200,y,sz,(255,236,140),(214,110,40),ow=1.6 if sz>20 else 1); y+=sz*1.25
    return p
def mapa():
    p=P(400,319); p.grad(R(0,0,400,319),(232,208,150),(206,176,116)); p.noise(R(0,0,400,319),16,3,7); p.noise(R(0,0,400,319),8,1,8); p.vignette(.35); INK=(96,60,34); r=random.Random(4)
    def room(x0,y0,x1,y1,fill=(240,222,172)): p.rect(x0,y0,x1,y1,fill,150); p.lines([[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]],INK,1.2)
    room(104,136,166,204); room(104,76,166,136); room(170,136,230,204,(226,206,150)); room(234,136,300,204); p.ell(290,96,22,22,(240,222,172),150); p.lines([[(290+22*math.cos(a/12*6.283),96+22*math.sin(a/12*6.283)) for a in range(13)]],INK,1.2)
    p.rect(186,160,214,180,(120,170,190),170); p.lines([[(186,160),(214,160),(214,180),(186,180),(186,160)]],INK,.8)
    p.lines([[(110,214),(104,280),(300,280),(300,214)]],INK,1,200); 
    for _ in range(26): x,y=r.uniform(112,292),r.uniform(220,274); p.ell(x,y,3,2.4,(120,140,84),170)
    p.ell(150,250,5,5,(206,196,176)); p.ell(150,250,3,3,(60,40,30)); p.rect(244,226,284,262,(240,222,172),170); p.lines([[(244,226),(284,226),(284,262),(244,262),(244,226)]],INK,1)
    cx,cy=346,250; p.lines([[(cx,cy-22),(cx,cy+22)],[(cx-22,cy),(cx+22,cy)],[(cx-12,cy-12),(cx+12,cy+12)],[(cx-12,cy+12),(cx+12,cy-12)]],INK,.8); p.poly([(cx,cy-24),(cx-4,cy-8),(cx+4,cy-8)],(150,40,36)); p.ell(cx,cy,4,4,INK)
    moon(p,52,60,13); p.lines([[(8,8),(392,8),(392,311),(8,311),(8,8)]],INK,1.4)
    return p,{'PATIO':(200,150),'BIBLIOTECA':(118,188),'APOSENTOS':(118,100),'ALMAZARA':(246,188),'TORRE':(290,96),'JARDIN':(196,240)}
