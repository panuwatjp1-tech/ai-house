from art import *
from art2 import Rel,fillc,sym,face,HAIR,SILK
PINK=((40,16,96),(150,120,232),(235,230,255)); LEAF=((22,30,8),(70,120,50),(170,220,170))
def ln(w,*P):
    def f(c): c.set_line_width(w); c.move_to(*P[0]); [c.curve_to(*P[i],*P[i+1],*P[i+2]) for i in range(1,len(P),3)]; c.stroke()
    return f
def many(*F): return lambda c:[f(c) for f in F]
def standing(K=1,gaze=False,stop=False):
    """พระปางรำพึง: standing, right hand over left on the chest"""
    r=Rel(900,1900,450,40,K); p=r.part
    for up,y,L in((0,1712,80),(1,1706,84)):
        for i in sorted(range(9),key=lambda i:-abs(i-4)):
            a=pi*(i+.5)/9; x=-cos(a)*300; yy=y+sin(a)*26; ww=86*(.45+.55*sin(a)); s=-1 if up else 1; le=x/300*22
            def f(c,x=x,yy=yy,ww=ww,s=s,le=le): c.move_to(x-ww*.42,yy); c.curve_to(x-ww*.75,yy+s*L*.5,x-ww*.3+le,yy+s*L*.8,x+le,yy+s*L); c.curve_to(x+ww*.3+le,yy+s*L*.8,x+ww*.75,yy+s*L*.5,x+ww*.42,yy); c.close_path(); c.fill()
            p(f,R=14)
    p(lambda c:(c.save(),c.translate(0,1640),c.scale(1,.13),c.arc(0,0,300,0,2*pi),c.restore(),c.fill()),R=18,tone=.8)
    for s in(-1,1): p(fillc([(s*22,1560),(s*108,1560),(s*122,1620),(s*112,1662),(s*24,1662)]),many(*[ln(3,(s*(40+i*17),1662),(s*(40+i*17),1652),(s*(40+i*17),1648),(s*(41+i*17),1640)) for i in range(5)]),R=20)
    # under robe, then outer robe
    p(sym([(0,1330),(196,1330),(206,1480),(196,1590),(0,1604)]),many(*[ln(3.5,(x,1420),(x*1.02,1480),(x*1.03,1540),(x*1.05,1600)) for x in range(-160,170,40)]),R=50,tone=.9)
    p(sym([(0,330),(58,345),(66,398),(140,428),(222,452),(264,540),(262,760),(280,1000),(296,1260),(290,1460),(210,1500),(0,1512)]),many(
        ln(6,(-150,432),(-110,640),(-120,1000),(-150,1490)),ln(4,(-176,440),(-140,660),(-150,1000),(-186,1484)),
        ln(6,(-60,410),(10,520),(120,680),(250,760)),ln(4,(-84,420),(-10,540),(100,710),(252,800)),
        *[ln(3.5,(-40+i*60,1000+i*16),(-20+i*56,1160),(-6+i*52,1320),(0+i*50,1500)) for i in range(5)],
        *[ln(3,(60+i*40,440+i*4),(110+i*34,540+i*24),(170+i*24,620+i*20),(250,660+i*22)) for i in range(4)],
        ln(3,(-66,372),(-40,404),(40,404),(66,372)),ln(3,(-68,392),(-40,428),(40,428),(68,392))),R=95)
    if stop: # ปางห้ามญาติ: right palm raised, left arm down
        p(fillc([(188,450),(258,480),(298,600),(312,760),(316,900),(306,960),(262,962),(252,900),(240,760),(214,640),(200,540)]),many(*[ln(4,(204,530+i*62),(240,555+i*62),(280,550+i*62),(304,522+i*62)) for i in range(6)]),R=42)
        p(fillc([(262,950),(306,950),(314,1000),(304,1070),(290,1092),(272,1086),(262,1030)]),many(*[ln(3,(276+i*11,1020),(276+i*11,1040),(277+i*10,1060),(278+i*9,1080)) for i in range(3)]),R=17)
        p(fillc([(-190,450),(-262,482),(-306,590),(-316,700),(-284,752),(-226,742),(-170,650),(-128,560),(-172,534),(-214,600),(-222,560),(-206,520)]),ln(3,(-212,610),(-236,622),(-268,620),(-308,600)),R=40)
        p(fillc([(-176,560),(-190,510),(-196,440),(-184,410),(-150,400),(-116,410),(-106,450),(-114,520),(-128,566)]),many(ln(3,(-178,470),(-160,480),(-136,480),(-114,468))),R=20)
        for x,y in((-184,322),(-161,300),(-138,304),(-117,330)): p(lambda c,x=x,y=y:limb(c,(x*.98-3,430),(x,y),11.5,8.5),R=10)
        p(lambda c:limb(c,(-112,470),(-84,404),12,8),R=10)
    elif not gaze:
        # arms folded over chest
        for s in(1,-1):
            yo=0 if s<0 else 34
            p(fillc([(s*190,450),(s*262,482),(s*300,590),(s*306,720),(s*262,792),(s*170,776+yo*.3),(s*40,716+yo),(s*-60,672+yo),(s*-52,622+yo),(s*40,644+yo),(s*160,690+yo*.4),(s*210,690),(s*206,600),(s*182,520)]),
              many(*([ln(4,(202,520+i*50),(240,545+i*50),(280,540+i*50),(302,512+i*50)) for i in range(5)] if s>0 else [ln(3,(-206,600),(-230,612),(-262,610),(-296,590))])),R=42)
            q=(-1 if s>0 else 1)
            p(fillc([(q*20,618+yo),(q*70,606+yo),(q*128,588+yo),(q*150,598+yo),(q*140,622+yo),(q*150,634+yo),(q*132,650+yo),(q*122,668+yo),(q*60,684+yo),(q*10,670+yo)]),many(*[ln(3,(q*70,626+i*16+yo),(q*95,620+i*15+yo),(q*118,616+i*14+yo),(q*142,612+i*13+yo)) for i in range(3)]),R=17)
    else: # ปางถวายเนตร: arms lowered, hands crossed in front
        for s in(1,-1):
            p(fillc([(s*188,450),(s*258,480),(s*298,590),(s*306,720),(s*270,830),(s*170,900),(s*60,945),(s*-10,962),(s*-24,922),(s*50,892),(s*150,836),(s*206,760),(s*214,650),(s*200,540)]),
              many(*([ln(4,(204,530+i*52),(240,555+i*52),(280,550+i*52),(302,522+i*52)) for i in range(6)] if s>0 else [ln(3,(-208,620),(-232,632),(-262,630),(-298,610))])),R=42)
            q=-1 if s>0 else 1
            p(fillc([(q*-20,914),(q*40,926),(q*92,958),(q*112,1000),(q*100,1050),(q*74,1062),(q*56,1034),(q*30,1000),(q*-26,966)]),many(*[ln(3,(q*(52+i*17),976-i*4),(q*(66+i*15),1000-i*4),(q*(74+i*12),1026-i*4),(q*(78+i*10),1050-i*6)) for i in range(3)]),R=17)
    # head
    for s in(-1,1): p(fillc([(s*96,208),(s*120,196),(s*128,236),(s*120,300),(s*114,350),(s*98,346),(s*96,280)]),R=10)
    def fl(c):
        for s in(-1,1):
            if gaze: c.new_path(); c.arc(s*52,246,8,0,2*pi); c.fill()
            ln(5.5,(s*14,226),(s*30,200),(s*62,196),(s*86,216))(c); ln(5 if gaze else 6,(s*22,246),(s*40,262),(s*64,260),(s*80,244))(c); ln(4 if gaze else 2.5,(s*24,240 if gaze else 238),(s*42,228 if gaze else 230),(s*62,228 if gaze else 230),(s*78,240))(c); ln(3.5,(s*14,226),(s*8,250),(s*10,270),(s*18,284),(s*16,294),(s*6,292),(0,293))(c)
        ln(5,(-34,314),(-20,322),(-8,314),(0,318),(8,314),(20,322),(34,314))(c); ln(3,(-18,328),(-6,334),(6,334),(18,328))(c)
    p(sym([(0,92),(60,104),(96,150),(106,212),(98,280),(66,336),(0,362)]),fl,R=62)
    def curls(c):
        for j in range(12):
            for i in range(-9,10): c.new_path(); c.arc(i*14+(j%2)*7,70+j*12,5,0,2*pi); c.set_line_width(2.6); c.stroke()
    p(sym([(0,70),(58,84),(104,140),(110,206),(88,196),(50,166),(0,160)]),curls,R=30,tone=.85); p(sym([(0,14),(34,30),(56,66),(60,96),(0,104)]),curls,R=26,tone=.9)
    p(lambda c:(c.move_to(-20,30),c.curve_to(-36,-4,-8,-14,0,-36),c.curve_to(8,-14,36,-4,20,30),c.close_path(),c.fill()),R=12,tone=1.15)
    return r.o
def brahma(K=1):
    """ท้าวสหัมบดีพรหม: four faces, kneeling with joined palms"""
    r=Rel(1000,1560,500,260,K); p=r.part; CR=((50,30,30),(190,170,190),(255,245,250))
    for sd in(-1,1):
        for i,(a,L) in enumerate(((2.4,420),(2.0,360))): p(lambda c,a=a,L=L,sd=sd:flame(c,sd*120,470+i*50,L,70,sd*a,sd*.5),R=16,pal=CR)
    p(sym([(0,740),(120,752),(200,850),(340,960),(410,1080),(400,1190),(260,1220),(0,1226)]),many(*[ln(4,(i*20,770),(i*36,900),(i*50,1040),(i*58,1200)) for i in range(-6,7)],ln(7,(-380,1150),(-140,1200),(140,1200),(380,1150))),R=80,pal=CR)
    for s in(-1,1): # rear arms with lotus and beads
        p(fillc([(s*130,440),(s*200,440),(s*290,430),(s*330,330),(s*372,344),(s*346,470),(s*270,500),(s*170,510)]),R=26); p(lambda c,s=s:(c.arc(s*352,320,24,0,2*pi),c.fill()),R=16)
        for i in range(-2,3): p(lambda c,s=s,i=i:flame(c,s*352+i*10,306,70,34,i*.42,0),R=12,pal=PINK)
    p(sym([(0,340),(50,352),(56,392),(120,424),(176,446),(176,520),(150,600),(116,690),(118,770),(0,800)]),lambda c:[(c.set_line_width(5),c.new_path(),c.arc(0,380,q,.3,pi-.3),c.stroke()) for q in(74,92,110)],R=70)
    for s in(-1,1): p(fillc([(s*130,432),(s*186,450),(s*226,560),(s*214,650),(s*150,672),(s*70,600),(s*16,530),(s*8,490),(s*30,486),(s*90,556),(s*146,600),(s*150,540)]),lambda c,s=s:[ln(5,(s*(146+i*4),506+i*18),(s*170,504+i*18),(s*190,502+i*18),(s*(212+i*4),500+i*18))(c) for i in range(2)],R=28)
    p(sym([(0,392),(14,420),(26,500),(24,560),(0,570)]),ln(4,(0,400),(0,450),(0,500),(0,560)),R=16)
    for s in(-1,1): # side faces in profile
        p(fillc([(s*50,110),(s*120,112),(s*152,160),(s*158,206),(s*178,236),(s*160,250),(s*164,284),(s*146,318),(s*90,330),(s*50,300)]),many(ln(4,(s*112,206),(s*124,196),(s*140,196),(s*152,206)),ln(4.5,(s*116,226),(s*126,234),(s*140,232),(s*150,224)),ln(3.5,(s*132,284),(s*144,286),(s*154,284),(s*162,280))),R=36,tone=.85)
    p(sym([(0,92),(60,104),(94,150),(102,212),(92,280),(58,334),(0,358)]),face,R=58)
    p(lambda c:(crown(c,-88,128,150,1.05),crown(c,88,128,150,1.05)),R=12,tone=.85); p(lambda c:crown(c,0,132,270,1.75),lambda c:[(c.set_line_width(4),c.move_to(-70+i*20,134),c.line_to(-60+i*20,148),c.line_to(-50+i*20,134),c.stroke()) for i in range(7)],R=16)
    return r.o
def lotus(open_=1.,K=1,pal=PINK):
    """side-view lotus, open_ 0 = bud .. 1 = full bloom"""
    r=Rel(700,560,350,470,K); p=r.part
    n=[(-3,.92),(3,.92),(-2,.98),(2,.98),(-1,1.02),(1,1.02),(0,1.05)]
    def pet(a,L,w): 
        def f(c): c.save(); c.rotate(a); c.move_to(-w*.2,0); c.curve_to(-w*1.05,-L*.35,-w*.62,-L*.8,0,-L); c.curve_to(w*.62,-L*.8,w*1.05,-L*.35,w*.2,0); c.close_path(); c.fill(); c.restore()
        def g(c): c.save(); c.rotate(a); [ln(2.5,(x*.15,-L*.08),(x*.9,-L*.35),(x*.6,-L*.65),(x*.08,-L*.9))(c) for x in(-w*.5,0,w*.5)]; c.restore()
        return f,g
    for back in(1,0):
        for i,k in n: a=i*(.06+.36*open_)+(.18*open_*(i>0)-.18*open_*(i<0) if back else 0); f,g=pet(a,(400 if back else 340)*k*(1-.12*open_*abs(i)/3),92 if back else 100); p(f,g,R=34,pal=pal,tone=.8 if back else 1.05)
    return r.o
def pad(K=1):
    r=Rel(620,220,310,110,K); r.part(lambda c:(c.save(),c.scale(1,.3),c.arc(0,0,290,.12,2*pi-.12),c.line_to(0,0),c.close_path(),c.restore(),c.fill()),many(*[ln(3,(0,0),(cos(a)*90,sin(a)*27),(cos(a)*180,sin(a)*54),(cos(a)*270,sin(a)*80)) for a in[i*pi/6+.26 for i in range(12)]]),R=26,pal=LEAF); return r.o
def chakra(n=1000):
    """ธรรมจักร"""
    r=Rel(n,n,n/2,n/2,1); p=r.part
    def ring(a,b): return lambda c:(c.set_fill_rule(C.FILL_RULE_EVEN_ODD),c.new_path(),c.arc(0,0,a,0,2*pi),c.close_path(),c.new_sub_path(),c.arc(0,0,b,0,2*pi),c.close_path(),c.fill())
    for i in range(8):
        a=i*pi/4
        p(lambda c,a=a:(c.save(),c.rotate(a),c.move_to(-15,-90),c.curve_to(-34,-170,-10,-210,-13,-340),c.line_to(13,-340),c.curve_to(10,-210,34,-170,15,-90),c.close_path(),c.fill(),c.restore()),R=14)
        p(lambda c,a=a:(c.save(),c.rotate(a),flame(c,0,-440,54,44,0,0),c.restore()),R=12)
    p(ring(440,330),lambda c:[(c.new_path(),c.arc(cos(i*pi/16)*385,sin(i*pi/16)*385,17,0,2*pi),c.set_line_width(4),c.stroke()) for i in range(32)],R=30)
    p(lambda c:(c.new_path(),c.arc(0,0,108,0,2*pi),c.fill()),lambda c:[(c.new_path(),c.arc(0,0,q,0,2*pi),c.set_line_width(5),c.stroke()) for q in(40,76)],R=40)
    return r.o
def naga(K=1):
    """พญานาค seven heads, hood spread"""
    W,H=1500,1380; s,c=surf(W,H); l,c2=surf(W,H)
    for q in(c,c2): q.set_source_rgba(1,1,1,1); q.translate(750,1230)
    crv(c,[(-190,60),(-230,-200),(-350,-400),(-330,-580),(-180,-690),(0,-720),(180,-690),(330,-580),(350,-400),(230,-200),(190,60)]); c.fill()
    for i in sorted(range(-3,4),key=lambda i:-abs(i)):
        a=i*.42; bx,by=sin(a)*540,-420-cos(a)*500; s_=1.2-.08*abs(i)
        limb(c,(sin(a)*240,-400-cos(a)*220),(bx,by),80,46)
        for q,f in((c,1),(c2,0)):
            q.save(); q.translate(bx,by); q.rotate(a); q.scale(s_,s_)
            if f:
                crv(q,[(-52,30),(-66,-30),(-44,-84),(0,-104),(44,-84),(66,-30),(52,30),(22,62),(0,70),(-22,62)]); q.fill(); flame(q,0,-88,150,52,0,0)
                for sd in(-1,1): flame(q,sd*44,-60,92,34,sd*.62,sd*.4); flame(q,sd*56,-10,70,28,sd*1.15,sd*.4)
            else:
                for sd in(-1,1): q.new_path(); q.arc(sd*26,-32,9,0,2*pi); q.fill(); q.set_line_width(4); q.move_to(sd*10,-46); q.curve_to(sd*22,-58,sd*40,-54,sd*48,-40); q.stroke()
                q.set_line_width(4); q.move_to(-34,16); q.curve_to(-14,34,14,34,34,16); q.stroke()
                for sd in(-1,1): q.move_to(sd*18,24); q.line_to(sd*14,44); q.line_to(sd*8,27); q.close_path(); q.fill()
            q.restore()
    for i in range(7): c2.set_line_width(5); y=-300+i*48; w=300-i*22; c2.move_to(-w*.62,y); c2.curve_to(-w*.2,y+26,w*.2,y+26,w*.62,y); c2.stroke()
    return leather(arr(s)[...,3],lines=arr(l)[...,3],sc=1.1)
def clock():
    s,c=surf(900,900); c.translate(450,450); c.new_path(); c.arc(0,0,420,0,2*pi); c.set_source_rgba(.03,.025,.05,.94); c.fill_preserve(); c.set_source_rgb(1,.76,.34); c.set_line_width(12); c.stroke(); c.new_path(); c.arc(0,0,392,0,2*pi); c.set_line_width(3); c.stroke()
    for i in range(60): c.save(); c.rotate(i*pi/30); c.rectangle(-5 if i%5==0 else -1.5,-376,10 if i%5==0 else 3,54 if i%5==0 else 20); c.fill(); c.restore()
    return arr(s)
