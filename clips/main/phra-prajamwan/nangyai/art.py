import cairocffi as C, numpy as np, cv2, math, random
from math import pi,sin,cos
def surf(w,h):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h); c=C.Context(s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); return s,c
def arr(s):
    s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4).copy()
def crv(c,P,closed=True,t=.5):
    n=len(P); g=(lambda i:P[i%n]) if closed else (lambda i:P[max(0,min(n-1,i))])
    c.move_to(*P[0])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); k=t/3*2
        c.curve_to(b[0]+(d[0]-a[0])*k/2,b[1]+(d[1]-a[1])*k/2,d[0]-(e[0]-b[0])*k/2,d[1]-(e[1]-b[1])*k/2,d[0],d[1])
    if closed:c.close_path()
def limb(c,p,q,a,b):
    an=math.atan2(q[1]-p[1],q[0]-p[0]); c.new_path()
    c.arc(p[0],p[1],a,an+pi/2,an-pi/2); c.arc(q[0],q[1],b,an-pi/2,an+pi/2); c.close_path(); c.fill()
def flame(c,x,y,L,w,ang,bend=.35):
    """kanok flame: S-curved teardrop with hooked tip"""
    c.save(); c.translate(x,y); c.rotate(ang)
    c.move_to(-w*.5,0); c.curve_to(-w*.9,-L*.35,-w*.1,-L*.55,bend*L*.55,-L)
    c.curve_to(bend*L*.5,-L*.7,w*1.0,-L*.45,w*.5,0); c.close_path(); c.fill(); c.restore()
GOLD=np.array([70,176,255],np.float32); GOLD2=np.array([120,220,255],np.float32)
def leather(mask,pat=True,base=(6,5,10),gold=GOLD,seed=0,sc=1.0,lines=None):
    """หนังใหญ่: dark leather, light shining through punched ornament"""
    m=(mask>127).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5)
    h,w=m.shape; g=np.zeros((h,w),np.float32)
    band=lambda a,b:np.clip(np.minimum(d-a,b-d)+.5,0,1)
    g=np.maximum(g,band(5*sc,8*sc)*.95)
    dots=np.zeros((h,w),np.uint8)
    for lv,st,r in((15*sc,13*sc,3.1*sc),):
        cs,_=cv2.findContours((d>lv).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
        for k in cs:
            k=k[:,0]; 
            for i in range(0,len(k)-int(st*.6),max(1,int(st))): cv2.circle(dots,(int(k[i][0]*16),int(k[i][1]*16)),int(r*16),255,-1,cv2.LINE_AA,4)
    g=np.maximum(g,dots/255.); g=np.maximum(g,band(22*sc,24.5*sc)*.8)
    if pat:
        s,c=surf(w,h); c.set_source_rgba(1,1,1,1); p=30*sc
        for j in range(int(h/p)+2):
            for i in range(int(w/p)+2):
                x=i*p+(j%2)*p/2; y=j*p
                c.new_path()
                for k in range(4):
                    a=k*pi/2; c.save(); c.translate(x,y); c.rotate(a); c.move_to(0,-2.5*sc); c.curve_to(5.5*sc,-6*sc,3*sc,-10*sc,0,-13*sc); c.curve_to(-3*sc,-10*sc,-5.5*sc,-6*sc,0,-2.5*sc); c.restore()
                c.fill()
        g=np.maximum(g,arr(s)[...,3]/255.*np.clip((d-30*sc)/4,0,1)*.8)
    if lines is not None: g=np.maximum(g*(1-np.clip(cv2.dilate(lines,np.ones((9,9)))/255.,0,1)),lines/255.)
    yy=np.linspace(1.12,.72,h)[:,None]
    a=mask.astype(np.float32)/255.
    o=np.zeros((h,w,4),np.float32); g=g*a
    for k in range(3): o[...,k]=(np.float32(base[k])*(1-g)+gold[k]*g*yy)*a
    o[...,3]=a*255
    return np.clip(o,0,255).astype(np.uint8)
def relief(mask,R=40,dark=None,tone=1.,light=(-.45,-.75,.55),K=1,pal=None):
    """gilded relief: bevel lit from top"""
    m=(mask>127).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5)
    t=np.clip(d/R,0,1); H=np.sqrt(1-(1-t)**2)*R; H=cv2.GaussianBlur(H,(0,0),R/9)
    if dark is not None: H=H-cv2.GaussianBlur(dark.astype(np.float32)/255.,(0,0),1.6*K)*7*K
    gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=3)/8
    n=np.sqrt(gx*gx+gy*gy+1); L=np.array(light)/np.linalg.norm(light)
    df=np.clip((-gx*L[0]-gy*L[1]+L[2])/n,0,1); hx,hy,hz=L[0],L[1],L[2]+1; q=math.sqrt(hx*hx+hy*hy+hz*hz)
    sp=np.clip((-gx*hx-gy*hy+hz)/n/q,0,1)**38
    rim=np.clip((gx*.9-gy*.0)/n,0,1)**2*.35
    a=mask.astype(np.float32)/255.
    v=(.16+.95*df**1.3)*tone
    if dark is not None: v*=1-dark.astype(np.float32)/255.*.72
    lo=np.array([10,38,92],np.float32); mi=np.array([48,150,238],np.float32); hi=np.array([190,240,255],np.float32)
    if pal: lo,mi,hi=(np.array(p,np.float32) for p in pal)
    o=np.zeros(mask.shape+(4,),np.float32)
    for k in range(3):
        col=np.where(v<.55,lo[k]+(mi[k]-lo[k])*np.clip(v/.55,0,1),mi[k]+(hi[k]-mi[k])*np.clip((v-.55)/.75,0,1))
        o[...,k]=np.clip(col*np.clip(v*2.2,0,1)+sp*170*(hi[k]/255)+rim*mi[k],0,255)*a
    o[...,3]=a*255
    return o.astype(np.uint8)
def over(d,s):
    a=s[...,3:4].astype(np.float32)/255; return np.clip(s+d*(1-a),0,255).astype(np.uint8)
def shadow(d,mask,dy=10,b=12,k=.6):
    m=cv2.GaussianBlur(np.roll(mask,dy,0),(0,0),b).astype(np.float32)/255*k
    o=d.copy().astype(np.float32); o[...,:3]*=(1-m)[...,None]; return o.astype(np.uint8)
# ---------- Buddha (sitting in meditation) ----------
def buddha(K=1,touch=False):
    W,H=int(1100*K),int(1300*K); cx=550; out=np.zeros((H,W,4),np.uint8)
    def part(f,lines=None,R=40,tone=1.):
        nonlocal out
        s,c=surf(W,H); c.set_source_rgba(1,1,1,1); c.scale(K,K); c.translate(cx,40); f(c); m=arr(s)[...,3]
        dk=None
        if lines: s,c=surf(W,H); c.set_source_rgba(1,1,1,1); c.scale(K,K); c.translate(cx,40); lines(c); dk=arr(s)[...,3]
        out=shadow(out,m,int(10*K),12*K); out=over(out,relief(m,R*K,dk,tone,K=K))
    def sym(c,P): crv(c,P+[(-x,y) for x,y in reversed(P) if abs(x)>.01]); c.fill()
    # lotus pedestal
    def petals(y,rx,ry,n,L,w,up):
        for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)):
            a=pi*(i+.5)/n; x=-cos(a)*rx; yy=y+sin(a)*ry; ww=w*(.45+.55*sin(a))
            def f(c,x=x,yy=yy,ww=ww):
                s=-1 if up else 1; lean=x/rx*30
                c.move_to(x-ww*.42,yy); c.curve_to(x-ww*.75,yy+s*L*.5,x-ww*.3+lean,yy+s*L*.8,x+lean,yy+s*L); c.curve_to(x+ww*.3+lean,yy+s*L*.8,x+ww*.75,yy+s*L*.5,x+ww*.42,yy); c.close_path(); c.fill()
            part(f,R=16)
    part(lambda c:(c.rectangle(-440,1040,880,60),c.fill()),R=22,tone=.6)
    petals(1090,455,38,13,92,100,False); petals(1082,450,34,13,104,100,True)
    def slab(c): c.save(); c.translate(0,1000); c.scale(1,.12); c.arc(0,0,452,0,2*pi); c.restore(); c.fill()
    part(slab,R=22,tone=.8)
    # torso
    T=[(0,330),(58,345),(66,398),(130,428),(212,446),(252,500),(240,600),(205,700),(178,790),(190,880),(0,900)]
    def tl(c):
        c.set_line_width(7); c.move_to(-60,410); c.curve_to(10,520,110,680,196,770); c.stroke()
        c.set_line_width(4); c.move_to(-84,418); c.curve_to(-14,530,90,690,190,792); c.stroke()
        c.set_line_width(6); c.move_to(-150,430); c.curve_to(-118,560,-112,700,-120,860); c.stroke(); c.move_to(-88,470); c.curve_to(-70,600,-66,720,-72,860); c.stroke(); c.move_to(-118,864); c.line_to(-74,864); c.stroke()
        for i in range(4):
            c.set_line_width(3); c.move_to(40+i*34,440+i*6); c.curve_to(90+i*30,520+i*20,140+i*20,600+i*14,214-i*2,650+i*8); c.stroke()
        c.set_line_width(3); c.arc(0,350,70,.35,pi-.35); c.stroke(); c.arc(0,372,72,.4,pi-.4); c.stroke()
    part(lambda c:sym(c,T),tl,R=75)
    # legs
    def leg(c,s):
        crv(c,[(s*-190,900),(s*-60,858),(s*150,812),(s*330,800),(s*440,842),(s*462,905),(s*400,962),(s*200,985),(s*-60,975),(s*-190,950)]); c.fill()
    def ll(s):
        def f(c):
            c.set_line_width(4)
            for i in range(5): c.move_to(s*(410-i*26),838+i*4); c.curve_to(s*(330-i*50),880+i*8,s*(200-i*60),905+i*10,s*(20-i*50),930+i*8); c.stroke()
        return f
    part(lambda c:leg(c,-1),ll(-1),R=52); part(lambda c:leg(c,1),ll(1),R=52)
    def foot(c): crv(c,[(-230,905),(-150,872),(-30,866),(40,884),(20,912),(-90,922),(-200,930)]); c.fill()
    part(foot,R=22)
    # arms
    for s in(-1,1):
        def arm(c,s=s):
            crv(c,[(s*196,446),(s*258,474),(s*290,560),(s*308,680),(s*300,770),(s*240,824),(s*120,862),(s*40,872),(s*36,834),(s*130,800),(s*206,740),(s*214,640),(s*200,540),(s*176,480)]); c.fill()
        def al(c,s=s):
            if s>0:
                c.set_line_width(4)
                for i in range(5): c.move_to(202+i*2,520+i*52); c.curve_to(240,540+i*52,280,530+i*50,303,500+i*54); c.stroke()
        if touch and s<0:
            def arm(c): crv(c,[(-196,446),(-258,474),(-296,560),(-322,680),(-346,790),(-362,880),(-352,900),(-306,898),(-290,860),(-268,760),(-236,660),(-206,560),(-176,480)]); c.fill()
        part(arm,al,R=44)
    def hand(c,y,s): crv(c,[(s*110,y-16),(s*40,y-22),(s*-60,y-14),(s*-104,y+2),(s*-60,y+18),(s*40,y+22),(s*112,y+18)]); c.fill()
    if not touch: part(lambda c:hand(c,868,-1),R=18)
    else:
        for i,(x,L) in enumerate(((-352,1004),(-336,1030),(-319,1034),(-303,1014))): part(lambda c,x=x,L=L:limb(c,(x+4,930),(x,L),11,7),R=9)
        part(lambda c:limb(c,(-296,908),(-276,966),12,8),R=9)
        part(lambda c:(crv(c,[(-360,886),(-332,878),(-300,886),(-288,920),(-296,956),(-326,964),(-354,952),(-366,920)]),c.fill()),R=20)
    part(lambda c:hand(c,846,1),lambda c:[(c.set_line_width(3),c.move_to(-90,842+i*8),c.line_to(-10,838+i*8),c.stroke()) for i in range(3)],R=18)
    # ears, head
    for s in(-1,1):
        part(lambda c,s=s:(crv(c,[(s*96,208),(s*120,196),(s*128,236),(s*120,300),(s*114,350),(s*98,346),(s*96,280)]),c.fill()),R=10)
    HD=[(0,92),(60,104),(96,150),(106,212),(98,280),(66,336),(0,362)]
    def hair(c): c.new_path(); sym(c,[(0,70),(58,84),(104,140),(110,206),(88,196),(50,166),(0,160)])
    def fl(c):
        for s in(-1,1):
            c.set_line_width(5.5); c.move_to(s*14,226); c.curve_to(s*30,200,s*62,196,s*86,216); c.stroke()
            c.set_line_width(6); c.move_to(s*22,246); c.curve_to(s*40,262,s*64,260,s*80,244); c.stroke()
            c.set_line_width(2.5); c.move_to(s*24,238); c.curve_to(s*42,230,s*62,230,s*78,240); c.stroke()
            c.set_line_width(3.5); c.move_to(s*14,226); c.curve_to(s*8,250,s*10,270,s*18,284); c.curve_to(s*16,294,s*6,292,0,293); c.stroke()
        c.set_line_width(5); c.move_to(-34,314); c.curve_to(-20,322,-8,314,0,318); c.curve_to(8,314,20,322,34,314); c.stroke()
        c.set_line_width(3); c.move_to(-18,328); c.curve_to(-6,334,6,334,18,328); c.stroke()
    part(lambda c:sym(c,HD),fl,R=62)
    def curls(c):
        for j in range(12):
            for i in range(-9,10):
                c.new_path(); c.arc(i*14+(j%2)*7,70+j*12,5,0,2*pi); c.set_line_width(2.6); c.stroke()
    part(hair,curls,R=30,tone=.85)
    part(lambda c:sym(c,[(0,14),(34,30),(56,66),(60,96),(0,104)]),curls,R=26,tone=.9)
    def ufl(c): c.move_to(-20,30); c.curve_to(-36,-4,-8,-14,0,-40+4); c.curve_to(8,-14,36,-4,20,30); c.close_path(); c.fill()
    part(ufl,R=12,tone=1.15)
    return out
# ---------- Bodhi tree ----------
def tree(W=2000,H=1500,seed=4,n=2600):
    R=random.Random(seed); s,c=surf(W,H); tips=[]; c.set_source_rgba(1,1,1,1)
    def br(x,y,a,L,w,dp):
        x2=x+cos(a)*L; y2=y+sin(a)*L; b=R.uniform(-.25,.25)
        c.set_line_width(w); c.move_to(x,y); c.curve_to(x+cos(a+b)*L*.4,y+sin(a+b)*L*.4,x+cos(a-b)*L*.7,y+sin(a-b)*L*.7,x2,y2); c.stroke()
        if dp<5: tips.append((x2,y2,dp))
        if dp==0:return
        for k in range(3 if dp>3 else 2):
            br(x2,y2,a+R.uniform(-.75,.75),L*R.uniform(.68,.86),w*.66,dp-1)
    for dx,a in((-60,-2.35),(-25,-1.85),(20,-1.3),(60,-.8),(-80,-2.75),(80,-.4)): 
        limb(c,(W/2+dx*.6,H),(W/2+dx*1.3,H-420),70,44); br(W/2+dx*1.3,H-420,a,235,66,6)
    # flared roots
    for i in range(-5,6): limb(c,(W/2+i*22,H-240),(W/2+i*62,H),34,24)
    trunk=arr(s)[...,3]; t=leather(trunk,False,base=(14,10,14),sc=.9)
    s2,c=surf(W,H)
    for i in range(n):
        x,y,_=R.choice(tips); x+=R.gauss(0,62); y+=R.gauss(0,52); z=R.uniform(15,30); g=R.random()
        c.save(); c.translate(x,y); c.rotate(R.gauss(0,.6)); c.scale(z/20,z/20)
        c.move_to(0,-14); c.curve_to(10,-24,24,-10,14,6); c.curve_to(8,16,3,18,0,36); c.curve_to(-3,18,-8,16,-14,6); c.curve_to(-24,-10,-10,-24,0,-14); c.close_path()
        k=i/n
        if g<.62: c.set_source_rgb(.05+.05*k,.05+.05*k,.05+.02*k); c.fill_preserve(); c.set_source_rgba(1,.72,.28,.25+.5*k); c.set_line_width(1.3); c.stroke()
        else: b=R.uniform(.45,1); c.set_source_rgb(.95*b,.62*b,.2*b); c.fill()
        c.set_source_rgba(.1,.05,.0,.7) if g>=.62 else c.set_source_rgba(1,.75,.3,.4*k+.1); c.set_line_width(1.3); c.move_to(0,-14); c.line_to(0,26); c.stroke(); c.restore()
    return over(t,arr(s2))
# ---------- yaksha soldiers ----------
def crown(c,x,y,h,s=1):
    for i,(w,k) in enumerate(((58,0),(50,.12),(40,.26),(31,.4),(22,.54),(14,.68))):
        c.new_path(); c.save(); c.translate(x,y-k*h); c.scale(1,.42); c.arc(0,0,w*s,0,2*pi); c.restore(); c.fill()
    c.move_to(x-13*s,y-.66*h); c.curve_to(x-8*s,y-.85*h,x-2*s,y-.9*h,x+2*s,y-h*1.1); c.curve_to(x+4*s,y-.9*h,x+10*s,y-.85*h,x+13*s,y-.66*h); c.close_path(); c.fill()
    c.move_to(x-44*s,y); c.curve_to(x-30*s,y-.3*h,x-15*s,y-.5*h,x-7*s,y-.8*h); c.line_to(x+7*s,y-.8*h); c.curve_to(x+15*s,y-.5*h,x+30*s,y-.3*h,x+44*s,y); c.close_path(); c.fill()
    c.rectangle(x-52*s,y-6,104*s,22); c.fill()
def yak_head(c,x,y,s=1):
    crv(c,[(x-58*s,y-40*s),(x-20*s,y-66*s),(x+34*s,y-56*s),(x+58*s,y-30*s),(x+66*s,y-6*s),(x+92*s,y+4*s),(x+90*s,y+22*s),(x+72*s,y+28*s),(x+86*s,y+44*s),(x+66*s,y+66*s),(x+20*s,y+72*s),(x-34*s,y+56*s),(x-60*s,y+10*s)]); c.fill()
    flame(c,x-44*s,y+14*s,120*s,34*s,-.75,-.3); flame(c,x-52*s,y+34*s,80*s,26*s,-1.5,-.3)
    crown(c,x-6*s,y-58*s,205*s,s)
def yak_face(c,x,y,s=1):
    c.new_path(); c.arc(x+32*s,y-16*s,13*s,0,2*pi); c.fill(); c.set_line_width(5*s)
    c.move_to(x+4*s,y-30*s); c.curve_to(x+20*s,y-50*s,x+44*s,y-46*s,x+58*s,y-28*s); c.stroke()
    c.set_line_width(4*s); c.move_to(x+76*s,y+32*s); c.curve_to(x+50*s,y+42*s,x+30*s,y+36*s,x+14*s,y+22*s); c.stroke()
    for u in(0,1): c.move_to(x+(38+u*22)*s,y+37*s); c.line_to(x+(44+u*22)*s,y+16*s); c.line_to(x+(51+u*22)*s,y+36*s); c.close_path(); c.fill()
def weapon(c,k,x,y,a,L=520):
    c.save(); c.translate(x,y); c.rotate(a)
    if k=='spear':
        c.rectangle(-6,-L*.62,12,L); c.fill(); c.move_to(-20,-L*.62); c.curve_to(-26,-L*.72,-6,-L*.8,0,-L*.88); c.curve_to(6,-L*.8,26,-L*.72,20,-L*.62); c.close_path(); c.fill()
        flame(c,4,-L*.55,150,42,-1.9,.3); flame(c,4,-L*.48,120,34,-1.7,.3)
    if k=='mace':
        c.rectangle(-9,-L*.5,18,L*.66); c.fill()
        for i in range(5): c.new_path(); c.save(); c.translate(0,-L*.3-i*32); c.scale(1,.55); c.arc(0,0,34-i*2,0,2*pi); c.restore(); c.fill()
        flame(c,0,-L*.55,70,30,0,.0)
    if k=='sword':
        c.rectangle(-8,-20,16,90); c.fill(); c.rectangle(-32,-30,64,14); c.fill(); c.move_to(-14,-30); c.curve_to(-20,-L*.4,-4,-L*.6,46,-L*.74); c.curve_to(30,-L*.5,22,-L*.3,14,-30); c.close_path(); c.fill()
    if k=='bow':
        c.set_line_width(17); c.move_to(-40,-L*.5); c.curve_to(110,-L*.3,110,L*.3,-40,L*.5); c.stroke(); c.set_line_width(4); c.move_to(-40,-L*.5); c.line_to(-40,L*.5); c.stroke()
        flame(c,-40,-L*.5,50,20,-.6,-.4)
    if k=='trident':
        c.rectangle(-6,-L*.6,12,L); c.fill(); flame(c,0,-L*.58,130,26,0,0); flame(c,-26,-L*.58,105,20,-.12,.15); flame(c,26,-L*.58,105,20,.12,-.15); c.rectangle(-38,-L*.6,76,14); c.fill()
    c.restore()
def yaksha(k='spear',pose=0):
    W,H=900,1150; ox,oy=430,700; s,c=surf(W,H); c.set_source_rgba(1,1,1,1); c.translate(ox,oy)
    kn=[(160,20),(175,-30),(130,40),(96,140)][pose]; ft=[(150,300),(190,250),(190,300),(96,300)][pose]
    bk=[(-160,40),(-150,60),(-175,20),(-86,140)][pose]; bf=[(-190,300),(-210,300),(-160,300),(-96,300)][pose]
    limb(c,(-20,0),bk,64,44); limb(c,bk,bf,44,24); limb(c,(20,0),kn,66,46); limb(c,kn,ft,46,24)
    for f in(ft,bf): crv(c,[(f[0]-30,f[1]-14),(f[0]+10,f[1]-18),(f[0]+70,f[1]+4),(f[0]+112,f[1]-22),(f[0]+96,f[1]+26),(f[0]-34,f[1]+28)]); c.fill()
    crv(c,[(-62,20),(-58,-90),(-92,-190),(-60,-232),(20,-246),(92,-226),(100,-170),(62,-80),(70,20),(0,50)]); c.fill()
    for i,(x,a,L) in enumerate(((-66,-2.2,190),(-58,-2.55,160),(66,2.3,170),(50,2.6,150),(0,pi,190),(26,2.95,150),(-28,-2.95,150))): flame(c,x*.8,0,L,54,a,.35 if x<0 else -.35)
    flame(c,-84,-205,120,48,-.95,-.3); flame(c,92,-205,110,44,.85,.3)
    hd=[(236,-300),(200,-330),(260,-200),(176,40)][pose]; el=[(176,-150),(180,-190),(190,-120),(160,-90)][pose]
    weapon(c,k,hd[0],hd[1],[.12,-.35,.3,2.55][pose])
    limb(c,(76,-196),el,38,30); limb(c,el,hd,30,20); c.new_path(); c.arc(hd[0],hd[1],27,0,2*pi); c.fill()
    e2=[(-190,-120),(-180,-240),(-190,-110),(-150,-90)][pose]; h2=[(-104,-28),(-230,-350),(-96,-30),(-150,30)][pose]
    limb(c,(-74,-196),e2,38,29); limb(c,e2,h2,29,19); c.new_path(); c.arc(h2[0],h2[1],24,0,2*pi); c.fill()
    limb(c,(8,-240),(20,-280),40,40); yak_head(c,22,-330,1.05)
    m=arr(s)[...,3]; s,c=surf(W,H); c.set_source_rgba(1,1,1,1); c.translate(ox,oy); yak_face(c,22,-330,1.05)
    c.set_line_width(5)
    for q,r in((el,36),(e2,36)): c.new_path(); c.arc(q[0],q[1],r*.45,0,2*pi); c.stroke()
    c.move_to(-64,-6); c.curve_to(-20,12,20,12,68,-6); c.stroke(); c.move_to(-64,10); c.curve_to(-20,28,20,28,68,10); c.stroke()
    return leather(m,lines=arr(s)[...,3])
def mara():
    """ten-armed Mara riding the war elephant, facing right"""
    W,H=2100,2100; s,c=surf(W,H); L,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(1000,1400)
    # elephant
    crv(c,[(-520,60),(-500,-120),(-380,-220),(-150,-240),(100,-220),(260,-260),(400,-330),(520,-320),(610,-230),(640,-110),(668,20),(700,170),(716,300),(690,420),(720,480),(790,470),(800,500),(740,560),(650,540),(604,440),(606,300),(580,170),(540,90),(470,120),(400,150),(300,230),(100,260),(-200,250),(-420,220)]); c.fill()
    for x,k in((-400,-20),(-230,14),(170,-14),(330,26)):
        limb(c,(x,120),(x+k,560),96,66); c.rectangle(x+k-74,540,148,70); c.fill()
    flame(c,-500,-60,360,40,pi+.35,-.2)
    for a,l in((1.75,330),(1.95,290)): flame(c,590,70,l,74,a,-.45)
    crv(c2,[(300,-250),(200,-190),(170,-40),(220,90),(300,130),(370,60),(420,-60),(420,-200)]); c2.set_line_width(9); c2.stroke()
    crv(c2,[(300,-215),(226,-160),(206,-40),(246,56),(296,84),(346,30),(386,-70),(384,-180)]); c2.set_line_width(4); c2.stroke()
    c2.new_path(); c2.arc(520,-140,17,0,2*pi); c2.fill(); c2.set_line_width(5); c2.move_to(480,-170); c2.curve_to(505,-190,540,-185,562,-162); c2.stroke()
    for i in range(9): c2.move_to(628+i*7,30+i*44); c2.curve_to(650+i*6,44+i*44,670+i*5,42+i*44,684+i*4,24+i*44); c2.stroke()
    crown(c,470,-310,150,.9)
    # howdah cloth
    crv(c2,[(-260,-232),(120,-222),(150,80),(-60,150),(-290,80)]); c2.set_line_width(10); c2.stroke()
    crv(c2,[(-232,-205),(94,-196),(118,62),(-62,122),(-258,62)]); c2.set_line_width(4); c2.stroke()
    # Mara
    X,Y=-60,-250
    c.save(); c2.save(); c.translate(X,Y); c2.translate(X,Y)
    limb(c,(0,0),(190,60),84,56); limb(c,(190,60),(170,230),54,30); limb(c,(0,0),(-190,50),84,56)
    crv(c,[(-90,40),(-84,-120),(-150,-270),(-90,-330),(0,-346),(100,-330),(154,-270),(88,-120),(96,40)]); c.fill()
    ws=['mace','sword','spear','trident','bow']
    for sd in(-1,1):
        for i in range(5):
            a=-1.42+i*.5; p=(sd*(96+6*i),-290+i*22); r1=205; r2=200
            e=(p[0]+sd*cos(a+.38)*r1,p[1]+sin(a+.38)*r1); h=(e[0]+sd*cos(a-.12)*r2,e[1]+sin(a-.12)*r2)
            limb(c,p,e,42,31); limb(c,e,h,31,20); c.new_path(); c.arc(h[0],h[1],28,0,2*pi); c.fill()
            weapon(c,ws[(i+(sd>0)*2)%5],h[0],h[1],sd*(a+1.5)*.62,470)
            c2.new_path(); c2.set_line_width(5); c2.arc(e[0],e[1],15,0,2*pi); c2.stroke()
    flame(c,-140,-290,190,66,-1.1,-.3); flame(c,140,-290,190,66,1.1,.3)
    limb(c,(0,-340),(10,-390),56,54); yak_head(c,6,-460,1.5); yak_face(c2,6,-460,1.5)
    for y in(-20,4): c2.set_line_width(6); c2.move_to(-88,y); c2.curve_to(-30,y+22,30,y+22,92,y); c2.stroke()
    crv(c2,[(-110,-300),(-50,-220),(0,-200),(50,-220),(110,-300)],False); c2.stroke()
    c.restore(); c2.restore()
    return leather(arr(s)[...,3],lines=arr(L)[...,3],sc=1.15)
# ---------- small things ----------
def arrow():
    s,c=surf(300,44); c.set_source_rgb(.08,.05,.03); c.rectangle(20,19,230,6); c.fill()
    c.set_source_rgb(1,.72,.3); c.move_to(296,22); c.line_to(244,8); c.line_to(256,22); c.line_to(244,36); c.close_path(); c.fill()
    for i in range(4): c.move_to(12+i*13,22); c.line_to(2+i*13,6); c.line_to(12+i*13,6); c.line_to(24+i*13,22); c.line_to(12+i*13,38); c.line_to(2+i*13,38); c.close_path(); c.fill()
    c.set_source_rgba(1,.7,.3,.8); c.rectangle(60,20.5,185,2); c.fill(); return arr(s)
def flower(kind=0):
    s,c=surf(160,160); c.translate(80,80)
    cols=[((1,.93,.78),(1,.62,.22)),((1,.66,.62),(.86,.16,.2)),((1,.86,.42),(.92,.45,.08))][kind]
    for ring,(n,L,w) in enumerate(((8,72,34),(8,54,28),(6,34,20))):
        for i in range(n):
            c.save(); c.rotate(2*pi*i/n+ring*.39); g=C.LinearGradient(0,0,0,-L); g.add_color_stop_rgb(0,*cols[1]); g.add_color_stop_rgb(1,*cols[0]); c.set_source(g)
            c.move_to(0,0); c.curve_to(-w,-L*.4,-w*.5,-L*.8,0,-L); c.curve_to(w*.5,-L*.8,w,-L*.4,0,0); c.fill_preserve(); c.set_source_rgba(.35,.1,.02,.6); c.set_line_width(1.6); c.stroke(); c.restore()
    c.new_path(); c.arc(0,0,10,0,2*pi); c.set_source_rgb(1,.8,.25); c.fill(); return arr(s)
def wave(W=2400,H=900,seed=0,dark=(.02,.10,.13),lite=(1,.76,.34),p=300):
    """ลายน้ำ: rows of curling Thai waves (tiles horizontally at W)"""
    s,c=surf(W,H); R=random.Random(seed); n=W//p
    def crest(x,y,k):
        c.save(); c.translate(x,y); c.scale(k,k)
        c.move_to(-190,260); c.curve_to(-130,120,-90,0,20,-60); c.curve_to(110,-104,190,-50,176,22); c.curve_to(166,72,100,76,92,34); c.curve_to(88,8,118,2,126,20); c.curve_to(110,-26,44,0,48,60); c.curve_to(54,150,150,200,250,260)
        g=C.LinearGradient(0,-80,0,260); g.add_color_stop_rgb(0,dark[0]*3+.05,dark[1]*3,dark[2]*3); g.add_color_stop_rgb(1,*dark); c.set_source(g); c.fill_preserve()
        c.set_source_rgb(*lite); c.set_line_width(7); c.stroke(); c.set_line_width(3)
        for i in range(1,6):
            c.set_source_rgba(*lite,.85-i*.12); o=i*17; c.move_to(-190+o*1.9,260); c.curve_to(-120+o*1.3,130,-80+o,14+o*.5,20+o*.35,-60+o*1.05); c.curve_to(34+o*.2,-64+o,44,-60+o*1.1,60-o*.1,-66+o*1.15); c.stroke()
        c.restore()
    c.rectangle(0,240,W,H); c.set_source_rgb(*dark); c.fill()
    for r in range(4):
        for i in range(-1,n+2): crest(i*p+(r%2)*p/2,110+r*150,.82+.1*((i%n)%2))
    return arr(s)
def cloud(W,H,seed,col,line):
    s,c=surf(W,H); R=random.Random(seed)
    for i in range(16):
        x=R.uniform(.12,.88)*W; y=H*.53+R.uniform(-.22,.18)*H; r=R.uniform(.1,.2)*H*1.2
        c.new_path(); c.arc(x,y,r,0,2*pi); c.set_source_rgba(*col,1); c.fill_preserve(); c.set_source_rgba(*line,.8); c.set_line_width(3.5); c.stroke()
        c.set_line_width(2.4); c.new_path()
        for k in range(60): a=k/60*4.2*pi+i; q=r*.86*(1-k/62); c.line_to(x+cos(a)*q,y+sin(a)*q)
        c.stroke()
    return arr(s)
