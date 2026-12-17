"""Isabel (con esqueleto y ciclos de animación) y el Espectro del Marqués."""
import math
from paint import *
FW,FH=44,68
SK,SKs=(238,186,146),(198,138,106); HA,HAs=(92,52,30),(56,30,20); JK,JKs=(126,146,86),(86,104,60); SH=(244,236,212)
TR,TRs=(74,88,134),(50,60,100); BT,BTs=(104,64,38),(66,40,26); BAG=(176,118,58); STRAP=(120,74,40); DK=(40,22,22)
def ang(x,y,L,a): r=math.radians(a); return (x+L*math.sin(r),y+L*math.cos(r))
def leg_side(p,hx,hy,a,b,far):
    k=ang(hx,hy,11,a); an=ang(k[0],k[1],10.5,a-b); t=TRs if far else TR; bt=BTs if far else BT
    p.line([(hx,hy),k,an],t,5.6); m=(k[0]+(an[0]-k[0])*.5,k[1]+(an[1]-k[1])*.5); p.line([m,an],bt,5.6)
    fr=math.radians(a-b); p.line([an,(an[0]+4.6*math.cos(fr),an[1]-4.6*math.sin(fr)+.8)],bt,3.6)
def arm_side(p,sx,sy,a,b,far):
    e=ang(sx,sy,8.5,a); h=ang(e[0],e[1],8,a+b); p.line([(sx,sy),e,h],JKs if far else JK,4.6); p.ell(h[0],h[1],2.4,2.4,SKs if far else SK)
def head_side(p,o,mouth=0):
    y=o; p.line([(15.5,9+y),(11.2,14+y),(11.8,22+y)],HAs,3.6); p.ell(11.4,15.5+y,1.9,1.2,(196,60,50))
    p.ell(20.5,11+y,7.6,8.2,HA); p.rect(20.6,17+y,24.6,22.5+y,SKs); p.ell(23.8,12.2+y,6,7.2,SK); p.ell(29.6,13.6+y,1.4,1.3,SK)
    p.ell(21.5,6.8+y,7.6,4.6,HA); p.ell(18,10+y,3.2,6,HA); p.ell(21.2,13+y,1.2,1.8,SKs)
    p.ell(26.6,11.6+y,.95,1.4,DK); p.line([(25.4,9.4+y),(28.2,9.2+y)],HAs,.8)
    if mouth: p.ell(27.8,16.6+y,1.1,.6+.4*mouth,(120,36,40))
    else: p.line([(26.4,16.5+y),(28.8,16.3+y)],(150,60,60),.9)
def lado(legA=(0,0),legB=(0,0),armA=(0,8),armB=(0,8),bob=0,mouth=0):
    p=P(FW,FH,8); p.ell(22,65.6,10,1.6,(0,0,0),70)
    arm_side(p,22.5,24+bob,*armB,True); leg_side(p,21.5,41+bob,*legB,True); leg_side(p,21.5,41+bob,*legA,False)
    p.poly([(16.4,21+bob),(27,21+bob),(28.2,31+bob),(27.4,42.5+bob),(16,42.5+bob),(15.4,31+bob)],JK)
    p.poly([(24.4,21+bob),(27,21+bob),(28.2,31+bob),(27.4,42.5+bob),(25,42.5+bob)],SH); p.rect(16,39.6+bob,27.5,41.4+bob,BTs)
    p.poly([(12,33.5+bob),(18.2,33.5+bob),(18.6,42+bob),(12.4,42+bob)],BAG); p.line([(26,21.5+bob),(15.5,34+bob)],STRAP,1.5)
    head_side(p,bob,mouth); arm_side(p,21.5,24+bob,*armA,False); return sprite(p)
def cara(p,o,eyes=0,mouth=0,look=0):
    p.ell(22,11+o,8.2,8.6,HA); p.rect(20,18+o,24,23+o,SKs); p.ell(22,12.6+o,6.1,7.1,SK)
    p.ell(22,6.6+o,7.8,4.4,HA); p.ell(15.6,11.5+o,2.1,5.4,HA); p.ell(28.4,11.5+o,2.1,5.4,HA); p.poly([(17,8+o),(22,6+o),(24,9.5+o),(19,10+o)],HA)
    for x in(19.4,24.6):
        if eyes==1: p.line([(x-1.1,12.2+o),(x+1.1,12.2+o)],DK,.8)
        else: p.ell(x,12.2+o,1.25,1.5,(250,250,250)); p.ell(x+look*.6,12.3+o,.8,1.15,DK)
        p.line([(x-1.3,9.9+o),(x+1.3,9.9+o)],HAs,.7)
    p.ell(22,14.6+o,.8,.6,SKs)
    if mouth: p.ell(22,17+o,1.3,.5+.4*mouth,(120,36,40))
    else: p.line([(20.6,16.9+o),(23.4,16.9+o)],(150,60,60),.9)
def nuca(p,o):
    p.ell(14.4,12.6+o,1.3,1.9,SKs); p.ell(29.6,12.6+o,1.3,1.9,SKs); p.rect(20,18+o,24,23+o,SKs); p.ell(22,11.4+o,8.2,8.8,HA)
    p.line([(22,10+o),(22,25+o)],HAs,4.2); p.ell(22,12+o,2.3,1.3,(196,60,50)); p.line([(17,6+o),(19,9+o)],HAs,.7); p.line([(27,6+o),(25,9+o)],HAs,.7)
def piernas(p,bob,liftL=0,liftR=0,crouch=0):
    for x,l,s in((18.4,liftL,-1),(25.6,liftR,1)):
        hy=41+bob; fy=64-l; kx=x+s*crouch*.55
        p.line([(x,hy),(kx,(hy+fy)/2),(x,fy-2)],TRs if l>1.4 else TR,6.2); p.line([(x,max(hy+4,fy-8)),(x,fy-1.4)],BT,6.2); p.ell(x+s*.5,fy+.4,3.7,1.9,BTs)
def frente(bob=0,liftL=0,liftR=0,sw=0,eyes=0,mouth=0,look=0,armR=None):
    p=P(FW,FH,8); p.ell(22,65.6,11,1.7,(0,0,0),70); piernas(p,bob,liftL,liftR); b=bob
    p.poly([(14,22+b),(30,22+b),(31,32+b),(29.6,42.6+b),(14.4,42.6+b),(13,32+b)],JK); p.poly([(19.6,22+b),(24.4,22+b),(23.8,40+b),(20.2,40+b)],SH)
    p.line([(19.6,22+b),(20.4,34+b)],JKs,.8); p.line([(24.4,22+b),(23.6,34+b)],JKs,.8); p.rect(14.4,39.6+b,29.6,41.6+b,BTs); p.rect(21,39.4+b,23,41.8+b,(220,180,70))
    p.line([(28.4,22.4+b),(15.4,37.6+b)],STRAP,1.6); p.poly([(10.4,36+b),(16.6,36+b),(16.8,44.4+b),(10.6,44.4+b)],BAG); p.rect(10.4,36+b,16.6,38+b,STRAP)
    p.line([(14.6,24+b),(12.2,32+b+sw*.5),(12.4,39+b+sw)],JK,4.6); p.ell(12.4,40+b+sw,2.4,2.4,SK)
    if armR: p.line([(29.4,24+b)]+[(x,y+b) for x,y in armR],JK,4.6); p.ell(armR[-1][0],armR[-1][1]+b,2.5,2.5,SK)
    else: p.line([(29.4,24+b),(31.8,32+b-sw*.5),(31.6,39+b-sw)],JK,4.6); p.ell(31.6,40+b-sw,2.4,2.4,SK)
    cara(p,b,eyes,mouth,look); return sprite(p)
def espalda(bob=0,liftL=0,liftR=0,sw=0,armL=None,armR=None,crouch=0):
    p=P(FW,FH,8); p.ell(22,65.6,11,1.7,(0,0,0),70); piernas(p,bob,liftL,liftR,crouch); b=bob
    p.poly([(14,22+b),(30,22+b),(31,32+b),(29.6,42.6+b),(14.4,42.6+b),(13,32+b)],JK); p.line([(22,23+b),(22,39+b)],JKs,.8); p.rect(14.4,39.6+b,29.6,41.6+b,BTs)
    p.line([(15.6,22.4+b),(28.6,37.6+b)],STRAP,1.6); p.poly([(27.4,36+b),(33.6,36+b),(33.4,44.4+b),(27.2,44.4+b)],BAG); p.rect(27.4,36+b,33.6,38+b,STRAP)
    for sx,arm,d in((14.6,armL,-1),(29.4,armR,1)):
        if arm: p.line([(sx,24+b)]+[(x,y+b) for x,y in arm],JK,4.6); p.ell(arm[-1][0],arm[-1][1]+b,2.5,2.5,SK)
        else: p.line([(sx,24+b),(sx+d*2.4,32+b+d*sw*.5),(sx+d*2.2,39+b+d*sw)],JK,4.6); p.ell(sx+d*2.2,40+b+d*sw,2.4,2.4,SK)
    nuca(p,b); return sprite(p)
def flip(a): return a[:,::-1].copy()
def isabel(out):
    S=lambda n,fr: sheet(fr,f'{out}/isabel_{n}.png')
    wr=[]
    for i in range(6):
        f=2*math.pi*i/6; a=30*math.sin(f); b=30*math.sin(f+math.pi)
        wr.append(lado((a,max(0,38*math.cos(f))+4),(b,max(0,38*math.cos(f+math.pi))+4),(-.8*a,14),(-.8*b,14),bob=-abs(math.cos(f))*1.2))
    S('wr',wr); S('wl',[flip(x) for x in wr])
    cyc=[(0,0,0),(2.6,0,-1),(1.2,0,-.5),(0,0,0),(0,2.6,-1),(0,1.2,-.5)]
    S('wd',[frente(bob=b,liftL=l,liftR=r,sw=(l-r)*.8) for l,r,b in cyc]); S('wu',[espalda(bob=b,liftL=l,liftR=r,sw=(l-r)*.8) for l,r,b in cyc])
    S('d',[frente()]); S('u',[espalda()]); r=lado(); S('r',[r]); S('l',[flip(r)])
    tk=[0,1,2,1,0,2]; hand=[None,[(33,29),(35,23)],[(33,30),(36,25)],None,[(33,29),(35,23)],None]
    S('td',[frente(mouth=m,armR=h,bob=-.4*(m>0)) for m,h in zip(tk,hand)]); S('tu',[espalda(bob=-.5*(m>0)) for m in tk])
    tr=[lado(mouth=m,armA=(20+10*(m>0),70+10*m),bob=-.4*(m>0)) for m in tk]; S('tr',tr); S('tl',[flip(x) for x in tr])
    reach=espalda(armR=[(33,19),(33.6,11)]); 
    for n in('push','open','close'): S(n,[reach])
    S('pull',[espalda(armL=[(11,19),(11.4,12)],armR=[(33,19),(32.6,12)],bob=1)])
    S('pick',[espalda(bob=8,crouch=7,armL=[(12,31),(15,37)],armR=[(32,31),(29,37)])])
    S('give',[lado(armA=(a,b)) for a,b in((20,30),(50,30),(72,18),(80,10),(72,18),(50,30))])
    S('cool',[frente(),frente(eyes=1),frente(look=1),frente(look=1,armR=[(33,30),(30,36)]),frente(look=-1),frente(eyes=1)])
def espectro(path):
    fr=[]
    for i in range(4):
        s=math.sin(i*math.pi/2); p=P(48,78,8); G0,G1,G2,GD=(214,244,250),(150,214,232),(96,160,200),(40,70,110); x=24+s*.8; o=1.5*abs(s)
        p.poly([(x-11,26+o),(x+11,26+o),(x+15+s*2,50),(x+13+s*3,76),(x-13+s*3,76),(x-15+s*2,50)],G2); p.poly([(x-4,28+o),(x+4,28+o),(x+6,76),(x-6,76)],G1)
        p.poly([(x-11,26+o),(x-6,26+o),(x-9,60),(x-14,58)],GD,120)
        p.ell(x,24.5+o,10,3.6,G0); p.ell(x,25.6+o,7,2.2,G1)
        p.ell(x,16+o,6.2,7.4,G0); p.ell(x-2.5,15.4+o,1.6,2,GD); p.ell(x+2.5,15.4+o,1.6,2,GD); p.poly([(x-1.4,19.4+o),(x+1.4,19.4+o),(x,23.4+o)],GD); p.line([(x-3,18.6+o),(x+3,18.6+o)],GD,.8)
        p.ell(x,9.6+o,12,2.6,G2); p.poly([(x-6.4,1.6+o),(x+6.4,1.6+o),(x+6.8,9.6+o),(x-6.8,9.6+o)],G2); p.rect(x-6.8,7.4+o,x+6.8,9+o,G0)
        p.poly([(x+5,3+o),(x+14,-1+o+s),(x+15,3+o+s),(x+7,7+o)],G0)
        p.line([(x+10,29+o),(x+15,37+o+s),(x+17,43+o+s*2)],G1,3.4); p.ell(x+17.2,44+o+s*2,2.2,2.2,G0)
        fr.append(sprite(p,colors=10,outline=GD,ghost=True))
    sheet(fr,path)
if __name__=='__main__':
    import os; os.makedirs('/tmp/pj',exist_ok=True); isabel('/tmp/pj'); espectro('/tmp/pj/espectro.png')
    ns=['wr','wd','wu','td','tr','give','cool']; c=Image.new('RGB',(88*6+420,136*len(ns)),(90,110,120))
    for j,n in enumerate(ns):
        im=Image.open(f'/tmp/pj/isabel_{n}.png'); c.paste(im,(0,j*136),im)
    x=540
    for n in('pick','push','pull','u','l'):
        im=Image.open(f'/tmp/pj/isabel_{n}.png'); c.paste(im,(x,0 if n in('pick','push','pull') else 140),im); x+=92 if n!='pull' else -184
    im=Image.open('/tmp/pj/espectro.png'); c.paste(im,(540,300),im); c.save('/tmp/pj.png')
