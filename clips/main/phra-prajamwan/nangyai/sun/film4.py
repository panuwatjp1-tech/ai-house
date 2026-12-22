import sys; sys.path[:0]=['..','../fri']
import film3 as F3, film2 as F2, film as F0, art, art2, art3, art4, numpy as np, cv2, json, pickle, os, random, subprocess, math
from film import B,rs,txt,ss,W,H,motes,fire,lean
from film2 import S,Z,P,pop,stars,leaves,soldiers,shake,CS,CL,at
from film3 import AN,orbit,daynight,stem
from math import sin,cos,pi,exp
VOE=json.load(open('cap.json'))[2]; END=F2.END=VOE+2.2; GOLD={2,5,9,13,17,20,25,28,30,32,34,38,42,44,46,47}
def build():
    X={}; b=art3.standing(2.0,True); X['sth']=np.ascontiguousarray(b[:3300]); X['st']=rs(b,.42); X['sts']=rs(b,.2); b=art3.standing(1.6,False,True); X['mon_b']=rs(b,.52)
    X['wr']=[rs(art4.warrior(k,p),.62) for k,p in(('sword',2),('spear',0),('sword',1),('trident',1),('mace',1),('spear',2))]
    X['green']=art2.shirt((.16,.62,.28)); X['blue']=art2.shirt((.30,.62,.92))
    X['caps']=[txt(l.replace('|','\n'),80 if len(l)<34 else 70,fill='gold' if i in GOLD else (240,250,255),stroke=11) for i,l in enumerate(CL)]
    red=(28,22,196); wh=(255,255,255)
    for k,v in dict(d_wd='วันพุธกลางวัน',d_wn='วันพุธกลางคืน',d_fr='วันศุกร์',sunT='วันอาทิตย์',monT='วันจันทร์',pose='ปางถวายเนตร',thx='ขอบคุณ').items(): X[k]=txt(v,206 if k in('sunT','monT') else 220 if k=='thx' else 150,stroke=12)
    X['hook']=txt('จ้องต้นไม้ต้นเดียว 7 วัน ไม่กะพริบตา',54,'Bold',wh,0,red); X['pose2']=txt('พระประจำวันอาทิตย์',60,'Bold',wh,0,red); X['tag']=txt('แท็กคนที่เคยช่วยคุณ',84,'Black',wh,0,red); X['x6']=txt('6 จบ',150,stroke=12); X['endT']=txt('ตอนจบ',70,'Bold',wh,0,red); X['ch']=[txt(x,112,stroke=9) for x in('อะ','วิช','สุ','นุต','สา','นุส','ติ')]; return X
if os.path.exists('X.pkl'): X=pickle.load(open('X.pkl','rb'))
else: X=build(); pickle.dump(X,open('X.pkl','wb'),4)
Z.update(X); S['fri']=S['hook']=None
def tree(d,t,x,y,k,al=1): B(d,S['tree'],x,y,ay=1,k=k,r=sin(t)*.005,al=al)
def two(d,t,sp=2.6,dk=None):
    daynight(d,t,sp) if dk is None else d.__setitem__(slice(None),dk); 
    if dk is None: orbit(d,t,sp,1120)
    B(d,S['h1'],540,1090,ay=.1,k=1.2); B(d,S['g'],260,980,k=2.8,al=.65+.15*sin(t*3),add=1); tree(d,t,235,1390,.53); B(d,S['h2'],540,1310,ay=0,k=1.3); B(d,S['g'],810,960,k=2.4,al=.55,add=1); B(d,S['halo'],810,702,k=.3,r=t*.15,add=1); B(d,Z['st'],810,1450,ay=AN,k=.545)
    for q in range(10): B(d,S['sp'],700-q*40,780+sin(t*4+q)*7+q*7,k=.8,al=.55+.45*sin(t*7-q),add=1)
    leaves(d,t); motes(d,t,40,6,46)
def title(d,t):
    two(d,t,1.4); d[:640]=(d[:640]*np.linspace(.35,1,640)[:,None,None]).astype(np.uint8); S['sunT']=Z['sunT']; S['hook']=Z['hook']; F2.TXT(d,'t1',t,-.3,99,205); F2.TXT(d,'sunT',t,-.3,99,365); F2.TXT(d,'hook',t,.45,99,545)
def eyes(d,t): F3.nx2(d,t)
def glowtree(d,t):
    z=1+.025*t; d[:]=S['bg1']; stars(d,t); B(d,S['g'],540,820,k=4.6,al=.8,add=1); B(d,S['ray'],540,820,k=1.9,al=.6,r=t*.06,add=1); B(d,S['halo'],540,780,k=1.05*z,r=t*.12,al=.7,add=1); B(d,S['h1'],540,1130,ay=.1,k=1.2); tree(d,t,540,1380,.80*z); B(d,S['h2'],540,1300,ay=0,k=1.3); leaves(d,t,22); motes(d,t,90,6,90)
def shelter(d,t):
    d[:]=S['bg2']; z=1+.03*t; fl=fire(t); B(d,S['g'],540,900,k=4.6,al=.8*fl,add=1); B(d,S['ray'],540,860,k=1.8,al=.6*fl,r=t*.05,add=1); B(d,S['h3'],540,1000,ay=0,k=1.4); d[1700:]=(9,5,14)
    soldiers(d,t,'ys',[-20+i*110+t*16 for i in range(11)],1130,1.05,1); tree(d,t,540,1400,.84*z); B(d,S['h2'],540,1310,ay=0,k=1.3); B(d,S['g'],540,1130,k=2.2,al=.9,add=1); B(d,S['halo'],540,1000,k=.42,r=t*.2,add=1); B(d,Z['bs'],540,1400,ay=.955,k=1.45*z)
    u=ss(t,at(9)-at(8)-.1,at(9)-at(8)+.6)
    c=np.zeros((480,270),np.uint8); cv2.ellipse(c,(135,350),(int(118+14*u),int(210+20*u)),0,180,360,int(150+100*u),2+int(2*u),cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.6),(W,H)); cv2.add(d,cv2.merge([c//3,(c*.75).astype(np.uint8),c]),d)
    R=random.Random(5)
    for i in range(30): a=R.uniform(pi*1.05,pi*1.95); hit=R.uniform(0,2.6); r=(hit-t)*1500; hx,hy=540+cos(a)*500,1400+sin(a)*880; (B(d,S['arrow'],hx+cos(a)*r,hy+sin(a)*r,ax=1,k=1.,r=a+pi) if 0<r<1300 else B(d,S['gw'],hx,hy,k=.7,al=max(0,1-(t-hit)*3),add=1) if t>hit else None)
    leaves(d,t,16); motes(d,t,60,4,260,'em')
def quiet(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,760,k=4,al=.7,add=1); B(d,S['ray'],540,760,k=1.6*(1-.35*ss(t,0,1.6)),al=.6,r=t*.05,add=1); B(d,S['h1'],540,1090,ay=0,k=1.3); B(d,S['h2'],540,1270,ay=0,k=1.3)
    for i in range(6): sd=-1 if i<3 else 1; x=540+sd*(250+110*(i%3))+sd*t*20; B(d,Z['dv'],x,820+(i%3)*110+sin(t*3+i)*8,k=.5,flip=sd>0); B(d,S['halo'],x,700+(i%3)*110,k=.12,add=1)
    B(d,S['halo'],540,790,k=.36,r=t*.15,add=1); B(d,Z['st'],540,1450,ay=AN,k=.50); leaves(d,t,10); motes(d,t,50,3,60)
def walk(d,t): F3.step(d,t)
def back(d,t): two(d,t,.01); P(d,'q',540,300,t,99)
def sunny(d,t):
    d[:]=Z['dawn']; B(d,S['ray'],540,560,k=2.3,al=1,r=t*.2,add=1); B(d,S['ray'],540,560,k=1.8,al=.8,r=-t*.15,add=1); B(d,S['g'],540,560,k=5,al=1,add=1); B(d,S['halo'],540,560,k=1.05,r=t*.3,al=.9,add=1); cv2.circle(d,(540,560),250,(150,235,255),-1,cv2.LINE_AA); B(d,S['h2'],540,1270,ay=0,k=1.3); B(d,Z['st'],540,1450,ay=AN,k=.62*(1+.02*t)); motes(d,t,90,4,240)
def rainy(d,t):
    d[:]=Z['rain']; fl=exp(-((t-.45)*7)**2); d[:]=cv2.convertScaleAbs(d,alpha=.85+1.2*fl); B(d,Z['bl'],540,900,k=4,al=.45+.4*fl,add=1)
    for i in range(4): B(d,S['cn'][i%3],100+i*300+sin(t+i)*30,260+(i%2)*110,k=1.25)
    B(d,S['h2'],540,1270,ay=0,k=1.3); B(d,S['g'],540,1000,k=2.4,al=.6,add=1); B(d,Z['st'],540,1450,ay=AN,k=.62*(1+.02*t)); rainlines(d,t)
def rainlines(d,t,n=200):
    R=random.Random(6); ov=np.zeros_like(d)
    for i in range(n): x=R.random()*1400; v=R.uniform(1700,2600); y=(R.random()*2000+t*v)%2000-60; L=R.uniform(30,90); cv2.line(ov,(int(x-y*.2),int(y)),(int(x-(y+L)*.2),int(y+L)),(170,150,120),2,cv2.LINE_AA)
    cv2.add(d,ov,d)
def lapse(d,t): two(d,t,7.)
def mute(d,t):
    d[:]=(S['bg1']*.8).astype(np.uint8); stars(d,t); B(d,S['moon'],540,520,k=.9); B(d,S['h1'],540,1140,ay=.1,k=1.2); tree(d,t,250,1360,.36); B(d,S['h2'],540,1290,ay=0,k=1.3); B(d,S['g'],820,1120,k=1.4,al=.6,add=1); B(d,Z['sts'],820,1400,ay=AN,k=.75)
    for q in range(16): B(d,S['sp'],760-q*26,1130+sin(q/15*pi)*-70,k=.8,al=max(0,min(1,t*3-q*.15)),add=1)
    motes(d,t,24,9,30)
def gaze(d,t):
    d[:]=Z['maroon']; z=1.25+.06*t; B(d,S['g'],540,760,k=5,al=.8,add=1); B(d,S['halo'],540,760,k=1.4,r=t*.1,al=.7,add=1); B(d,Z['gf'],540,760,ay=(40+240)*2.2/2400,k=z)
    ey=760+6*z*2.2/1.
    d[1300:]=(d[1300:]*np.linspace(1,.2,H-1300)[:,None,None]).astype(np.uint8); motes(d,t,60,8,60)
def thanks(d,t):
    glowtree(d,t+1); d[:]=(d*.8).astype(np.uint8); P(d,'thx',540,800,t,.0,1.1)
    for i in range(26): R=random.Random(i); B(d,S['fl'][i%3],R.random()*W+sin(t*1.5+i)*40,(R.random()*1500+t*R.uniform(150,260))%1500-40,k=R.uniform(.25,.5),r=t+i,al=.95)
def archs(d,t):
    F3.archs(d,t)
def rush(d,t):
    d[:]=Z['dawn']; B(d,S['g'],900,820,k=4,al=.9,add=1); B(d,S['ray'],900,820,k=2,al=.8,r=t*.1,add=1); B(d,S['h1'],(540-t*300)%400+340,1090,ay=0,k=1.6); B(d,S['h2'],540-(t*160)%60,1300,ay=0,k=1.4); R=random.Random(3); ov=np.zeros_like(d)
    for i in range(46): y=R.uniform(500,1450); L=R.uniform(120,460); x=(R.random()*1700-t*R.uniform(1500,2600))%1700-300; cv2.line(ov,(int(x),int(y)),(int(x+L),int(y)),(120,190,235),R.choice((2,3,5)),cv2.LINE_AA)
    cv2.add(d,ov,d); B(d,Z['m_stand'],560+sin(t*3)*10,1430-abs(sin(t*9))*22,ay=.955,k=.86,r=.10)
    for q in range(3): B(d,Z['m_stand'],470-q*90,1430-abs(sin(t*9-q*.4))*22,ay=.955,k=.86,r=.10,al=.22-.06*q)
def forgot(d,t):
    d[:]=Z['rain']; B(d,Z['bl'],250,900,k=2.8,al=.5,add=1); B(d,S['h2'],540,1280,ay=0,k=1.3); f=max(.12,1-.45*t)
    for i,(x,k) in enumerate(((120,.44),(250,.5),(390,.46))): B(d,S['g'],x,1200,k=1.*f,al=.7*f,add=1); B(d,Z['m_arms' if i==1 else 'm_stand'],x,1360,ay=.955,k=k,al=f)
    B(d,Z['m_stand'],800+t*22,1450,ay=.955,k=.92); leaves(d,t,10,.6); motes(d,t,30,3,40)
def podium(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,700,k=4.6,al=.85,add=1); B(d,S['ray'],540,700,k=2,al=.8,r=t*.1,add=1); B(d,S['halo'],540,720,k=.6,r=t*.2,add=1)
    for i,(w,y) in enumerate(((820,1500),(600,1390),(380,1280))): cv2.rectangle(d,(540-w//2,y),(540+w//2,1930),(12,9,16),-1); cv2.rectangle(d,(540-w//2,y),(540+w//2,y+9),(90,190,255),-1)
    B(d,Z['m_stand'],540,1290,ay=.955,k=.74); motes(d,t,90,4,130)
def shade(d,t,two_=False):
    d[:]=Z['dawn'] if not two_ else Z['maroon']; B(d,S['g'],540,820,k=4.6,al=.85,add=1); B(d,S['ray'],540,760,k=1.9,al=.7,r=t*.06,add=1); g=ss(t,0,.8); B(d,S['h1'],540,1130,ay=.1,k=1.2); tree(d,t,540,1400,.66+.12*g); B(d,S['h2'],540,1300,ay=0,k=1.3)
    if two_: B(d,Z['m_stand'],400,1440,ay=.955,k=.6); B(d,S['gw'],680,1000,k=1.,al=.4,add=1); B(d,Z['m_stand'],680,1440,ay=.955,k=.6,flip=True); [B(d,S['sp'],430+q*28,1120-sin(q/8*pi)*60,k=.9,al=.6+.4*sin(t*6-q),add=1) for q in range(9)]; P(d,'tag',540,300,t,at(44)-at(43))
    else: B(d,Z['m_stand'],540,1440,ay=.955,k=.66)
    leaves(d,t,18); motes(d,t,60,6,70)
def tak(which):
    I=dict(zip(('','sri','mon','kal'),((0,0),(3,0),(6,3),(7,6)))); N=dict(sri='d_wd',mon='d_wn',kal='d_fr')
    def f(d,t):
        d[:]=Z['maroon']; idx,prev=I[which]; K=which=='kal'; dl=((idx-prev+4)%8)-4; u=ss(t,0,.7); rot=-(prev+dl*u)*pi/4 if which else -(1-ss(t,0,1.3))*2.4; cy=760; z=(.86+.01*t)*(1 if which else .5+.5*ss(t,0,.6))
        B(d,S['gr' if K else 'g'],540,cy,k=4.6,al=.7,add=1); B(d,S['ray'],540,cy,k=1.8,al=.5,r=t*.07,add=1,tint=(.4,.3,1) if K else (1,1,1)); B(d,Z['wh'],540,cy,k=z,r=rot)
        for i in range(8): a=rot+i*pi/4-pi/2; on=(i==idx and u>.7); B(d,Z['day'][i],540+cos(a)*318*z,cy+sin(a)*318*z,k=(1.35 if on else .92)*z,al=1 if on or not which else .55)
        if which: B(d,S['gr' if K else 'gw'],540,cy-318*z,k=.75,al=(.5+.2*sin(t*6))*u*.7,add=1); P(d,which,540,1235,t,.15 if not K else at(34)-at(33)); P(d,N[which],540,1400,t,.35 if not K else .1,.86)
        motes(d,t,60,4,70,'em' if K else 'sp')
    return f
def tip1(d,t):
    d[:]=Z['night']; stars(d,t); B(d,S['moon'],930,300,k=.26); B(d,S['h2'],540,1270,ay=0,k=1.3); B(d,Z['m_sit'],330,1400,ay=.69,k=.86); g=ss(t,at(38)-at(37)-.1,at(38)-at(37)+.5); P(d,'n1',150,250,t,.05,.8)
    for i,(x,y,r) in enumerate(((440,1000,.05),(510,900,.08))): B(d,S['halo'],x,y,k=r*g+.001,al=g,add=1)
    B(d,S['g'],690,720,k=2.8*g+.01,al=.9*g,add=1); B(d,S['halo'],690,720,k=.62*g+.01,r=t*.2,al=g,add=1); B(d,Z['m_stand'],690,920,ay=.955,k=.42,al=g); motes(d,t,50,2,50)
def tip2(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,820,k=4.6,al=.65,add=1); B(d,S['ray'],540,800,k=1.8,al=.5,r=-t*.06,add=1); B(d,S['halo'],540,800,k=.95,r=t*.12,al=.75,add=1); B(d,Z['sts'],540,1090,ay=AN,k=.72)
    for i,s in enumerate(Z['ch']): a=-pi/2+(i-3)*pi/4.; q,al=pop(t,.75+i*.24,.25); B(d,s,540+cos(a)*400,800+sin(a)*430,k=q*.95,al=al)
    P(d,'n2',130,250,t,.05,.7); P(d,'x6',540,1290,t,at(40)-at(39)); motes(d,t,60,4,70)
def tip3(d,t):
    a=at(42)-at(41); d[:]=Z['maroon']; g=ss(t,a-.1,a+.2); B(d,S['gt'],290,860,k=3,al=.9,add=1); B(d,S['g'],290,860,k=2.4,al=.5,add=1); B(d,S['gr'],790,860,k=3,al=.95*g,add=1); P(d,'n3',540,270,t,.05,.85); B(d,S['halo'],290,860,k=.5,r=t*.2,add=1); q,al=pop(t,.35); B(d,Z['green'],290,860+sin(t*2)*10,k=.92*q,al=al,r=sin(t*1.6)*.03); q,al=pop(t,a); B(d,Z['blue'],790,860+sin(t*2+1)*10,k=.92*q,al=al if t>a else 0,r=sin(t*1.6+1)*.03)
    u=ss(t,a+.45,a+.7)
    if u>0:
        for s in(-1,1): L=int(200*u); cv2.line(d,(790-L,860-s*L),(790+L,860+s*L),(20,14,60),36,cv2.LINE_AA); cv2.line(d,(790-L,860-s*L),(790+L,860+s*L),(60,50,240),24,cv2.LINE_AA)
    motes(d,t,60,4,90)
def army(d,t,push=0,y=1330,k=1.25):
    for r in range(3):
        for i in range(4):
            for sd in(-1,1): x=540+sd*(330-push+i*150+r*40); B(d,Z['wr'][(i+r+(sd>0)*3)%6],x,y-170+r*110-abs(sin(t*5+i+r))*14,ay=.86,k=k*(.62+.16*r),r=lean(t,i+r),flip=sd>0)
def river(d,t,w=170):
    p=np.array([[500,1010],[580,1010],[540+w*2,1920],[540-w*2,1920]],np.int32); cv2.fillConvexPoly(d,p,(120,84,30),cv2.LINE_AA)
    for i in range(16):
        u=((i/16+t*.18)%1)**1.6; yy=int(1015+u*900); ww=40+u*(w*2-40); xs=np.linspace(-ww*.9,ww*.9,14); q=np.stack([540+xs,yy+np.sin(xs*.05+t*5+i)*5*(u+.3)],1).astype(np.int32); cv2.polylines(d,[q],False,(225,205,150),1+int(3*u),cv2.LINE_AA)
def endA(d,t):
    d[:]=S['bg2']; B(d,S['g'],540,900,k=4.6,al=.85*fire(t),add=1); B(d,S['ray'],540,900,k=1.8,al=.6,r=t*.06,add=1); B(d,S['h3'],540,980,ay=0,k=1.4); d[1800:]=(9,5,14); river(d,t); army(d,t,0,1400); motes(d,t,80,4,280,'em'); d[:600]=(d[:600]*np.linspace(.4,1,600)[:,None,None]).astype(np.uint8); P(d,'endT',540,150,t,.05); P(d,'man',540,290,t,.35); P(d,'monT',540,485,t,.6,1.05)
def endB(d,t):
    ox,oy=shake(t,6); d[:]=S['bg2']; B(d,S['gr'],540,900,k=5,al=.9,add=1); B(d,S['g'],540,820,k=2.6,al=.9*fire(t),add=1); B(d,S['ray'],540,820,k=1.7,al=.7,r=t*.2,add=1); u=ss(t,0,1.4)
    for i in range(3): B(d,S['cl'][i],180+i*360,300+(i%2)*120,k=1.1)
    for sd in(-1,1): B(d,Z['wr'][2 if sd<0 else 0],540+sd*(420-110*u)+ox,1500+oy,ay=.86,k=1.95,r=lean(t,sd)*1.3,flip=sd>0)
    for i in range(10): R=random.Random(int(t*15)*11+i); a=R.uniform(0,2*pi); L=R.uniform(60,240)*u; cv2.line(d,(540,700),(int(540+cos(a)*L),int(700+sin(a)*L)),(170,235,255),3,cv2.LINE_AA)
    B(d,S['gw'],540,700,k=.9*u+.01,al=.9,add=1); motes(d,t,110,4,380,'em')
def endC(d,t):
    d[:]=S['bg3']; u=ss(t,.1,1.2); B(d,S['g'],540,820,k=4.8,al=.9,add=1); B(d,S['ray'],540,760,k=2.*u+.1,al=.9,r=t*.1,add=1); B(d,S['h3'],540,980,ay=0,k=1.4); d[1800:]=(9,5,14); river(d,t,200); army(d,t,-60*u,1400); B(d,S['halo'],540,640,k=.62*u+.01,r=t*.15,add=1); B(d,S['gw'],540,700,k=1.6*u+.01,al=.4,add=1); B(d,Z['mon_b'],540,1370+160*(1-u),ay=AN,k=.68,al=u); motes(d,t,80,3,120)
_a=F3.archs
def archs(d,t): _a(d,t)
F2.SH=[(0,title),(2,eyes),(3,glowtree),(5,F2.under),(6,F2.siege),(7,F2.devas),(8,shelter),(10,lambda d,t:F2.calm(d,t,True)),(11,quiet),(12,walk),(13,back),(14,sunny),(15,rainy),(16,lapse),(17,gaze),(18,mute),(19,gaze),(20,thanks),(21,archs),(22,F2.friends),(24,rush),(25,forgot),(26,F3.teach),(27,podium),(28,shade),(29,tak('')),(30,tak('sri')),(32,tak('mon')),(33,tak('kal')),(36,F2.three),(37,tip1),(39,tip2),(41,tip3),(43,lambda d,t:shade(d,t,True)),(45,endA),(46,endB),(47,endC)]
F2.ST=[0]+[at(i)-.06 for i,_ in F2.SH[1:]]; F2.FLASH={8,10,20,21,46,47}; F2.capy=lambda i:1590 if 29<=i<36 else 1560; F2.N=int(END*30)
if __name__=='__main__':
    print('N',F2.N); src=open('../film2.py').read(); exec(compile(src[src.index("if __name__=='__main__':"):],'main','exec'),{**vars(F2),'__name__':'__main__'})
