import re,json,numpy as np
src=open('../snd.py').read(); head=src[:src.index('# drone')]; head=re.sub(r'D=20\.6','D=83.96',head); exec(head)
from scipy.signal import butter,sosfilt
import subprocess
CS,CL,VE=json.load(open('cap.json')); c=[x+.12 for x in CS]; sc=[220*2**(k/7) for k in range(22)]
def curve(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
for f,g in((55,.5),(82.4,.3),(110.3,.22),(164.8,.1)): wet+=np.sin(2*np.pi*f*t+.5*np.sin(2*np.pi*.17*t+f))*g*.15*curve([(0,.3),(1,1),(c[7],1),(c[11],.6),(c[18],1),(c[19],.6),(c[23],1),(c[26],.7),(c[31],1),(82,.8)])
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
def cric(a,b,g=.05):
    x=a; R=np.random.default_rng(int(a*10))
    while x<b-.3:
        for q in range(3): n=int(.05*sr); u=np.arange(n)/sr; put(dry,np.sin(2*np.pi*4300*u)*np.hanning(n),x+q*.075,g)
        x+=.62+R.random()*.35
def trump(x,g=.3):
    n=int(1.1*sr); u=np.arange(n)/sr; f=330+260*np.minimum(1,u/.35)-120*np.clip(u-.7,0,1); p=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*27*u)))/sr; put(wet,sum(np.sin(k*p)/k for k in(1,2,3,4,5,6))*np.minimum(1,u/.08)*np.minimum(1,(1.1-u)/.3),x,g*.4)
put(wet,gong(),0,.5); put(wet,gong(98,4),.1,.5); mel(.6,c[3],[7,9,11,None,9,7,8,4,None],.4,.13); put(wet,gong(131,6),c[2],.8)
for i in range(7): put(wet,ranat(sc[7+i]),c[1]+i*.13,.13)
for x in np.arange(c[3],c[5],.45): put(wet,drum(170,.06),x,.35)
put(wet,gong(73,3),c[4],.4); cric(c[5],c[6]); put(wet,gong(98,4),c[6],.5); mel(c[6],c[7],[7,None,9,None],.4,.12)
war(c[7],c[8],.5,.5); put(wet,gong(131,6),c[8],.7); war(c[9],c[10],.55,.45)
mel(c[10],c[13],[7,None,9,None,11,None],.5,.12)
for i in range(5): put(wet,drum(46,.3),c[11]+i*.5,.4)
cric(c[12],c[17],.05); put(wet,gong(65,3),c[13],.4)
for i in range(5): put(wet,drum(40,.45),c[14]+.1+i*.42,.75)
trump(c[14]+.9,.16); mel(c[14],c[16],[7,9,11,14,None,12,11,9],.4,.12)
for i in range(8): put(wet,ranat(sc[14+(i*3)%7]),c[15]+.1+i*.11,.08)
put(wet,gong(65,3),c[16],.6); trump(c[16]+.25,.22); put(wet,drum(42,.8),c[16],.8)
for i in range(4): put(wet,drum(120,.1),c[17]+.05+i*.27,.4)
put(wet,gong(131,6),c[18],.8); mel(c[18],c[19],[14,16,18,None,16],.26,.14)
for f in(220,330,440): n=int(4*sr); put(wet,np.sin(2*np.pi*f*np.arange(n)/sr)*np.hanning(n),c[18]-.6,.05)
mel(c[19],c[22],[4,None,2,None,1,None],.45,.11); put(wet,gong(73,2.4),c[20],.5); n=int((c[22]-c[21]+.4)*sr); put(dry,noise(n,1500,7000)*np.hanning(n),c[21],.14)
put(wet,gong(131,4),c[22],.5); mel(c[22],c[23],[7,9,11,14],.36,.13); put(wet,gong(131,6),c[23],.9); mel(c[23]+.2,c[24],[14,16,18,None,16,14,12,11],.36,.14)
cric(c[24],c[26],.04); mel(c[24],c[26],[7,None,9,None],.5,.11); n=int((c[27]-c[26]+.3)*sr); put(dry,noise(n,1500,7000)*np.hanning(n),c[26],.14)
mel(c[27],c[30],[7,None,9,11,None,12,14,16],.4,.13); put(wet,gong(131,4),c[28],.6); put(wet,gong(65,4),c[30],.7)
for i,g in((31,.45),(32,.5),(34,.5)): put(wet,gong(98,3),c[i],g); put(dry,whoosh(.7,300,2500),c[i],.25)
mel(c[32],c[35],[7,9,11,None,12,11,9,None],.36,.12); put(wet,gong(65,3),c[35],.75); war(c[35],c[38],.9,.42)
for k in range(3): put(wet,drum(80,.25),c[38]+.1+k*.2,.6)
mel(c[39],c[45],[7,None,9,None,11,9,8,None],.4,.12)
for i in(39,41,43): put(wet,drum(70,.35),c[i],.6); put(wet,ranat(sc[14]),c[i],.16)
cric(c[45],c[47],.05)
for i in range(4): put(wet,drum(40,.45),c[46]-.1+i*.36,.65)
put(wet,gong(131,4),c[46],.5); mel(c[47],c[49],[7,9,11,14,None,12,14],.3,.13); put(wet,gong(131,5),c[48],.5)
put(wet,drum(44,1.),c[49],1.); put(wet,gong(98,5),c[49],.8)
for i in range(8): put(wet,ranat(sc[9+i]),c[50]+.05+i*.1,.16)
mel(c[51],D-1.6,[14,16,18,None,16,14,12,14],.34,.14); put(wet,gong(131,5),D-2.4,.7)
L=[]
for s in(2,3):
    q=np.random.default_rng(s); n=int(2.4*sr); ir=q.normal(size=n)*np.exp(-np.arange(n)/sr/.6); ir=sosfilt(butter(2,4500,fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); m=N+n
    L.append(dry+wet*.85+.36*np.fft.irfft(np.fft.rfft(wet+dry*.3,m)*np.fft.rfft(ir,m),m)[:N])
x=np.stack(L,1); x=np.tanh(x/np.percentile(np.abs(x),99.8)*.95)*.85; x*=np.minimum(1,(D-t)/.6)[:,None].clip(0,1)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.mp3','-af','loudnorm=I=-16:TP=-2','-ar','44100','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32); V=np.zeros(N); o=int(.12*sr); m=min(len(v),N-o); V[o:o+m]=v[:m]
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),V**2).clip(0)); duck=1-.62*np.clip(e/.06,0,1); duck=sosfilt(butter(1,4,fs=sr,output='sos'),duck)
bed=x*duck[:,None]*.30; print('voice/bed dB',20*np.log10(np.sqrt((V[e>.03]**2).mean())/np.sqrt((bed[e>.03]**2).mean())))
wavfile.write('m2.wav',sr,(np.clip(V[:,None]+bed,-1,1)*32767).astype(np.int16))
