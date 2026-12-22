import sys; sys.path[:0]=['..','../fri','../sun']
import film4 as F4, film3 as F3, film2 as F2, film as F0, art, art2, art3, art4, art5, numpy as np, cv2, json, pickle, os, random, subprocess, math
from film import B,rs,txt,ss,W,H,motes,fire,lean
from film2 import S,Z,P,pop,stars,leaves,shake,CS,CL,at
from film3 import AN
from film4 import river,army,tree
from math import sin,cos,pi,exp
END=F2.END=json.load(open('cap.json'))[2]+2.6; GOLD={2,4,12,14,17,20,28,30,32,34,38,42,44,46,47}
Z['chest_st'],Z['gaze_st']=pickle.load(open('Y.pkl','rb'))['st'],Z['st']
def build():
    V={}; b=art3.standing(2.0,False,True); V['sth']=np.ascontiguousarray(b[:3300]); V['st']=rs(b,.42); V['sts']=rs(b,.2)
    V['dn']=[rs(art4.warrior(k,3),.62) for k in('sword','spear','sword','trident','mace','spear')]; V['ph']=art5.phone(); V['dry']=art5.parched(); V['red']=art2.shirt((.86,.12,.12))
    V['caps']=[txt(l.replace('|','\n'),80 if len(l)<34 else 70,fill='gold' if i in GOLD else (240,250,255),stroke=11) for i,l in enumerate(CL)]
    red=(28,22,196); wh=(255,255,255)
    for k,v in dict(d_sa='วันเสาร์',d_fr='วันศุกร์',d_su='วันอาทิตย์',monT='วันจันทร์',pose='ปางห้ามญาติ',pa='ฝั่งพ่อ',ma='ฝั่งแม่',wat='น้ำ',blo='เลือดพี่น้อง',wh7='คุณเกิดวันไหน?').items(): V[k]=txt(v,206 if k=='monT' else 130 if k=='wh7' else 150 if k[0] in 'dp' and k!='pa' else 120,stroke=12)
    V['hook']=txt('ยืนกลางสนามรบ ไม่มีอาวุธสักชิ้น',58,'Bold',wh,0,red); V['pose2']=txt('พระประจำวันจันทร์',60,'Bold',wh,0,red); V['tag']=txt('แท็กพี่น้องที่เคยโกรธกัน',78,'Black',wh,0,red); V['x15']=txt('15 จบ',150,stroke=12); V['ch']=[txt(x,120,stroke=9) for x in('อิ','ระ','ชา','คะ','ตะ','ระ','สา')]; V['c7']=txt('ครบ 7 วันแล้ว',120,stroke=12); return V
if os.path.exists('V.pkl'): V=pickle.load(open('V.pkl','rb'))
else: V=build(); pickle.dump(V,open('V.pkl','wb'),4)
Z.update(V); S['fri']=S['hook']=None
def war(d,t,hot=1.):
    d[:]=S['bg2']; B(d,S['g'],540,880,k=4.6,al=.85*fire(t)*hot,add=1); B(d,S['ray'],540,860,k=1.9,al=.6*hot,r=t*.06,add=1); B(d,S['h3'],540,980,ay=0,k=1.4); d[1800:]=(9,5,14)
def low(d,t,g,y=1330,k=1.25,push=0):
    n=0
    for r in range(3):
        for i in range(4):
            for sd in(-1,1):
                x=540+sd*(330-push+i*150+r*40); u=ss(g,.04*n,.04*n+.25); n+=1; q=(i+r+(sd>0)*3)%6; kk=k*(.62+.16*r); yy=y-170+r*110
                B(d,Z['wr'][q],x,yy,ay=.86,k=kk,r=lean(t,i+r)*(1-u),flip=sd>0,al=1-u); B(d,Z['dn'][q],x,yy,ay=.86,k=kk,flip=sd>0,al=u)
def title(d,t):
    war(d,t); river(d,t,190); army(d,t,0,1430); B(d,S['halo'],540,820,k=.40,r=t*.15,add=1); B(d,S['gw'],540,900,k=1.3,al=.35,add=1); B(d,Z['st'],540,1480,ay=AN,k=.54*(1+.02*t)); motes(d,t,80,4,260,'em')
    d[:640]=(d[:640]*np.linspace(.35,1,640)[:,None,None]).astype(np.uint8); S['monT'],S['hook']=Z['monT'],Z['hook']; F2.TXT(d,'t1',t,-.3,99,200); F2.TXT(d,'monT',t,-.3,99,370); F2.TXT(d,'hook',t,.45,99,555)
def lone(d,t):
    war(d,t); B(d,S['halo'],540,620,k=.75,r=t*.12,add=1); B(d,S['gw'],540,760,k=2,al=.35,add=1); B(d,Z['sth'],540,620,ay=.18,k=.66+.02*t); d[1250:]=(d[1250:]*np.linspace(1,.15,H-1250)[:,None,None]).astype(np.uint8)
    for sd in(-1,1): B(d,Z['wr'][2 if sd<0 else 0],540+sd*(570+20*t),1760,ay=.86,k=1.8,r=lean(t,sd),flip=sd>0)
    motes(d,t,80,5,260,'em')
def calmriver(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,900,k=4,al=.8,add=1); B(d,S['ray'],540,880,k=1.9,al=.6,r=t*.05,add=1); B(d,S['h1'],540,1010,ay=0,k=1.4); d[1700:]=(12,9,12); river(d,t,220)
    for sd in(-1,1): tree(d,t,540+sd*420,1290,.30); [B(d,Z['m_stand' if i%2 else 'm_arms'],540+sd*(230+i*95),1400+i*36,ay=.955,k=.34+.05*i,flip=sd>0) for i in range(4)]
    leaves(d,t,10); motes(d,t,40,2,60)
def kin(d,t):
    calmriver(d,t+1); g=ss(t,0,.5)
    for q in range(17): u=q/16; B(d,S['sp'],310+460*u,1160-sin(u*pi)*210,k=1.1,al=g*(.6+.4*sin(t*7-q)),add=1)
    B(d,S['halo'],540,900,k=.16*g+.001,r=t,add=1); B(d,S['gw'],540,900,k=.7*g+.01,al=.7,add=1)
def side(which):
    def f(d,t):
        d[:]=Z['dawn'] if which else Z['maroon']; B(d,S['g'],540,820,k=4.2,al=.8,add=1); B(d,S['ray'],540,820,k=1.8,al=.6,r=t*.08,add=1); B(d,S['halo'],540,760,k=.62,r=t*.15,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3); sd=1 if which else -1; u=ss(t,0,.5)
        for i in range(5): B(d,Z['dn'][(i+3*(which))%6],540+(i-2)*200+sd*300*(1-u),1400+(i%2)*50,ay=.86,k=.95 if i!=2 else 1.25,flip=bool(which))
        P(d,'ma' if which else 'pa',540,330,t,.15,1.2); motes(d,t,60,4,80)
    return f
def drought(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,560,k=5,al=1,add=1); B(d,S['ray'],540,560,k=2.3,al=1,r=t*.2,add=1); B(d,S['halo'],540,560,k=.7,r=t*.3,add=1); cv2.circle(d,(540,560),170,(150,235,255),-1,cv2.LINE_AA); z=1+.05*t; B(d,Z['dry'],540,1010,ay=0,k=1.05*z)
    for sd in(-1,1): B(d,S['tree'],540+sd*430,1130,ay=1,k=.24,tint=(.35,.3,.3),r=sd*.05)
    m=(np.sin(np.arange(H)*.05+t*9)*3*np.clip((np.arange(H)-860)/160,0,1)*np.clip((1180-np.arange(H))/160,0,1)).astype(int)
    for y in range(870,1180): 
        if m[y]: d[y]=np.roll(d[y],m[y],0)
    motes(d,t,60,4,140,'em')
def lowwater(d,t):
    d[:]=S['bg3']; B(d,S['g'],540,820,k=4,al=.6,add=1); B(d,Z['dry'],540,960,ay=0,k=1.1); u=max(.12,1-.5*t); river(d,t,190*u)
    for sd in(-1,1): [B(d,Z['m_stand' if i%2 else 'm_arms'],540+sd*(290+i*120),1240+i*70,ay=.955,k=.42+.08*i,flip=sd>0) for i in range(3)]
    motes(d,t,50,3,80,'em')
def quarrel(d,t):
    d[:]=Z['maroon']; ox,oy=shake(t,3); B(d,S['gr'],540,900,k=4.6,al=.95,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3)
    for sd in(-1,1):
        for i in range(3): B(d,Z['m_red' if i==0 else 'm_arms'],540+sd*(210+i*150)+ox*sd,1420+i*12+oy,ay=.955,k=.84-.1*i,flip=sd>0,r=-sd*.03*sin(t*9+i))
    for i in range(5):
        R=random.Random(int(t*14)*7+i); p=[(430,700+i*70)]
        while p[-1][0]<650: p.append((p[-1][0]+R.randint(18,46),700+i*70+R.randint(-46,46)))
        cv2.polylines(d,[np.array(p,np.int32)],False,(140,200,255),5,cv2.LINE_AA)
    B(d,S['gw'],540,840,k=1.1+.2*sin(t*20),al=.6,add=1); motes(d,t,80,4,200,'em')
def march(d,t):
    ox,oy=shake(t,4); war(d,t); river(d,t,150)
    for i in range(3): B(d,S['cl'][i],160+i*380-t*20,300+(i%2)*110,k=1.1)
    army(d,t,min(110,60*t),1430,1.4); B(d,S['gr'],540,1200,k=4.6,ky=1.4,al=.4,add=1); motes(d,t,100,5,340,'em'); d[:]=np.roll(d,int(ox),1)
def blades(d,t):
    war(d,t,1.1); R=random.Random(4)
    for i in range(14):
        u=ss(t,i*.03,i*.03+.22); x=40+i*77; sd=1 if i%2 else -1; B(d,Z['wr'][2],x,1560+260*(1-u)+R.uniform(-70,70),ay=.62,k=1.35+R.uniform(-.2,.2),r=sd*.09+lean(t,i)*.5,flip=sd<0)
    for i in range(9): f=max(0,sin(t*5+i*2.1))**14; B(d,S['gw'],90+i*120,640+(i*137)%360,k=.5*f+.01,al=f,add=1)
    motes(d,t,90,5,360,'em')
def center(d,t):
    war(d,t); river(d,t,190); u=1-(1-min(1,t/1.0))**3; army(d,t,-40*u,1430); B(d,S['ray'],540,800,k=1.8*u+.05,al=.8*u,r=t*.1,add=1); B(d,S['halo'],540,700,k=.55*u+.01,r=t*.15,add=1); B(d,S['gw'],540,820,k=1.8*u+.01,al=.4,add=1); B(d,Z['gaze_st'],540,1470,ay=AN,k=.62,al=u); motes(d,t,80,4,200,'em')
def raiseh(d,t):
    d[:]=S['bg3']; u=1-(1-min(1,t/.6))**3; B(d,S['g'],540,760,k=5,al=.9,add=1); B(d,S['ray'],430,640,k=2.2*u+.05,al=.9,r=t*.12,add=1); B(d,S['halo'],540,560,k=1.,r=t*.12,al=.85,add=1); px,py=540-160*2*.80,620+(365-325)*2*.80*.6
    for q in range(3):
        v=t-.15-q*.25
        if 0<v<1.2: c=np.zeros((480,270),np.uint8); cv2.circle(c,(int(px/4),int(py/4)),int(20+230*v),int(255*(1-v/1.2)),4,cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.4),(W,H)); cv2.add(d,cv2.merge([c//2,(c*.8).astype(np.uint8),c]),d)
    B(d,Z['sth'],540,620,ay=.18,k=.80+.03*t)
    B(d,S['gw'],px,py,k=.9*u,al=.45,add=1); d[1250:]=(d[1250:]*np.linspace(1,.15,H-1250)[:,None,None]).astype(np.uint8); motes(d,t,60,4,100)
def ask(d,t):
    a=.75; d[:]=Z['maroon']; B(d,S['gt'],270,800,k=3,al=.95,add=1); B(d,S['gr'],810,800,k=3.2,al=1.*ss(t,a,a+.3),add=1); beat=1+.07*max(0,sin(t*7))**3; bal=sin(t*2.2)*.05+.16*ss(t,1.4,2.4)
    cv2.line(d,(540,620),(540,1180),(80,170,240),14,cv2.LINE_AA); cv2.ellipse(d,(540,1190),(150,26),0,0,360,(60,140,215),-1,cv2.LINE_AA); L=320; dx,dy=cos(bal)*L,sin(bal)*L; cv2.line(d,(int(540-dx),int(620-dy)),(int(540+dx),int(620+dy)),(100,195,250),14,cv2.LINE_AA); cv2.circle(d,(540,620),24,(130,220,255),-1,cv2.LINE_AA)
    for sd in(-1,1):
        x,y=int(540+sd*dx),int(620+sd*dy); [cv2.line(d,(x,y),(x+q,y+190),(80,170,240),4,cv2.LINE_AA) for q in(-110,110)]; cv2.ellipse(d,(x,y+190),(135,40),0,0,180,(60,140,215),-1,cv2.LINE_AA)
        if sd<0: B(d,S['gw'],x,y+130,k=.5,al=.5,add=1); p=np.array([[x,y+20],[x+48,y+110],[x+40,y+160],[x,y+184],[x-40,y+160],[x-48,y+110]],np.int32); cv2.fillPoly(d,[p],(225,150,50),cv2.LINE_AA); cv2.circle(d,(x,y+134),48,(225,150,50),-1,cv2.LINE_AA); cv2.circle(d,(x-16,y+118),11,(255,235,200),-1,cv2.LINE_AA)
        elif t>a: r=int(40*beat); [cv2.circle(d,(x+q,y+100),r,(50,40,220),-1,cv2.LINE_AA) for q in(-34,34)]; cv2.fillPoly(d,[np.array([[x-int(70*beat),y+116],[x+int(70*beat),y+116],[x,y+190]],np.int32)],(50,40,220),cv2.LINE_AA); cv2.circle(d,(x-44,y+88),10,(200,190,255),-1,cv2.LINE_AA); B(d,S['gr'],x,y+120,k=.8*beat,al=.6,add=1)
    P(d,'wat',270,1090,t,.1,.95); P(d,'blo',800,1090,t,a,.62); P(d,'q',540,360,t,at(17)-at(16),.9); motes(d,t,50,4,60)
def hush(d,t):
    d[:]=(S['bg2']*.55).astype(np.uint8); B(d,S['g'],540,900,k=3.4,al=.55,add=1); B(d,S['h3'],540,980,ay=0,k=1.4); d[1800:]=(9,5,14); river(d,t*.25,190)
    for r in range(3):
        for i in range(4):
            for sd in(-1,1): B(d,Z['wr'][(i+r+(sd>0)*3)%6],540+sd*(330+i*150+r*40),1260+r*110,ay=.86,k=1.25*(.62+.16*r),flip=sd>0)
    B(d,S['halo'],540,780,k=.46,r=t*.08,add=1); B(d,Z['st'],540,1470,ay=AN,k=.58); motes(d,t,24,9,30)
def lower(d,t):
    d[:]=cv2.addWeighted(S['bg2'],1-.7*ss(t,.3,2.4),Z['dawn'],.7*ss(t,.3,2.4),0); B(d,S['g'],540,860,k=4.4,al=.8,add=1); B(d,S['ray'],540,800,k=1.9,al=.7,r=t*.06,add=1); B(d,S['h1'],540,1010,ay=0,k=1.4); d[1800:]=(9,5,14); river(d,t*.6,200); low(d,t,t*.55,1430); B(d,S['halo'],540,780,k=.5,r=t*.12,add=1); B(d,Z['st'],540,1470,ay=AN,k=.60)
    for i in range(14): R=random.Random(i); B(d,S['fl'][i%3],R.random()*W+sin(t+i)*30,(R.random()*1300+t*R.uniform(90,170))%1300-40,k=R.uniform(.22,.42),r=t+i,al=.9*ss(t,.8,1.8))
    motes(d,t,60,3,70)
def middle(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,900,k=4,al=.8,add=1); B(d,S['h1'],540,1080,ay=0,k=1.3); B(d,S['h2'],540,1290,ay=0,k=1.3)
    for sd in(-1,1):
        B(d,Z['m_arms'],540+sd*(330-40*ss(t,.3,1.2)),1400,ay=.955,k=.80,flip=sd>0); [B(d,S['sp'],540+sd*(90+q*22),1050-sin(q/7*pi)*50,k=1.,al=.6+.4*sin(t*7-q),add=1) for q in range(8)]
    B(d,S['halo'],540,860,k=.36,r=t*.2,add=1); B(d,Z['m_stand'],540,1440,ay=.955,k=.92); motes(d,t,50,2,60)
def speak(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,760,k=4.4,al=.8,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3)
    for q in range(4):
        v=(t*.8+q/4)%1; c=np.zeros((480,270),np.uint8); cv2.circle(c,(135,212),int(20+190*v),int(230*(1-v)),4,cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.4),(W,H)); cv2.add(d,cv2.merge([c//3,(c*.75).astype(np.uint8),c]),d)
    B(d,Z['m_stand'],540,1430,ay=.955,k=.92*(1+.02*t)); motes(d,t,60,4,90)
def loveall(d,t):
    d[:]=Z['dawn']; u=ss(t,0,1.1); B(d,S['g'],540,860,k=4.6,al=.9,add=1); B(d,S['ray'],540,800,k=2,al=.8,r=t*.08,add=1); B(d,S['halo'],540,800,k=.8,r=t*.15,al=.9,add=1); B(d,S['h2'],540,1290,ay=0,k=1.3)
    for i in(2,1):
        for sd in(-1,1): B(d,Z['m_stand' if i==1 else 'm_arms'],540+sd*(i*(250-95*u)),1410+i*8,ay=.955,k=.86-.08*i,flip=sd>0)
    B(d,Z['m_stand'],540,1430,ay=.955,k=.92)
    for i in range(18): R=random.Random(i); B(d,S['fl'][i%3],R.random()*W+sin(t+i)*30,(R.random()*1300+t*R.uniform(110,200))%1300-40,k=R.uniform(.22,.45),r=t+i,al=.95)
def tak(which):
    I=dict(zip(('','sri','mon','kal'),((1,1),(4,1),(7,4),(0,7)))); N=dict(sri='d_sa',mon='d_fr',kal='d_su')
    def f(d,t):
        d[:]=Z['maroon']; idx,prev=I[which]; K=which=='kal'; dl=((idx-prev+4)%8)-4; u=ss(t,0,.7); rot=-(prev+dl*u)*pi/4 if which else -pi/4-(1-ss(t,0,1.3))*2.4; cy=760; z=(.86+.01*t)*(1 if which else .5+.5*ss(t,0,.6))
        B(d,S['gr' if K else 'g'],540,cy,k=4.6,al=.7,add=1); B(d,S['ray'],540,cy,k=1.8,al=.5,r=t*.07,add=1,tint=(.4,.3,1) if K else (1,1,1)); B(d,Z['wh'],540,cy,k=z,r=rot)
        for i in range(8): a=rot+i*pi/4-pi/2; on=(i==idx and u>.7); B(d,Z['day'][i],540+cos(a)*318*z,cy+sin(a)*318*z,k=(1.35 if on else .92)*z,al=1 if on or not which else .55)
        if which: B(d,S['gr' if K else 'gw'],540,cy-318*z,k=.75,al=(.5+.2*sin(t*6))*u*.7,add=1); P(d,which,540,1235,t,.15 if not K else at(34)-at(33)); P(d,N[which],540,1400,t,.35 if not K else .1,.86)
        motes(d,t,60,4,70,'em' if K else 'sp')
    return f
def tip1(d,t):
    a=at(38)-at(37); d[:]=Z['night']; stars(d,t); B(d,S['g'],540,820,k=3.8,al=.6,add=1); P(d,'n1',150,250,t,.05,.8); g=ss(t,a,a+.3); r=sin(t*42)*.05*g*(1 if (t-a)%1<.55 else 0)
    for q in range(3):
        v=((t-a)*.9+q/3)%1; 
        if t>a: c=np.zeros((480,270),np.uint8); cv2.circle(c,(135,205),int(70+110*v),int(210*(1-v)),4,cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.2),(W,H)); cv2.add(d,cv2.merge([c//3,(c*.75).astype(np.uint8),c]),d)
    q,al=pop(t,.15); B(d,Z['ph'],540,820,k=1.08*q,r=r,al=al); motes(d,t,50,2,50)
def tip2(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,820,k=4.6,al=.65,add=1); B(d,S['ray'],540,800,k=1.8,al=.5,r=-t*.06,add=1); B(d,S['halo'],540,800,k=.95,r=t*.12,al=.75,add=1); B(d,Z['sts'],540,1090,ay=AN,k=.72)
    for i,s in enumerate(Z['ch']): an=-pi/2+(i-3)*pi/4.; q,al=pop(t,.75+i*.24,.25); B(d,s,540+cos(an)*400,800+sin(an)*430,k=q*.95,al=al)
    P(d,'n2',130,250,t,.05,.7); P(d,'x15',540,1290,t,at(40)-at(39)); motes(d,t,60,4,70)
def tip3(d,t):
    d[:]=Z['maroon']; B(d,S['gr'],540,850,k=4.6,al=.85,add=1); P(d,'n3',540,270,t,.05,.85); q,al=pop(t,.35); B(d,Z['red'],540,870+sin(t*2)*10,k=1.25*q,al=al,r=sin(t*1.6)*.03); u=ss(t,1.1,1.35)
    if u>0:
        for s in(-1,1): L=int(270*u); cv2.line(d,(540-L,870-s*L),(540+L,870+s*L),(20,14,60),42,cv2.LINE_AA); cv2.line(d,(540-L,870-s*L),(540+L,870+s*L),(90,200,255),26,cv2.LINE_AA)
    motes(d,t,60,4,90,'em')
def bros(d,t):
    a=at(44)-at(43); u=ss(t,a-.2,a+.8); d[:]=cv2.addWeighted(Z['rain'],1-u,Z['dawn'],u,0); B(d,S['g'],540,860,k=4.2*u+.05,al=.85*u,add=1); B(d,S['ray'],540,820,k=1.8*u+.05,al=.7*u,r=t*.08,add=1); B(d,S['halo'],540,820,k=.6*u+.01,r=t*.15,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3); x=330-190*u
    B(d,Z['m_arms'],540-x,1410,ay=.955,k=.9,flip=u<.5); B(d,Z['m_stand'],540+x,1410,ay=.955,k=.9,flip=u>=.5); P(d,'tag',540,320,t,a); leaves(d,t,12); motes(d,t,50,3,60)
def seven(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,820,k=4.8,al=.8,add=1); B(d,S['ray'],540,820,k=2,al=.7,r=t*.07,add=1); B(d,Z['wh'],540,820,k=.92,r=0)
    for i in range(8): an=i*pi/4-pi/2; q,al=pop(t,.02+i*.08,.2); X,Y=540+cos(an)*318*.92,820+sin(an)*318*.92; B(d,S['gw'],X,Y,k=.42*q,al=.4*al,add=1); B(d,Z['day'][i],X,Y,k=1.05*q,al=al)
    P(d,'c7',540,240,t,.1); motes(d,t,80,4,110)
def gallery(d,t):
    d[:]=S['bg1']; stars(d,t); B(d,S['g'],540,820,k=4.8,al=.7,add=1); B(d,S['ray'],540,760,k=2,al=.6,r=t*.05,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3)
    L=[('chest_st',150,1330,.40,.35),('gaze_st',930,1330,.40,.5),('bs',330,1370,1.0,.2),('bt',750,1370,.44,.65),('st',540,1450,.60,0)]
    for n,x,y,k,a in L:
        q,al=pop(t,a,.35); hy=y-(610 if n[-2:]=='st' else 0)*k*1.95 if n[-2:]=='st' else y-430; B(d,S['halo'],x,hy,k=.2 if n!='st' else .36,r=t*.15,al=al,add=1); B(d,Z[n],x,y,ay=AN if n[-2:]=='st' else .955,k=k*q,al=al)
    P(d,'wh7',540,280,t,.25); motes(d,t,90,6,90)
def last(d,t):
    d[:]=Z['dawn']; z=1+.02*t; B(d,S['g'],540,820,k=4.8,al=.8,add=1); B(d,S['ray'],540,720,k=2.1,al=.8,r=t*.08,add=1); B(d,S['halo'],540,680,k=.95*z,r=t*.12,al=.9,add=1); B(d,Z['sth'],540,640,ay=.18,k=.60*z); d[1200:]=(d[1200:]*np.interp(np.arange(1200,H),[1200,1500],[1,.12])[:,None,None]).astype(np.uint8)
    for i in range(26): R=random.Random(i); B(d,S['fl'][i%3],R.random()*W+sin(t+i)*30,(R.random()*1500+t*R.uniform(110,220))%1500-40,k=R.uniform(.22,.48),r=t+i,al=.95)
    motes(d,t,80,3,90)
_ar=F3.archs
F2.SH=[(0,title),(2,lone),(3,calmriver),(4,kin),(5,side(0)),(6,side(1)),(7,drought),(8,lowwater),(9,quarrel),(10,march),(11,blades),(12,F4.endB),(13,center),(14,raiseh),(16,ask),(18,hush),(20,lower),(21,_ar),(22,F2.friends),(23,middle),(24,F2.rain),(25,F3.teach),(26,speak),(27,raiseh),(28,loveall),(29,tak('')),(30,tak('sri')),(32,tak('mon')),(33,tak('kal')),(36,F2.three),(37,tip1),(39,tip2),(41,tip3),(43,bros),(45,seven),(46,gallery),(47,last)]
F2.ST=[0]+[at(i)-.06 for i,_ in F2.SH[1:]]; F2.FLASH={10,12,13,14,21,45}; F2.capy=lambda i:1590 if 29<=i<36 else 1560; F2.N=int(END*30)
if __name__=='__main__':
    print('N',F2.N); src=open('../film2.py').read(); exec(compile(src[src.index("if __name__=='__main__':"):],'main','exec'),{**vars(F2),'__name__':'__main__'})
