import numpy as np, json, wave
SR=44100; DUR=26.0; N=int(SR*DUR); t=np.arange(N)/SR
out=np.zeros((N,2))
rng=np.random.default_rng(7)
def add(sig,start,gain=1.0,pan=0.0):
    i=int(start*SR); j=min(N,i+len(sig)); s=sig[:j-i]*gain
    out[i:j,0]+=s*(1-pan)*0.5*2**0.5*0.7; out[i:j,1]+=s*(1+pan)*0.5*2**0.5*0.7
def env(n,a,d):
    e=np.ones(n); A=int(a*SR); e[:A]=np.linspace(0,1,A) if A else 1; e*=np.exp(-np.arange(n)/SR/d); return e
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0.0
    for k in range(len(x)): s=(1-a)*x[k]+a*s; y[k]=s
    return y
def kick():
    n=int(.45*SR); tt=np.arange(n)/SR; f=48+90*np.exp(-tt*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-tt*7.5)*1.0
def clap():
    n=int(.25*SR); x=rng.standard_normal(n); x=x-lp(x,1200); return x*env(n,0.001,0.06)*0.35
def hat():
    n=int(.06*SR); x=rng.standard_normal(n); x=x-lp(x,7000); return x*env(n,0.0005,0.015)*0.18
def note(f,dur,kind='pad'):
    n=int(dur*SR); tt=np.arange(n)/SR
    if kind=='pad':
        x=sum(np.sign(np.sin(2*np.pi*f*d*tt))*0.0+ (2*((f*d*tt)%1)-1) for d in (0.996,1.0,1.004))/3
        x=lp(x,1400); e=np.minimum(1,tt/0.35)*np.minimum(1,(dur-tt)/0.4); return x*e*0.16
    if kind=='bass':
        x=np.sin(2*np.pi*f*tt)+0.25*np.sin(4*np.pi*f*tt); return x*env(n,0.004,0.16)*0.42
    if kind=='bell':
        x=np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*f*2.01*tt)+0.12*np.sin(2*np.pi*f*3.98*tt); return x*env(n,0.002,0.5)*0.14
def hz(m): return 440*2**((m-69)/12)
# chords C G Am F (pad voicings), roots
CH=[([60,64,67,72],48),([59,62,67,71],43),([57,60,64,69],45),([57,60,65,69],41)]
# intro pad (0-3): Am add9 swell + riser
for m in [57,64,69,71]: add(note(hz(m),3.1,'pad'),0,0.9*0.8)
r=rng.standard_normal(int(2.6*SR)); r=r-lp(r,2500); rt=np.arange(len(r))/SR; add(r*(rt/2.6)**2*0.12,0.4)
# hit at 3.0
add(kick()*1.2,3.0); add(clap()*1.2,3.0)
bar=2.0
T0,T1=3.0,21.5
k=0; tb=T0
while tb<T1-0.01:
    notes,root=CH[k%4]
    for m in notes: add(note(hz(m),bar,'pad'),tb,1.0)
    for e in range(8):
        te=tb+e*0.25
        if te>=T1: break
        add(note(hz(root-12 if e%2==0 else root),0.24,'bass'),te,0.9)
    k+=1; tb+=bar
b=T0
while b<T1-0.01:
    i=round((b-T0)/0.5)
    dark=13.0<=b<17.0
    add(kick(),b,0.85 if not dark else 0.95)
    if i%2==1: add(clap(),b,0.9)
    add(hat(),b+0.25,1.0,0.3); 
    if not dark: add(hat(),b+0.125,0.5,-0.3); add(hat(),b+0.375,0.5,-0.3)
    b+=0.5
# bell arpeggio in end + bars
for j,m in enumerate([72,76,79,84,79,76,72,67]):
    add(note(hz(m),1.2,'bell'),T1+0.25*j,1.0,(-1)**j*0.3)
add(kick()*1.1,T1); 
for m in [48,60,64,67,72,76]: add(note(hz(m),4.5,'pad'),T1,0.9)
# tap ticks
M=json.load(open('cap/meta.json'))
taps=[4.4,4.9,6.0,17.75]+[18.7+i*.4 for i in range(len(M['lena_taps']))]
for tt in taps:
    n=int(.03*SR); x=np.sin(2*np.pi*2400*np.arange(n)/SR)*env(n,0.0005,0.006); add(x,tt,0.25)
# whoosh at pushes
for tw in [6.15,9.0,13.0,17.1,18.05]:
    n=int(.45*SR); x=rng.standard_normal(n); x=lp(x,1800)-lp(x,300); e=np.sin(np.pi*np.arange(n)/n)**2; add(x*e*0.5,tw-0.1)
# master
fade=np.ones(N); fs=int(24.6*SR); fade[fs:]=np.linspace(1,0,N-fs)
out*=fade[:,None]; out=np.tanh(out*1.3); out/=np.abs(out).max()/0.89
w=wave.open('music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
print('ok')
