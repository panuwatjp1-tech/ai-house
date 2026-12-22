import re,json,numpy as np
src=open('../snd.py').read(); head=src[:src.index('# drone')]; head=re.sub(r'D=20\.6','D=92.9',head); exec(head)
from scipy.signal import butter,sosfilt
import subprocess
CS,CL,VE=json.load(open('cap.json')); c=[x+.12 for x in CS]; sc=[220*2**(k/7) for k in range(22)]
def curve(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
for f,g in((55,.5),(82.4,.3),(110.3,.22),(164.8,.1)): wet+=np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.17*t+f))*g*.15*curve([(0,.3),(1,1),(c[20],1),(c[24],.7),(c[27],1),(92,.8)])
def mel(a,b,pat,step=.42,g=.13):
    i=0;x=a
    while x<b-.3:
        k=pat[i%len(pat)]
        if k is not None: put(wet,ranat(sc[k]),x,g)
        i+=1;x+=step
def war(a,b,bt=.8,g=.62):
    x=a
    while x<b-.2:
        put(wet,drum(58),x,g)
        for o,h in((.5,.45),(.75,.6)): put(wet,drum(92,.2),x+o*bt,g*h)
        x+=bt
put(wet,gong(),0,.5); mel(.6,c[3],[7,9,11,None,9,7,8,4]); put(wet,gong(98,3),c[2],.35)
n=int((c[4]-c[3])*sr); put(dry,noise(n,140,2600)*np.hanning(n),c[3],.4); put(wet,gong(73,2.4),c[3],.6); war(c[3],c[4],.8,.45)
mel(c[4],c[7],[4,None,7,9,None,8,7,None,5,4,None,7]); put(wet,gong(65,3),c[6],.45); put(dry,whoosh(1.9,120,1200),c[6],.4)
mel(c[7],c[9],[4,None,3,None,2,None],.5,.11); put(wet,gong(65,3),c[8],.35)
put(wet,drum(44,.9),c[9],1.); put(wet,gong(131,5),c[9],.75); put(dry,whoosh(1.8,200,2600),c[9],.4); mel(c[9],c[10],[18,16,14,12,11,9],.3,.14)
put(dry,whoosh(1.4,400,4000),c[10],.35); mel(c[10],c[13],[7,9,11,12,None,14,12,11,None,9],.4,.13); put(wet,gong(98,3),c[11],.4)
for f in(220,330,440): n=int((c[14]-c[13]+1)*sr); put(wet,np.sin(2*np.pi*f*np.arange(n)/sr)*np.hanning(n),c[13],.05)
mel(c[13],c[17],[7,None,9,None,11,None,8,None],.38,.12); n=int((c[17]-c[15])*sr); put(dry,noise(n,90,700)*np.hanning(n),c[15],.4)
R2=np.random.default_rng(5)
for i in range(16): put(wet,ranat(R2.uniform(700,1500)),c[15]+R2.uniform(0,2.8),.05)
put(wet,gong(131,4),c[17]+.5,.7); mel(c[17]+.4,c[18],[7,9,11,14,16,18],.22,.17)
war(c[18],c[20],.8,.4); mel(c[18],c[20],[7,9,11,12,14,12,11,9],.4,.14); put(wet,drum(44,.9),c[19],1.); put(wet,gong(98,5),c[19],.75)
put(wet,gong(131,4),c[20],.5); mel(c[20],c[23],[7,9,11,14,None,12,11,9,8,None],.38,.13)
for i in range(int((c[24]-c[23])/.25)): put(wet,ranat(1320 if i%2 else 1100),c[23]+i*.25,.08)
put(wet,gong(65,3),c[23]+1.2,.4); mel(c[24],c[27],[7,None,9,11,None,12,14,16],.4,.13); put(wet,gong(131,4),c[26],.5)
for i,g in((27,.45),(28,.5),(30,.5)): put(wet,gong(98,3),c[i],g); put(dry,whoosh(.7,300,2500),c[i],.25)
mel(c[28],c[31],[7,9,11,None,12,11,9,None],.36,.12); put(wet,gong(65,3),c[31],.75); war(c[31],c[34],.9,.42)
for k in range(3): put(wet,drum(80,.25),c[34]+.1+k*.2,.6)
mel(c[35],c[41],[7,None,9,None,11,9,8,None],.4,.12)
for i in(35,37,39): put(wet,drum(70,.35),c[i],.6); put(wet,ranat(sc[14]),c[i],.16)
war(c[41],c[43],.6,.45); n=int((D-c[43])*sr); put(dry,noise(n,300,6000)*np.minimum(1,np.arange(n)/sr/.5),c[43],.13); put(wet,gong(65,4),c[43],.6)
for q in(.15,2.05,3.95): put(dry,noise(int(2*sr),30,220)*np.exp(-np.arange(int(2*sr))/sr/.6),c[43]+q,1.3)
war(c[44],c[44]+3,1.,.4)
L=[]
for s in(2,3):
    q=np.random.default_rng(s); n=int(2.4*sr); ir=q.normal(size=n)*np.exp(-np.arange(n)/sr/.6); ir=sosfilt(butter(2,4500,fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); m=N+n
    L.append(dry+wet*.85+.36*np.fft.irfft(np.fft.rfft(wet+dry*.3,m)*np.fft.rfft(ir,m),m)[:N])
x=np.stack(L,1); x=np.tanh(x/np.percentile(np.abs(x),99.8)*.95)*.85; x*=np.minimum(1,(D-t)/.6)[:,None].clip(0,1)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-af','loudnorm=I=-16:TP=-2','-ar','44100','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32); V=np.zeros(N); o=int(.12*sr); m=min(len(v),N-o); V[o:o+m]=v[:m]
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),V**2).clip(0)); duck=1-.62*np.clip(e/.06,0,1); duck=sosfilt(butter(1,4,fs=sr,output='sos'),duck)
bed=x*duck[:,None]*.30; print('voice/bed dB',20*np.log10(np.sqrt((V[e>.03]**2).mean())/np.sqrt((bed[e>.03]**2).mean())))
wavfile.write('m2.wav',sr,(np.clip(V[:,None]+bed,-1,1)*32767).astype(np.int16))
