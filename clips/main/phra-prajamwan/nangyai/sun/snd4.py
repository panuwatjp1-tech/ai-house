import re,json,numpy as np
src=open('../snd.py').read(); head=src[:src.index('# drone')]; head=re.sub(r'D=20\.6','D=92.00',head); exec(head)
from scipy.signal import butter,sosfilt
import subprocess
CS,CL,VE=json.load(open('cap.json')); c=[x+.12 for x in CS]; sc=[220*2**(k/7) for k in range(22)]
def curve(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
for f,g in((55,.5),(82.4,.3),(110.3,.22),(164.8,.1)): wet+=np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.17*t+f))*g*.15*curve([(0,.3),(1,1),(c[20],1),(c[25],.7),(c[29],1),(90,.8)])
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
put(wet,gong(),0,.5); mel(.6,c[5],[7,9,11,None,9,7,8,4,None,7,9,None]); put(wet,gong(131,4),c[2],.4); put(wet,gong(98,3),c[3],.4)
put(wet,gong(73,2.4),c[6],.7); war(c[6],c[8],.7,.6); put(dry,whoosh(1.2,300,2400),c[7],.4); mel(c[7],c[8],[16,14,12,11],.25,.12)
war(c[8],c[10],.8,.4)
for i in range(22): put(dry,whoosh(.32,1500,6000),c[8]+i*.11,.13)
put(wet,gong(131,4),c[9],.6); put(wet,gong(131,5),c[10],.7); mel(c[10],c[14],[7,9,11,14,None,12,11,9,8,None,9,11],.38,.13)
for f in(220,330,440,554): n=int(4*sr); put(wet,np.sin(2*np.pi*f*np.arange(n)/sr)*np.hanning(n),c[10]-.3,.05)
put(wet,gong(98,3),c[13],.45); put(wet,drum(50,.6),c[14],.7); put(wet,ranat(sc[14]),c[14],.15)
n=int((c[16]-c[15]+.5)*sr); put(dry,noise(n,500,7000)*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/sr/.25),c[15],.2); put(dry,noise(int(1.6*sr),30,220)*np.exp(-np.arange(int(1.6*sr))/sr/.5),c[15]+.4,1.3)
for i in range(int((c[17]-c[16])/.16)): put(wet,ranat(sc[7+(i*2)%9]),c[16]+i*.16,.08)
mel(c[17],c[20],[7,None,9,None,11,None],.5,.12); put(wet,gong(65,3),c[18],.3)
put(wet,gong(131,6),c[20],.8); put(wet,gong(98,5),c[20],.4)
for i,k in enumerate([7,9,11,14,16,18]): put(wet,ranat(sc[k]),c[20]+.1+i*.2,.17)
for f in(220,330,440): n=int(4*sr); put(wet,np.sin(2*np.pi*f*np.arange(n)/sr)*np.hanning(n),c[20]-.6,.05)
put(wet,gong(98,4),c[21],.5); mel(c[21],c[24],[7,9,11,14,None,12,11,9],.38,.13); war(c[24],c[25],.45,.4); put(dry,whoosh(1.8,300,3000),c[24],.3)
mel(c[25],c[26],[4,None,2,None],.45,.11); mel(c[26],c[29],[7,None,9,11,None,12,14,16],.4,.13); put(wet,drum(50,.6),c[27],.7); put(wet,gong(131,4),c[28],.5)
for i,g in((29,.45),(30,.5),(32,.5)): put(wet,gong(98,3),c[i],g); put(dry,whoosh(.7,300,2500),c[i],.25)
mel(c[30],c[33],[7,9,11,None,12,11,9,None],.36,.12); put(wet,gong(65,3),c[33],.75); war(c[33],c[36],.9,.42)
for k in range(3): put(wet,drum(80,.25),c[36]+.1+k*.2,.6)
mel(c[37],c[45],[7,None,9,None,11,9,8,None],.4,.12)
for i in(37,39,41): put(wet,drum(70,.35),c[i],.6); put(wet,ranat(sc[14]),c[i],.16)
put(wet,gong(131,4),c[43],.45); put(wet,gong(73,2.4),c[45],.8); war(c[45],c[47],.6,.6)
for q in(.3,.75,1.3,1.7): n=int(.5*sr); u=np.arange(n)/sr; put(wet,sum(np.sin(2*np.pi*f*u) for f in(2310,3170,4390))*np.exp(-u/.12)*.2,c[46]+q,.35)
put(wet,drum(44,1.),c[47],1.); put(wet,gong(98,5),c[47],.9)
L=[]
for s in(2,3):
    q=np.random.default_rng(s); n=int(2.4*sr); ir=q.normal(size=n)*np.exp(-np.arange(n)/sr/.6); ir=sosfilt(butter(2,4500,fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); m=N+n
    L.append(dry+wet*.85+.36*np.fft.irfft(np.fft.rfft(wet+dry*.3,m)*np.fft.rfft(ir,m),m)[:N])
x=np.stack(L,1); x=np.tanh(x/np.percentile(np.abs(x),99.8)*.95)*.85; x*=np.minimum(1,(D-t)/.6)[:,None].clip(0,1)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-af','loudnorm=I=-16:TP=-2','-ar','44100','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32); V=np.zeros(N); o=int(.12*sr); m=min(len(v),N-o); V[o:o+m]=v[:m]
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),V**2).clip(0)); duck=1-.62*np.clip(e/.06,0,1); duck=sosfilt(butter(1,4,fs=sr,output='sos'),duck)
bed=x*duck[:,None]*.30; print('voice/bed dB',20*np.log10(np.sqrt((V[e>.03]**2).mean())/np.sqrt((bed[e>.03]**2).mean())))
wavfile.write('m2.wav',sr,(np.clip(V[:,None]+bed,-1,1)*32767).astype(np.int16))
