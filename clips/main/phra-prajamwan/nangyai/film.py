import art,numpy as np,cv2,ctypes,math,random,sys,os,subprocess,pickle
from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi,exp
W,H,F=1080,1920,30
lib=ctypes.CDLL('./blit.so'); f=ctypes.c_float
def B(d,s,x,y,ax=.5,ay=.5,k=1,ky=None,r=0,al=1,add=0,tint=(1,1,1),wrap=0,flip=False):
    if al<=.003:return
    h,w=s.shape[:2]; sx=-k if flip else k
    lib.blit(d.ctypes.data_as(ctypes.c_void_p),W,H,s.ctypes.data_as(ctypes.c_void_p),w,h,f(x),f(y),f(ax*w),f(ay*h),f(sx),f(k if ky is None else ky),f(r),f(al),f(add),f(tint[0]),f(tint[1]),f(tint[2]),wrap)
def rs(a,k): return np.ascontiguousarray(cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
def glow(n,col,p=2.):
    y,x=np.mgrid[0:n,0:n]; r=np.hypot(x-n/2+.5,y-n/2+.5)/(n/2); v=np.clip(1-r,0,1)**p
    return np.ascontiguousarray((np.dstack([v*c for c in col]+[v*0])).clip(0,255).astype(np.uint8))
def rays(n,col,m=28):
    y,x=np.mgrid[0:n,0:n].astype(np.float32); x-=n/2;y-=n/2; r=np.hypot(x,y)/(n/2); a=np.arctan2(y,x)
    v=(np.clip(np.cos(a*m),0,1)**2*.7+np.clip(np.cos(a*m/2+1),0,1)**6*.5)*np.clip(1-r,0,1)**1.3*np.clip(r*5-.6,0,1)
    return np.ascontiguousarray(np.dstack([v*c for c in col]+[v*0]).clip(0,255).astype(np.uint8))
def halo(n=1100):
    """ornamental aura disc: gold filigree rings"""
    s,c=art.surf(n,n); c.translate(n/2,n/2); g=lambda a:c.set_source_rgba(1,.78,.36,a)
    for r,w,a in((300,6,1),(316,2.5,.9),(400,3,.9),(414,7,1),(500,2.5,.7)): c.new_path(); c.arc(0,0,r,0,2*pi); c.set_line_width(w); g(a); c.stroke()
    for i in range(32):
        c.save(); c.rotate(i*pi/16); g(.95); c.set_line_width(3.2); c.move_to(-26,-320); c.curve_to(-44,-352,-14,-372,0,-396); c.curve_to(14,-372,44,-352,26,-320); c.stroke()
        g(.8); c.move_to(0,-326); c.curve_to(-12,-346,-6,-360,0,-374); c.curve_to(6,-360,12,-346,0,-326); c.fill()
        g(1); art.flame(c,0,-420,76 if i%2 else 110,30,0,0); c.restore()
        c.new_path(); c.arc(cos(i*pi/16)*358*1,sin(i*pi/16)*358,0.1,0,2*pi)
    for i in range(96): c.new_path(); c.arc(cos(i*pi/48)*308,sin(i*pi/48)*308,2.6,0,2*pi); g(1); c.fill()
    return art.arr(s)
def grad(stops):
    ys=np.linspace(0,1,H); a=np.array([s[0] for s in stops]); o=np.zeros((H,W,3),np.float32)
    for k in range(3): o[...,k]=np.interp(ys,a,[s[1][k] for s in stops])[:,None]
    return o
def lacquer(bg,seed,amt):
    n=np.random.default_rng(seed).normal(0,1,(H//4,W//4)).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),14)*28,(W,H)); m=np.random.default_rng(seed+1).normal(0,1,(H,W)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1)
    return (bg*(1+n*amt+m*.09)[...,None]).clip(0,255).astype(np.uint8)
def hills(seed,amp,col,line,h=700):
    s,c=art.surf(1600,h); R=random.Random(seed); ph=[R.uniform(0,6) for _ in range(4)]
    P=[(x,amp+amp*.5*sum(sin(2*pi*x/1600*(k+1)+ph[k])/(k+1) for k in range(4))) for x in range(0,1601,10)]
    c.move_to(0,h); [c.line_to(*p) for p in P]; c.line_to(1600,h); c.close_path(); c.set_source_rgb(*col); c.fill()
    for j in range(5):
        c.new_path(); [c.line_to(x,y+j*17) for x,y in P]; c.set_source_rgba(*line,.7-.13*j); c.set_line_width(3.2-.4*j); c.stroke()
    return art.arr(s)
def txt(t,size,font='Black',fill='gold',stroke=9,box=None):
    ft=ImageFont.truetype(f'Kanit-{font}.ttf',size); L=t.split('\n'); d=ImageDraw.Draw(Image.new('L',(9,9)))
    bb=[d.textbbox((0,0),l,font=ft,stroke_width=stroke,anchor='ls') for l in L]; w=max(b[2]-b[0] for b in bb)+80; lh=int(size*1.36); h=lh*len(L)+int(size*.7)
    st=Image.new('L',(w,h),0); fl=Image.new('L',(w,h),0)
    for i,l in enumerate(L):
        p=(w/2,size*1.18+i*lh); ImageDraw.Draw(st).text(p,l,font=ft,fill=255,stroke_width=stroke,anchor='ms'); ImageDraw.Draw(fl).text(p,l,font=ft,fill=255,anchor='ms')
    st=np.array(st).astype(np.float32)/255; fl=np.array(fl).astype(np.float32)/255; sh=cv2.GaussianBlur(st,(0,0),14)*.75
    if fill=='gold':
        y=((np.arange(h)-size*.2)%lh)/lh; c=np.stack([np.interp(y,[0,.35,.62,.68,1],v) for v in((205,120,40,95,150),(250,215,150,190,225),(255,255,235,250,255))],-1)[:,None]
    else: c=np.array(fill,np.float32)[None,None]
    o=np.zeros((h,w,4),np.float32); a=np.maximum(st,sh)
    o[...,:3]=np.array([8,6,22])*a[...,None]*(1-fl[...,None])+c*fl[...,None]; o[...,3]=np.maximum(a,fl)*255
    if box:
        bg=Image.new('L',(w,h),0); ImageDraw.Draw(bg).rounded_rectangle((8,size*.12,w-8,h-size*.12),radius=26,fill=255); b=np.array(bg).astype(np.float32)/255
        base=np.zeros_like(o); base[...,:3]=np.array(box)*b[...,None]; base[...,3]=b*255; al=fl[...,None]; o=base*(1-al); o[...,:3]+=c*al; o[...,3]=np.maximum(b,fl)*255
    return np.ascontiguousarray(o.clip(0,255).astype(np.uint8))
def build():
    S={}; b=art.buddha(); S['b']=rs(b,.62); S['tree']=rs(art.tree(n=3800),.86)
    ks=[('spear',0),('mace',1),('sword',2),('trident',1),('spear',2),('bow',0)]
    ys=[art.yaksha(*k) for k in ks]; S['yb']=[rs(y,.95) for y in ys]; S['ym']=[rs(y,.55) for y in ys]; S['ys']=[rs(y,.34) for y in ys]
    S['mara']=rs(art.mara(),.62); S['arrow']=art.arrow(); S['fl']=[art.flower(i) for i in range(3)]
    S['wv']=[rs(art.wave(2400,900,1),.8),rs(art.wave(2400,900,2,(.015,.075,.105)),1.),rs(art.wave(2400,900,3,(.01,.045,.07)),1.)]
    S['cl']=[art.cloud(1000,420,i,(.13,.02,.03),(1,.5,.18)) for i in range(4)]; S['cn']=[art.cloud(1000,420,i+9,(.04,.05,.11),(.75,.6,.38)) for i in range(3)]
    S['halo']=halo(); S['g']=glow(512,(60,150,255)); S['gw']=glow(512,(150,215,255),1.5); S['gr']=glow(512,(20,50,255)); S['sp']=glow(48,(110,200,255),1.6); S['em']=glow(40,(30,110,255),1.4); S['gt']=glow(512,(190,170,60))
    S['ray']=rays(1500,(60,140,220)); S['h1']=hills(1,150,(.03,.035,.07),(.8,.6,.3)); S['h2']=hills(5,130,(.012,.012,.03),(1,.72,.32)); S['h3']=hills(8,120,(.05,.01,.015),(1,.5,.2))
    moon,c=art.surf(700,700); c.arc(350,350,330,0,2*pi); c.set_source_rgb(1,.86,.55); c.fill(); m=art.arr(moon).astype(np.float32); n=np.random.default_rng(3).normal(0,1,(88,88)).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),5)*5,(700,700),interpolation=cv2.INTER_CUBIC); m[...,:3]*=np.clip(1-.16*np.abs(n)-.05*n,.6,1)[...,None]; S['moon']=np.ascontiguousarray(m.clip(0,255).astype(np.uint8))
    lf,c=art.surf(80,90); c.translate(40,36); c.scale(1.4,1.4); c.move_to(0,-14); c.curve_to(10,-24,24,-10,14,6); c.curve_to(8,16,3,18,0,36); c.curve_to(-3,18,-8,16,-14,6); c.curve_to(-24,-10,-10,-24,0,-14); c.set_source_rgb(1,.68,.25); c.fill(); S['leaf']=art.arr(lf)
    S['bg1']=lacquer(grad([(0,(46,16,10)),(.45,(92,44,24)),(.72,(70,60,60)),(1,(20,8,6))]),1,.25)
    S['bg2']=lacquer(grad([(0,(8,4,26)),(.4,(14,22,120)),(.7,(24,84,228)),(1,(6,8,40))]),2,.35)
    S['bg3']=lacquer(grad([(0,(8,6,34)),(.45,(26,66,170)),(.75,(16,34,120)),(1,(6,4,26))]),3,.3)
    S['bg4']=lacquer(grad([(0,(44,26,6)),(.45,(120,92,22)),(.75,(84,60,14)),(1,(24,14,4))]),4,.25)
    S['t1']=txt('ผู้ชาย',120,fill=(245,250,255)); S['t2']=txt('วันพฤหัส',206,stroke=12); S['t3']=txt('มารทั้งกองทัพ ล้อมคนคนเดียว',58,'Bold',(255,255,255),0,(28,22,196))
    S['c2']=txt('คืนนั้น กองทัพมาร\nล้อมต้นโพธิ์ไว้ทุกด้าน',74,fill=(240,250,255),stroke=11); S['c3a']=txt('อาวุธนับหมื่น\nพุ่งเข้าใส่คนที่นั่งนิ่ง',74,fill=(240,250,255),stroke=11); S['c3b']=txt('แต่ทุกชิ้น...\nกลายเป็นดอกไม้',84,fill=(240,250,255),stroke=11)
    S['c4a']=txt('แล้วแผ่นดิน\nก็กลายเป็นสายน้ำ',80,fill=(240,250,255),stroke=11); S['c4b']=txt('ทำไมคืนนี้ ถึงเป็นของ\nผู้ชายวันพฤหัส?',80); S['wm']=txt('ภนว | AI Guide',30,'Medium',(215,225,235),2)
    y,x=np.mgrid[0:H,0:W].astype(np.float32); v=1-.62*np.clip(np.hypot((x-W/2)/(W*.72),(y-H*.47)/(H*.62))-.35,0,1)**1.5; S['vig']=np.repeat((v*255).astype(np.uint8)[...,None],3,2)
    S['grain']=[np.random.default_rng(i).integers(0,11,(H,W,1),np.uint8).repeat(3,2) for i in range(5)]
    return S
if os.path.exists('S.pkl'): S=pickle.load(open('S.pkl','rb'))
else: S=build(); pickle.dump(S,open('S.pkl','wb'),4)
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
def pop(t,a,b,d=.28):
    if t<a or t>b:return None
    u=min(1,(t-a)/d); k=1+.28*(1-u)**2-.05*sin(u*pi); return k,min(1,u*2)*min(1,(b-t)/.2)
def text(d,n,t,a,b,y,x=540):
    p=pop(t,a,b)
    if p and n[0]=='c': band(d,y,p[1])
    if p: k=min(1,1030/S[n].shape[1]); B(d,S[n],x,y,k=p[0]*k,al=p[1])
def band(d,y,a):
    y0,y1=y-230,min(H,y+230); g=1-.62*a*np.exp(-((np.arange(y0,y1)-y)/125.)**2)[:,None,None]; d[y0:y1]=(d[y0:y1]*g.astype(np.float32)).astype(np.uint8)
def motes(d,t,n,seed,sp,spr='sp',up=True,k=1.,al=1.):
    R=random.Random(seed)
    for i in range(n):
        x0,y0,v,z,p=R.random(),R.random(),R.uniform(.5,1.4),R.uniform(.25,1.2),R.uniform(0,6.3)
        y=((y0-(t*sp*v/H if up else -t*sp*v/H))%1.1-.05)*H; x=x0*W+sin(t*v*1.7+p)*38
        B(d,S[spr],x,y,k=z*k,al=al*(.45+.55*sin(t*3*v+p)**2),add=1)
def lean(t,i): return sin(t*5.2+i*1.7)*.045
T=[0,4.6,9.4,14.6,20.6]
def s1(d,t):
    z=1+.03*t; cx,cy=540,1000; P=lambda x,y,p=1:(cx+(x-cx)*(1+(z-1)*p),cy+(y-cy)*(1+(z-1)*p))
    d[:]=S['bg1']; R=random.Random(2)
    for i in range(90): B(d,S['sp'],R.random()*W,R.random()*900,k=R.uniform(.08,.28),al=.5+.5*sin(t*2+i),add=1)
    x,y=P(540,860,.4); B(d,S['g'],x,y,k=4.2,al=.55,add=1); B(d,S['moon'],x,y,k=1.12*(1+.012*t))
    for i,(a,b,v) in enumerate(((160,690,14),(900,980,-11),(300,1110,18))): B(d,S['cn'][i],a+v*t,b,k=.8,al=.93)
    x,y=P(540,1150,.6); B(d,S['h1'],x,y+240,k=1.15,ay=.4)
    x,y=P(540,1405); B(d,S['tree'],x,y,ay=1,k=.92*z,r=sin(t*.8)*.004)
    B(d,S['h2'],540,1330,ay=0,k=1.2*z)
    x,y=P(540,1430); pu=.85+.15*sin(t*2.2); B(d,S['g'],x,y-300*z,k=2.5,al=.75*pu,add=1); B(d,S['halo'],x,y-560*z,k=.42*z,r=t*.12,al=.95,add=1); B(d,S['b'],x,y,ay=.955,k=.92*z)
    for i in range(16):
        R=random.Random(i+50); v=R.uniform(60,130); y=(R.random()*1900+t*v)%1900-40; B(d,S['leaf'],R.random()*W+sin(t*1.4+i)*60,y,k=R.uniform(.4,.85),ky=R.uniform(.4,.85)*cos(t*2+i) or .1,r=t*1.2+i,al=.9)
    motes(d,t,46,7,46)
    u=ss(t,1.7,3.6)
    for i in range(6): 
        B(d,S['yb'][i],-60+i*235,2560-640*u+(i%2)*90+sin(t*5+i)*9,ay=.6,k=.86,r=lean(t,i),flip=i>=3)
    d[:620]=(d[:620].astype(np.float32)*(np.linspace(.45,1,620)[:,None,None])).astype(np.uint8)
    text(d,'t1',t,-.3,9,205); text(d,'t2',t,-.3,9,365); text(d,'t3',t,.45,9,545)
def fire(t): return .86+.09*sin(t*13)+.05*sin(t*29+1)
def s2(d,t):
    hit=exp(-((t%.8)*7)); sh=hit*9; ox,oy=sin(t*61)*sh,cos(t*53)*sh
    d[:]=S['bg2']; fl=fire(t); B(d,S['g'],540,980,k=5,al=.95*fl,add=1); B(d,S['gr'],540,1250,k=5,al=.6,add=1); B(d,S['ray'],540,900,k=1.5,al=.5*fl,r=t*.05,add=1)
    for i,(x,y,v) in enumerate(((100,330,30),(880,250,-24),(500,560,20),(980,640,-34))): B(d,S['cl'][i],x+v*t+ox*.4,y,k=1.05,al=.96)
    B(d,S['h3'],540+ox*.4-t*8,1000,ay=0,k=1.3)
    for i in range(11): B(d,S['ys'][i%6],-60+i*118-t*26+ox*.5,1110+(i%3)*16+abs(sin(t*4+i))*-12,ay=.86,r=lean(t,i),flip=i%4==0,tint=(1.3,1,1))
    for i in range(8): B(d,S['ym'][(i*2+1)%6],-90+i*180+t*30+ox*.7,1290+(i%2)*26+abs(sin(t*4+i*2))*-16,ay=.86,r=lean(t,i+3))
    k=.80+.035*t; B(d,S['g'],540,820,k=2.6,al=.5*fl,add=1); B(d,S['mara'],520+ox,1330+oy+sin(t*3.9)*9,ax=.47,ay=.965,k=k,r=sin(t*1.95)*.018)
    B(d,S['gr'],540,1440,k=4.6,ky=1.5,al=.42*fl,add=1)
    for i in range(5): B(d,S['yb'][(i+2)%6],-140+i*330-t*62+ox*1.6,1990+(i%2)*60+abs(sin(t*4+i))*-26+oy,ay=.86,k=1.05,r=lean(t,i)*1.3,flip=i%2==1)
    motes(d,t,95,11,330,'em',k=1.)
    text(d,'c2',t,.35,4.65,1520)
def s3(d,t):
    d[:]=S['bg3']; pw=ss(t,1.6,2.4); cx,cy=540,840; fl=fire(t)
    B(d,S['gr'],540,1000,k=5.4,al=.75*(1-.6*pw),add=1); B(d,S['ray'],cx,cy,k=1.9,al=.38+.4*pw,r=t*.1,add=1); B(d,S['ray'],cx,cy,k=1.5,al=.2+.3*pw,r=-t*.07,add=1)
    B(d,S['g'],cx,cy,k=4.6,al=.36+.2*pw,add=1)
    for i,(x,y) in enumerate(((40,210),(1040,300),(60,1180),(1020,1130))): B(d,S['cl'][i],x,y+sin(t+i)*10,k=.8,al=.9*(1-.5*pw))
    z=1+.02*t; B(d,S['halo'],cx,cy,k=(.98+.05*pw)*z,r=t*.16,al=.8+.2*pw,add=1); B(d,S['halo'],cx,cy,k=.66*z,r=-t*.22,al=.55,add=1)
    B(d,S['gw'],cx,cy-60,k=1.5+.3*pw,al=.22+.16*pw,add=1)
    for q in range(3):
        u=(t-1.75-q*.35)/1.1
        if 0<u<1: 
            c=np.zeros((480,270),np.uint8); cv2.circle(c,(cx//4,cy//4),int(80+260*u),int(255*(1-u)),max(1,int(9*(1-u))),cv2.LINE_AA); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.5),(W,H)); cv2.add(d,cv2.merge([c//3,(c*.7).astype(np.uint8),c]),d)
    R=random.Random(9)
    for i in range(230):
        a=R.uniform(0,2*pi) if i%3 else R.choice((R.uniform(-.7,.5),R.uniform(pi-.5,pi+.7))); hit=.45+i*.0168+R.uniform(0,.12); rad=R.uniform(440,520); v=R.uniform(1500,2000); kd=R.randrange(3); sz=R.uniform(.5,1.05); w=R.uniform(-2,2)
        hx,hy=cx+cos(a)*rad,cy+sin(a)*rad*1.12
        if t<hit:
            r=(hit-t)*v
            if r<1300: B(d,S['arrow'],hx+cos(a)*r,hy+sin(a)*r,ax=1,k=1.15,r=a+pi)
        else:
            u=t-hit; k=sz*min(1,u*6)*(1+.4*exp(-u*8)); x=hx+cos(a)*60*(1-exp(-u*4))+sin(u*2+i)*26; y=hy+sin(a)*50*(1-exp(-u*4))+95*u*u+40*u
            if u<.3: B(d,S['gw'],hx,hy,k=.42*(1+u*3),al=.6*(1-u/.3),add=1)
            if y<1950: B(d,S['fl'][kd],x,y,k=k*.8,ky=k*.8*(.72+.28*cos(u*2.4+i)),r=u*w+i)
    B(d,S['b'],cx,cy+400*z,ay=.955,k=.98*z)
    for sd in(0,1):
        for i in range(4): B(d,S['ym'][(i+sd*3)%6],(1080+70-i*82 if sd else -70+i*82)+(1 if sd else -1)*110*pw,1470-i*14+abs(sin(t*4+i))*-9,ay=.86,k=1.05,r=lean(t,i)+(.16 if sd else -.16)*pw,flip=bool(sd))
    motes(d,t,60,3,90)
    text(d,'c3a',t,.2,2.1,1590); text(d,'c3b',t,2.15,5.3,1590)
def s4(d,t):
    d[:]=S['bg4']; up=ss(t,.1,2.6); z=1+.015*t; cx,cy=540,690
    B(d,S['gt'],540,800,k=5,al=.7,add=1); B(d,S['ray'],cx,cy,k=1.7,al=.45,r=t*.06,add=1); B(d,S['g'],cx,cy,k=4,al=.4,add=1)
    for i,(x,y,v) in enumerate(((120,300,16),(960,420,-14),(200,800,10))): B(d,S['cn'][i],x+v*t,y,k=.75,al=.85)
    B(d,S['moon'],cx,cy-20,k=.98,al=.9,tint=(.8,.8,.82)); B(d,S['halo'],cx,cy,k=.84*z,r=t*.12,al=.9,add=1); B(d,S['gw'],cx,cy-60,k=1.6,al=.08,add=1)
    for i in range(10): R=random.Random(i+70); B(d,S['fl'][i%3],R.random()*W+sin(t+i)*40,(R.random()*1500+t*R.uniform(50,100))%1500-60,k=R.uniform(.25,.5),r=t*.8+i,al=.95)
    B(d,S['h1'],540,1080,ay=0,k=1.2,al=1-up); B(d,S['b'],cx,cy+375*z+sin(t*1.5)*5,ay=.955,k=.86*z)
    def tumble(j,base,n,set_,k):
        for i in range(n):
            x=-100+((i*1290/n+j*70)-t*(95+20*j))%1290; y=base+sin(t*2.3+i*1.9+j)*46; B(d,S[set_][(i+j)%6],x,y,ay=.5,k=k,r=sin(t*1.5+i*2.1)*.55+(i%2-.5)*1.5*up+t*.12)
    lv=1500-420*up
    B(d,S['wv'][0],-t*190,lv+sin(t*2)*16,ax=0,ay=0,k=.8,wrap=1); tumble(0,lv+190,7,'ys',1.05)
    B(d,S['wv'][1],-t*330+200,lv+190+sin(t*2+1)*22,ax=0,ay=0,k=.92,wrap=1); tumble(1,lv+430,5,'ym',1.)
    B(d,S['wv'][2],-t*520,lv+430+sin(t*2.3+2)*28,ax=0,ay=0,k=1.15,wrap=1)
    motes(d,t,70,5,60); 
    text(d,'c4a',t,.3,2.9,1540); text(d,'c4b',t,3.0,9,1540)
def frame(n):
    t=n/F; i=max(k for k in range(4) if t>=T[k]-1e-6); d=np.zeros((H,W,3),np.uint8); (s1,s2,s3,s4)[i](d,t-T[i])
    q=cv2.resize(d,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(95,95,95,0)); q=cv2.GaussianBlur(q,(0,0),11); d=cv2.addWeighted(d,1,cv2.resize(q,(W,H)),.75,0)
    d=cv2.multiply(d,S['vig'],scale=1/255); d=cv2.subtract(cv2.add(d,S['grain'][n%5]),(5,5,5,0)); 
    u=t-T[i]
    if i and u<.3: d=cv2.addWeighted(d,1,np.full_like(d,(120,205,255)),(1-u/.3)**2*.8,0)
    if t<.0: pass
    e=T[-1]-t
    if e<.35: d=cv2.convertScaleAbs(d,alpha=max(0,e/.35))
    B(d,S['wm'],540,1850,al=.62); return d
if __name__=='__main__':
    if sys.argv[1]=='s':
        for x in sys.argv[2:]: cv2.imwrite(f'f_{x}.png',frame(int(float(x)*F)))
        ims=[cv2.resize(cv2.imread(f'f_{x}.png'),(540,960),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; n=4
        ims+= [ims[0]*0]*((-len(ims))%n); cv2.imwrite('prev.jpg',np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
    else:
        cv2.setNumThreads(1); a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(frame(n).tobytes())
        p.stdin.close(); 
        if p.wait()==0: os.rename('tmp_'+o,o)
