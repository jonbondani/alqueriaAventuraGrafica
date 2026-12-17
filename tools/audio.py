"""Banda sonora con síntesis FM de dos operadores (aire de tarjeta AdLib). python3 tools/audio.py"""
import numpy as np, wave, subprocess, os
SR=22050; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public','assets','snd'); os.makedirs(OUT,exist_ok=True)
N={n:i for i,n in enumerate(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'])}
def hz(s): return 0 if s=='-' else 440*2**((N[s[:-1]]+12*(int(s[-1])-4)-9)/12)
def fm(f,n,ratio=2.0,idx=1.6,dec=3.0):
    if f==0: return np.zeros(n)
    t=np.arange(n)/SR; e=np.exp(-t*dec); a=np.minimum(1,t/.012)
    return np.sin(2*np.pi*f*t+idx*e*np.sin(2*np.pi*f*ratio*t))*a*(.35+.65*e)
def sq(f,n,duty=.5,ph=0): return fm(f,n,1.0,2.2,6)
def tune(mel,bass,beat,duty=.35,gap=.12,slice_=.018):
    """Melodía (timbre de laúd) sobre bajo y quintas sostenidas"""
    T=int(sum(l for _,l in mel)*beat*SR)+SR; out=np.zeros(T); pos=0
    for m,l in mel:
        n=int(beat*l*SR); tail=min(T-pos,n+int(.5*SR))
        out[pos:pos+tail]+=fm(hz(m),tail,3.0,1.8,3.2 if bass else 1.2)*(.55 if bass else .8); pos+=n
    if bass:
        nb=int(beat*4*SR); k=0; pos2=0
        while pos2<pos:
            f=hz(bass[k%len(bass)]); n=min(nb,T-pos2); out[pos2:pos2+n]+=fm(f,n,1.0,1.2,1.4)*.42+fm(f*1.5,n,2.0,.6,2.0)*.16; pos2+=nb; k+=1
    return out[:pos+int(.4*SR)]
def save(name,x,vol=.28):
    x=np.convolve(x/max(1e-6,np.abs(x).max()),np.ones(3)/3,'same')*vol*1.6; p=f'/tmp/{name}.wav'
    w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-c:a','libvorbis','-q:a','3',f'{OUT}/{name}.ogg'],check=True)
# Título: modo frigio dominante de Mi (aire andalusí)
A=[('E4',2),('F4',1),('G#4',1),('A4',2),('G#4',1),('F4',1),('E4',3),('-',1),('B4',2),('C5',1),('B4',1),('A4',2),('G#4',1),('F4',1),('E4',4),
   ('A4',2),('B4',1),('C5',1),('D5',2),('C5',1),('B4',1),('A4',1),('G#4',1),('F4',1),('G#4',1),('E4',4),('F4',1),('E4',1),('D4',1),('F4',1),('E4',4)]
save('sintonia1',np.tile(tune(A,['E2','E2','F2','E2','A2','A2','F2','E2'],.23),2))
save('sintonia3',tune([('E4',1),('G#4',1),('B4',1),('E5',2),('D5',1),('C5',1),('B4',1),('A4',1),('G#4',1),('F4',1),('E4',6),('-',2)],['E2','A2','E2','E2'],.26))
r=np.random.RandomState(1)
amb=[]; 
for n in ['E3','-','-','F3','-','E3','-','-','B2','-','-','C3','-','B2','-','-']: amb.append((n,4))
save('ambiente',tune(amb,None,.42,duty=.12,gap=.55),.16)
save('cripta',tune([(n,6) for n in ['E2','F2','E2','-','A#2','A2','-','F2']],None,.4,duty=.08,gap=.3),.2)
save('final',tune([('E4',1),('G#4',1),('B4',1),('E5',3),('C#5',1),('B4',1),('A4',2),('G#4',1),('A4',1),('B4',2),('E5',6)],['E2','A2','B2','E2'],.24))
def noise(n): return np.sign(r.rand(n)-.5)
def step(f): n=int(.05*SR); return noise(n)*(np.arange(n)<n*f)*np.linspace(1,0,n)
for nm,f in(('step',.4),('step_wood',.8),('step_grass',.25),('step_rug',.2)): save(nm,step(f),.2)
save('medal',np.concatenate([sq(hz(n),int(.07*SR),.3) for n in('E5','G#5','B5','E6','B5','E6')]))
save('coger',np.concatenate([sq(hz(n),int(.05*SR),.3) for n in('A5','E6')]))
n=int(.7*SR); f=np.linspace(260,70,n); save('puerta',np.where((np.cumsum(f)/SR)%1<.2,1.,-1.)*((np.arange(n)//400)%2))
n=int(2.2*SR); k=np.arange(n); save('mecanismo',np.where((k%int(SR*.11))<260,noise(n),0)+sq(46,n,.5)*np.linspace(.2,1,n)*(k>SR*.9),.3)
n=int(2.6*SR); f=520-260*np.linspace(0,1,n)**.6+18*np.sin(np.arange(n)/SR*2*np.pi*5); save('espectro',np.where((np.cumsum(f)/SR)%1<.15,1.,-1.)*np.minimum(1,np.linspace(0,6,n))*np.linspace(1,0,n)**.5,.3)
print(sorted(os.listdir(OUT)))
