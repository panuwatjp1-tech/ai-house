import art
from art import *
def h_head(c,x,y,s=1):
    crv(c,[(x-46*s,y-30*s),(x-14*s,y-56*s),(x+34*s,y-48*s),(x+50*s,y-16*s),(x+54*s,y-2*s),(x+66*s,y+14*s),(x+54*s,y+22*s),(x+56*s,y+36*s),(x+40*s,y+58*s),(x+4*s,y+60*s),(x-34*s,y+44*s),(x-50*s,y+8*s)]); c.fill()
    crv(c,[(x-60*s,y-18*s),(x-50*s,y-62*s),(x,y-92*s),(x+46*s,y-66*s),(x+60*s,y-22*s)]); c.fill(); limb(c,(x-4*s,y-84*s),(x-6*s,y-116*s),15*s,9*s); flame(c,x-6*s,y-108*s,96*s,32*s,-.1,-.3); flame(c,x-46*s,y-10*s,64*s,26*s,-1.5,-.3)
def h_face(c,x,y,s=1):
    c.set_line_width(4*s); c.move_to(x+16*s,y-8*s); c.curve_to(x+26*s,y-15*s,x+38*s,y-13*s,x+46*s,y-4*s); c.stroke(); c.new_path(); c.arc(x+32*s,y-2*s,5*s,0,2*pi); c.fill()
    c.move_to(x+10*s,y-24*s); c.curve_to(x+24*s,y-34*s,x+40*s,y-30*s,x+50*s,y-20*s); c.stroke(); c.move_to(x+52*s,y+30*s); c.line_to(x+30*s,y+32*s); c.stroke(); c.set_line_width(5*s); c.move_to(x-58*s,y-22*s); c.curve_to(x-20*s,y-32*s,x+20*s,y-34*s,x+58*s,y-26*s); c.stroke()
def warrior(k='sword',pose=0):
    a,b=art.yak_head,art.yak_face; art.yak_head,art.yak_face=h_head,h_face
    try: return art.yaksha(k,pose)
    finally: art.yak_head,art.yak_face=a,b
