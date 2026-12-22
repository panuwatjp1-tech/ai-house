import sys; sys.path[:0]=['..','../fri']
import film3 as F3, film2 as F2, film as F0, art, art2, art3, art4, art6, numpy as np, cv2, json, pickle, os, random, subprocess, math
from film import B,rs,txt,ss,W,H,motes,fire,lean
from film2 import S,Z,P,pop,stars,leaves,shake,CS,CL,at
from film3 import AN
from math import sin,cos,pi,exp
END=F2.END=json.load(open('cap.json'))[2]+2.6; GOLD={2,4,9,12,14,18,23,28,30,32,34,36,40,42,44,46,48,50}
def build():
    V={}; b=art6.palilai(2.0); V['pb']=np.ascontiguousarray(b[:2300]); V['p']=rs(b,.45); V['ps']=rs(b,.2)
    for i in range(3): V[f'e{i}']=rs(art6.elephant(i),.8)
    V['mk']=art6.monkey(); V['mk0']=art6.monkey(False); V['cb']=art6.comb(1.3); V['bowl']=art6.bowl(); V['pot']=art6.pot(); V['city']=art6.city(); V['org']=art2.shirt((1.,.42,.06))
    for i in range(3): V[f'k{i}']=art6.monk(i)
    m=pickle.load(open('../mon/V.pkl','rb')); V['stop']=m['st']; V['d_sa']=m['d_sa']; x=pickle.load(open('X.pkl','rb')); V['thx']=x['thx']; V['clk']=pickle.load(open('Y.pkl','rb'))['clk']
    V['caps']=[txt(l.replace('|','\n'),80 if len(l)<34 else 70,fill='gold' if i in GOLD else (240,250,255),stroke=11) for i,l in enumerate(CL)]
    red=(28,22,196); wh=(255,255,255)
    for k,v,z in(('d_mo','วันจันทร์',150),('d_th','วันพฤหัส',150),('dayT','วันพุธกลางคืน',150),('pose','ปางป่าเลไลยก์',145),('hr','18.00 – 05.59 น.',120),('n8','8',560),('x12','12 จบ',150),('w8','วันที่ 8',170),('t8','พิมพ์ 8',170)): V[k]=txt(v,z,stroke=14 if z>400 else 12)
    V['hook']=txt('วันที่ 8 ที่คนมักลืม',62,'Bold',wh,0,red); V['pose2']=txt('พระประจำวันพุธกลางคืน',60,'Bold',wh,0,red); V['tag']=txt('แท็กช้างของคุณ',88,'Black',wh,0,red); V['ch']=[txt(x,112,stroke=9) for x in('คะ','พุท','ปัน','ทู','ธัม','วะ','คะ')]; return V
if os.path.exists('V.pkl'): V=pickle.load(open('V.pkl','rb'))
else: V=build(); pickle.dump(V,open('V.pkl','wb'),4)
Z.update(V); S['fri']=S['hook']=None; PY=.977
def forest(d,t,warm=1.,z=1.,front=True,moon=(800,400)):
    d[:]=S['bg1']; stars(d,t); B(d,S['g'],540,840,k=4.4,al=.6*warm+.05,add=1); B(d,S['moon'],moon[0]-t*5,moon[1],k=.55)
    for x,y,k in((150,1140,.34),(960,1150,.36),(560,1120,.27)): B(d,S['tree'],x,y,ay=1,k=k,tint=(.5,.38,.32),r=sin(t*.9+x)*.004)
    B(d,S['h1'],540,1100,ay=.1,k=1.2); B(d,S['tree'],-30,1330,ay=1,k=.56*z,r=sin(t*.8)*.005); B(d,S['tree'],1120,1330,ay=1,k=.58*z,r=-sin(t*.8)*.005,flip=True); B(d,S['h2'],540,1250,ay=0,k=1.3)
def firefly(d,t,n=26):
    for i in range(n): R=random.Random(i+9); B(d,S['sp'],R.random()*W+sin(t*.9+i)*50,500+R.random()*900+cos(t*.7+i*2)*40,k=.9,al=max(0,sin(t*2+i*1.7)),add=1)
def bud(d,t,x,y,k,h=True):
    hy=y-1080*k*.9+0; hy=y-(1484-230)*.9*k
    if h: B(d,S['g'],x,hy+300*k,k=3.2*k,al=.75,add=1); B(d,S['halo'],x,hy,k=.62*k,r=t*.14,add=1)
    B(d,Z['p'],x,y,ay=PY,k=k)
def el(d,t,n,x,y,k,flip=False,walk=0,al=1): 
    B(d,S['g'],x,y-420*k,k=2.8*k,ky=2.0*k,al=.7*al,add=1); B(d,Z[f'e{n}'],x,y-abs(sin(t*4.4))*16*walk,ay=.862,k=k,r=sin(t*4.4)*.018*walk+sin(t*1.3)*.006,flip=flip,al=al)
def ripple(d,t,x,y,sp=.8,n=4,r=190):
    for q in range(n):
        v=(t*sp+q/n)%1; c=np.zeros((480,270),np.uint8); cv2.circle(c,(int(x/4),int(y/4)),int(12+r*v),int(220*(1-v)),4,cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.4),(W,H)); cv2.add(d,cv2.merge([c//3,(c*.75).astype(np.uint8),c]),d)
def dark(d,a,b,lo=.12): d[a:]=(d[a:]*np.interp(np.arange(a,H),[a,b],[1,lo])[:,None,None]).astype(np.uint8)
def title(d,t):
    forest(d,t); B(d,S['ray'],540,860,k=1.6,al=.5,r=t*.05,add=1); el(d,t,1,250,1400,.42); bud(d,t,560,1430,.56); B(d,S['g'],900,1260,k=1.2,al=.6,add=1); B(d,Z['mk'],890,1430,ay=.93,k=.36,flip=True,r=sin(t*3)*.02); firefly(d,t)
    d[:640]=(d[:640]*np.linspace(.3,1,640)[:,None,None]).astype(np.uint8); S['dayT'],S['hook']=Z['dayT'],Z['hook']; F2.TXT(d,'t1',t,-.3,99,200); F2.TXT(d,'dayT',t,-.3,99,365); F2.TXT(d,'hook',t,.45,99,540)
def eighth(d,t):
    a=at(2)-at(1); d[:]=Z['maroon']; g=ss(t,a,a+.4); B(d,S['g'],540,800,k=4.6,al=.7-.4*g,add=1); B(d,S['ray'],540,800,k=1.9,al=.6-.3*g,r=t*.07,add=1); B(d,Z['wh'],540,800,k=.92); n=0
    for i in(0,1,2,3,5,7,4):
        an=i*pi/4-pi/2; q,al=pop(t,n*.13,.2); n+=1; B(d,Z['day'][i],540+cos(an)*293,800+sin(an)*293,k=1.05*q,al=al*(1-.62*g))
    X,Y=540+cos(pi)*293,800; 
    if t>a: q,al=pop(t,a,.35); B(d,S['gw'],X,Y,k=1.3*q,al=.6+.25*sin(t*7),add=1); B(d,Z['day'][6],X,Y,k=1.7*q,al=al); P(d,'w8',540,240,t,a+.1)
    motes(d,t,60,4,90)
def hours(d,t):
    a=at(4)-at(3); u=ss(t,a-.2,a+1.7); d[:]=cv2.addWeighted(Z['dawn'],1-ss(t,0,1.),S['bg1'],ss(t,0,1.),0); stars(d,t); B(d,S['g'],540,760,k=4,al=.55,add=1); B(d,S['halo'],540,760,k=1.05,r=t*.1,al=.6,add=1); B(d,Z['clk'],540,760,k=.95)
    m=6*60+u*719; hh=m/720*2*pi-pi/2; mm=(m%60)/60*2*pi-pi/2; c=np.zeros((H,W,3),np.uint8); cv2.ellipse(c,(540,760),(330,330),0,90,90+360*u,(40,95,150),-1,cv2.LINE_AA); cv2.add(d,(c*.55).astype(np.uint8),d)
    for w,L,an in((18,200,hh),(9,310,mm)): cv2.line(d,(540,760),(int(540+cos(an)*L),int(760+sin(an)*L)),(110,205,255),w,cv2.LINE_AA)
    cv2.circle(d,(540,760),22,(130,220,255),-1,cv2.LINE_AA); P(d,'hr',540,1330,t,a); motes(d,t,50,3,60)
def you(d,t):
    d[:]=Z['night']; stars(d,t); B(d,S['moon'],540,620,k=1.0*(1+.03*t)); B(d,S['g'],540,800,k=4,al=.55,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3); B(d,Z['m_stand'],540,1430,ay=.955,k=.94); firefly(d,t)
def cityshot(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,820,k=4.6,al=.85,add=1); B(d,S['ray'],540,820,k=2,al=.8,r=t*.06,add=1); B(d,S['cn'][0],220+t*20,330,k=.8); B(d,S['cn'][1],880-t*20,480,k=.8); B(d,Z['city'],540,1010,k=.98*(1+.03*t)); dark(d,1180,1420,.25); motes(d,t,60,3,70)
def split(d,t):
    a=at(8)-at(7); b=at(9)-at(7); g=ss(t,a,a+.4); h=ss(t,b,b+.4); ox,oy=shake(t,3*(1-g*(1-h))); d[:]=Z['maroon']; B(d,S['gr'],540,900,k=4.6,al=.8,add=1); B(d,Z['city'],540,850,k=.98,al=.55); dark(d,1000,1300,.35)
    if g>0: B(d,S['ray'],540,760,k=1.7*g+.01,al=.8*g*(1-.6*h),r=t*.1,add=1); B(d,S['halo'],540,800-0,k=.40*g+.01,r=t*.15,al=1-.6*h,add=1); B(d,Z['stop'],540,1420,ay=AN,k=.52,al=g); 
    sp=ss(t,0,.5)*30+210*g
    for sd in(-1,1):
        for i in(2,1,0): f=sd>0; B(d,Z['k1'],540+sd*(200+i*150+sp)+ox*sd,1430+i*8+oy,ay=.953,k=.80-.08*i,flip=f,r=-sd*.03*sin(t*9+i))
    if g<.5:
        for i in range(5):
            R=random.Random(int(t*14)*7+i); y0=640+i*60; p=[(410,y0)]
            while p[-1][0]<670: p.append((p[-1][0]+R.randint(18,46),y0+R.randint(-46,46)))
            cv2.polylines(d,[np.array(p,np.int32)],False,(140,200,255),5,cv2.LINE_AA)
    motes(d,t,80,4,200,'em')
def calmface(d,t): F2.face(d,t)
def away(d,t): F3.step(d,t)
def enter(d,t):
    z=1+.06*t; forest(d,t,1,z); B(d,S['halo'],540,870,k=.24*z,r=t*.2,add=1); B(d,S['g'],540,1080,k=1.8,al=.8,add=1); B(d,Z['stop' if 0 else 'st'],540,1330,ay=AN,k=.36*(1+.02*t))
    for x,k,f in((-330,1.0,0),(1410,1.0,1)): B(d,S['tree'],x-(x>540 and -1 or 1)*t*60,1880,ay=1,k=k,tint=(.22,.18,.2),flip=bool(f))
    leaves(d,t,12); firefly(d,t)
def solo(d,t):
    forest(d,t,.35); d[:]=(d*.75).astype(np.uint8); bm=np.zeros((480,270),np.uint8); cv2.fillConvexPoly(bm,np.array([[118,0],[152,0],[212,360],[58,360]]),130); bm=cv2.resize(cv2.GaussianBlur(bm,(0,0),9),(W,H)); cv2.add(d,cv2.merge([bm//3,bm//2,(bm*.8).astype(np.uint8)]),d); bud(d,t,540,1440,.62*(1.04-.02*t)); leaves(d,t,10); motes(d,t,24,8,30)
def arrive(d,t):
    forest(d,t); bud(d,t,800,1440,.56); u=1-(1-min(1,t/1.9))**2; el(d,t,0,-420+660*u,1440,.60,walk=1-ss(t,1.5,2.)); leaves(d,t,12); firefly(d,t)
def water(d,t):
    forest(d,t); u=ss(t,0,.8); x=240+60*u; y=1440; k=.60; bud(d,t,850,1440,.52); el(d,t,2,x,y,k,walk=1-u); px,py=x+760*.8*k,y-673*.8*k; B(d,S['g'],px,py+50,k=.9,al=.7,add=1); B(d,Z['pot'],px,py-10,ay=.16,k=.55,r=sin(t*5)*.06)
    for i in range(12): v=(t*1.5+i/12)%1; B(d,S['sp'],px-30+i*6,py+120+v*170,k=.6,al=1-v,add=1)
    firefly(d,t)
def guard(d,t):
    forest(d,t,.6); d[:]=(d*.8).astype(np.uint8); R=random.Random(3)
    for i in range(9):
        x,y=R.uniform(690,1050),R.uniform(560,820); o=ss(t,i*.07,i*.07+.2)*(1 if (t*1.1+i*.37)%1.6>.12 else .1)
        for q in(-1,1): cv2.ellipse(d,(int(x+q*19),int(y)),(10,max(1,int(6*o))),q*12,0,360,(90,130,255),-1,cv2.LINE_AA)
        B(d,S['gr'],x,y,k=.3,al=.28*o,add=1)
    bud(d,t,235,1440,.50); el(d,t,1,640,1460,.60); firefly(d,t,14); motes(d,t,30,5,40)
def peek(d,t):
    forest(d,t); bud(d,t,300,1430,.5); el(d,t,0,-60,1430,.5); u=ss(t,0,.9); x=1220-420*u; y=1430-abs(sin(u*3*pi))*110; B(d,S['g'],x,1220,k=2.,al=.7,add=1); B(d,Z['mk0'],x,y,ay=.93,k=.56,flip=True,r=sin(t*8)*.03*(1-u)); P(d,'q',820,760,t,.8,.5) if 0 else None; firefly(d,t)
def offer(d,t):
    d[:]=S['bg3']; B(d,S['g'],640,860,k=4.8,al=.85,add=1); B(d,S['ray'],560,840,k=2,al=.7,r=t*.07,add=1); B(d,S['h2'],540,1300,ay=0,k=1.3); u=ss(t,0,.8); bud(d,t,800,1450,.70); x=210+50*u; B(d,Z['mk'],x,1450,ay=.93,k=.74,r=-.04+.05*u); B(d,S['gw'],x+170,980,k=.8,al=.22+.12*sin(t*6),add=1)
    for i in range(14): R=random.Random(i); B(d,S['fl'][2],R.random()*W+sin(t+i)*30,(R.random()*1400+t*R.uniform(90,170))%1400-40,k=R.uniform(.18,.34),r=t+i,al=.9)
    motes(d,t,70,4,90)
def empty(d,t):
    a=at(20)-at(19); g=ss(t,a-.1,a+.25); d[:]=Z['rain']; B(d,S['gt'],540,820,k=4,al=.35,add=1); B(d,Z['city'],540,880,k=1.); B(d,S['h2'],540,1230,ay=0,k=1.3); v=t-a
    for i in range(4): sd=-1 if i<2 else 1; B(d,Z['m_stand' if i%2 else 'm_arms'],540+sd*(190+110*(i%2)+max(0,v)*70),1300,ay=.955,k=.46,al=max(0,1-.35*max(0,v)))
    for x in(170,910): B(d,Z['k0'],x,1500,ay=.953,k=.72)
    if g>0: B(d,S['g'],540,1130,k=1.9*g+.01,al=.7*g,add=1); B(d,Z['bowl'],540,1130,k=1.15*g+.01,al=g)
    for i in range(12): B(d,S['leaf'],(i*190+t*420)%1300-100,560+(i*137)%800,k=.6,r=t*3+i,al=.7)
def sorry(d,t):
    d[:]=Z['rain']; B(d,Z['bl'],540,900,k=3.6,al=.4,add=1); B(d,Z['city'],540,860,k=1.,al=.5); B(d,S['h2'],540,1240,ay=0,k=1.3); u=ss(t,0,.5)
    for i,(x,k) in enumerate(((190,.72),(880,.72),(540,.92))): B(d,Z['k2'],x,1440,ay=.945,k=k,r=.10*u,flip=i==1)
    R=random.Random(6); ov=np.zeros_like(d)
    for i in range(170): x=R.random()*1200; v=R.uniform(1500,2400); y=(R.random()*2000+t*v)%2000-60; L=R.uniform(30,80); cv2.line(ov,(int(x-y*.08),int(y)),(int(x-(y+L)*.08),int(y+L)),(170,150,120),2,cv2.LINE_AA)
    cv2.add(d,ov,d)
def invite(d,t):
    forest(d,t,1.2); d[:]=cv2.addWeighted(d,1-.45*ss(t,0,1.2),Z['dawn'],.45*ss(t,0,1.2),0); B(d,S['ray'],700,820,k=1.8,al=.7,r=t*.07,add=1); bud(d,t,740,1420,.60)
    for i,(x,k) in enumerate(((90,.62),(240,.70),(390,.62))): B(d,Z['k2'],x-40*(1-ss(t,0,.4)),1450+i%2*20,ay=.945,k=k)
    leaves(d,t,10); motes(d,t,60,3,70)
def archs(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,900,k=4.6,al=.6,add=1); B(d,S['ray'],540,820,k=1.7,al=.5,r=t*.06,add=1); u=ss(t,0,.6); z=1+.012*t; B(d,Z['ar'],540,860,k=(.9+.06*u)*z,al=u); bud(d,t,540,1390,.66*z); v=ss(t,.5,1.1); B(d,Z['e1'],170-200*(1-v),1470,ay=.862,k=.32); B(d,S['g'],900,1330,k=.9,al=.6*v,add=1); B(d,Z['mk'],905+200*(1-v),1470,ay=.93,k=.33,flip=True); P(d,'pose',540,205,t,.25); P(d,'pose2',540,345,t,1.6); motes(d,t,60,6,60)
def teach(d,t):
    d[:]=Z['night']; stars(d,t); B(d,S['g'],540,640,k=4.2,al=.6,add=1); B(d,S['halo'],540,500,k=.9,r=t*.1,al=.8,add=1); B(d,Z['pb'],540,560,ay=.235,k=.52+.01*t); dark(d,900,1300); B(d,S['h2'],540,1240,ay=0,k=1.3); B(d,Z['m_lotus'],540,1420,ay=.735,k=.72); motes(d,t,50,3,50)
def walkout(d,t):
    d[:]=Z['dawn']; B(d,S['g'],620,880,k=4.4,al=.9,add=1); B(d,S['ray'],620,860,k=2,al=.8,r=t*.06,add=1); B(d,S['h1'],540,1060,ay=0,k=1.3); B(d,S['h2'],540,1290,ay=0,k=1.3); sh=np.clip(np.linspace(1.35,-.5,W),0,1)[None,:,None]*.75; d[:]=(d*(1-sh)).astype(np.uint8)
    for i in range(4): B(d,Z['m_arms' if i%2 else 'm_stand'],-20+i*95,1400+(i%2)*30,ay=.955,k=.66,al=.85)
    x=520+t*110; B(d,S['gw'],x,1000,k=1.5,al=.4,add=1); B(d,S['halo'],x,820,k=.3,r=t*.2,al=.8,add=1); B(d,Z['m_stand'],x,1440-abs(sin(t*5))*10,ay=.955,k=.88); leaves(d,t,12); motes(d,t,50,3,60)
def missed(d,t):
    a=at(30)-at(29); g=ss(t,a,a+.6); d[:]=Z['maroon']; f=1-.75*g; B(d,S['g'],540,900,k=4.2,al=.8*f,add=1); B(d,S['ray'],540,860,k=1.8,al=.7*f,r=t*.06,add=1); B(d,S['h2'],540,1270,ay=0,k=1.3)
    for i,(x,k) in enumerate(((120,.68),(300,.74),(790,.74),(970,.68))): B(d,Z['m_arms' if i%2 else 'm_stand'],x,1410,ay=.955,k=k,flip=(x>540) ^ (g<.5))
    B(d,Z['m_stand'],540,1440,ay=.955,k=.94,al=1-g); d[:]=(d*(1-.45*g)).astype(np.uint8)
    if g>0:
        bm=np.zeros((480,270),np.uint8); cv2.fillConvexPoly(bm,np.array([[122,0],[148,0],[182,352],[88,352]]),170); cv2.ellipse(bm,(135,352),(47,9),0,0,360,220,-1); bm=cv2.resize(cv2.GaussianBlur(bm,(0,0),5),(W,H)); q=(bm*g); cv2.add(d,cv2.merge([(q*.4).astype(np.uint8),(q*.65).astype(np.uint8),(q*.85).astype(np.uint8)]),d); leaves(d,t,8)
    motes(d,t,40,4,60)
src=open('../mon/film5.py').read(); s=src[src.index('def tak(which)'):src.index('def tip1(')]
for o,n in(("((1,1),(4,1),(7,4),(0,7))","((6,6),(1,6),(4,1),(5,4))"),("dict(sri='d_sa',mon='d_fr',kal='d_su')","dict(sri='d_mo',mon='d_sa',kal='d_th')"),("at(34)-at(33)","at(36)-at(35)"),("else -pi/4-(1","else -6*pi/4-(1")): assert o in s,o; s=s.replace(o,n)
exec(s)
def tip1(d,t):
    a=at(40)-at(39); g=ss(t,a-.1,a+.5); d[:]=cv2.addWeighted(Z['maroon'],1-g,Z['night'],g,0); B(d,S['gr'],540,900,k=4.4,al=.6*(1-g),add=1); B(d,S['g'],540,900,k=4.,al=.6*g+.01,add=1)
    if g<1:
        for sd in(-1,1): [B(d,Z['m_arms' if i else 'm_stand'],540+sd*(330+i*150+g*300),1410,ay=.955,k=.8-.1*i,flip=sd<0,al=1-g) for i in(1,0)]
        ripple(d,t,540,900,1.3,3,120) if g<.3 else None
        B(d,S['h2'],540,1270,ay=0,k=1.3,al=1-g); B(d,Z['m_stand'],540,1430,ay=.955,k=.9,al=1-g)
    if g>0: B(d,S['moon'],800,430,k=.5,al=g); B(d,S['tree'],540,1390,ay=1,k=.72,al=g,r=sin(t)*.005); B(d,S['h2'],540,1290,ay=0,k=1.3,al=g); B(d,S['gw'],540,1240,k=1.1,al=.4*g,add=1); B(d,Z['m_lotus'],540,1410,ay=.735,k=.62,al=g); leaves(d,t,10,g*.9)
    P(d,'n1',130,240,t,.05,.7); motes(d,t,50,3,50)
def tip2(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,820,k=4.6,al=.65,add=1); B(d,S['ray'],540,800,k=1.8,al=.5,r=-t*.06,add=1); B(d,S['halo'],540,800,k=.95,r=t*.12,al=.75,add=1); B(d,Z['p'],540,1060,ay=PY,k=.40)
    for i,s in enumerate(Z['ch']): an=-pi/2+(i-3)*pi/4.; q,al=pop(t,.75+i*.3,.25); B(d,s,540+cos(an)*400,800+sin(an)*430,k=q*.95,al=al)
    P(d,'n2',130,250,t,.05,.7); P(d,'x12',540,1290,t,at(42)-at(41)); motes(d,t,60,4,70)
def tip3(d,t):
    d[:]=Z['night']; B(d,S['gt'],540,850,k=4.2,al=.5,add=1); B(d,S['g'],540,870,k=2.6,al=.35,add=1); P(d,'n3',540,270,t,.05,.85); q,al=pop(t,.35); B(d,Z['org'],540,870+sin(t*2)*10,k=1.25*q,al=al,r=sin(t*1.6)*.03); u=ss(t,.9,1.15)
    if u>0:
        for s in(-1,1): L=int(270*u); cv2.line(d,(540-L,870-s*L),(540+L,870+s*L),(20,14,60),42,cv2.LINE_AA); cv2.line(d,(540-L,870-s*L),(540+L,870+s*L),(60,60,240),26,cv2.LINE_AA)
    motes(d,t,60,4,90)
def friend(d,t):
    a=at(46)-at(45); g=ss(t,a-.2,a+.9); forest(d,t,.25+.8*g); d[:]=(d*(.7+.3*g)).astype(np.uint8); B(d,S['g'],400,1000,k=3.4*g+.01,al=.7*g,add=1); B(d,S['halo'],330,900,k=.7*g+.01,r=t*.15,al=.6*g,add=1); el(d,t,0,250-180*(1-g),1450,.66,walk=1-g,al=g); B(d,Z['m_sit'],850,1470,ay=.69,k=.72,flip=True); firefly(d,t); motes(d,t,40,4,50)
def tag(d,t):
    a=at(48)-at(47); d[:]=Z['dawn']; B(d,S['g'],540,860,k=4.4,al=.85,add=1); B(d,S['ray'],540,820,k=1.9,al=.75,r=t*.08,add=1); B(d,S['h2'],540,1290,ay=0,k=1.3); B(d,Z['e1'],480,1390,ay=.862,k=.60,al=.42); x=230-60*ss(t,.3,1.2); B(d,Z['m_stand'],540-x,1430,ay=.955,k=.9); B(d,Z['m_arms'],540+x,1430,ay=.955,k=.9,flip=True); P(d,'tag',540,250,t,.0); P(d,'thx',540,480,t,a,.8)
    for i in range(18): R=random.Random(i); B(d,S['fl'][i%3],R.random()*W+sin(t+i)*30,(R.random()*1400+t*R.uniform(110,200))%1400-40,k=R.uniform(.22,.42),r=t+i,al=.95*ss(t,a,a+.4))
    motes(d,t,50,3,60)
def big8(d,t):
    a=at(50)-at(49); d[:]=Z['night']; stars(d,t); B(d,S['g'],540,780,k=4.8,al=.6,add=1); B(d,S['ray'],540,780,k=2,al=.7,r=t*.08,add=1); B(d,S['halo'],540,780,k=1.05,r=t*.15,add=1); P(d,'n8',540,780,t,.05,1.0+.05*max(0,sin(t*7)))
    for i in range(14):
        R=random.Random(i+3); v=t-a-i*.07; 
        if v>0: B(d,Z['n8'],R.uniform(80,1000),1500-v*R.uniform(380,640),k=R.uniform(.13,.24),al=max(0,min(1,v*5,2.4-v)),r=sin(t*2+i)*.2)
    P(d,'t8',540,270,t,a); motes(d,t,80,4,100)
def last(d,t):
    forest(d,t,1.2); z=1+.015*t; B(d,S['ray'],540,820,k=1.9,al=.65,r=t*.06,add=1); el(d,t,1,215,1420,.44*z); bud(d,t,560,1440,.60*z); B(d,S['g'],910,1260,k=1.2,al=.6,add=1); B(d,Z['mk'],905,1440,ay=.93,k=.38*z,flip=True); P(d,'t8',540,250,t,.2); firefly(d,t,34); leaves(d,t,12); motes(d,t,60,3,60)
F2.SH=[(0,title),(1,eighth),(3,hours),(5,you),(6,cityshot),(7,split),(10,calmface),(11,away),(12,enter),(13,solo),(14,arrive),(15,water),(16,guard),(17,peek),(18,offer),(19,empty),(21,sorry),(22,invite),(23,archs),(24,F3.think),(26,F2.rain),(27,teach),(28,walkout),(29,missed),(31,tak('')),(32,tak('sri')),(34,tak('mon')),(35,tak('kal')),(38,F2.three),(39,tip1),(41,tip2),(43,tip3),(45,friend),(47,tag),(49,big8),(51,last)]
F2.ST=[0]+[at(i)-.06 for i,_ in F2.SH[1:]]; F2.FLASH={5,14,18,34}; F2.capy=lambda i:1590 if 31<=i<38 else 1560; F2.N=int(END*30)
if __name__=='__main__':
    print('N',F2.N); src=open('../film2.py').read(); exec(compile(src[src.index("if __name__=='__main__':"):],'main','exec'),{**vars(F2),'__name__':'__main__'})
