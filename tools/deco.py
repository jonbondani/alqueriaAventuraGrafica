"""Atrezo reutilizable para llenar los escenarios de detalle."""
import math, random
from paint import *
def rr(s): return random.Random(s)
def sh(c,d): return tuple(max(0,min(255,v+d)) for v in c)
def cracks(p,x0,y0,x1,y1,n,seed,col=(70,48,36),a=110):
    r=rr(seed); g=[]
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1); q=[(x,y)]
        for _ in range(r.randint(3,6)): x+=r.uniform(-4,4); y=min(y1,y+r.uniform(2,6)); q.append((x,y))
        g.append(q)
    p.lines(g,col,.5,a)
def stains(p,x0,y0,x1,y1,n,seed,col=(90,70,50),a=34):
    r=rr(seed)
    for _ in range(n): p.ell(r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(4,12),r.uniform(3,9),col,a,blur=3)
def patch(p,x,y,w,h,seed,brick=(178,104,70)):
    r=rr(seed); q=[(x+w/2*math.cos(i*math.pi/5)*r.uniform(.6,1),y+h/2*math.sin(i*math.pi/5)*r.uniform(.6,1)) for i in range(10)]
    p.poly(q,brick); p.bricks(x-w/2,y-h/2,x+w/2,y+h/2,6,3,(104,56,40),170,clip=q)
def vine(p,path,seed,leaf=(58,118,60),flower=None,w=5,drop=0,dens=1.0):
    r=rr(seed)
    for i in range(len(path)-1):
        (x0,y0),(x1,y1)=path[i],path[i+1]; n=int(math.hypot(x1-x0,y1-y0)*dens)+1
        for k in range(n):
            t=k/n; x,y=x0+(x1-x0)*t,y0+(y1-y0)*t
            for _ in range(2): p.ell(x+r.uniform(-w,w),y+r.uniform(-w*.6,w*.6)+drop*r.random()**2,r.uniform(1.6,3.2),r.uniform(1.2,2.2),sh(leaf,r.randint(-26,22)))
            if flower and r.random()<.55: p.ell(x+r.uniform(-w,w),y+r.uniform(-w*.6,w*.6)+drop*r.random()**2,1.5,1.3,sh(flower,r.randint(-20,20)))
def jar(p,x,y,rx,ry,col=(206,124,74)):
    p.ell(x,y,rx*1.1,2.2,(0,0,0),90,blur=1); p.grad(None,sh(col,10),sh(col,-80),horizontal=True,ell=(x,y-ry,rx,ry)); p.rect(x-rx*.42,y-2*ry-3,x+rx*.42,y-2*ry+3,sh(col,-50)); p.ell(x,y-2*ry-3,rx*.55,1.5,sh(col,-100)); p.ell(x-rx*.4,y-ry*1.3,rx*.15,ry*.28,sh(col,50),130)
def barrel(p,x,y,w,h):
    p.ell(x,y,w*.6,2,(0,0,0),90,blur=1); p.grad([(x-w/2,y-h),(x+w/2,y-h),(x+w/2,y),(x-w/2,y)],(150,98,54),(84,50,28),horizontal=True); p.ell(x,y-h,w/2,2,(110,70,40))
    for t in(.18,.5,.82): p.rect(x-w/2-.6,y-h*t-1,x+w/2+.6,y-h*t+.6,(70,72,82))
    p.lines([[(x-w/2+i*w/5,y-h),(x-w/2+i*w/5,y)] for i in range(1,5)],(60,36,22),.4,150)
def crate(p,x,y,w,h): p.rect(x,y-h,x+w,y,(150,104,60)); p.lines([[(x,y-h),(x+w,y)],[(x+w,y-h),(x,y)],[(x,y-h),(x+w,y-h),(x+w,y),(x,y),(x,y-h)]],(90,56,30),.7)
def sack(p,x,y,w,h,col=(196,170,120)): p.ell(x,y,w*.6,1.6,(0,0,0),80,blur=1); p.grad(None,sh(col,16),sh(col,-60),horizontal=True,ell=(x,y-h/2,w/2,h/2)); p.poly([(x-2,y-h+1),(x+2,y-h+1),(x+3.4,y-h-3),(x-3.4,y-h-3)],sh(col,-30)); p.line([(x-2.4,y-h+.6),(x+2.4,y-h+.6)],(110,80,50),.7)
def basket(p,x,y,rx,fill=None):
    p.ell(x,y,rx*1.1,1.6,(0,0,0),80,blur=1); p.poly([(x-rx,y-rx*.9),(x+rx,y-rx*.9),(x+rx*.8,y),(x-rx*.8,y)],(190,150,84)); p.lines([[(x-rx,y-rx*.9+i*2),(x+rx,y-rx*.9+i*2)] for i in range(int(rx*.45)+1)],(130,96,50),.5); p.ell(x,y-rx*.9,rx,rx*.28,(120,90,50))
    if fill:
        r=rr(int(x))
        for _ in range(int(rx*2)): p.ell(x+r.uniform(-rx*.8,rx*.8),y-rx*.9+r.uniform(-1.4,.6),1.1,.9,sh(fill,r.randint(-30,30)))
def cobweb(p,x,y,s,dx=1,dy=1):
    g=[[(x,y),(x+dx*s*math.cos(a),y+dy*s*math.sin(a))] for a in(0,.4,.8,1.2,1.57)]
    for k in(.35,.65,.95): g.append([(x+dx*s*k*math.cos(a),y+dy*s*k*math.sin(a)*(1-.12*math.sin(a*2))) for a in(0,.4,.8,1.2,1.57)])
    p.lines(g,(230,230,240),.35,110)
def lantern(p,x,y,lit=False,chain=10):
    p.line([(x,y-chain),(x,y)],(50,46,50),.6); p.poly([(x-3,y),(x+3,y),(x+4,y+2),(x-4,y+2)],(60,54,50)); p.rect(x-3,y+2,x+3,y+9,(255,214,110) if lit else (150,170,170)); p.lines([[(x-3,y+2),(x-3,y+9)],[(x+3,y+2),(x+3,y+9)],[(x,y+2),(x,y+9)]],(50,46,50),.6); p.rect(x-3.6,y+9,x+3.6,y+10.4,(60,54,50))
    if lit: p.ell(x,y+6,16,16,(255,190,90),70,blur=6)
def plate(p,x,y,r,col=(44,92,158)): p.ell(x,y,r,r,(236,232,220)); p.ell(x,y,r*.72,r*.72,col); p.ell(x,y,r*.4,r*.4,(236,232,220)); p.ell(x,y,r*.16,r*.16,(214,160,50))
def curtain(p,x0,y0,x1,y1,col,side=1):
    p.grad([(x0,y0),(x1,y0),(x1 if side>0 else x0+(x1-x0)*.5,y1),(x0+(x1-x0)*.5 if side>0 else x0,y1)],col,sh(col,-50)); p.lines([[(x0+(x1-x0)*t,y0),(x0+(x1-x0)*(.5+t*.5 if side>0 else t*.5),y1)] for t in(.25,.5,.75)],sh(col,-70),.5,170)
def bench(p,x0,y,x1,tile=(44,92,158)):
    p.rect(x0,y-12,x1,y,(226,214,186)); p.rect(x0-1,y-13,x1+1,y-10.6,(196,92,56)); p.rect(x0,y-22,x1,y-13,tile); p.lines([[(x0+i*4,y-22),(x0+i*4,y-13)] for i in range(int((x1-x0)/4)+1)]+[[(x0,y-17.5),(x1,y-17.5)]],(236,232,220),.5,200); p.rect(x0,y-1.4,x1,y,(150,138,116))
def ladder(p,x0,y0,x1,y1,w=7):
    p.line([(x0,y0),(x1,y1)],(120,78,40),1.2); p.line([(x0+w,y0),(x1+w,y1)],(96,58,30),1.2); n=int(abs(y1-y0)/7)
    p.lines([[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n),(x0+w+(x1-x0)*i/n,y0+(y1-y0)*i/n)] for i in range(1,n)],(140,92,50),.9)
def globe(p,x,y,r): p.line([(x,y+r),(x,y+r+5)],(120,78,40),1.4); p.ell(x,y+r+5,r*.8,1.2,(96,58,30)); p.grad(None,(120,170,190),(50,90,120),horizontal=True,ell=(x,y,r,r)); p.ell(x-r*.2,y-r*.1,r*.42,r*.5,(150,150,90)); p.ell(x+r*.4,y+r*.3,r*.2,r*.26,(150,150,90)); p.line([(x-r,y-r*.4),(x+r,y+r*.4)],(190,150,70),.5)
def skull(p,x,y,s=1,c=(226,220,200)): p.ell(x,y-2.6*s,2.6*s,2.6*s,c); p.rect(x-1.6*s,y-1.4*s,x+1.6*s,y,sh(c,-24)); p.ell(x-1*s,y-2.6*s,.7*s,.8*s,(20,14,24)); p.ell(x+1*s,y-2.6*s,.7*s,.8*s,(20,14,24))
def bones(p,x,y,seed):
    r=rr(seed)
    for _ in range(4):
        a=r.uniform(0,3.14); l=r.uniform(3,6); cx,cy=x+r.uniform(-8,8),y+r.uniform(-1.5,1.5); p.line([(cx-l*math.cos(a),cy-l*.3*math.sin(a)),(cx+l*math.cos(a),cy+l*.3*math.sin(a))],(220,214,196),1)
def arms(p,x,y,s=1): 
    p.line([(x-9*s,y-10*s),(x+9*s,y+10*s)],(170,174,190),1.1*s); p.line([(x+9*s,y-10*s),(x-9*s,y+10*s)],(170,174,190),1.1*s)
    p.poly([(x-6*s,y-8*s),(x+6*s,y-8*s),(x+6*s,y+1*s),(x,y+8*s),(x-6*s,y+1*s)],(150,36,44)); p.poly([(x-4.4*s,y-6.4*s),(x+4.4*s,y-6.4*s),(x+4.4*s,y+.4*s),(x,y+5.6*s),(x-4.4*s,y+.4*s)],(40,60,130))
    from PIL import ImageChops; p.put(ImageChops.subtract(p.mask(ell=(x,y-1.4*s,2.8*s,2.8*s)),p.mask(ell=(x+1.3*s,y-1.9*s,2.4*s,2.4*s))),(240,220,120))
def clock(p,x,y,h=78): p.grad(R(x-7,y-h,x+7,y),(126,78,40),(80,46,24),horizontal=True); p.poly([(x-8,y-h),(x,y-h-6),(x+8,y-h)],(96,58,30)); p.ell(x,y-h+9,5,5,(240,232,208)); p.line([(x,y-h+9),(x+2.4,y-h+6.6)],(20,14,14),.6); p.line([(x,y-h+9),(x,y-h+12.4)],(20,14,14),.6); p.rect(x-4,y-h+18,x+4,y-12,(30,18,14)); p.rect(x-8,y-3,x+8,y,(70,40,22))
def fireplace(p,x,y,w,h,night=False):
    p.grad(R(x-w/2,y-h,x+w/2,y),(196,184,160),(140,128,106)); p.bricks(x-w/2,y-h,x+w/2,y,8,4,(96,86,70),90); p.rect(x-w/2-3,y-h-3,x+w/2+3,y-h+1.4,(120,78,40)); p.poly(arch(x,y,w*.62,h*.66,1.0),(16,10,10)); p.ell(x,y-3,w*.34,h*.3,(255,130,40),150,blur=4)
    for k in(-1,1): p.line([(x+k*4,y-1),(x-k*7,y-3)],(60,34,20),1.6)
    p.poly([(x-w*.34,y-h+1.4),(x+w*.34,y-h+1.4),(x+w*.26,y-h-30),(x-w*.26,y-h-30)],(176,164,140))
def bottles(p,x0,y,x1,seed):
    r=rr(seed); x=x0
    while x<x1-2:
        w=r.uniform(2.4,4); h=r.uniform(6,11); c=r.choice([(70,120,60),(150,110,40),(60,90,110),(170,140,60),(120,60,40)])
        p.rect(x,y-h,x+w,y,c); p.rect(x+w*.3,y-h-2.6,x+w*.7,y-h,sh(c,-20)); p.rect(x+w*.1,y-h+1,x+w*.3,y-2,sh(c,60)); x+=w+r.uniform(.6,2)
def orange_tree(p,x,y,s=1):
    r=rr(int(x)); p.ell(x,y+1,10*s,2*s,(0,0,0),80,blur=1); p.poly([(x-7*s,y-12*s),(x+7*s,y-12*s),(x+5*s,y),(x-5*s,y)],(44,92,158)); p.rect(x-7.6*s,y-13.6*s,x+7.6*s,y-11.4*s,(236,232,220)); p.lines([[(x-6*s+i*3*s,y-11*s),(x-5*s+i*2.6*s,y-1)] for i in range(5)],(236,232,220),.5,200)
    p.line([(x,y-12*s),(x+1,y-34*s)],(96,66,40),2.2*s)
    for _ in range(46):
        a=r.uniform(0,6.28); d=r.uniform(0,1)**.6; p.ell(x+1+17*s*d*math.cos(a),y-44*s+14*s*d*math.sin(a),4*s,3*s,sh((46,110,56),r.randint(-22,26)))
    for _ in range(9):
        a=r.uniform(0,6.28); d=r.uniform(.2,.9); p.ell(x+1+15*s*d*math.cos(a),y-44*s+12*s*d*math.sin(a),1.7*s,1.7*s,(244,150,40))
def bush(p,x,y,rx,ry,col,flower=None,seed=0):
    r=rr(seed+int(x)); p.ell(x,y,rx,1.8,(0,0,0),80,blur=1)
    for _ in range(int(rx*ry*.5)):
        a=r.uniform(0,6.28); d=r.uniform(0,1)**.6; p.ell(x+rx*d*math.cos(a),y-ry+ry*d*math.sin(a),2.6,2,sh(col,r.randint(-26,26)))
    if flower:
        for _ in range(int(rx)): a=r.uniform(0,6.28); d=r.uniform(.1,.95); p.ell(x+rx*d*math.cos(a),y-ry+ry*d*math.sin(a),1.2,1.2,sh(flower,r.randint(-20,20)))
def fronds(p,x,y,n,L,a0,a1,col=(20,44,34),seed=0):
    r=rr(seed)
    for i in range(n):
        a=a0+(a1-a0)*i/max(1,n-1)+r.uniform(-.08,.08); l=L*r.uniform(.75,1); q=[]; 
        for t in range(9): u=t/8; q.append((x+l*u*math.cos(a),y+l*u*math.sin(a)+l*.35*u*u))
        w=l*.13; p.poly([(q[0][0],q[0][1])]+[(q[t][0]-w*math.sin(a)*math.sin(t/8*3.14),q[t][1]+w*math.cos(a)*math.sin(t/8*3.14)) for t in range(1,8)]+[q[8]]+[(q[t][0]+w*math.sin(a)*math.sin(t/8*3.14),q[t][1]-w*math.cos(a)*math.sin(t/8*3.14)) for t in range(7,0,-1)],sh(col,r.randint(-6,14)))
        p.line(q,sh(col,26),.4)
def beams(p,n,col=(92,58,32),y=22,x0=44,x1=356):
    for i in range(n):
        x=i*400/(n-1)-6; f=lambda v:x0+(v/400)*(x1-x0); p.poly([(x,0),(x+12,0),(f(x+12),y),(f(x),y)],col); p.line([(x+12,0),(f(x+12),y)],sh(col,-40),.6)
