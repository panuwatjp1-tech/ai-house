import film as F0, art, art2, numpy as np, cv2, json, pickle, os, sys, random, subprocess, math
from film import B,rs,txt,ss,W,H,motes,fire,lean,glow,band
from math import sin,cos,pi,exp
S=F0.S; F=30
CS,CL,VE=json.load(open('cap.json')); OFF=.12; CS=[c+OFF for c in CS]; END=98.9
def build():
    Z={}; b=art.buddha(2.4); Z['face']=np.ascontiguousarray(b[:2200,420:2220]); del b
    b=art.buddha(2.4,True); Z['hand']=np.ascontiguousarray(b[900:3000]); Z['bt']=rs(b,.27); del b
    Z['bs']=rs(S['b'],.42); th=art2.thorani(1.5); Z['th']=rs(th,.6); Z['thc']=np.ascontiguousarray(th[150:]); Z['dv']=art2.thep(); Z['mb']=art2.marabust(); 
    for p in('stand','arms','sit','lotus'): Z['m_'+p]=art2.man(p)
    Z['m_red']=art2.man('arms',(60,60,255)); Z['wh']=art2.wheel(); Z['sh1']=art2.shirt((.03,.03,.04)); Z['sh2']=art2.shirt((.42,.43,.46)); Z['ck']=art2.crack(); Z['ar']=art2.arch()
    Z['rose']=glow(512,(120,110,255)); Z['bl']=glow(512,(255,150,60))
    from film import lacquer,grad
    Z['dawn']=lacquer(grad([(0,(70,34,40)),(.35,(110,90,190)),(.52,(120,190,255)),(.62,(60,110,190)),(1,(40,26,30))]),7,.18)
    Z['night']=lacquer(grad([(0,(34,12,8)),(.5,(74,34,20)),(1,(16,8,6))]),8,.25); Z['rain']=lacquer(grad([(0,(40,30,24)),(.6,(84,66,52)),(1,(20,14,12))]),9,.3); Z['maroon']=lacquer(grad([(0,(14,8,40)),(.45,(34,26,104)),(1,(10,5,28))]),10,.3)
    Z['caps']=[txt(l.replace('|','\n'),80 if len(l)<34 else 72,fill='gold' if i in GOLDC else (240,250,255),stroke=11) for i,l in enumerate(CL)]
    days=['อาทิตย์','จันทร์','อังคาร','พุธ','เสาร์','พฤหัส','พุธ\nกลางคืน','ศุกร์']; Z['day']=[txt(x,50 if '\n' not in x else 36,'Bold',(200,225,245),4) for x in days]
    for k,v in dict(sri=('ศรี',(30,120,225)),mon=('มนตรี',(60,140,40)),kal=('กาลกิณี',(30,20,170))).items(): Z[k]=txt(v[0],110,'Black',(255,255,255),0,v[1])
    for k,v in dict(d_sun='วันอาทิตย์',d_wed='วันพุธกลางวัน',d_sat='วันเสาร์',fri='วันศุกร์').items(): Z[k]=txt(v,150,stroke=12)
    Z['next']=txt('ตอนหน้า',70,'Bold',(255,255,255),0,(28,22,196)); Z['man']=txt('ผู้ชาย',110,fill=(245,250,255)); Z['pose']=txt('ปางสมาธิ',170,stroke=12); Z['pose2']=txt('พระประจำวันพฤหัส',60,'Bold',(255,255,255),0,(28,22,196))
    for i in(1,2,3): Z[f'n{i}']=txt(str(i),230,stroke=14)
    Z['ch']=[txt(x,120,stroke=9) for x in('ภะ','สัม','สัม','วิ','สะ','เท','ภะ')]; Z['x19']=txt('19 จบ',150,stroke=12); Z['tag']=txt('แท็กเพื่อนวันเสาร์',84,'Black',(255,255,255),0,(28,22,196)); Z['q']=txt('?',260,stroke=14); Z['five']=txt('วันละ 5 นาที',110,stroke=11)
    return Z
GOLDC={11,24,32,34,36,38,42,48,50}
Z=pickle.load(open('Z.pkl','rb')) if os.path.exists('Z.pkl') else None
if Z is None: Z=build(); pickle.dump(Z,open('Z.pkl','wb'),4)
HL=[None]; TXT=F0.text; F0.text=lambda *a:None
SK={0}
def at(i): return CS[i]
def pop(t,a=0.,d=.3): u=min(1,max(0,(t-a)/d)); return (.6+.4*(1-(1-u)**3)+.12*sin(u*pi)),min(1,u*2.2)
def P(d,n,x,y,t,a=0,k=1,r=0): 
    q,al=pop(t,a); s=Z[n]; k=min(k,1010/s.shape[1]); B(d,s,x,y,k=q*k,al=al if t>=a else 0,r=r)
def shake(t,a): return sin(t*61)*a,cos(t*53)*a
def stars(d,t,n=90,top=1000): 
    R=random.Random(2); [B(d,S['sp'],R.random()*W,R.random()*top,k=R.uniform(.08,.28),al=.5+.5*sin(t*2+i),add=1) for i in range(n)]
def leaves(d,t,n=14,a=.9):
    for i in range(n):
        R=random.Random(i+50); v=R.uniform(60,130); B(d,S['leaf'],R.random()*W+sin(t*1.4+i)*60,(R.random()*1900+t*v)%1900-40,k=R.uniform(.4,.85),ky=.5*cos(t*2+i)+.12,r=t*1.2+i,al=a)
def soldiers(d,t,key,xs,y,k,seed=0,flip=None,amp=14,al=1):
    for i,x in enumerate(xs): B(d,S[key][(i*2+seed)%6],x,y+(i%2)*k*24-abs(sin(t*4+i))*amp,ay=.86,k=k,r=lean(t,i+seed),flip=(i%2==1 if flip is None else flip),al=al)
def lines_water(d,t,x,y,y2,w,n=26):
    ov=np.zeros_like(d[:,:,:]); ys=np.arange(y,y2,14)
    for i in range(n):
        u=(i/(n-1)-.5); g=(ys-y)/(H-y+1); xs=x+u*w*(.35+1.5*g)+np.sin(ys*.013+t*-9+i*1.3)*(5+26*g); p=np.stack([xs,ys],1).astype(np.int32); c=(255,225,150) if i%3 else (190,240,255); cv2.polylines(ov,[p],False,tuple(int(v*(.45+.4*abs(sin(i*2.1)))) for v in c),3 if i%2 else 6,cv2.LINE_AA)
    cv2.add(d,ov,d); cv2.add(d,cv2.resize(cv2.GaussianBlur(cv2.resize(ov,(270,480)),(0,0),7),(W,H)),d)
# ---- shots ----
def title(d,t):
    F0.s1(d,t); TXT(d,'t1',t,-.3,9,205); TXT(d,'t2',t,-.3,9,365); TXT(d,'t3',t,.45,9,545)
def siege(d,t):
    d[:]=S['bg2']; z=1+.05*t; fl=fire(t); B(d,S['ray'],540,760,k=1.4*z,al=.7*fl,r=t*.08,add=1); B(d,S['g'],540,760,k=3.2*z,al=.9*fl,add=1)
    B(d,S['h3'],540,900,ay=0,k=1.3); B(d,S['halo'],540,640,k=.3*z,r=t*.2,add=1); B(d,Z['bs'],540,960,ay=.955,k=1.15*z)
    d[1500:]=(9,5,14)
    soldiers(d,t,'ys',[60+i*110-(20*t) for i in range(10)],1090,1.05,1); soldiers(d,t,'ym',[-20-t*8,170-t*8,360-t*14],1330,1.15,0,False); soldiers(d,t,'ym',[720+t*14,910+t*8,1100+t*8],1330,1.15,1,True)
    k=1.25+.05*t
    for i,(x,f) in enumerate(((-30,0),(1110,1))): B(d,S['yb'][i*3],x+(t*22 if i else -t*22),2010,ay=.86,k=k,r=lean(t,i),flip=bool(f))
    motes(d,t,60,4,260,'em')
def under(d,t):
    z=1.0+.035*t; d[:]=S['bg1']; stars(d,t); B(d,S['g'],540,760,k=4,al=.45,add=1); B(d,S['moon'],760-t*6,470,k=.62)
    for i,(a,b,v) in enumerate(((160,600,14),(960,820,-11),(260,1010,18))): B(d,S['cn'][i],a+v*t,b,k=.75,al=.93)
    B(d,S['h1'],540,1090,ay=.1,k=1.2); B(d,S['tree'],540,1320,ay=1,k=.70*z,r=sin(t*.8)*.004); B(d,S['h2'],540,1230,ay=0,k=1.2)
    B(d,S['g'],540,1130,k=1.5,al=.7+.1*sin(t*2),add=1); B(d,Z['bs'],540,1330,ay=.955,k=1.25*z); leaves(d,t); motes(d,t,40,6,46)
def face(d,t,cold=False):
    d[:]=S['bg4'] if cold else S['bg1']; z=(.74+.022*t) if not cold else (.98-.03*t); y=640
    B(d,S['g'],540,y,k=4.4,al=.55,add=1); B(d,S['halo'],540,y+10,k=1.05*z/.74,r=t*.1,al=.8,add=1)
    if cold:
        for i in range(26):
            R=random.Random(i); x=((R.random()*1500+t*R.uniform(900,1500)*(1 if i%2 else -1))%1500)-200; B(d,S['arrow'],x,R.random()*1500,k=.9,al=.5,r=0 if i%2 else pi)
    B(d,Z['face'],540,y+(20*sin(t*.8) if cold else 0),ax=.4967,ay=.2553,k=z)
    d[1300:]=(d[1300:]*np.linspace(1,.12,H-1300)[:,None,None]).astype(np.uint8); leaves(d,t,8); motes(d,t,46,8,50)
def marapull(d,t):
    d[:]=S['bg2']; fl=fire(t); ox,oy=shake(t,7*exp(-t*3)); B(d,S['g'],540,800,k=5,al=.9*fl,add=1); B(d,S['ray'],540,700,k=1.6,al=.6*fl,r=t*.1,add=1)
    for i,(x,y) in enumerate(((100,300),(930,240),(520,520))): B(d,S['cl'][i],x+(20-i*20)*t,y,k=1.1)
    k=1.62-.72*ss(t,0,2.2); B(d,S['g'],540,760,k=2.8,al=.5*fl,add=1); B(d,S['mara'],540+ox,700+oy,ax=.47,ay=.40+.12*ss(t,0,2.2),k=k,r=sin(t*2)*.02); motes(d,t,95,11,330,'em')
def sky(d,t):
    d[:]=S['bg2']; fl=fire(t+3); B(d,S['g'],540,900,k=5,al=.9*fl,add=1); B(d,S['ray'],540,980,k=1.8,al=.7*fl,r=-t*.1,add=1)
    for i in range(4): B(d,S['cl'][i],(i*340+t*60)%1300-100,230+i*130,k=.95)
    R=random.Random(3)
    for i in range(15): k=R.uniform(.5,1.); x,y=R.random()*1080,R.random()*760; B(d,S['ym'][i%6],x+(540-x)*t*.22,y+t*150*k,k=k,r=sin(t*3+i)*.3+(.5 if x>540 else -.5),flip=x<540)
    soldiers(d,t,'ys',[-40+i*115+t*40 for i in range(11)],1180,1.1); soldiers(d,t,'ym',[-60+i*180-t*60 for i in range(8)],1420,1.1,2); motes(d,t,80,5,340,'em')
def devas(d,t):
    d[:]=S['bg3']; B(d,S['gw'],760,330,k=4,al=.45,add=1); B(d,S['ray'],860,240,k=1.7,al=.6,r=t*.1,add=1)
    for i,(x,y) in enumerate(((160,1150),(900,1300),(420,1420))): B(d,S['cl'][i],x-t*30,y,k=1.1)
    for i,(x,y,k,v) in enumerate(((60,620,.5,1),(560,500,.5,1.15),(300,900,.72,1.3),(-120,1150,.72,1.4),(620,1100,.8,1.2))):
        u=t*v; xx,yy=x+190+u*190,y-60-u*250; B(d,S['g'],xx,yy,k=1.5*k,al=.55,add=1); B(d,S['halo'],xx,yy-250*k,k=.17*k*1.6,r=t*.5,al=.9,add=1); B(d,Z['dv'],xx,yy+sin(t*6+i)*9,k=k*.92,r=.22+sin(t*5+i)*.05,flip=bool(i%2))
        for q in range(7): B(d,S['sp'],xx-60-q*26,yy+250*k+q*44+sin(t*8+q)*8,k=.9-.1*q,al=.8,add=1)
    motes(d,t,50,3,-90)
def alone(d,t):
    d[:]=(S['bg1']*.45).astype(np.uint8); stars(d,t,50); z=1.12-.05*t
    bm=np.zeros((480,270),np.uint8); cv2.fillConvexPoly(bm,np.array([[120,0],[150,0],[205,300],[65,300]]),150); bm=cv2.resize(cv2.GaussianBlur(bm,(0,0),9),(W,H)); cv2.add(d,cv2.merge([bm//4,bm//2,(bm*.8).astype(np.uint8)]),d)
    B(d,S['h2'],540,1100,ay=0,k=1.2); B(d,S['g'],540,1130,k=2.2,ky=.9,al=.7,add=1); B(d,Z['bs'],540,1200,ay=.955,k=1.05*z); motes(d,t,34,9,40)
    soldiers(d,t,'yb',[-10,1090],2130,1.15,0,al=ss(t,0,.5))
def weapons(d,t):
    d[:]=S['bg2']; ox,oy=shake(t,4); fl=fire(t); B(d,S['g'],900,820,k=4,al=.8*fl,add=1); B(d,S['ray'],900,820,k=1.8,al=.8,r=t*.2,add=1); B(d,S['halo'],900,820,k=.34,r=t*.3,add=1); B(d,Z['bs'],900,1000,ay=.955,k=.9)
    R=random.Random(5)
    for i in range(95):
        z=R.uniform(.5,2.); y=R.random()*1500; v=1500*z; x=((R.random()*2400+t*v)%2400)-500; a=math.atan2(820-y,2300)*.8; B(d,S['arrow'],x+ox,y+oy+(x*math.tan(a)*.4),k=.8*z,r=a,al=1 if z<1.6 else .85)
    motes(d,t,60,7,200,'em')
def flowers(d,t): F0.s3(d,t+1.35)
def point(d,t):
    ox,oy=shake(t,10*exp(-((t-.55)*3)**2)); d[:]=S['bg2']; fl=fire(t); B(d,S['g'],620,760,k=5,al=.95*fl,add=1); B(d,S['ray'],520,700,k=1.9,al=.6*fl,r=t*.1,add=1)
    for i,(x,y) in enumerate(((120,240),(960,360))): B(d,S['cl'][i],x-t*20,y,k=1.1)
    u=ss(t,.1,.6); B(d,Z['mb'],470-60*(1-u)+ox,1010+oy,ax=.44,ay=.60,k=.68+.05*u+.012*t,r=.05*(1-u)); B(d,S['gr'],470+30,840,k=.35,al=.8*fl,add=1); motes(d,t,90,12,330,'em')
def quote(d,t):
    d[:]=S['bg3']; fl=fire(t); B(d,S['g'],820,900,k=3,al=.7,add=1); B(d,S['gr'],200,800,k=4,al=.8*fl,add=1); B(d,S['halo'],850,840,k=.45,r=t*.2,add=1); B(d,S['h3'],540,1180,ay=0,k=1.3)
    B(d,Z['bs'],850,1230,ay=.955,k=1.55); B(d,Z['mb'],190+t*9,1130,ax=.44,ay=.62,k=.62+.012*t,r=sin(t*5)*.012); motes(d,t,80,2,300,'em'); q=1+.04*sin(t*7); B(d,Z['q'],850,440,k=.9*q,al=ss(t,1.4,1.7))
def touch(d,t):
    d[:]=S['bg4']; z=.52+.16*ss(t,0,1.5); hit=1.25; g=ss(t,hit,hit+.5); B(d,S['g'],540,900,k=4.4,al=.5+.35*g,add=1); dy=-70*(1-ss(t,.2,hit)); B(d,S['h2'],540,1130,ay=0,k=1.4)
    B(d,Z['hand'],540,900+dy,ax=.2015,ay=.643,k=z*1.25)
    if t>hit:
        u=t-hit
        for q in range(3):
            v=u-q*.14
            if v>0: 
                c=np.zeros((480,270),np.uint8); cv2.ellipse(c,(135,266),(int(20+240*v),int(6+66*v)),0,0,360,int(255*max(0,1-v)),3,cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.2),(W,H)); cv2.add(d,cv2.merge([c//2,(c*.8).astype(np.uint8),c]),d)
        B(d,S['gw'],540,1064,k=1.7*g,ky=.6*g,al=.45,add=1)
    motes(d,t,50,5,70)
def quake(d,t):
    ox,oy=shake(t,17*exp(-t*1.1)); d[:]=S['bg3']; B(d,S['g'],540,1050,k=5,al=.8,add=1); u=ss(t,0,.7); B(d,Z['bt'],540+ox*.4,960+oy*.4,ay=.955,k=.72); B(d,S['h3'],540+ox,930+oy,ay=0,k=1.4)
    B(d,S['g'],540+ox,1080+oy,k=4*u,ky=1.6*u,al=.9,add=1); B(d,Z['ck'],540+ox,1080+oy,ay=.222,k=1.35*u+.05,al=.95)
    for i in range(8): x=(-60+i*170); B(d,S['ym'][i%6],x+ox*2,1380+(i%2)*60+oy*2-60*abs(sin(t*9+i)),ay=.86,k=1.,r=sin(t*13+i*2)*.3,flip=x>540)
    R=random.Random(4)
    for i in range(40): a=R.uniform(.3,pi-.3); v=R.uniform(500,1200); x,y=540+cos(a)*v*t,1080-sin(a)*v*t+900*t*t; cv2.circle(d,(int(x),int(y)),int(R.uniform(5,17)),(20,34,60),-1,cv2.LINE_AA)
def tho(d,t):
    u=1-(1-min(1,t/1.0))**3; d[:]=S['bg4']; B(d,S['gt'],540,800,k=5,al=.75,add=1); B(d,S['ray'],540,620,k=1.9,al=.6,r=t*.07,add=1); B(d,S['g'],540,640,k=3.4,al=.6,add=1); B(d,S['halo'],540,560,k=.78,r=t*.15,al=.9,add=1)
    y=1500+900*(1-u); k=.98+.02*t; B(d,Z['th'],520,y,ax=.468,ay=.985,k=k*1.05)
    if t>1.3: lines_water(d,t,540+213*k*1.05*1.0*.9+0,int(y-560*k),int(min(H,y-560*k+(t-1.3)*1700)),110)
    B(d,S['h2'],540,1440,ay=0,k=1.3); B(d,Z['ck'],540,1500,ay=.222,k=1.2,al=.8); motes(d,t,60,4,80)
def hair(d,t):
    d[:]=S['bg4']; B(d,S['gt'],700,800,k=5,al=.8,add=1); B(d,S['g'],620,700,k=3.6,al=.6,add=1); k=.86+.05*t; B(d,Z['thc'],560,760,ax=.625,ay=.3844,k=k); lines_water(d,t,560+18*k,int(760+330*k),H,150,34); motes(d,t,60,14,-420,'sp')
def ocean(d,t):
    d[:]=S['bg4']; B(d,S['gt'],540,700,k=5,al=.75,add=1); B(d,S['moon'],760,420,k=.6); 
    for i,(x,y) in enumerate(((150,330),(930,650))): B(d,S['cn'][i],x+t*18,y,k=.8)
    up=ss(t,0,1.5); soldiers(d,t,'ym',[-20+i*190+t*70 for i in range(7)],1420,1.1,1,amp=40)
    B(d,S['wv'][0],-t*300,1150-260*up,ax=0,ay=0,k=1.1,wrap=1); B(d,S['wv'][1],-t*520+200,1420-330*up,ax=0,ay=0,k=1.35,wrap=1); B(d,S['wv'][2],-t*800,1800-420*up,ax=0,ay=0,k=1.7,wrap=1); motes(d,t,90,8,-200)
def flood(d,t):
    d[:]=S['bg4']; B(d,S['gt'],540,700,k=5,al=.7,add=1); B(d,S['ray'],540,520,k=1.8,al=.5,r=t*.08,add=1)
    B(d,S['cn'][0],180+t*18,330,k=.8); B(d,S['cn'][1],900-t*18,480,k=.8); y=900+190*t; B(d,S['wv'][0],-t*300,930+sin(t*3)*20,ax=0,ay=0,k=1.,wrap=1); B(d,S['mara'],560-t*70,y,ax=.47,ay=.6,k=.86,r=-.22-.2*t)
    def tb(j,b,n,key,k): 
        for i in range(n): x=(i*1400/n+j*70-t*(240+60*j))%1400-150; B(d,S[key][(i+j)%6],x,b+sin(t*3+i*1.9+j)*60,k=k,r=sin(t*2+i*2.1)*.8+(i%2-.5)*2+t*.5)
    B(d,S['wv'][1],-t*560+200,1130+sin(t*3+1)*26,ax=0,ay=0,k=1.1,wrap=1); tb(0,1330,6,'ym',.95); B(d,S['wv'][2],-t*860,1440+sin(t*3.2+2)*34,ax=0,ay=0,k=1.4,wrap=1); motes(d,t,80,5,-160)
def calm(d,t,burst=False):
    d[:]=Z['dawn'] if burst else Z['night']; hz=1120; cy=760; z=1+.02*t
    if not burst: stars(d,t,80,1000); B(d,S['moon'],540,cy-20,k=.95)
    g=1 if burst else .5; q=ss(t,0,.6) if burst else 0
    B(d,S['g'],540,cy,k=4.6,al=.5*g+.2*q,add=1)
    if burst: B(d,S['ray'],540,cy-60,k=1.2+.8*q,al=.7,r=t*.15,add=1); B(d,S['ray'],540,cy-60,k=1.6*q,al=.35,r=-t*.1,add=1)
    B(d,S['halo'],540,cy-20,k=(.86+.1*q)*z,r=t*.12,al=.9,add=1)
    d[hz:]=(d[hz-1:hz-1-(H-hz):-1]*.5).astype(np.uint8)
    B(d,Z['bs'],540,hz+26,ay=.955,k=2.05*z,ky=-1.7*z,al=.35); B(d,S['b'],540,hz+22,ay=.955,k=.86*z)
    for i in range(24):
        y=hz+8+i*i*1.5; w=140+i*24
        if y<H: cv2.line(d,(int(540-w+sin(t*2+i)*40),int(y)),(int(540+w+sin(t*2+i)*40),int(y)),(150,190,230) if burst else (150,130,90),1+i//8,cv2.LINE_AA)
    for i in range(9): x=60+i*122; B(d,S['fl'][i%3],x+sin(t+i)*8,hz+90+(i%3)*70,k=.42,ky=.2)
    if burst: 
        for i in range(22): R=random.Random(i); B(d,S['fl'][i%3],R.random()*W+sin(t*1.5+i)*40,(R.random()*1200+t*R.uniform(120,220))%1200-40,k=R.uniform(.25,.5),r=t+i)
    motes(d,t,60,3,70)
def archs(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,900,k=4.6,al=.6,add=1); B(d,S['ray'],540,820,k=1.7,al=.5,r=t*.06,add=1); u=ss(t,0,.6); z=1+.012*t
    B(d,S['halo'],540,840,k=.6*z,r=t*.15,al=.9,add=1); B(d,Z['ar'],540,860,k=(.9+.06*u)*z,al=u); B(d,S['b'],540,1330,ay=.955,k=.86*z); P(d,'pose',540,205,t,.25); P(d,'pose2',540,345,t,1.55); motes(d,t,60,6,60)
def hill(d,t,n,sky='night',x=540,k=.8,y=1330,edge=1):
    d[:]=Z[sky]; stars(d,t,80 if sky=='night' else 0,1000)
def calmman(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,960,k=4,al=.7,add=1); B(d,S['ray'],540,960,k=1.9,al=.7,r=t*.05,add=1); B(d,S['cn'][0],200+t*12,420,k=.8,al=.9); B(d,S['cn'][1],900-t*12,620,k=.7,al=.9); B(d,S['h1'],540,1080,ay=0,k=1.3); B(d,S['halo'],540,770,k=.42,r=t*.15,al=.7,add=1); B(d,S['h2'],540,1290,ay=0,k=1.3); B(d,Z['m_stand'],540,1370,ay=.955,k=.86*(1+.02*t)); leaves(d,t,12); motes(d,t,40,2,60)
def friends(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,900,k=3.6,al=.8,add=1); B(d,S['h1'],540,1080,ay=0,k=1.3); B(d,S['h2'],540,1290,ay=0,k=1.3)
    for i,(x,k,f) in enumerate(((130,.62,0),(950,.62,1),(290,.72,0),(800,.72,1))): u=ss(t,.08*i,.08*i+.35); B(d,Z['m_arms' if i%2 else 'm_stand'],x+(-1 if x<540 else 1)*260*(1-u),1385,ay=.955,k=k,flip=bool(f))
    B(d,S['gw'],540,820,k=1.6,al=.4,add=1); B(d,Z['m_stand'],540,1440,ay=.955,k=.98); motes(d,t,40,2,60)
def rain(d,t):
    d[:]=Z['rain']; B(d,S['cn'][0],260+t*20,260,k=1.2); B(d,S['cn'][1],860-t*16,330,k=1.2); B(d,S['cn'][2],520,180,k=1.2); B(d,Z['bl'],540,1000,k=2.6,al=.3,add=1); B(d,S['h2'],540,1230,ay=0,k=1.3); z=1+.03*t; B(d,Z['m_sit'],540,1360,ay=.69,k=1.0*z)
    R=random.Random(6); ov=np.zeros_like(d)
    for i in range(170): x=R.random()*1200; v=R.uniform(1500,2400); y=(R.random()*2000+t*v)%2000-60; L=R.uniform(30,80); cv2.line(ov,(int(x-y*.08),int(y)),(int(x-(y+L)*.08),int(y+L)),(170,150,120),2,cv2.LINE_AA)
    cv2.add(d,ov,d)
def teach(d,t):
    d[:]=Z['night']; stars(d,t); B(d,S['g'],540,640,k=4.2,al=.6,add=1); B(d,S['halo'],540,560,k=.95,r=t*.1,al=.8,add=1); B(d,Z['face'],540,640,ax=.4967,ay=.2836,k=.56+.01*t,al=.96); d[900:]=(d[900:]*np.interp(np.arange(900,H),[900,1300],[1,.12])[:,None,None]).astype(np.uint8); B(d,S['h2'],540,1240,ay=0,k=1.3); B(d,Z['m_lotus'],540,1420,ay=.735,k=.72); motes(d,t,50,3,50)
def good(d,t):
    sw=at(32)-at(31); g=ss(t,sw-.1,sw+1.3); d[:]=Z['night']; stars(d,t); hz=1150; B(d,S['g'],540,900,k=4.6*(.3+.7*g),al=.8*g,add=1); B(d,S['ray'],540,760,k=1.7*g+.05,al=.7*g,r=t*.07,add=1)
    if g>0: B(d,S['tree'],540,hz+30,ay=1,k=.62*(.25+.75*g),ky=.62*(.05+.95*g),al=min(1,g*3))
    B(d,S['h2'],540,1020,ay=0,k=1.3); B(d,S['halo'],540,840,k=.5*g+.01,r=t*.2,al=g,add=1); B(d,Z['m_stand'],540,1230,ay=.955,k=.6)
    R=random.Random(12)
    for i in range(46):
        x0,y0=R.random()*1080,R.uniform(1240,1500); v=R.uniform(.7,1.3); u=ss(t,sw*.9+R.random()*.5,sw+1.2+R.random()*.8); x=x0+(540+cos(i)*300-x0)*u; y=y0+(560+sin(i*2)*260-y0)*u; B(d,S['sp'],x,y,k=(1.1+.5*sin(t*5+i))*(1+.3*u),al=min(1,.25+t*.4),add=1)
def tak(which):
    def f(d,t):
        d[:]=Z['maroon']; pu={'': .5,'sri':.8,'mon':.7,'kal':.5}[which]; idx={'':5,'sri':0,'mon':3,'kal':4}[which]; prev={'':5,'sri':5,'mon':0,'kal':3}[which]
        dl=((idx-prev+4)%8)-4; u=ss(t,0,.7); rot=-(prev+dl*u)*pi/4 if which else -5*pi/4-(1-ss(t,0,1.3))*2.4; cy=760; z=(.86+.01*t)*(1 if which else .5+.5*ss(t,0,.6))
        B(d,S['gr' if which=='kal' else 'g'],540,cy,k=4.6,al=pu,add=1); B(d,S['ray'],540,cy,k=1.8,al=.5,r=t*.07,add=1,tint=(.4,.3,1) if which=='kal' else (1,1,1)); B(d,Z['wh'],540,cy,k=z,r=rot)
        for i in range(8):
            a=rot+i*pi/4-pi/2; on=(i==idx and u>.7); B(d,Z['day'][i],540+cos(a)*318*z,cy+sin(a)*318*z,k=(1.35 if on else .92)*z,al=1 if on or not which else .55)
        if which:
            B(d,S['gr' if which=='kal' else 'gw'],540,cy-318*z,k=.75,al=(.5+.2*sin(t*6))*u*.7,add=1); n={'sri':'d_sun','mon':'d_wed','kal':'d_sat'}[which]; P(d,which,540,1235,t,.15 if which!='kal' else at(38)-at(37)); P(d,n,540,1400,t,.35 if which!='kal' else .1,.86)
        motes(d,t,60,4,70,'em' if which=='kal' else 'sp')
    return f
def three(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,850,k=4.4,al=.6,add=1); B(d,S['ray'],540,850,k=1.8,al=.6,r=t*.12,add=1)
    for i in range(3): q,al=pop(t,.1+i*.2); B(d,S['halo'],210+i*330,850,k=.3*q,r=t*.4,al=al,add=1); B(d,Z[f'n{i+1}'],210+i*330,850,k=.8*q,al=al)
    motes(d,t,60,4,70)
def tip1(d,t):
    d[:]=Z['dawn']; B(d,S['g'],540,900,k=4,al=.7,add=1); B(d,S['ray'],540,860,k=1.8,al=.6,r=t*.05,add=1); B(d,S['halo'],540,830,k=(.62+.03*sin(t*2)),r=t*.15,al=.9,add=1); B(d,S['h2'],540,1190,ay=0,k=1.3); B(d,Z['m_lotus'],540,1330,ay=.735,k=1.2); P(d,'n1',150,250,t,.05,.8); P(d,'five',620,260,t,.8,.95); leaves(d,t,10); motes(d,t,50,2,60)
def tip2(d,t):
    d[:]=Z['maroon']; B(d,S['g'],540,820,k=4.6,al=.65,add=1); B(d,S['ray'],540,800,k=1.8,al=.5,r=-t*.06,add=1); B(d,S['halo'],540,800,k=.95,r=t*.12,al=.75,add=1); B(d,S['b'],540,1080,ay=.955,k=.52)
    s0=.75
    for i,s in enumerate(Z['ch']): a=-pi/2+(i-3)*pi/4.0; q,al=pop(t,s0+i*.23,.25); B(d,s,540+cos(a)*400,800+sin(a)*430,k=q*.95,al=al)
    P(d,'n2',130,250,t,.05,.7); P(d,'x19',540,1270,t,at(44)-at(43)); motes(d,t,60,4,70)
def tip3(d,t):
    d[:]=Z['maroon']; B(d,S['gr'],540,850,k=4.6,al=.75,add=1); P(d,'n3',540,270,t,.05,.85)
    for i,x in enumerate((290,790)):
        q,al=pop(t,.55+i*.5); B(d,Z[f'sh{i+1}'],x,860+sin(t*2+i)*10,k=.92*q,al=al,r=sin(t*1.6+i)*.04)
        u=ss(t,1.35+i*.15,1.6+i*.15)
        if u>0:
            for s in(-1,1): L=int(200*u); cv2.line(d,(x-L,860-s*L),(x+L,860+s*L),(20,14,60),36,cv2.LINE_AA); cv2.line(d,(x-L,860-s*L),(x+L,860+s*L),(60,50,240),24,cv2.LINE_AA)
    motes(d,t,60,4,90,'em')
def duel(d,t):
    d[:]=Z['maroon']; B(d,S['g'],260,900,k=3,al=.75,add=1); B(d,S['gr'],820,900,k=3.4,al=.95,add=1); B(d,S['h2'],540,1250,ay=0,k=1.3); u=ss(t,0,.5); B(d,Z['m_arms'],290-300*(1-u),1400,ay=.955,k=.98); B(d,Z['m_red'],790+300*(1-u),1400,ay=.955,k=.98,flip=True)
    for i in range(3):
        R=random.Random(int(t*14)*7+i); p=[(420,760+i*70)]; 
        while p[-1][0]<660: p.append((p[-1][0]+R.randint(18,46),760+i*70+R.randint(-46,46)))
        cv2.polylines(d,[np.array(p,np.int32)],False,(150,220,255),5,cv2.LINE_AA)
    B(d,S['gw'],540,830,k=.9+.2*sin(t*20),al=.6,add=1); P(d,'tag',540,330,t,.9 if False else at(48)-at(47)); motes(d,t,60,4,140,'em')
def nxt(d,t):
    d[:]=S['bg1']; stars(d,t); z=1.05+.02*t; B(d,S['g'],540,900,k=4,al=.45,add=1); B(d,S['moon'],540,800,k=1.); B(d,S['tree'],540,1400,ay=1,k=.86*z,al=1); B(d,S['h2'],540,1300,ay=0,k=1.3); B(d,S['b'],540,1410,ay=.955,k=.8*z,tint=(.2,.16,.16)); B(d,S['halo'],540,900,k=.4,r=t*.1,al=.5,add=1)
    d[:560]=(d[:560]*np.linspace(.35,1,560)[:,None,None]).astype(np.uint8); P(d,'next',540,150,t,.05); P(d,'man',540,290,t,.35); P(d,'fri',540,440,t,.6,1.3); leaves(d,t); motes(d,t,40,6,46)
SH=[(0,title),(2,siege),(3,under),(4,face),(6,marapull),(7,sky),(8,devas),(9,alone),(10,weapons),(11,flowers),(12,point),(13,quote),(15,lambda d,t:face(d,t,True)),(16,touch),(17,quake),(18,tho),(20,hair),(21,ocean),(22,flood),(23,calm),(24,lambda d,t:calm(d,t,True)),(25,archs),(26,calmman),(27,friends),(28,rain),(30,teach),(31,good),(33,tak('')),(34,tak('sri')),(36,tak('mon')),(37,tak('kal')),(40,three),(41,tip1),(43,tip2),(45,tip3),(47,duel),(49,nxt)]
ST=[0]+[at(min(i,len(CS)-1))-.06 for i,_ in SH[1:]]
FLASH={10,11,17,24,25}
def capy(i): return 1590 if i>=33 and i<40 else 1560
def frame(n):
    t=n/F; j=max(k for k in range(len(ST)) if t>=ST[k]-1e-6); d=np.zeros((H,W,3),np.uint8); SH[j][1](d,t-ST[j])
    i=max([k for k in range(len(CS)) if t>=CS[k]-.04],default=None)
    if i is not None and i not in SK:
        e=CS[i+1]-.04 if i+1<len(CS) else END; u=min(1,(t-CS[i]+.04)/.2); s=Z['caps'][i]; band(d,capy(i),1.); B(d,s,540,capy(i),k=min(1,1040/s.shape[1])*(1+.16*(1-u)**2),al=min(1,u*2.5))
    q=cv2.resize(d,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(95,95,95,0)); q=cv2.GaussianBlur(q,(0,0),11); d=cv2.addWeighted(d,1,cv2.resize(q,(W,H)),.7,0)
    d=cv2.multiply(d,S['vig'],scale=1/255); d=cv2.subtract(cv2.add(d,S['grain'][n%5]),(5,5,5,0)); u=t-ST[j]
    if j and u<.22: d=cv2.addWeighted(d,1,np.full_like(d,(150,215,255)),(1-u/.22)**2*(.75 if SH[j][0] in FLASH else .22),0)
    if END-t<.45: d=cv2.convertScaleAbs(d,alpha=max(0,(END-t)/.45))
    B(d,S['wm'],540,1850,al=.62); return d
N=int(END*F)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[ST[j]+((ST+[END])[j+1]-ST[j])*float(sys.argv[2]) for j in (range(len(ST)) if len(sys.argv)<4 else map(int,sys.argv[3].split(',')))]
        ims=[cv2.resize(frame(int(x*F)),(360,640),interpolation=cv2.INTER_AREA) for x in ts]; n=int(sys.argv[4]) if len(sys.argv)>4 else 10; ims+=[ims[0]*0]*((-len(ims))%n); R=[np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]
        for q in range(0,len(R),2): cv2.imwrite(f'p{q//2}.jpg',np.vstack(R[q:q+2]))
    else:
        cv2.setNumThreads(1); a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','14M','-bufsize','24M','-pix_fmt','yuv420p','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n).tobytes())
        p.stdin.close()
        if p.wait()==0: os.rename('tmp_'+o,o)
