from art import *
from art2 import Rel,fillc,sym
from art3 import ln,many
STONE=((26,24,30),(96,92,112),(190,200,225))
def head(p):
    for s in(-1,1): p(fillc([(s*96,208),(s*120,196),(s*128,236),(s*120,300),(s*114,350),(s*98,346),(s*96,280)]),R=10)
    def fl(c):
        for s in(-1,1):
            ln(5.5,(s*14,226),(s*30,200),(s*62,196),(s*86,216))(c); ln(6,(s*22,246),(s*40,262),(s*64,260),(s*80,244))(c); ln(2.5,(s*24,238),(s*42,230),(s*62,230),(s*78,240))(c); ln(3.5,(s*14,226),(s*8,250),(s*10,270),(s*18,284),(s*16,294),(s*6,292),(0,293))(c)
        ln(5,(-34,314),(-20,322),(-8,314),(0,318),(8,314),(20,322),(34,314))(c); ln(3,(-18,328),(-6,334),(6,334),(18,328))(c)
    p(sym([(0,92),(60,104),(96,150),(106,212),(98,280),(66,336),(0,362)]),fl,R=62)
    def curls(c):
        for j in range(12):
            for i in range(-9,10): c.new_path(); c.arc(i*14+(j%2)*7,70+j*12,5,0,2*pi); c.set_line_width(2.6); c.stroke()
    p(sym([(0,70),(58,84),(104,140),(110,206),(88,196),(50,166),(0,160)]),curls,R=30,tone=.85); p(sym([(0,14),(34,30),(56,66),(60,96),(0,104)]),curls,R=26,tone=.9)
    p(lambda c:(c.move_to(-20,30),c.curve_to(-36,-4,-8,-14,0,-36),c.curve_to(8,-14,36,-4,20,30),c.close_path(),c.fill()),R=12,tone=1.15)
def palilai(K=1):
    """พระปางป่าเลไลยก์: seated on a rock, legs down, left hand palm down, right hand palm up. feet at y=1440, head like standing()"""
    r=Rel(1100,1560,550,40,K); p=r.part
    p(fillc([(-420,900),(-300,846),(0,830),(300,846),(430,910),(470,1080),(440,1290),(480,1440),(300,1480),(0,1490),(-310,1480),(-490,1430),(-440,1260),(-476,1070)]),many(ln(5,(-400,1000),(-330,1060),(-350,1150),(-420,1200)),ln(5,(390,960),(330,1040),(380,1130),(430,1160)),ln(4,(-380,1300),(-300,1330),(-280,1400),(-330,1460)),ln(4,(330,1240),(300,1310),(350,1380),(420,1410))),R=70,pal=STONE)
    for s in(-1,1): p(fillc([(s*52,1390),(s*150,1386),(s*176,1430),(s*170,1470),(s*120,1484),(s*56,1476)]),many(*[ln(3,(s*(76+i*19),1482),(s*(76+i*19),1470),(s*(76+i*19),1464),(s*(77+i*19),1456)) for i in range(5)]),R=20)
    # torso
    p(sym([(0,330),(58,345),(66,398),(140,428),(218,450),(256,520),(240,640),(212,760),(214,900),(0,930)]),many(ln(6,(-150,432),(-118,560),(-116,700),(-140,880)),ln(4,(-176,440),(-146,570),(-146,700),(-172,880)),ln(6,(-60,410),(10,520),(110,680),(212,790)),ln(4,(-84,420),(-10,540),(92,708),(206,824)),*[ln(3,(50+i*40,440+i*4),(100+i*34,530+i*22),(160+i*22,600+i*18),(236-i*4,640+i*20)) for i in range(4)],ln(3,(-66,372),(-40,404),(40,404),(66,372)),ln(3,(-68,392),(-40,428),(40,428),(68,392))),R=80)
    # drape between the knees, then legs
    p(sym([(0,890),(230,890),(250,1100),(214,1400),(120,1424),(0,1430)]),many(*[ln(4,(-150+i*10,980+i*52),(-70,1040+i*58),(70,1040+i*58),(150-i*10,980+i*52)) for i in range(6)],ln(5,(-200,1396),(-80,1412),(80,1412),(200,1396))),R=60,tone=.92)
    for s in(-1,1): p(fillc([(s*84,872),(s*190,846),(s*292,880),(s*322,960),(s*296,1080),(s*252,1240),(s*222,1400),(s*150,1414),(s*112,1396),(s*128,1250),(s*132,1080),(s*92,980)]),many(ln(3.5,(s*262,1000),(s*250,1120),(s*220,1250),(s*192,1398)),ln(3.5,(s*222,1010),(s*214,1130),(s*190,1260),(s*164,1404)),ln(4,(s*100,930),(s*160,900),(s*240,910),(s*300,950)),ln(4,(s*116,1386),(s*150,1398),(s*190,1396),(s*222,1386))),R=62)
    # arms
    p(fillc([(186,450),(256,480),(300,590),(330,720),(326,820),(296,900),(250,900),(236,850),(248,780),(222,680),(196,560)]),many(*[ln(4,(200,530+i*54),(240,552+i*54),(284,548+i*54),(312,520+i*54)) for i in range(6)]),R=42)
    p(fillc([(236,860),(300,862),(322,900),(318,966),(296,996),(264,1002),(236,974),(226,910)]),many(*[ln(3,(252+i*19,930),(252+i*19,950),(253+i*18,970),(254+i*17,992)) for i in range(3)]),R=17)
    p(fillc([(-186,450),(-256,480),(-302,590),(-332,720),(-322,830),(-286,886),(-240,870),(-238,800),(-250,730),(-222,650),(-198,540)]),ln(3,(-214,600),(-240,614),(-272,612),(-306,594)),R=42)
    p(fillc([(-318,850),(-262,836),(-212,846),(-168,866),(-120,880),(-124,904),(-190,914),(-250,924),(-306,908)]),many(*[ln(3,(-226+i*4,862+i*13),(-196+i*4,868+i*12),(-166+i*3,874+i*10),(-134,884+i*7)) for i in range(3)]),R=17)
    head(p); return r.o
def elephant(pose=0):
    """wild elephant facing right. 0 trunk hanging, 1 trunk raised in salute, 2 trunk forward carrying"""
    W,H=1700,1500; s,c=surf(W,H); L,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(720,640)
    crv(c,[(-520,60),(-505,-120),(-400,-236),(-180,-276),(80,-246),(230,-262),(350,-340),(480,-340),(580,-250),(622,-120),(630,10),(560,110),(470,140),(400,170),(300,240),(100,270),(-200,260),(-420,230)]); c.fill()
    T={0:[(590,-60),(640,120),(650,300),(610,460),(650,560),(730,550)],1:[(580,-70),(720,40),(800,-60),(800,-240),(750,-380),(800,-480)],2:[(590,-60),(660,110),(760,190),(860,150),(910,60),(890,-20)]}[pose]
    N=60; pts=[]
    from numpy import interp
    ts=np.linspace(0,len(T)-1,N); P=[T[0]]+T+[T[-1]]
    for u in ts:
        i=min(int(u),len(T)-2); f=u-i; a,b,d,e=P[i],P[i+1],P[i+2],P[i+3]
        pts.append(tuple(.5*((2*b[k])+(-a[k]+d[k])*f+(2*a[k]-5*b[k]+4*d[k]-e[k])*f*f+(-a[k]+3*b[k]-3*d[k]+e[k])*f**3) for k in(0,1)))
    w=np.interp(np.arange(N),[0,8,N-1],[92,80,30])
    for i in range(N-1): limb(c,pts[i],pts[i+1],w[i],w[i+1])
    for i in range(8,N-4,4):
        (x,y),(x2,y2)=pts[i],pts[i+1]; a=math.atan2(y2-y,x2-x); q=w[i]*.62; nx,ny=-sin(a),cos(a); c2.set_line_width(5); c2.move_to(x-nx*q,y-ny*q); c2.curve_to(x-nx*q*.3+cos(a)*16,y-ny*q*.3+sin(a)*16,x+nx*q*.3+cos(a)*16,y+ny*q*.3+sin(a)*16,x+nx*q,y+ny*q); c2.stroke()
    for x,k,top in((-390,-14,100),(-210,24,140),(170,-20,140),(330,22,120)):
        limb(c,(x,top),(x+k,600),104,74); crv(c,[(x+k-84,580),(x+k+84,580),(x+k+96,650),(x+k-92,650)]); c.fill()
        for i in range(3): c2.new_path(); c2.arc(x+k-44+i*46,642,17,pi,2*pi); c2.set_line_width(5); c2.stroke()
    limb(c,(-500,-40),(-570,190),24,13); flame(c,-570,170,110,40,pi,.1)
    # tusk drawn as light shape
    def tusk(q): q.move_to(548,60); q.curve_to(600,190,700,230,800,160); q.curve_to(710,190,640,150,604,34); q.close_path()
    tusk(c); c.fill()
    crv(c2,[(300,-262),(196,-210),(150,-60),(186,90),(270,150),(350,80),(404,-50),(414,-200)]); c2.set_line_width(9); c2.stroke()
    crv(c2,[(300,-224),(222,-176),(188,-56),(216,60),(270,104),(326,52),(368,-60),(376,-180)]); c2.set_line_width(4); c2.stroke()
    c2.new_path(); c2.arc(500,-120,17,0,2*pi); c2.fill(); c2.set_line_width(5); c2.move_to(456,-150); c2.curve_to(482,-176,524,-172,546,-146); c2.stroke(); c2.move_to(462,-92); c2.curve_to(490,-80,520,-82,540,-98); c2.stroke()
    o=leather(arr(s)[...,3],lines=arr(L)[...,3],sc=1.15)
    s,c=surf(W,H); c.translate(720,640); tusk(c); g=C.LinearGradient(560,60,800,160); g.add_color_stop_rgb(0,.72,.5,.24); g.add_color_stop_rgb(1,1,.94,.76); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.1,.05,.02); c.set_line_width(4); c.stroke()
    return over(o,arr(s))
def comb(K=1):
    """รวงผึ้ง"""
    s,c=surf(int(420*K),int(420*K)); c.scale(K,K); c.translate(210,70); P=[(-150,0),(-90,-34),(0,-40),(90,-34),(150,0),(160,110),(110,220),(40,300),(-20,306),(-100,230),(-158,110)]
    crv(c,P); g=C.LinearGradient(0,-40,0,300); g.add_color_stop_rgb(0,1,.86,.42); g.add_color_stop_rgb(1,.86,.42,.06); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for j in range(12):
        for i in range(-6,7):
            x=i*34+(j%2)*17; y=-30+j*29; c.new_path(); [c.line_to(x+cos(pi/6+k*pi/3)*17,y+sin(pi/6+k*pi/3)*17) for k in range(6)]; c.close_path(); c.set_source_rgba(.45,.17,.02,.75) if (i*7+j*5)%4 else c.set_source_rgba(1,.93,.6,.9); c.fill_preserve(); c.set_source_rgb(1,.78,.3); c.set_line_width(4); c.stroke()
    c.restore(); crv(c,P); c.set_source_rgb(.3,.12,.02); c.set_line_width(6); c.stroke()
    for x,y in((-20,318),(44,312)): c.move_to(x,y-20); c.curve_to(x-13,y+8,x-9,y+26,x,y+26); c.curve_to(x+9,y+26,x+13,y+8,x,y-20); c.set_source_rgb(1,.72,.2); c.fill()
    return arr(s)
def monkey(hold=True):
    """kneeling monkey facing right, both hands lifting a honeycomb"""
    W,H=1000,1100; s,c=surf(W,H); L,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(400,560)
    c.set_line_width(34); c.move_to(-130,330); c.curve_to(-330,360,-370,120,-270,20); c.curve_to(-210,-40,-150,30,-210,80); c.stroke()
    crv(c,[(-60,-140),(-150,-40),(-190,140),(-170,320),(-40,380),(90,330),(110,160),(90,-20),(50,-140)]); c.fill()
    limb(c,(-60,290),(150,190),92,62); limb(c,(150,190),(110,400),56,34); crv(c,[(70,390),(140,384),(236,404),(240,432),(70,436)]); c.fill()
    limb(c,(40,-90),(180,20),52,36); limb(c,(180,20),(316,-90),35,24); limb(c,(-10,-80),(130,50),50,36); limb(c,(130,50),(290,-50),34,22)
    c.new_path(); c.arc(-14,-250,112,0,2*pi); c.fill(); crv(c,[(20,-310),(110,-290),(166,-236),(170,-190),(120,-160),(30,-160)]); c.fill(); c.new_path(); c.arc(-96,-236,46,0,2*pi); c.fill()
    (c.new_path(),c.arc(-24,-334,46,0,2*pi),c.fill())
    limb(c,(-20,-170),(-10,-100),70,76)
    c2.set_line_width(6); crv(c2,[(6,-312),(80,-306),(112,-262),(156,-226),(154,-192),(100,-174),(30,-180),(0,-240)]); c2.stroke(); c2.new_path(); c2.arc(62,-258,14,0,2*pi); c2.fill(); c2.set_line_width(5); c2.move_to(82,-196); c2.curve_to(104,-190,130,-194,150,-206); c2.stroke(); c2.new_path(); c2.arc(-96,-236,24,0,2*pi); c2.stroke(); c2.new_path(); c2.arc(140,-236,5,0,2*pi); c2.fill()
    o=leather(arr(s)[...,3],lines=arr(L)[...,3],sc=.95)
    if not hold: return o
    b=np.zeros_like(o); q=comb(.86); h,w=q.shape[:2]; X,Y=400+310-w//2,560-90-int(h*.80); b[Y:Y+h,X:X+w]=q; return over(o,b)
def monk(pose=0,edge=(60,170,255)):
    """monk silhouette in robe. 0 standing calm, 1 arguing with raised hand, 2 kneeling joined palms (facing right)"""
    W,H=700,1100; s,c=surf(W,H); L,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(350,60)
    def hd(x,y): c.save(); c.translate(x,y-6); c.scale(45,60); c.new_path(); c.arc(0,0,1,0,2*pi); c.restore(); c.fill(); limb(c,(x,y+30),(x,y+90),30,38); [(c.save(),c.translate(x+k*46,y+6),c.scale(8,17),c.new_path(),c.arc(0,0,1,0,2*pi),c.restore(),c.fill()) for k in(-1,1)]
    if pose<2:
        hd(0,80); crv(c,[(-30,156),(-120,186),(-146,300),(-150,520),(-138,860),(138,860),(150,520),(146,300),(120,186),(30,156)]); c.fill()
        for x in(-50,50): limb(c,(x,840),(x,960),24,20); crv(c,[(x-32,950),(x+32,950),(x+40,990),(x-40,990)]); c.fill()
        if pose: limb(c,(104,226),(220,330),36,28); limb(c,(220,330),(262,170),24,17); limb(c,(262,170),(268,110),12,8); limb(c,(-104,226),(-180,380),36,28); limb(c,(-180,380),(-110,460),24,18)
        else: limb(c,(-104,226),(-150,400),36,30); limb(c,(104,226),(150,400),36,30)
        c2.set_line_width(5); c2.move_to(-60,170); c2.curve_to(0,300,80,420,146,500); c2.stroke()
        for i in range(5): c2.set_line_width(3.5); c2.move_to(-110+i*54,420+i*36); c2.curve_to(-112+i*55,560,-116+i*57,700,-116+i*58,850); c2.stroke()
        c2.set_line_width(5); c2.move_to(-140,800); c2.curve_to(-60,826,60,826,140,800); c2.stroke()
    else:
        hd(20,330); crv(c,[(-10,410),(-110,440),(-160,560),(-200,760),(-250,900),(-240,980),(170,980),(200,900),(120,760),(110,560),(80,430)]); c.fill(); limb(c,(60,480),(120,620),36,28); limb(c,(120,620),(190,500),24,16); limb(c,(190,500),(206,440),14,6)
        c2.set_line_width(5); c2.move_to(-60,430); c2.curve_to(-10,580,60,700,130,770); c2.stroke()
        for i in range(4): c2.set_line_width(3.5); c2.move_to(-120+i*50,640+i*30); c2.curve_to(-130+i*50,760,-160+i*66,860,-190+i*90,960); c2.stroke()
    m=arr(s)[...,3]; l=arr(L)[...,3]; d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5); g=np.clip(np.clip(np.minimum(d-4,7.2-d)+.5,0,1)+l/255.*.8,0,1); a=m/255.; o=np.zeros((H,W,4),np.float32)
    robe=np.zeros((H,W),np.float32); robe[60+165:60+866 if pose<2 else H]=1; robe=robe if pose<2 else np.where(np.arange(H)[:,None]>60+425,1.,0.)*np.ones((H,W),np.float32); robe=cv2.GaussianBlur(robe.astype(np.float32),(0,0),6)
    for k,(dk,rb) in enumerate(((10,12),(8,34),(9,86))): o[...,k]=((dk*(1-robe)+rb*robe)*(1-g)+edge[k]*g)*a
    o[...,3]=a*255; return np.clip(o,0,255).astype(np.uint8)
def city(W=1500,H=700):
    """old Indian city skyline, gold rim"""
    s,c=surf(W,H); R=random.Random(8)
    for layer,(col,n,b) in enumerate((((.20,.07,.09),9,330),((.05,.03,.06),7,470))):
        for i in range(n):
            x=(i+.5)*W/n+R.uniform(-20,20); w=R.uniform(70,105); h=R.uniform(150,300)*(1 if layer else 1.1); y=b
            c.new_path(); c.rectangle(x-w,y-h*.4,2*w,H); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(1,.72,.32,.55+.3*layer); c.set_line_width(3); c.stroke()
            if (i+layer)%2:
                c.move_to(x-w*.7,y-h*.4); c.curve_to(x-w*.9,y-h*.75,x-w*.2,y-h*.85,x,y-h*1.25); c.curve_to(x+w*.2,y-h*.85,x+w*.9,y-h*.75,x+w*.7,y-h*.4); c.close_path()
            else:
                for k in range(3): c.move_to(x-w*(1.1-k*.3),y-h*(.4+k*.22)); c.line_to(x,y-h*(.72+k*.24)); c.line_to(x+w*(1.1-k*.3),y-h*(.4+k*.22)); c.close_path()
            c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(1,.72,.32,.6+.3*layer); c.stroke()
            for k in(-1,0,1): c.new_path(); c.arc(x+k*w*.5,y+20,w*.14,pi,2*pi); c.rectangle(x+k*w*.5-w*.14,y+20,w*.28,46); c.set_source_rgba(1,.74,.32,.85 if layer else .5); c.fill()
    return arr(s)
def bowl():
    s,c=surf(420,320); c.translate(210,60); crv(c,[(-150,0),(-176,70),(-140,180),(-50,226),(50,226),(140,180),(176,70),(150,0)]); g=C.LinearGradient(-170,0,170,0); [g.add_color_stop_rgb(*q) for q in((0,.05,.04,.06),(.35,.34,.26,.2),(.5,.16,.11,.1),(1,.03,.02,.04))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(1,.76,.34); c.set_line_width(6); c.stroke()
    c.save(); c.scale(1,.2); c.new_path(); c.arc(0,0,152,0,2*pi); c.restore(); c.set_source_rgb(.02,.015,.03); c.fill_preserve(); c.set_source_rgb(1,.76,.34); c.stroke(); return arr(s)
def pot():
    s,c=surf(300,320); c.translate(150,50); crv(c,[(-50,0),(-40,40),(-110,100),(-120,180),(-60,244),(60,244),(120,180),(110,100),(40,40),(50,0)]); g=C.LinearGradient(-120,0,120,0); [g.add_color_stop_rgb(*q) for q in((0,.36,.15,.05),(.35,.95,.56,.24),(1,.3,.11,.04))]; c.set_source(g); c.fill_preserve(); c.set_source_rgb(1,.8,.42); c.set_line_width(5); c.stroke()
    for y in(110,130): c.move_to(-108,y); c.curve_to(-40,y+18,40,y+18,108,y); c.set_line_width(3); c.stroke()
    c.save(); c.scale(1,.25); c.new_path(); c.arc(0,0,52,0,2*pi); c.restore(); c.set_source_rgb(.85,.75,.35); c.fill(); return arr(s)
if __name__=='__main__':
    L=[palilai(.8),elephant(0),elephant(1),elephant(2),monkey(),monk(0),monk(1),monk(2),bowl(),pot()]; O=[]
    for q in L:
        k=600/max(q.shape[0],1); q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if q.shape[0]>600 else q; b=np.full((600,q.shape[1],3),(60,90,150),np.uint8); h=q.shape[0]; a=q[...,3:]/255.; b[600-h:]=np.clip(q[...,:3]+b[600-h:]*(1-a),0,255); O.append(b)
    cv2.imwrite('a6.jpg',cv2.vconcat([cv2.copyMakeBorder(r,0,0,0,2600-r.shape[1],cv2.BORDER_CONSTANT) for r in(cv2.hconcat(O[:4]),cv2.hconcat(O[4:]))]))
