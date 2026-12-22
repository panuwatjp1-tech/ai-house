import re,json,numpy as np
src=open('snd.py').read(); head=src[:src.index('# drone')]; head=re.sub(r'D=20\.6','D=98.9',head); exec(head)
from scipy.signal import butter,sosfilt
import subprocess
CS,CL,VE=json.load(open('cap.json')); c=[x+.12 for x in CS]; sc=[220*2**(k/7) for k in range(22)]
def curve(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
for f,g in((55,.5),(82.4,.3),(110.3,.22),(164.8,.1)): wet+=np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.17*t+f))*g*.15*curve([(0,.3),(1,1),(c[23],1),(c[24],.7),(c[33],1),(98,.8)])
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
put(wet,gong(),0,.5); mel(.6,c[2],[7,9,11,None,9,7,8,4]); war(c[2],c[3],.8,.6); put(wet,gong(73,2.4),c[2],.55)
mel(c[3],c[6],[4,None,7,9,None,8,7,None,5,4,None,7]); put(wet,gong(73,2.4),c[6],.75); war(c[6],c[8]); put(dry,whoosh(1.7,300,2400),c[8],.4); mel(c[8],c[9],[16,14,12,11,9,8],.2,.12)
put(wet,gong(65,3),c[9],.45); war(c[10],c[11],.5,.6)
for i in range(34): put(dry,whoosh(.32,1500,6000),c[10]+i*.07,.15)
put(wet,gong(131,4),c[11],.6); mel(c[11],c[12],[7,9,11,12,14,16,14,18],.24,.17)
put(wet,drum(50,.7),c[12]+.45,1.); put(wet,gong(65,2.4),c[12],.6); war(c[13],c[15],1.,.45)
mel(c[15],c[16],[7,None,4,None],.42,.12); put(wet,drum(44,.9),c[16]+1.3,.9); put(wet,gong(98,4),c[16]+1.3,.6)
n=int(2.2*sr); put(dry,noise(n,35,160)*np.exp(-np.arange(n)/sr/.9),c[17],1.6); put(wet,drum(40,1.),c[17],1.)
put(wet,gong(131,4),c[18],.55); mel(c[18],c[21],[9,11,12,14,16,14,12,11],.32,.13)
n=int((c[24]-c[19])*sr); u=np.arange(n)/sr; put(dry,noise(n,140,3000)*np.interp(u,[0,1.2,c[21]-c[19],c[22]-c[19],c[23]-c[19],c[24]-c[19]],[.05,.3,.85,1.,.35,0]),c[19],.38); war(c[21],c[23],.6,.6); put(wet,gong(73,2.4),c[21],.6)
mel(c[23],c[24],[7,9,None,11],.42,.12); put(wet,gong(131,5),c[24],.8); put(wet,gong(98,4),c[25],.45)
for f in(220,330,440,554): n=int(5*sr); put(wet,np.sin(2*np.pi*f*np.arange(n)/sr)*np.hanning(n),c[24]-.3,.05)
mel(c[24],c[28],[7,9,11,14,None,12,11,9,8,None,9,11],.36,.13); mel(c[28],c[30],[4,None,3,None,2,None],.5,.11)
n=int((c[30]-c[28])*sr); put(dry,noise(n,900,7000)*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/sr/.3),c[28],.13)
mel(c[30],c[33],[7,None,9,11,None,12,14,16],.4,.13); put(wet,gong(131,4),c[32],.45)
for i,g in((33,.45),(34,.5),(36,.5)): put(wet,gong(98,3),c[i],g); put(dry,whoosh(.7,300,2500),c[i],.25)
mel(c[34],c[37],[7,9,11,None,12,11,9,None],.36,.12); put(wet,gong(65,3),c[37],.75); war(c[37],c[40],.9,.42)
for k in range(3): put(wet,drum(80,.25),c[40]+.1+k*.2,.6)
mel(c[41],c[45],[7,None,9,None,11,9,8,None],.4,.12); 
for i in(41,43,45): put(wet,drum(70,.35),c[i],.6); put(wet,ranat(sc[14]),c[i],.16)
war(c[45],c[47],.9,.3); put(wet,drum(50,.5),c[45]+1.4,.6); put(wet,drum(50,.5),c[45]+1.6,.6)
war(c[47],c[49],.6,.5); put(wet,gong(98,4),c[49],.6); mel(c[49],97,[7,9,11,None,14,12,None,9],.42,.13); put(wet,gong(73,4),c[50]+1.7,.6)
L=[]
for s in(2,3):
    q=np.random.default_rng(s); n=int(2.4*sr); ir=q.normal(size=n)*np.exp(-np.arange(n)/sr/.6); ir=sosfilt(butter(2,4500,fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); m=N+n
    L.append(dry+wet*.85+.36*np.fft.irfft(np.fft.rfft(wet+dry*.3,m)*np.fft.rfft(ir,m),m)[:N])
x=np.stack(L,1); x=np.tanh(x/np.percentile(np.abs(x),99.8)*.95)*.85; x*=np.minimum(1,(D-t)/.6)[:,None].clip(0,1)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-af','loudnorm=I=-16:TP=-2','-ar','44100','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32); V=np.zeros(N); o=int(.12*sr); m=min(len(v),N-o); V[o:o+m]=v[:m]
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),V**2).clip(0)); duck=1-.62*np.clip(e/.06,0,1); duck=sosfilt(butter(1,4,fs=sr,output='sos'),duck)
bed=x*duck[:,None]*.30; print('voice/bed dB',20*np.log10(np.sqrt((V[e>.03]**2).mean())/np.sqrt((bed[e>.03]**2).mean())))
wavfile.write('m2.wav',sr,(np.clip(V[:,None]+bed,-1,1)*32767).astype(np.int16))
