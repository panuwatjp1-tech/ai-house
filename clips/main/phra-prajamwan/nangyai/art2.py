from art import *
class Rel:
    def __init__(s,W,H,cx,cy=0,K=1): s.W,s.H,s.cx,s.cy,s.K=int(W*K),int(H*K),cx,cy,K; s.o=np.zeros((s.H,s.W,4),np.uint8)
    def lay(s,f): q,c=surf(s.W,s.H); c.set_source_rgba(1,1,1,1); c.scale(s.K,s.K); c.translate(s.cx,s.cy); f(c); return arr(q)[...,3]
    def part(s,f,lines=None,R=40,tone=1.,pal=None):
        m=s.lay(f); d=s.lay(lines) if lines else None; s.o=over(shadow(s.o,m,int(10*s.K),12*s.K),relief(m,R*s.K,d,tone,K=s.K,pal=pal))
HAIR=((12,8,6),(58,40,34),(170,190,215)); SILK=((60,34,8),(170,130,52),(235,245,220))
def fillc(P): return lambda c:(crv(c,P),c.fill())
def sym(P): return fillc(P+[(-x,y) for x,y in reversed(P) if abs(x)>.01])
def thorani(K=1):
    """แม่พระธรณีบีบมวยผม"""
    r=Rel(1260,1640,590,180,K); p=r.part
    # kneeling skirt
    def sk(c):
        for i in range(-6,7): c.set_line_width(4); c.move_to(i*18,860); c.curve_to(i*34,980,i*52,1120,i*62,1290); c.stroke()
        c.set_line_width(7); c.move_to(-400,1240); c.curve_to(-150,1290,150,1290,400,1240); c.stroke(); c.move_to(-396,1210); c.curve_to(-150,1258,150,1258,396,1210); c.stroke()
    p(sym([(0,830),(118,846),(210,930),(350,1040),(430,1170),(440,1290),(300,1330),(0,1340)]),sk,R=85,pal=SILK)
    p(sym([(0,1300),(300,1296),(500,1330),(560,1390),(480,1440),(0,1450)]),lambda c:[(c.set_line_width(4),c.move_to(-500+i*20,1350+i*18),c.curve_to(-200,1330+i*20,200,1330+i*20,500-i*20,1350+i*18),c.stroke()) for i in range(4)],R=40,tone=.6)
    # hair behind head
    p(fillc([(-20,96),(80,120),(150,220),(190,360),(250,470),(330,560),(352,660),(330,780),(300,900),(262,890),(262,780),(270,690),(220,610),(130,520),(84,400),(70,250)]),lambda c:[(c.set_line_width(4),c.move_to(20+i*13,120+i*10),c.curve_to(100+i*12,300,180+i*16,480,270+i*9,610),c.curve_to(300+i*4,700,290+i*6,800,274+i*5,890),c.stroke()) for i in range(6)],R=34,pal=HAIR)
    tor=[(0,340),(50,352),(56,392),(118,424),(168,446),(170,520),(150,600),(108,690),(100,760),(128,850),(0,880)]
    def tl(c):
        c.set_line_width(5); c.arc(0,372,74,.3,pi-.3); c.stroke(); c.arc(0,388,92,.35,pi-.35); c.stroke()
        for i in range(-4,5): c.new_path(); c.arc(sin(i*.27)*106,398+cos(i*.27)*106-8,6,0,2*pi); c.fill()
        c.set_line_width(6); c.move_to(-152,536); c.curve_to(-60,520,60,520,152,536); c.stroke()
        for i in range(5): c.set_line_width(3); c.move_to(-150+i*6,570+i*26); c.curve_to(-50,590+i*26,50,586+i*24,150-i*6,556+i*24); c.stroke()
        c.set_line_width(8); c.move_to(-104,800); c.curve_to(-40,820,40,820,104,800); c.stroke()
    p(sym(tor),tl,R=70)
    # near arm (viewer left) crosses to the hair, far arm bends down
    p(fillc([(-120,430),(-176,450),(-206,540),(-196,650),(-150,716),(-20,736),(120,740),(236,742),(238,700),(120,690),(0,680),(-110,650),(-136,590),(-130,510)]),lambda c:[(c.set_line_width(5),c.move_to(-206,560+i*16),c.line_to(-128,548+i*16),c.stroke()) for i in range(2)],R=32)
    p(fillc([(120,430),(180,446),(236,520),(330,560),(420,600),(424,644),(380,672),(320,668),(318,636),(350,628),(270,606),(190,570),(140,510)]),lambda c:[(c.set_line_width(5),c.move_to(190+i*14,470+i*6),c.line_to(170+i*14,540+i*6),c.stroke()) for i in range(2)],R=28)
    for y,x in((664,300),(722,246)):
        for i in range(4): p(lambda c,i=i,x=x,y=y:limb(c,(x-6,y-22+i*15),(x+68,y-26+i*16),10,8),R=9)
    for s in(-1,1): p(lambda c,s=s:(c.arc(s*106,246,13,0,2*pi),c.fill(),flame(c,s*106,300,44,22,pi,0)),R=9)
    p(sym([(0,92),(60,104),(94,150),(102,212),(92,280),(58,334),(0,358)]),lambda c:face(c),R=58)
    p(sym([(0,96),(52,104),(98,150),(108,214),(92,206),(70,170),(0,150)]),None,R=20,pal=HAIR)
    def cr(c): crown(c,0,130,190,1.6)
    p(cr,lambda c:[(c.set_line_width(4),c.move_to(-70+i*20,132),c.line_to(-60+i*20,146),c.line_to(-50+i*20,132),c.stroke()) for i in range(7)],R=16)
    return r.o
def face(c):
    for s in(-1,1):
        c.set_line_width(4.5); c.move_to(s*16,226); c.curve_to(s*30,204,s*60,200,s*82,218); c.stroke()
        c.set_line_width(5); c.move_to(s*22,244); c.curve_to(s*38,258,s*60,256,s*76,240); c.stroke()
        c.set_line_width(2.5); c.move_to(s*22,240); c.curve_to(s*40,230,s*60,230,s*76,238); c.stroke()
        c.set_line_width(3); c.move_to(s*12,232); c.curve_to(s*7,254,s*8,268,s*14,280); c.curve_to(s*12,288,s*5,287,0,288); c.stroke()
    c.set_line_width(5); c.move_to(-26,310); c.curve_to(-14,317,-6,310,0,313); c.curve_to(6,310,14,317,26,310); c.stroke(); c.set_line_width(3); c.move_to(-14,323); c.curve_to(-5,328,5,328,14,323); c.stroke()
def deva():
    """เทวดาเหาะ profile, flying right"""
    W,H=1000,860; s,c=surf(W,H); l,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(600,430)
    crv(c,[(-40,-50),(60,-90),(110,-70),(100,0),(20,60),(-60,90),(-110,60)]); c.fill()
    limb(c,(-70,60),(-230,80),58,40); limb(c,(-230,80),(-360,10),38,20); limb(c,(-60,70),(-200,150),56,38); limb(c,(-200,150),(-370,170),36,18)
    crv(c,[(-352,-14),(-400,-40),(-430,-30),(-380,16)]); c.fill(); crv(c,[(-366,150),(-430,160),(-440,180),(-366,190)]); c.fill()
    limb(c,(70,-50),(150,10),28,22); limb(c,(150,10),(200,-70),21,13); limb(c,(196,-66),(212,-130),14,6)
    limb(c,(84,-84),(112,-120),30,28)
    crv(c,[(80,-200),(120,-222),(160,-210),(178,-180),(190,-168),(180,-158),(182,-138),(160,-112),(110,-112),(84,-150)]); c.fill(); c.save(); c.translate(116,-196); c.rotate(.22); crown(c,0,0,170,.86); c.restore()
    flame(c,92,-150,70,24,-1.2,-.3)
    for a,L,x,y in((-1.9,330,-40,-30),(-2.05,280,-60,10),(-1.75,300,20,-70),(-2.3,230,-120,60),(-1.6,250,-150,90)): flame(c,x,y,L,46,a,-.5)
    c2.new_path(); c2.set_line_width(4); c2.move_to(148,-172); c2.curve_to(154,-166,164,-166,170,-172); c2.stroke(); c2.move_to(140,-188); c2.curve_to(150,-196,162,-196,172,-188); c2.stroke(); c2.move_to(180,-140); c2.line_to(164,-136); c2.stroke()
    return leather(arr(s)[...,3],base=(70,52,30),gold=np.array([120,205,255],np.float32),lines=arr(l)[...,3],sc=.9)
def marabust():
    """giant Mara, pointing right"""
    W,H=1700,1700; s,c=surf(W,H); l,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(680,960)
    crv(c,[(-460,760),(-450,420),(-380,250),(-160,170),(150,170),(330,240),(420,400),(400,760)]); c.fill()
    flame(c,-330,280,330,130,-.9,-.3); flame(c,300,260,250,110,.6,.3)
    limb(c,(300,330),(560,470),120,82); limb(c,(560,470),(760,330),80,52)
    crv(c,[(716,340),(740,270),(800,250),(850,262),(956,232),(966,252),(866,302),(850,350),(800,392),(740,390)]); c.fill()
    limb(c,(0,220),(30,120),130,120); yak_head(c,20,-60,3.3); yak_face(c2,20,-60,3.3)
    c2.set_line_width(8)
    for r in(150,190): c2.new_path(); c2.save(); c2.translate(10,170); c2.scale(1.5,1); c2.arc(0,0,r,.35,pi-.35); c2.restore(); c2.stroke()
    for i in range(3): c2.move_to(796+i*6,300+i*26); c2.curve_to(830,290+i*26,850,296+i*24,862,306+i*20); c2.stroke()
    c2.new_path(); c2.arc(560,470,44,0,2*pi); c2.stroke(); c2.new_path(); c2.arc(560,470,26,0,2*pi); c2.stroke()
    return leather(arr(s)[...,3],lines=arr(l)[...,3],sc=1.8)
def man(pose='stand',edge=(70,176,255),fillc_=(.035,.03,.05)):
    """modern man silhouette, thin gold rim"""
    W,H=700,1100; s,c=surf(W,H); c.set_source_rgba(1,1,1,1); c.translate(350,60); L=[]
    def head(x,y):
        crv(c,[(x-46,y-10),(x-40,y-54),(x,y-72),(x+42,y-54),(x+46,y-8),(x+38,y+36),(x+14,y+62),(x-14,y+62),(x-38,y+36)]); c.fill(); flame(c,x-10,y-56,34,40,.7,.3)
        limb(c,(x,y+36),(x,y+90),33,38)
    if pose in('stand','arms'):
        head(0,80); crv(c,[(-30,160),(-112,184),(-124,260),(-104,420),(-98,560),(98,560),(104,420),(124,260),(112,184),(30,160)]); c.fill()
        limb(c,(-52,550),(-58,760),52,38); limb(c,(-58,760),(-60,960),37,25); limb(c,(52,550),(58,760),52,38); limb(c,(58,760),(62,960),37,25)
        for x in(-66,68): crv(c,[(x-30,950),(x+28,950),(x+36,990),(x-38,990)]); c.fill()
        if pose=='stand': 
            for k in(-1,1): limb(c,(k*110,214),(k*138,380),30,24); limb(c,(k*138,380),(k*120,540),23,17); c.new_path(); c.arc(k*118,556,20,0,2*pi); c.fill()
        else: # arms crossed
            for k in(-1,1): limb(c,(k*110,214),(k*140,360),30,26); limb(c,(k*140,360),(-k*40,340),25,20)
    if pose=='sit': # side view, knees up, looking down
        head(-30,250); crv(c,[(-60,330),(-120,370),(-150,500),(-146,680),(-20,700),(20,560),(26,420),(-4,340)]); c.fill()
        limb(c,(-80,660),(130,520),60,42); limb(c,(130,520),(170,730),40,26); crv(c,[(146,716),(200,716),(246,744),(150,752)]); c.fill()
        limb(c,(-20,390),(60,540),30,24); limb(c,(60,540),(168,560),22,15)
    if pose=='lotus':
        head(0,250); crv(c,[(-30,330),(-112,354),(-126,440),(-104,600),(-110,690),(110,690),(104,600),(126,440),(112,354),(30,330)]); c.fill()
        for k in(-1,1): limb(c,(k*70,690),(k*250,720),52,40); limb(c,(k*250,720),(-k*20,752),38,26); limb(c,(k*110,386),(k*156,560),30,24); limb(c,(k*156,560),(k*200,690),22,15)
    m=arr(s)[...,3]; d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); g=np.clip(np.minimum(d-4,7.2-d)+.5,0,1)+.35*np.clip(np.minimum(d-12,13.5-d)+.5,0,1)
    sh=np.clip(1-d/34,0,1)**2*.3; a=m/255.; o=np.zeros((H,W,4),np.float32)
    for k in range(3): o[...,k]=np.clip(fillc_[2-k]*255+edge[k]*(g+sh),0,255)*a
    o[...,3]=m; return o.astype(np.uint8)
def wheel(n=1100,active=None):
    """วงล้อทักษา 8 ช่อง"""
    s,c=surf(n,n); c.translate(n/2,n/2); g=lambda a:c.set_source_rgba(1,.76,.34,a)
    c.new_path(); c.arc(0,0,500,0,2*pi); c.set_source_rgba(.03,.02,.05,.93); c.fill()
    for i in range(8):
        a=i*pi/4-pi/2; c.new_path(); c.move_to(0,0); c.arc(0,0,440,a-pi/8,a+pi/8); c.close_path(); c.set_source_rgba(*((.17,.06,.05,1) if i%2 else (.08,.06,.14,1))); c.fill_preserve(); g(.9); c.set_line_width(3); c.stroke()
        c.save(); c.rotate(i*pi/4); g(.75); c.set_line_width(2.5)
        for k in(0,1): c.move_to(-60+k*14,-178+k*12); c.curve_to(-96+k*18,-300,-50+k*10,-400+k*14,0,-424+k*22); c.curve_to(50-k*10,-400+k*14,96-k*18,-300,60-k*14,-178+k*12); c.stroke()
        c.restore()
    for r,w in((500,7),(486,2.5),(446,5),(170,5),(158,2)): c.new_path(); c.arc(0,0,r,0,2*pi); g(1); c.set_line_width(w); c.stroke()
    for i in range(72): c.new_path(); c.arc(cos(i*pi/36)*467,sin(i*pi/36)*467,4.4 if i%9 else 9,0,2*pi); g(1); c.fill()
    c.new_path(); c.arc(0,0,156,0,2*pi); c.set_source_rgb(.12,.05,.02); c.fill()
    for i in range(16): c.save(); c.rotate(i*pi/8); g(1); flame(c,0,-70,72 if i%2 else 54,26,0,0); c.restore()
    c.new_path(); c.arc(0,0,58,0,2*pi); g(1); c.fill()
    return arr(s)
def shirt(col,line=(1,.76,.34)):
    s,c=surf(520,560); c.translate(260,40)
    crv(c,[(-60,10),(-130,40),(-230,150),(-176,216),(-128,176),(-134,470),(134,470),(128,176),(176,216),(230,150),(130,40),(60,10),(30,46),(0,56),(-30,46)],t=.3); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*line); c.set_line_width(7); c.stroke()
    c.set_line_width(4); c.move_to(0,58); c.line_to(0,466); c.stroke(); c.move_to(-58,14); c.line_to(-22,92); c.line_to(0,58); c.line_to(22,92); c.line_to(58,14); c.stroke()
    for i in range(5): c.new_path(); c.arc(12,120+i*76,5,0,2*pi); c.fill()
    return arr(s)
def crack(seed=1,n=1200):
    s,c=surf(n,900); R=random.Random(seed); c.set_source_rgba(1,.8,.4,1)
    def go(x,y,a,L,w):
        while L>0 and w>.8:
            x2=x+cos(a)*34; y2=y+sin(a)*34*.55; c.set_line_width(w); c.move_to(x,y); c.line_to(x2,y2); c.stroke(); x,y=x2,y2; a+=R.uniform(-.5,.5); w*=.95; L-=34
            if R.random()<.17: go(x,y,a+R.choice((-1,1))*R.uniform(.5,1),L*.6,w*.7)
    for i in range(11): go(n/2,200,i*2*pi/11+R.uniform(-.2,.2),620,17)
    return arr(s)
def arch():
    """ซุ้มเรือนแก้ว frame"""
    s,c=surf(1000,1300); c.translate(500,60); c.set_source_rgb(1,.78,.36)
    def path(k): c.new_path(); c.move_to(-400+k,1180); c.line_to(-400+k,560); c.curve_to(-400+k,330,-250+k*.7,250,-140+k*.4,170+k*.6); c.curve_to(-60,110+k,-20,60+k,0,0+k*1.7); c.curve_to(20,60+k,60,110+k,140-k*.4,170+k*.6); c.curve_to(250-k*.7,250,400-k,330,400-k,560); c.line_to(400-k,1180)
    for k,w in((0,9),(20,3),(52,3),(66,6)): path(k); c.set_line_width(w); c.stroke()
    for y in range(560,1180,44):
        for sd in(-1,1): c.new_path(); c.arc(sd*364,y,7,0,2*pi); c.fill(); flame(c,sd*400,y+20,66,30,sd*.9,-sd*.4)
    for t in range(9):
        u=t/8; x=400*(1-u)**.8; y=540-470*u**1.05
        for sd in(-1,1): flame(c,sd*(x+4),y,96,36,sd*(.75-.5*u),-sd*.4)
    flame(c,0,14,74,40,0,0); return arr(s)
def thep(K=.62):
    """เทพพนมเหาะ: praying deva, gown trailing"""
    r=Rel(900,1500,450,240,K); p=r.part; PK=((40,20,70),(120,90,215),(225,215,255))
    for sd in(-1,1):
        for i,(a,L) in enumerate(((2.5,520),(2.15,420),(1.75,330))): p(lambda c,a=a,L=L,sd=sd:flame(c,sd*110,450+i*40,L*.8,70,sd*a,sd*.5),R=16,pal=PK,tone=1.1)
    p(fillc([(-112,740),(112,740),(170,880),(150,1020),(60,1130),(-40,1210),(-150,1240),(-90,1160),(-110,1060),(-170,900)]),lambda c:[(c.set_line_width(4),c.move_to(-80+i*32,770),c.curve_to(-110+i*44,900,-90+i*34,1040,-80+i*10,1180),c.stroke()) for i in range(6)],R=60,pal=SILK)
    p(sym([(0,340),(50,352),(56,392),(120,424),(176,446),(176,520),(150,600),(112,690),(112,760),(0,790)]),lambda c:[(c.set_line_width(5),c.new_path(),c.arc(0,380,q,.3,pi-.3),c.stroke()) for q in(74,92,110)],R=70)
    for s in(-1,1): p(fillc([(s*130,432),(s*186,450),(s*226,560),(s*214,650),(s*150,672),(s*70,600),(s*16,530),(s*8,490),(s*30,486),(s*90,556),(s*146,600),(s*150,540)]),lambda c,s=s:[(c.set_line_width(5),c.move_to(s*(146+i*4),506+i*18),c.line_to(s*(212+i*4),500+i*18),c.stroke()) for i in range(2)],R=28)
    p(sym([(0,392),(14,420),(26,500),(24,560),(0,570)]),lambda c:(c.set_line_width(4),c.move_to(0,400),c.line_to(0,560),c.stroke()),R=16)
    for s in(-1,1): p(lambda c,s=s:(c.new_path(),c.arc(s*106,246,13,0,2*pi),c.fill(),flame(c,s*106,300,44,22,pi,0),flame(c,s*108,200,90,40,s*.5,s*.3)),R=9)
    p(sym([(0,92),(60,104),(94,150),(102,212),(92,280),(58,334),(0,358)]),face,R=58)
    p(lambda c:crown(c,0,136,250,1.7),lambda c:[(c.set_line_width(4),c.move_to(-70+i*20,138),c.line_to(-60+i*20,152),c.line_to(-50+i*20,138),c.stroke()) for i in range(7)],R=16)
    return r.o
