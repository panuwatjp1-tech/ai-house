import sys; sys.path.insert(0,'..')
import film2 as F2, film as F0, art, art2, art3, numpy as np, cv2, json, pickle, os, random, subprocess, math
from film import B,rs,txt,ss,W,H,motes,fire,lean
from film2 import S,Z,P,pop,stars,leaves,soldiers,shake,CS,CL,at
from math import sin,cos,pi,exp
END=F2.END=94.5; GOLD={2,12,17,19,26,28,30,32,36,42,44}
def build():
    Y={}; b=art3.standing(2.0); Y['sth']=np.ascontiguousarray(b[:3300]); Y['st']=rs(b,.42); Y['sts']=rs(b,.2); del b
    br=art3.brahma(1.2); Y['br']=br; Y['brs']=rs(br,.5); Y['l1']=art3.lotus(1.); Y['l5']=art3.lotus(.45); Y['l0']=art3.lotus(0.); Y['pad']=art3.pad(); Y['ck']=art3.chakra(); Y['ng']=art3.naga(); Y['clk']=art3.clock(); Y['pink']=art2.shirt((.98,.42,.64))
    Y['caps']=[txt(l.replace('|','\n'),80 if len(l)<34 else 70,fill='gold' if i in GOLD else (240,250,255),stroke=11) for i,l in enumerate(CL)]
    for k,v in dict(d_tue='วันอังคาร',d_thu='วันพฤหัส',d_wn='วันพุธกลางคืน',fri='วันศุกร์',sat='วันเสาร์',pose='ปางรำพึง').items(): Y[k]=txt(v,206 if k=='fri' else 170 if k=='pose' else 150,stroke=12)
    red=(28,22,196); wh=(255,255,255); Y['hook']=txt('รู้คำตอบทั้งโลก แต่เกือบไม่บอกใคร',56,'Bold',wh,0,red); Y['pose2']=txt('พระประจำวันศุกร์',60,'Bold',wh,0,red); Y['tag']=txt('แท็กเพื่อนวันพุธกลางคืน',76,'Black',wh,0,red); Y['x21']=txt('21 จบ',150,stroke=12); Y['one']=txt('เริ่มวันนี้ 1 อย่าง',104,stroke=11); Y['ch']=[txt(x,120,stroke=9) for x in('วา','โธ','โน','อะ','มะ','มะ','วา')]
    return Y
Y=pickle.load(open('Y.pkl','rb')) if os.path.exists('Y.pkl') else None
if Y is None: Y=build(); pickle.dump(Y,open('Y.pkl','wb'),4)
Z.update(Y); F2.GOLDC=GOLD
if os.path.exists('E.pkl'): X=pickle.load(open('E.pkl','rb'))
else:
    b=art3.standing(2.2,True); X=dict(gf=np.ascontiguousarray(b[:2400]),gz=rs(b,.38),sun=txt('วันอาทิตย์',206,stroke=12),caps={i:txt(CL[i].replace('|','\n'),72,fill='gold' if i==44 else (240,250,255),stroke=11) for i in(43,44)}); pickle.dump(X,open('E.pkl','wb'),4)
Z.update({k:v for k,v in X.items() if k!='caps'}); [Z['caps'].__setitem__(i,v) for i,v in X['caps'].items()]
AN=1720/1900
def roots(d,x,y,k,t,seed=3):
    R=random.Random(seed)
    for i in range(16):
        a=x+(R.random()-.5)*1150*k; 
        if abs(a-x)<170*k: continue
        L=R.uniform(260,620)*k; ys=np.linspace(0,1,12); p=np.stack([a+np.sin(ys*5+i)*9+sin(t*1.1+i)*14*ys,y+ys*L],1).astype(np.int32); cv2.polylines(d,[p],False,(16,18,26),int(9*k)+2,cv2.LINE_AA); cv2.polylines(d,[p+1],False,(60,130,190),1,cv2.LINE_AA)
def night(d,t,moon=(540,820,1.),z=1.):
    d[:]=S['bg1']; stars(d,t); B(d,S['g'],moon[0],moon[1],k=4*moon[2],al=.5,add=1); B(d,S['moon'],moon[0],moon[1],k=moon[2]*z)
    for i,(a,b,v) in enumerate(((160,690,14),(920,940,-11),(300,1090,18))): B(d,S['cn'][i],a+v*t,b,k=.75,al=.92)
def title(d,t):
    z=1+.02*t; night(d,t,(540,900,1.1),z); B(d,S['tree'],540,1470,ay=1,k=.92*z,r=sin(t*.8)*.004); roots(d,540,760,.95,t); B(d,S['h2'],540,1370,ay=0,k=1.3); B(d,S['g'],540,1050,k=2.6,al=.7,add=1); B(d,S['halo'],540,800,k=.3*z,r=t*.12,add=1); B(d,Z['st'],540,1500,ay=AN,k=.555*z); leaves(d,t); motes(d,t,46,7,46)
    d[:640]=(d[:640]*np.linspace(.4,1,640)[:,None,None]).astype(np.uint8)
    F2.TXT(d,'t1',t,-.3,99,205); S['fri']=Z['fri']; S['hook']=Z['hook']; F2.TXT(d,'fri',t,-.3,99,365); F2.TXT(d,'hook',t,.45,99,545)
def chest(d,t):
    d[:]=S['bg1']; z=.62+.02*t; B(d,S['g'],540,620,k=4.4,al=.6,add=1); B(d,S['halo'],540,470,k=1.0,r=t*.1,al=.85,add=1); B(d,Z['sth'],540,560,ay=.18,k=z*1.12); d[1250:]=(d[1250:]*np.linspace(1,.15,H-1250)[:,None,None]).astype(np.uint8); leaves(d,t,8); motes(d,t,46,8,50)
def victory(d,t): F0.s4(d,t+2.6)
def banyan(d,t):
    z=1.12-.035*t; night(d,t,(780,480,.6)); B(d,S['h1'],540,1090,ay=.1,k=1.2); B(d,S['tree'],540,1330,ay=1,k=.78*z); roots(d,540,720,.8*z,t); B(d,S['h2'],540,1240,ay=0,k=1.2); B(d,S['g'],540,1130,k=1.6,al=.75,add=1); B(d,Z['sts'],540,1340,ay=AN,k=.92*z); leaves(d,t); motes(d,t,40,6,46)
def hands(d,t):
    d[:]=S['bg4']; z=1.02-.05*t; B(d,S['gt'],540,800,k=5,al=.6,add=1); B(d,S['g'],540,800,k=4,al=.55,add=1); B(d,S['ray'],540,800,k=1.8,al=.45,r=t*.06,add=1); B(d,Z['sth'],540,800,ay=.40,k=z*1.05); B(d,S['gw'],540,810,k=1.2+.15*sin(t*4),al=.3,add=1); d[1250:]=(d[1250:]*np.linspace(1,.12,H-1250)[:,None,None]).astype(np.uint8); motes(d,t,50,5,60)
def deep(d,t):
    d[:]=(S['bg4']*.55).astype(np.uint8); B(d,S['gt'],540,260,k=4,al=.6,add=1); c=(540,900)
    for i in range(9): u=((i/9+t*.12)%1); B(d,S['halo'],c[0],c[1],k=.08+1.6*u**1.6,r=t*.3*(1 if i%2 else -1)+i,al=.85*sin(pi*u),add=1)
    B(d,S['gw'],540,900,k=.9+.2*sin(t*3),al=.8,add=1); B(d,Z['ck'],540,900,k=.30+.03*t,r=t*.5); motes(d,t,90,4,-120)
def crowd(d,t,light=False):
    d[:]=Z['rain'] if not light else Z['dawn']; B(d,Z['bl'] if not light else S['g'],540,700,k=4,al=.35 if not light else .8,add=1); B(d,S['h1'],540,980,ay=0,k=1.3)
    for r in range(3):
        k=.36+.16*r; n=9-2*r
        for i in range(n): x=(i+.5)*1180/n-50+sin(t*.9+i*2+r)*30; B(d,Z['m_stand' if (i+r)%2 else 'm_arms'],x,1180+r*140,ay=.955,k=k,flip=bool(i%2))
    if not light:
        for i in range(3): B(d,S['cn'][i],(i*420+t*(50-i*30))%1400-150,1050+i*90,k=1.2,al=.55); B(d,S['cn'][i],200+i*350-t*20,300+i*60,k=1.,al=.9)
        for i in range(5): P(d,'q',160+i*195,560+(i%2)*170+sin(t*2+i)*14,t,.1+i*.12,.42)
    motes(d,t,40,2,50)
def silent(d,t):
    F2.alone.__globals__['Z']['bs_']=Z['bs']; d[:]=(S['bg1']*.4).astype(np.uint8); stars(d,t,60); B(d,S['h2'],540,1160,ay=0,k=1.2); B(d,S['g'],540,1130,k=2.*max(.35,1-.35*t),al=.8,add=1); B(d,Z['sts'],540,1270,ay=AN,k=.80-.05*t); motes(d,t,24,9,30)
def heaven(d,t):
    d[:]=Z['dawn']; ox,oy=shake(t,12*exp(-t*1.6)); B(d,S['g'],540,760,k=4.5,al=.8,add=1); B(d,S['ray'],540,1700,k=2.6,al=.9,r=t*.1,add=1)
    for q in range(4):
        u=(t-.15-q*.3)/1.3
        if 0<u<1: c=np.zeros((480,270),np.uint8); cv2.ellipse(c,(135,440),(int(260*u),int(330*u)),0,180,360,int(255*(1-u)),4,cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.6),(W,H)); cv2.add(d,cv2.merge([c//2,(c*.8).astype(np.uint8),c]),d)
    for i,(x,y,k) in enumerate(((150,400,.42),(935,360,.42),(540,760,.72))): B(d,S['halo'],x+ox,y-240*k+oy,k=.36*k/.6,r=t*.4,add=1); B(d,Z['br' if i==2 else 'dv'],x+ox,y+oy+sin(t*3+i)*10,k=k*(1. if i==2 else .8),ay=.45)
    for i in range(12): B(d,S['cn'][i%3],(i*220+(i//6)*110+t*24)%1300-90+ox,980+(i%3)*90+(i//6)*250+oy,k=.95)
    motes(d,t,60,3,90)
def descend(d,t):
    u=1-(1-min(1,t/1.3))**3; night(d,t,(270,430,.55)); bm=np.zeros((480,270),np.uint8); cv2.fillConvexPoly(bm,np.array([[170,0],[215,0],[262,330],[120,330]]),170); bm=cv2.resize(cv2.GaussianBlur(bm,(0,0),10),(W,H)); cv2.add(d,cv2.merge([bm//3,bm//2,(bm*.8).astype(np.uint8)]),d)
    B(d,S['h1'],540,1100,ay=.1,k=1.2); B(d,S['h2'],540,1270,ay=0,k=1.3); B(d,S['g'],280,900,k=2.6,al=.7,add=1); B(d,S['halo'],280,660,k=.36,r=t*.15,add=1); B(d,Z['st'],280,1390,ay=AN,k=.62)
    y=1390-900*(1-u); B(d,S['gw'],770,y-260,k=1.7,al=.4,add=1); B(d,S['halo'],770,y-470,k=.3,r=-t*.2,add=1); B(d,Z['brs'],770,y,ay=.955,k=.88)
    for q in range(14): B(d,S['sp'],770+sin(q*2.4)*120,y-700-q*60,k=.9-.05*q,al=(1-u)*1+.15,add=1)
    motes(d,t,50,6,60)
def plead(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,760,k=4.6,al=.75,add=1); B(d,S['ray'],540,640,k=1.9,al=.6,r=t*.07,add=1); B(d,S['halo'],540,560,k=.85,r=t*.14,al=.9,add=1); B(d,Z['br'],540,760+sin(t*1.8)*6,ay=.45,k=.80+.02*t); d[1300:]=(d[1300:]*np.linspace(1,.2,H-1300)[:,None,None]).astype(np.uint8); motes(d,t,60,4,70)
def dust(d,t):
    crowd(d,t); d[:]=(d*.55).astype(np.uint8); g=ss(t,.4,1.2)
    for i,(x,y,k) in enumerate(((330,1320,.52),(760,1460,.68))): B(d,S['g'],x,y-260*k,k=2.2*g*k+.01,al=g,add=1); B(d,Z['m_stand'],x,y,ay=.955,k=k); B(d,S['gw'],x,y-430*k,k=.5*g+.01,al=.9*g*(.8+.2*sin(t*6)),add=1)
    motes(d,t,50,5,60)
def look(d,t):
    d[:]=S['bg1']; stars(d,t,120,1300); B(d,S['gt'],540,1500,k=5,al=.6*ss(t,.2,1.4),add=1); B(d,S['g'],540,1240,k=3.6,ky=1.2,al=.8,add=1); B(d,S['h1'],540,1150,ay=0,k=1.3); R=random.Random(8)
    for i in range(170): x,y=R.random()*W,1190+R.random()**1.4*420; B(d,S['sp'],x,y,k=R.uniform(.25,.8),al=ss(t,R.random()*1.2,R.random()*1.2+1.3)*(.6+.4*sin(t*4+i)),add=1)
    B(d,S['halo'],540,470,k=.5,r=t*.12,add=1); B(d,S['g'],540,760,k=2.6,al=.5,add=1); B(d,Z['st'],540,1180,ay=AN,k=.72*(1+.02*t))
def surface(d,y,t,al=1.):
    ov=d[y:]; d[y:]=(ov*np.array([.95,.72,.45])+np.array([34,24,2])).clip(0,255).astype(np.uint8)
    for i in range(3): xs=np.arange(0,W+20,20); p=np.stack([xs,y+i*13+np.sin(xs*.012+t*(1.6+i*.4)+i)*7],1).astype(np.int32); cv2.polylines(d,[p],False,(230,220,170) if i==0 else (170,150,90),4-i,cv2.LINE_AA)
def stem(d,x,y0,y1,t,w=13): ys=np.linspace(0,1,16); p=np.stack([x+np.sin(ys*4+t)*18*ys,y0+(y1-y0)*ys],1).astype(np.int32); cv2.polylines(d,[p],False,(20,40,14),w+6,cv2.LINE_AA); cv2.polylines(d,[p],False,(70,130,60),w,cv2.LINE_AA); cv2.polylines(d,[p-3],False,(140,200,130),2,cv2.LINE_AA)
def bubbles(d,t,top,n=26):
    R=random.Random(4)
    for i in range(n):
        y=(R.random()*1500-t*R.uniform(80,190))%(H-top)+top; r=int(R.uniform(3,12)); cv2.circle(d,(int(R.random()*W+sin(t*2+i)*14),int(y)),r,(230,220,170),1,cv2.LINE_AA)
def pondbg(d,t,y):
    d[:]=Z['dawn']; B(d,S['g'],540,min(y,900)-160,k=4,al=.8,add=1); B(d,S['ray'],540,min(y,900)-160,k=1.8,al=.6,r=t*.05,add=1)
def pond(d,t):
    y=880; pondbg(d,t,y); surface(d,y,t)
    for x,yy,k,s in((150,1240,.42,'l0'),(930,1330,.42,'l0'),(330,900,.5,'l0'),(760,905,.52,'l5'),(540,690,.8,'l1')): stem(d,x,yy,1950,t+x); B(d,S['gw'] if s=='l1' else S['g'],x,yy-120*k,k=1.6*k,al=.45 if yy<1000 else .12,add=1); B(d,Z[s],x,yy+sin(t*1.5+x)*8,ay=.84,k=k*(1+.03*t),r=sin(t+x)*.03,tint=(1,1,1) if yy<1000 else (.9,.62,.5))
    for x in(180,900,430): B(d,Z['pad'],x+sin(t+x)*8,y+16,k=.62)
    bubbles(d,t,y+30); motes(d,t,40,3,40)
def under(d,t):
    d[:]=(S['bg4']*.5).astype(np.uint8); B(d,S['gt'],540,0,k=5,al=.8,add=1)
    for i in range(6): 
        bm=np.zeros((480,270),np.uint8); a=20+i*46+int(sin(t*.7+i)*9); cv2.fillConvexPoly(bm,np.array([[a,0],[a+18,0],[a+60,430],[a-20,430]]),46); bm=cv2.resize(cv2.GaussianBlur(bm,(0,0),6),(W,H)); cv2.add(d,cv2.merge([bm,(bm*.9).astype(np.uint8),bm//3]),d)
    for x,yy,k in((200,1120,.55),(890,1020,.5),(540,900,.95)): stem(d,x,yy,1950,t+x,16); B(d,Z['l0'],x,yy,ay=.84,k=k,r=sin(t*1.2+x)*.05,tint=(1.,.68,.55))
    bubbles(d,t,0,44); motes(d,t,40,3,40,al=.5)
def half(d,t):
    y=930; pondbg(d,t,y); stem(d,540,y,1950,t,18); surface(d,y,t); B(d,S['g'],540,y-120,k=2.,al=.5,add=1); B(d,Z['l5'],540,y+34-20*ss(t,0,1.4)+sin(t*2)*6,ay=.84,k=1.05); ov=d[y+22:y+90].copy(); d[y+22:y+90]=(ov*.6+np.array([90,70,24])*.4).astype(np.uint8)
    for x in(130,950): B(d,Z['pad'],x+sin(t+x)*8,y+26,k=.8)
    bubbles(d,t,y+40); motes(d,t,40,3,40)
def bloom(d,t):
    y=1330; pondbg(d,t,900); u=ss(t,.5,1.7); surface(d,y,t); stem(d,540,900,1950,t,20); B(d,S['ray'],540,760,k=.6+1.4*u,al=.9*u,r=t*.12,add=1); B(d,S['halo'],540,740,k=.55+.45*u,r=t*.15,al=u,add=1); B(d,S['gw'],540,740,k=1.2+1.2*u,al=.25+.2*u,add=1)
    a=1-ss(t,.6,1.0); B(d,Z['l5'],540,900,ay=.84,k=1.15,al=a); B(d,Z['l1'],540,900,ay=.84,k=(1.1+.25*u),al=ss(t,.5,.8))
    for x in(170,900): B(d,Z['pad'],x+sin(t+x)*8,y+20,k=.8)
    motes(d,t,90,3,110)
def step(d,t):
    d[:]=Z['dawn']; hz=1010; B(d,S['g'],540,880,k=4.4,al=.85,add=1); B(d,S['ray'],540,860,k=2.,al=.75,r=t*.06,add=1); B(d,S['h2'],540,960,ay=0,k=1.3); d[1800:]=(9,5,8); cv2.fillConvexPoly(d,np.array([[480,1060],[600,1060],[980,1920],[100,1920]],np.int32),(44,90,170)); cv2.polylines(d,[np.array([[480,1060],[100,1920]],np.int32),np.array([[600,1060],[980,1920]],np.int32)],False,(120,210,255),6,cv2.LINE_AA)
    for i in range(7):
        u=((i/7+t*.12)%1)**1.7; yy=1090+u*800; B(d,Z['l1'],540+(1 if i%2 else -1)*(20+150*u),yy,ay=.84,k=.1+.42*u,ky=.05+.24*u)
    k=.58+.14*t; B(d,S['halo'],540,1330-1060*k*.78,k=.62*k,r=t*.15,add=1); B(d,S['gw'],540,1330-700*k,k=1.6,al=.3,add=1); B(d,Z['st'],540,1360+abs(sin(t*4))*-8,ay=AN,k=k); leaves(d,t,10); motes(d,t,60,3,70)
def wheelrise(d,t):
    d[:]=Z['maroon']; u=ss(t,0,.8); B(d,S['g'],540,780,k=4.8*u+.1,al=.9,add=1); B(d,S['ray'],540,780,k=2.1*u+.1,al=.85,r=t*.12,add=1); B(d,S['ray'],540,780,k=1.7*u+.1,al=.5,r=-t*.1,add=1); B(d,S['halo'],540,780,k=1.05*u+.01,r=-t*.15,al=.8,add=1); B(d,Z['ck'],540,780,k=.78*(.4+.6*u),r=t*.55)
    for i in range(9): B(d,Z['m_lotus'],60+i*120,1400+(i%2)*50,ay=.735,k=.36)
    motes(d,t,100,3,150)
def archs(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,900,k=4.6,al=.6,add=1); B(d,S['ray'],540,820,k=1.7,al=.5,r=t*.06,add=1); u=ss(t,0,.6); z=1+.012*t; B(d,S['halo'],540,660,k=.42*z,r=t*.15,al=.9,add=1); B(d,Z['ar'],540,860,k=(.9+.06*u)*z,al=u); B(d,Z['st'],540,1420,ay=AN,k=.655*z); P(d,'pose',540,205,t,.25); P(d,'pose2',540,345,t,1.4); motes(d,t,60,6,60)
def charm(d,t):
    F2.calmman(d,t)
    for i in range(12): B(d,S['fl'][i%3],540+cos(t*.6+i*pi/6)*380,900+sin(t*.6+i*pi/6)*330,k=.32,r=t+i,al=.95)
def think(d,t):
    d[:]=Z['night']; stars(d,t); B(d,S['g'],540,820,k=3.6,al=.55,add=1); B(d,S['h2'],540,1250,ay=0,k=1.3)
    for i in range(6): r=.22+.13*i; B(d,S['halo'],540,560,k=r,r=t*(.8-.1*i)*(1 if i%2 else -1),al=.8*ss(t,i*.15,i*.15+.3),add=1)
    B(d,Z['m_stand'],540,1420,ay=.955,k=.92)
    motes(d,t,60,3,70)
def late(d,t):
    d[:]=Z['rain']; B(d,Z['bl'],540,720,k=3.6,al=.4,add=1); B(d,Z['clk'],540,700,k=.95)
    for w,L,sp in((16,210,.9),(9,310,7.)): a=-pi/2+t*sp; cv2.line(d,(540,700),(int(540+cos(a)*L),int(700+sin(a)*L)),(90,185,255),w,cv2.LINE_AA)
    cv2.circle(d,(540,700),20,(120,210,255),-1,cv2.LINE_AA); B(d,S['h2'],540,1230,ay=0,k=1.3); B(d,Z['m_stand'],300,1390,ay=.955,k=.5); x=760+t*130; B(d,S['g'],x,1220,k=1.3*max(.2,1-.3*t),al=.9,add=1); B(d,S['fl'][2],x,1220,k=.6*max(.25,1-.25*t),r=t,al=max(0,1-.3*t))
    for i in range(12): B(d,S['leaf'],(i*190+t*420)%1300-100,500+(i*137)%800,k=.6,r=t*3+i,al=.6)
def teach(d,t):
    d[:]=Z['night']; stars(d,t); B(d,S['g'],540,640,k=4.2,al=.6,add=1); B(d,S['halo'],540,480,k=.9,r=t*.1,al=.8,add=1); B(d,Z['sth'],540,600,ay=.1667,k=.55+.01*t); d[900:]=(d[900:]*np.interp(np.arange(900,H),[900,1300],[1,.12])[:,None,None]).astype(np.uint8); B(d,S['h2'],540,1240,ay=0,k=1.3); B(d,Z['m_lotus'],540,1420,ay=.735,k=.72); motes(d,t,50,3,50)
def one(d,t):
    sw=at(26)-at(25); g=ss(t,sw-.1,sw+.7); crowd(d,t); d[:]=(d*(.75-.4*g)).astype(np.uint8); x=790; B(d,S['g'],x,1120,k=3.6*g+.01,al=g,add=1); B(d,S['ray'],x,1080,k=1.5*g+.01,al=.8*g,r=t*.1,add=1); B(d,S['h2'],540,1290,ay=0,k=1.3); B(d,Z['m_stand'],x,1430,ay=.955,k=.72,al=g); B(d,Z['m_stand'],250+t*24,1450,ay=.955,k=.9)
    if g>.3: 
        for q in range(9): B(d,S['sp'],330+t*24+q*48,1180-sin(q/8*pi)*90+sin(t*5+q)*8,k=.9,al=g,add=1)
    motes(d,t,60,4,70)
def tak(which):
    def f(d,t):
        d[:]=Z['maroon']; pu={'':.5,'sri':.8,'mon':.7,'kal':.5}[which]; idx={'':7,'sri':2,'mon':5,'kal':6}[which]; prev={'':7,'sri':7,'mon':2,'kal':5}[which]
        dl=((idx-prev+4)%8)-4; u=ss(t,0,.7); rot=-(prev+dl*u)*pi/4 if which else -7*pi/4-(1-ss(t,0,1.3))*2.4; cy=760; z=(.86+.01*t)*(1 if which else .5+.5*ss(t,0,.6)); K=which=='kal'
        B(d,S['gr' if K else 'g'],540,cy,k=4.6,al=pu,add=1); B(d,S['ray'],540,cy,k=1.8,al=.5,r=t*.07,add=1,tint=(.4,.3,1) if K else (1,1,1)); B(d,Z['wh'],540,cy,k=z,r=rot)
        for i in range(8): a=rot+i*pi/4-pi/2; on=(i==idx and u>.7); B(d,Z['day'][i],540+cos(a)*318*z,cy+sin(a)*318*z,k=(1.35 if on else .92)*z,al=1 if on or not which else .55)
        if which: B(d,S['gr' if K else 'gw'],540,cy-318*z,k=.75,al=(.5+.2*sin(t*6))*u*.7,add=1); P(d,which,540,1235,t,.15 if not K else at(32)-at(31)); P(d,{'sri':'d_tue','mon':'d_thu','kal':'d_wn'}[which],540,1400,t,.35 if not K else .1,.86)
        motes(d,t,60,4,70,'em' if K else 'sp')
    return f
def tip1(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,900,k=4,al=.7,add=1); B(d,S['ray'],540,860,k=1.8,al=.6,r=t*.05,add=1); P(d,'n1',540,230,t,.05,.85)
    for i in range(7): x=90+i*170; h=1290-i*58; u=ss(t,.1*i,.1*i+.3); cv2.rectangle(d,(x-85,int(h+(1-u)*200)),(x+85,1930),(10,9,14),-1); cv2.line(d,(x-85,int(h+(1-u)*200)),(x+85,int(h+(1-u)*200)),(90,190,255),7,cv2.LINE_AA)
    s=min(5.,t*1.15); i=int(s); f=ss(s-i,.35,1.); x=90+(i+f)*170; y=1290-(i+f)*58-sin(f*pi)*46; B(d,Z['m_stand'],x,y,ay=.955,k=.5); P(d,'one',540,430,t,at(36)-at(35)); motes(d,t,50,2,60)
def tip2(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,820,k=4.6,al=.65,add=1); B(d,S['ray'],540,800,k=1.8,al=.5,r=-t*.06,add=1); B(d,S['halo'],540,800,k=.95,r=t*.12,al=.75,add=1); B(d,Z['sts'],540,1090,ay=AN,k=.72)
    for i,s in enumerate(Z['ch']): a=-pi/2+(i-3)*pi/4.; q,al=pop(t,.75+i*.22,.25); B(d,s,540+cos(a)*400,800+sin(a)*430,k=q*.95,al=al)
    P(d,'n2',130,250,t,.05,.7); P(d,'x21',540,1290,t,at(38)-at(37)); motes(d,t,60,4,70)
def tip3(d,t):
    d[:]=Z['maroon']; B(d,Z['rose'],540,820,k=4.4,al=.75,add=1); B(d,S['ray'],540,820,k=1.8,al=.6,r=t*.08,add=1); P(d,'n3',540,250,t,.05,.85); B(d,S['halo'],540,840,k=.95,r=t*.14,al=.8,add=1); q,al=pop(t,.4); B(d,Z['pink'],540,850+sin(t*2)*10,k=1.25*q,al=al,r=sin(t*1.6)*.03)
    for i in range(18): R=random.Random(i); B(d,S['fl'][1],R.random()*W+sin(t+i)*30,(R.random()*1400+t*R.uniform(80,170))%1400-40,k=R.uniform(.25,.5),r=t+i,al=.95)
    motes(d,t,60,4,90)
def duel(d,t):
    d[:]=Z['maroon']; B(d,S['g'],270,900,k=3,al=.75,add=1); B(d,Z['bl'],820,900,k=3.4,al=.9,add=1); B(d,S['h2'],540,1250,ay=0,k=1.3); u=ss(t,0,.5)
    for sd,x in((0,290),(1,790)):
        for i in range(4): B(d,S['halo'],x,560,k=.1+.075*i,r=t*(1.2-.2*i)*(1 if (i+sd)%2 else -1),al=.85*u,add=1)
    B(d,Z['m_arms'],290-300*(1-u),1400,ay=.955,k=.92); B(d,Z['m_stand'],790+300*(1-u),1400,ay=.955,k=.92,flip=True)
    P(d,'tag',540,330,t,at(42)-at(41)); motes(d,t,60,4,140)
def nxt(d,t):
    d[:]=Z['rain']; fl=exp(-((t%1.9)-.15)**2*60); d[:]=cv2.convertScaleAbs(d,alpha=.8+1.1*fl); B(d,Z['bl'],540,900,k=4,al=.5+.4*fl,add=1)
    for i in range(3): B(d,S['cn'][i],180+i*360+sin(t+i)*30,640,k=1.2)
    B(d,S['h2'],540,1330,ay=0,k=1.3); z=1+.02*t; u=ss(t,.2,1.3); B(d,Z['ng'],540,1480+260*(1-u),ay=.97,k=.72*z,r=sin(t*1.3)*.015); B(d,S['g'],540,1240,k=1.5,al=.5,add=1); B(d,S['b'],540,1450,ay=.955,k=.52*z,tint=(.42,.36,.36))
    R=random.Random(6); ov=np.zeros_like(d)
    for i in range(190): x=R.random()*1400; v=R.uniform(1700,2600); y=(R.random()*2000+t*v)%2000-60; L=R.uniform(30,90); cv2.line(ov,(int(x-y*.2),int(y)),(int(x-(y+L)*.2),int(y+L)),(170,150,120),2,cv2.LINE_AA)
    cv2.add(d,ov,d); d[:600]=(d[:600]*np.linspace(.4,1,600)[:,None,None]).astype(np.uint8); P(d,'next',540,150,t,.05); P(d,'man',540,290,t,.35); P(d,'sat',540,440,t,.6,1.3)
def orbit(d,t,sp,cy,R1=560):
    for i,n in enumerate(('moon','sunb')):
        a=-pi/2+t*sp+i*pi; x,y=540+cos(a)*R1,cy+sin(a)*R1*.95
        if n=='moon': B(d,S['gw'],x,y,k=1.0,al=.4,add=1); B(d,S['moon'],x,y,k=.24)
        else: B(d,S['g'],x,y,k=2.2,al=.95,add=1); B(d,S['halo'],x,y,k=.2,r=t,add=1); cv2.circle(d,(int(x),int(y)),62,(120,225,255),-1,cv2.LINE_AA)
def daynight(d,t,sp): w=.25+.75*(.5-.5*cos(t*sp)); d[:]=cv2.addWeighted(Z['dawn'],w,S['bg1'],1-w,0)
def nx1(d,t):
    daynight(d,t,2.6); orbit(d,t,2.6,1120); B(d,S['h1'],540,1090,ay=.1,k=1.2); B(d,S['g'],270,1010,k=2.4,al=.6,add=1); B(d,S['tree'],250,1345,ay=1,k=.44,r=sin(t)*.006); B(d,S['h2'],540,1270,ay=0,k=1.3); B(d,S['g'],800,960,k=2.2,al=.55,add=1); B(d,S['halo'],800,735,k=.27,r=t*.15,add=1); B(d,Z['gz'],800,1400,ay=AN,k=.47)
    for q in range(9): B(d,S['sp'],700-q*42,800+sin(t*4+q)*7+q*9,k=.75,al=.55+.45*sin(t*7-q),add=1)
    leaves(d,t); motes(d,t,40,6,46); d[:600]=(d[:600]*np.linspace(.4,1,600)[:,None,None]).astype(np.uint8); P(d,'next',540,150,t,.05); P(d,'man',540,290,t,.35); P(d,'sun',540,445,t,.6,1.05)
def nx2(d,t):
    daynight(d,t+1.2,3.4); B(d,S['g'],540,620,k=4,al=.5,add=1); orbit(d,t+.4,3.4,640,520); B(d,S['halo'],540,560,k=.98,r=t*.12,al=.85,add=1); z=.80+.055*t; B(d,Z['gf'],540,640,ay=(40+240)*2.2/2400,k=z); d[1250:]=(d[1250:]*np.linspace(1,.12,H-1250)[:,None,None]).astype(np.uint8)
    for i in range(7): q,al=pop(t,.9+i*.17,.2); B(d,S['fl'][2],540+(i-3)*92,1385,k=.4*q,al=al,r=t*.5)
    leaves(d,t,10); motes(d,t,46,8,50)
F2.SH=[(0,title),(2,chest),(3,victory),(4,banyan),(5,hands),(6,deep),(7,crowd),(8,silent),(9,heaven),(10,descend),(11,plead),(12,dust),(13,look),(14,pond),(15,under),(16,half),(17,bloom),(18,step),(19,wheelrise),(20,archs),(21,charm),(22,think),(23,late),(24,teach),(25,one),(27,tak('')),(28,tak('sri')),(30,tak('mon')),(31,tak('kal')),(34,F2.three),(35,tip1),(37,tip2),(39,tip3),(41,duel),(43,nx1),(44,nx2)]
F2.ST=[0]+[at(i)-.06 for i,_ in F2.SH[1:]]; F2.FLASH={9,17,19,20}; F2.capy=lambda i:1590 if 27<=i<34 else 1560; F2.N=int(END*30)
if __name__=='__main__':
    print('N',F2.N); src=open('../film2.py').read(); exec(compile(src[src.index("if __name__=='__main__':"):],'main','exec'),{**vars(F2),'__name__':'__main__'})
