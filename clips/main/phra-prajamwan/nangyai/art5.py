from art import *
def phone():
    s,c=surf(420,760); c.translate(210,380)
    def rr(w,h,r): c.new_path(); c.arc(w-r,-h+r,r,-pi/2,0); c.arc(w-r,h-r,r,0,pi/2); c.arc(-w+r,h-r,r,pi/2,pi); c.arc(-w+r,-h+r,r,pi,1.5*pi); c.close_path()
    rr(190,360,46); c.set_source_rgb(.03,.025,.05); c.fill_preserve(); c.set_source_rgb(1,.76,.34); c.set_line_width(9); c.stroke(); rr(166,322,28); c.set_source_rgb(.10,.07,.16); c.fill_preserve(); c.set_line_width(3); c.set_source_rgba(1,.76,.34,.7); c.stroke()
    c.set_source_rgb(1,.8,.42); c.new_path(); c.arc(0,-140,46,0,2*pi); c.fill(); crv(c,[(-92,14),(-70,-60),(0,-86),(70,-60),(92,14)]); c.fill()
    c.set_source_rgb(.18,.72,.32); c.new_path(); c.arc(0,196,66,0,2*pi); c.fill(); c.set_source_rgb(1,1,1); c.set_line_width(17); c.new_path(); c.arc(0,226,44,1.18*pi,1.82*pi); c.stroke(); limb(c,(-40,206),(-34,222),13,13); limb(c,(40,206),(34,222),13,13)
    return arr(s)
def parched(W=1300,H=900,seed=3):
    """cracked dry riverbed in perspective"""
    s,c=surf(W,H); R=random.Random(seed); c.set_source_rgb(.36,.19,.08); c.rectangle(0,0,W,H); c.fill(); pts=[]
    for j in range(11):
        y=H*(j/10)**1.7; k=.25+1.0*(j/10); row=[]
        for i in range(-8,9): row.append((W/2+(i+R.uniform(-.28,.28)+(j%2)*.5)*170*k,y+R.uniform(-.2,.2)*90*k))
        pts.append(row)
    for j in range(10):
        for i in range(16):
            P=[pts[j][i],pts[j][i+1],pts[j+1][i+1],pts[j+1][i]]; cx=sum(p[0] for p in P)/4; cy=sum(p[1] for p in P)/4; Q=[(cx+(x-cx)*.93,cy+(y-cy)*.9) for x,y in P]; b=R.uniform(.75,1.1)
            c.new_path(); [c.line_to(*q) for q in Q]; c.close_path(); c.set_source_rgb(.56*b,.32*b,.14*b); c.fill_preserve(); c.set_source_rgba(1,.72,.34,.55); c.set_line_width(2.4); c.stroke()
            for q in range(4): a,e=P[q],P[(q+1)%4]; c.set_source_rgb(.09,.04,.03); c.set_line_width(4+5*(j/10)); c.move_to(*a); c.line_to(*e); c.stroke()
    return arr(s)
