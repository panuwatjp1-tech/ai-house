import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
sr=44100; D=20.6; N=int(D*sr); r=np.random.default_rng(1); t=np.arange(N)/sr; dry=np.zeros(N); wet=np.zeros(N)
def put(b,x,at,g=1):
    i=int(at*sr); n=min(len(x),N-i)
    if n>0: b[i:i+n]+=x[:n]*g
def env(n,a,d): u=np.arange(n)/sr; return np.minimum(1,u/a)*np.exp(-u/d)
def drum(f=62,d=.42):
    n=int(1.3*sr); u=np.arange(n)/sr; return (np.sin(2*np.pi*(f*u+26*(1-np.exp(-u*32))/32*3))*env(n,.002,d)+sosfilt(butter(2,[250,1600],'band',fs=sr,output='sos'),r.normal(size=n))*env(n,.001,.035)*.9)
def gong(f=98,d=3.):
    n=int(6*sr); u=np.arange(n)/sr; return sum(np.sin(2*np.pi*f*k*u+i)*np.exp(-u/(d/(1+.35*i)))*a for i,(k,a) in enumerate(((1,1),(1.51,.6),(2.02,.55),(2.74,.4),(3.41,.25),(5.1,.12))))*np.minimum(1,u/.006)/2
def ranat(f):
    n=int(1.2*sr); u=np.arange(n)/sr; return (np.sin(2*np.pi*f*u)*np.exp(-u/.34)+.35*np.sin(2*np.pi*f*3.93*u)*np.exp(-u/.06))*np.minimum(1,u/.002)
def noise(n,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),r.normal(size=n))
def whoosh(d,lo,hi): n=int(d*sr); return noise(n,lo,hi)*np.sin(np.pi*np.linspace(0,1,n)**1.6)**2
# drone
for f,g in((55,.5),(82.4,.3),(110.3,.22),(164.8,.1)): wet+=np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.17*t+f))*g*.17*np.interp(t,[0,.6,4.6,14,18,20.6],[.2,.8,1.1,1.1,.8,.5])
put(wet,gong(),0,.5)
sc=[220*2**(k*1.2/6.0*6/7/1.0286) for k in range(20)]; sc=[220*2**(k/7) for k in range(20)] # 7-tone equal Thai tuning
mel=[(0,7),(.4,9),(.8,11),(1.4,9),(1.8,7),(2.2,8),(2.6,4)]
for at,k in mel: put(wet,ranat(sc[k]),.6+at,.19)
put(dry,whoosh(1.4,200,1400),3.3,.35)
# war drums
b=4.6
while b<9.3:
    put(wet,drum(58),b,.75)
    for o,g in((.4,.35),(.6,.45)): put(wet,drum(92,.2),b+o,g)
    b+=.8
put(wet,gong(73,2.4),4.6,.75); put(dry,noise(int(4.9*sr),90,420)*np.hanning(int(4.9*sr)),4.6,.35)
for k in np.arange(9.4,11.2,.2): put(wet,drum(105,.14),k,.3+.2*(k-9.4))
for i in range(42): put(dry,whoosh(.32,1500,6000),9.45+i*.045+r.uniform(0,.04),.13)
# flowers bloom
put(wet,gong(131,4),11.2,.7); put(wet,drum(50,.7),11.2,.8)
for i,k in enumerate([7,9,11,12,14,16,14,12,11,12,14,16,18]): put(wet,ranat(sc[k]),11.3+i*.24,.2)
for f in(220,330,440,554): 
    n=int(4*sr); put(wet,np.sin(2*np.pi*f*np.arange(n)/sr+.8*np.sin(2*np.pi*5*np.arange(n)/sr)*.15)*np.hanning(n),11.1,.05)
# flood
n=int(6*sr); w=noise(n,120,2600)*np.interp(np.arange(n)/sr,[0,1.2,2.4,4,6],[.1,.9,1,.5,.25])*(1+.35*np.sin(2*np.pi*.45*np.arange(n)/sr)); put(dry,w,14.6,.42); put(wet,drum(44,.9),14.6,1.); put(wet,gong(98,3),14.6,.4)
for at,k in((17.6,7),(18.0,9),(18.4,11),(18.8,14)): put(wet,ranat(sc[k]),at,.22)
put(wet,gong(98,3),18.9,.5)
L=[]
for s in(2,3):
    q=np.random.default_rng(s); n=int(2.4*sr); ir=q.normal(size=n)*np.exp(-np.arange(n)/sr/.6); ir=sosfilt(butter(2,4500,fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum())
    m=N+n; L.append((dry+wet*.85+.38*np.fft.irfft(np.fft.rfft(wet+dry*.3,m)*np.fft.rfft(ir,m),m)[:N]))
x=np.stack(L,1); x=np.tanh(x/np.percentile(np.abs(x),99.7)*.95)*.85; x*=np.minimum(1,(D-t)/.5)[:,None].clip(0,1); wavfile.write('m.wav',sr,(x*32767).astype(np.int16))
