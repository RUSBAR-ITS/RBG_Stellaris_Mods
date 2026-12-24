"""Compact Outliner. Original glyphs on a 40-unit design grid."""
from math import cos, sin, pi, sqrt, atan2, asin
from PIL import Image, ImageDraw

WHITE = '#f9fafb'
DARK = '#091923'
TEAL = '#55dbc5'
GREEN = '#13eb76'
BLUE = '#589fe7'
RED = '#d0383d'
GOLD = '#e8a447'
MINT = '#9ce8e0'
DULL = '#39605f'
PALE = '#a0b7bc'
FOAM = '#51bbb2'
CLEAR = (0, 0, 0, 0)
S = 6


def shade(c, k):
    return tuple(min(255, round(int(c[i:i+2], 16) * k)) for i in (1, 3, 5))


def polar(x, y, r, n, a=0):
    return [(x+r*sin(i*2*pi/n+a), y-r*cos(i*2*pi/n+a)) for i in range(n)]


class Pen:
    def __init__(self, w=40, h=40):
        self.image = Image.new('RGBA', (S*w, S*h))
        self.draw = ImageDraw.Draw(self.image)

    def poly(self, pts, c, edge=None, thick=1.6):
        self.draw.polygon([(round(x*S), round(y*S)) for x,y in pts], c)
        if edge:
            self.line(pts+[pts[0]], edge, thick)

    def line(self, pts, c, w=2.5):
        self.draw.line([(round(x*S), round(y*S)) for x,y in pts], c, round(w*S), joint='curve')

    def box(self, x,y,u,v,c,edge=None,w=1.5,r=0):
        self.draw.rounded_rectangle((x*S,y*S,u*S-1,v*S-1), round(r*S), c, edge, round(w*S))

    def dot(self, x,y,r,c,edge=None,w=1.6):
        self.draw.ellipse(((x-r)*S,(y-r)*S,(x+r)*S-1,(y+r)*S-1),c,edge,round(w*S))

    def gear(self,x,y,r,c):
        self.poly([(x+sin(i*pi/16)*r*f,y-cos(i*pi/16)*r*f)
                   for i in range(32) for f in [(1,1,.78,.78)[i%4]]],c)
        self.dot(x,y,r*.42,DARK,shade(c,.6),1)

    def star(self,x,y,r,c,n=5):
        self.poly([(x+sin(i*pi/n)*r*f,y-cos(i*pi/n)*r*f)
                   for i in range(n*2) for f in [.49 if i%2 else 1]],c)


    def ship(self,x,y,r,c,angle=0):
        def turn(points):
            return [(x+r*(a*cos(angle)-b*sin(angle)),y+r*(a*sin(angle)+b*cos(angle))) for a,b in points]
        # Broad swept wings and a shaded centre hull. Leave the engine notch visible at 24 px.
        rim = max(1.6, r*.155)
        self.poly(turn([(-.065,-1),(.065,-1),(.33,.07),(.76,.64),(.69,.75),(.26,.72),
                        (.12,.91),(-.11,.91),(-.29,.72),(-.71,.75),(-.77,.64),(-.33,.07)]),
                  shade(c,.34),c,rim)
        self.poly(turn([(0,-.78),(-.25,.15),(-.59,.58),(-.09,.45)]),shade(c,.50))
        self.poly(turn([(0,-.78),(.05,.54),(.56,.58),(.29,.2)]),shade(c,.26))
        self.line(turn([(-.61,.49),(-.31,.10),(-.055,-.93)]),shade(c,1.4),.85)
        self.line(turn([(-.16,.72),(0,.80),(.16,.72)]),shade(c,1.35),rim*.8)

    def person(self,x,y,r,c):
        self.dot(x,y-r*.58,r*.34,c)
        self.poly([(x-r*.59,y+r*.07),(x-r*.33,y-r*.16),(x+r*.32,y-r*.16),
                   (x+r*.62,y+r*.07),(x+r*.51,y+r*.41),(x+r*.32,y+r*.31),
                   (x+r*.28,y+r*.97),(x+r*.04,y+r*.97),(x,y+.4*r),
                   (x-.08*r,y+r*.97),(x-r*.31,y+r*.97),(x-r*.33,y+r*.31),
                   (x-r*.51,y+r*.41)],c)

    def shield(self,x,y,r,c):
        self.poly([(x-.68*r,y-.87*r),(x+.68*r,y-.87*r),(x+.75*r,y+.18*r),
                   (x+.42*r,y+.59*r),(x,y+.99*r),(x-.49*r,y+.51*r),(x-.74*r,y+.15*r)],c)
        self.poly([(x-.34*r,y-.53*r),(x+.34*r,y-.53*r),(x+.34*r,y+.1*r),
                   (x,y+.54*r),(x-.34*r,y+.14*r)],DARK)
        self.line([(x,y-.5*r),(x,y+.41*r)],c,2)

    def tool(self,x,y,r,c):
        self.line([(x-r*.8,y+r*.82),(x+r*.52,y-r*.52)],c,r*.33)
        self.dot(x+r*.47,y-r*.47,r*.45,c)
        self.line([(x+r*.45,y-r*.45),(x+r,y-r)],DARK,r*.34)

    def flag(self,x,y,r,c):
        self.line([(x-r*.63,y-r),(x-r*.63,y+r)],c,2.7)
        self.poly([(x-r*.61,y-r*.88),(x-r*.16,y-r*.93),(x+r*.79,y-r*.55),
                   (x+r*.48,y-r*.21),(x-r*.61,y+.1*r)],shade(c,.44),c,2)

    def arrow(self,x,y,r,c):
        points = [(x-r,y+r*.02),(x,y-r),(x+r,y+r*.02),(x+r*.38,y+.02*r),
                  (x+r*.38,y+r),(x-r*.38,y+r),(x-r*.38,y+.02*r)]
        self.poly(points,'#975c26' if c==GOLD else c,c,3.5)

    def planet(self,x,y,r,c):
        self.dot(x,y,r,shade(c,.34),c)
        self.line([(x-.71*r,y-.36*r),(x-.37*r,y-.66*r),(x+.03*r,y-.81*r)],WHITE,1.4)
        self.line([(x-r*1.25,y+r*.13),(x-r*1.34,y+r*.57),(x-r*.48,y+r*.36),
                   (x+r*.7,y-.08*r),(x+r*1.29,y-.49*r),(x+r*1.04,y-.64*r)],c,2)


    def saturn(self,x,y,r):
        bronze = '#b68757'
        rim = '#ecbd88'
        orbit = [(x+1.38*r*cos(j*pi/32),y+r*(.44*sin(j*pi/32)-.43*cos(j*pi/32)))
                 for j in range(65)]
        self.line(orbit[32:],bronze,3)
        self.dot(x,y,r,'#664128',bronze,1.6)
        for j in range(14):
            f=j/14
            self.dot(x-.14*r*f,y-.24*r*f,r*(.85-.052*j),shade(bronze,.88+.032*j))
        self.line(orbit[:33],'#9f754e',4.2)
        self.line(orbit[:33],rim,1.6)
        self.line([(x-r*.78,y-r*.28),(x-r*.47,y-r*.68),(x-.1*r,y-.88*r)],'#ffe1bd',1.25)

    def banner(self,x,y,r,c):
        self.dot(x,y+r*.18,r*.79,'#10222a','#396963',1.7)
        self.poly([(x-.72*r,y),(x-.46*r,y-.42*r),(x-.12*r,y-.49*r),(x+.13*r,y-.15*r),
                   (x-r*.1,y+r*.11),(x+.14*r,y+r*.36),(x+r*.02,y+r*.71),
                   (x-.17*r,y+r*.47),(x-.58*r,y+r*.31)],'#378785')
        self.poly([(x+r*.65,y-.15*r),(x+.31*r,y-.03*r),(x+.16*r,y+.21*r),
                   (x+.35*r,y+.44*r),(x+r*.62,y+.34*r)],'#2f7474')
        self.line([(x-r*.15,y+r*.34),(x-r*.6,y-r*.9)],'#a3b1aa',1.6)
        self.poly([(x-r*.74,y-r*.69),(x+r*.07,y-r),(x+r*.58,y-r*.95),
                   (x+r*.84,y-r*.41),(x+r*.44,y-r*.46),(x-r*.32,y-r*.10)],c,'#492820',1.25)
        self.poly([(x+r*.05,y-r*.93),(x+r*.55,y-r*.91),(x+r*.74,y-r*.55),
                   (x+r*.32,y-r*.52)],shade(c,.73))

    def trade(self,x,y,r,c):
        for k in (0,1):
            cx=x+(k-.5)*r*.92
            self.dot(cx,y+r*.22,r*.43,DARK,c,2)
            self.line([(cx-r*.18,y-r*.36),(cx+r*.18,y-r*.36),(cx,y-r*.2),(cx-r*.18,y-r*.36)],c,2.1)

    def skull(self,x,y,r,c):
        self.dot(x,y-r*.16,r*.84,shade(c,.57),c,2)
        self.box(x-r*.53,y+r*.24,x+r*.53,y+r*.94,c)
        for d in (-1,1):
            self.dot(x+r*d*.37,y-r*.04,r*.24,DARK)
            self.line([(x+r*d*.15,y+r*.67),(x+r*d*.15,y+r)],DARK,1.6)
        self.poly([(x-r*.12,y+r*.42),(x+r*.12,y+r*.42),(x,y+r*.11)],DARK)

    def flame(self,x,y,r,c):
        self.poly([(x,y+r),(x-r*.8,y+r*.45),(x-r*.66,y-r*.44),(x-r*.32,y-r*.02),
                   (x,y-r),(x+r*.48,y-r*.1),(x+r*.76,y-r*.37),(x+r*.77,y+r*.45)],c)
        self.poly([(x,y+r),(x-r*.36,y+r*.53),(x,y-r*.22),(x+r*.37,y+r*.56)],shade(c,.32))

    def fist(self,x,y,r,c):
        self.box(x-r*.57,y-r*.27,x+r*.61,y+r,c,DARK)
        for j in range(4):
            u=x+r*(j-2)*.43
            self.box(u,y-r*(.8 if j in (0,3) else 1),u+.43*r,y+r*.11,c,DARK,1.3,2)
        self.poly([(x-r*.84,y+.35*r),(x-r*.3,y-.22*r),(x+.36*r,y-.19*r),
                   (x+.21*r,y+.12*r),(x-r*.04,y+.2*r),(x-r*.21,y+.5*r)],c,DARK)

    def eye(self,x,y,r,c):
        self.poly([(x-r,y),(x-.51*r,y-r*.46),(x,y-r*.59),(x+.51*r,y-r*.46),(x+r,y),
                   (x+.5*r,y+.46*r),(x,y+.59*r),(x-.5*r,y+.46*r)],shade(c,.18),c,2.4)
        self.dot(x,y,r*.42,c)
        self.dot(x,y,r*.24,DARK)
        self.dot(x-.11*r,y-.1*r,r*.1,WHITE)


def status(p,i):
    c = RED if i in (6,9,11) else GOLD
    bronze = '#94571f' if c==GOLD else '#731f23'
    recess = '#4e2a10' if c==GOLD else '#441520'
    edge = '#ffd985' if c==GOLD else '#ff9281'
    if i==1:
        p.poly([(5,15),(20,4),(35,15),(35,36),(5,36)],bronze,c,3.2)
        p.poly([(1,15),(19,2),(21,2),(39,15),(36,19),(20,8),(4,19)],c)
        p.line([(2,15),(20,2.5),(38,15)],edge,1.15)
        p.box(10,16,19,32,recess,c,1.75,1)
        p.box(22,16,30,25,recess,c,1.75,1)
        p.line([(13,19),(13,29)],'#74401a',1.4)
        p.line([(23,23),(29,23)],edge,.9)
        p.line([(5,35),(35,35)],c,3.2)
    elif i==2:
        p.box(2,2,38,38,c,edge,1.2,2)
        for x in (10,23,36,49,62):
            a,b=max(3,x-37),min(37,x-3)
            p.line([(a,x-a),(b,x-b)],bronze,3.4)
        p.box(2,2,38,38,None,c,2.1,2)
    elif i in (3,5):
        p.arrow(20,20,16.5,c)
        if i==3:
            p.line([(3,36),(37,36)],c,3)
            p.line([(5,35),(35,35)],edge,1)
        else:
            p.line([(7,17),(20,5),(33,17)],edge,1)
    elif i==4:
        p.box(4,10,32,35,bronze,c,3,2)
        p.box(12,4,24,12,None,c,3,2)
        p.box(6,19,16,22,c)
        p.gear(29,26,10,c)
    elif i in (6,7):
        p.box(11,5,29,17,None,c,3.3,2)
        p.box(2,11,38,36,bronze,c,3.5,2)
        p.box(5,14,35,21,shade(c,.72))
        p.line([(3,20),(37,20)],c,3.4)
        p.box(17,18,23,24,c,None,1,1)
        p.line([(4,12),(36,12)],edge,1)
    elif i==8:
        for x,y in [(11,29),(29,29),(20,11)]:
            p.box(x-8,y-7,x+8,y+7,bronze,c,2.5,2)
            p.line([(x-5,y-3),(x+5,y-3)],edge,1.2)
    elif i==9:
        for y,d in ((12,-1),(28,1)):
            p.poly([(20-16*d,y-4),(20+3*d,y-4),(20+3*d,y-10),(20+17*d,y),
                    (20+3*d,y+10),(20+3*d,y+4),(20-16*d,y+4)],bronze,c,2.7)
    elif i==10:
        p.poly([(6,3),(25,3),(33,11),(33,37),(6,37)],bronze,c,3)
        for y in (13,20,27):p.line([(11,y),(24,y)],c,2)
        p.dot(31,21,7,recess,c,2.8)
        p.line([(27,26),(21,33)],c,3.5)
    else:
        p.person(10,23,14,c)
        p.person(28,17,14,c)
        p.line([(2,4),(38,36)],recess,6.7)
        p.line([(2,4),(38,36)],c,3.9)


def station(p,i):
    c = '#08ef72'
    core = '#0e7039'
    def hub(x,y,r,stroke):
        p.poly(polar(x,y,r,6),core,c,stroke)
        p.line([(x-r*.83,y-r*.45),(x,y-r*.94),(x+r*.83,y-r*.45)],'#99f7c1',.85)
        if r>6:
            p.poly([(x-r*.67,y+r*.25),(x,y+r*.66),(x+r*.67,y+r*.25),
                    (x+r*.67,y+r*.41),(x,y+r*.79),(x-r*.67,y+r*.41)],'#104c2c')
    if i<=5:
        if i==2:
            p.line([(4,20),(36,20)],c,3.5)
            for x in (5,35):hub(x,20,3.8,1.6)
        elif i==3:
            pts=[(6,9),(34,9),(34,31),(6,31)]
            for x,y in pts:p.line([(x,y),(20,20)],c,2.8)
            for x in (6,34):p.line([(x,10),(x,30)],c,2.6)
            for x,y in pts:hub(x,y,3.7,1.85)
        elif i in (4,5):
            pts=polar(20,20,16,6,pi/6)
            p.line(pts+pts[:1],c,2.5)
            for x,y in pts:
                p.line([(20,20),(x,y)],c,3)
                hub(x,y,3.25,1.7)
        hub(20,20,16 if i==1 else 9.2,2.6 if i!=2 else 2.1)
        if i==5:
            p.dot(20,20,5,c)
            p.dot(20,20,2.7,core)
    elif i<=9:
        p.dot(20,20,17,core if i==6 else CLEAR,c,2.9)
        if i==6:
            p.poly(polar(20,20,8,5),core,c,2.1)
            for a,b in zip(polar(20,20,16,5),polar(20,20,7,5)):p.line([a,b],c,2.1)
        else:
            p.dot(20,20,7,core,c,2.4)
            for x,y in polar(20,20,15,i-5,pi/2 if i==7 else 0):p.dot(x,y,4,core,c,2)
    elif i<=12:
        p.poly([(4,5),(36,5),(38,10),(35,17),(26,23),(25,35),(20,38),
                (15,35),(14,23),(5,17),(2,10)],core,c,2.3)
        p.line([(5,16),(35,16)],c,2.2)
        p.line([(12,21),(28,21)],c,1.8)
        if i==10:p.line([(4,10),(36,10)],c,2)
        else:
            for j in range(i-9):p.dot(20+(j-(i-10)/2)*11,10,5,core,c,2)
            for x in (3,37):p.line([(x,5),(x,19)],c,2.5)
    elif i<=15:
        n=i-12
        for j in range(n):
            x=20+12*(j-(n-1)/2)
            p.box(x-5,6,x+5,34,DARK,WHITE,1.5,4)
            p.box(x-3,14,x+3,26,WHITE,None,1,1)
            p.box(x-1.6,16,x+1.6,24,DARK)
            for y in (3,9,31,37):p.line([(x-3,y),(x+3,y)],WHITE,1.8)
    else:
        p.box(2,6,38,34,DARK,TEAL,2,3)
        for x,y in [(10,21),(20,14),(30,24)]:
            p.line([(x,10),(x,30)],TEAL,2)
            p.dot(x,y,3,TEAL)


def fleet(p,i):
    c=BLUE
    if i in (1,6,9,11,21,22):c=RED
    if i in (3,8,15):c=GREEN
    if i in (2,7,20,28,29,31):c=TEAL
    if i in (23,30):c='#ffdc48'
    if i in (3,23):
        # Flight path behind the hull, one satellite in the upper-right corner.
        orbit=[]
        for j in range(72):
            a=2*pi*j/71
            orbit.append((19.6+16.3*cos(a)-6.8*sin(a),19.5+15.6*cos(a)+7.1*sin(a)))
        p.line(orbit,c,2.8)
        p.ship(17.2,23,15,c,-.79)
        p.dot(29.4,10.4,7.1,shade(c,.29),c,2.3)
        p.line([(25,7),(28,4.9),(31,5)],shade(c,1.5),1)
    elif i in (4,22):
        p.poly([(16,12),(24,12),(27,33),(24,37),(16,37),(13,33)],shade(c,.26),c,1.7)
        for y in (19,24,29,34):
            a=(y-12)*.14+3
            p.line([(20-a,y),(20+a,y)],c,1.5)
        p.ship(19,8.5,7.9,c,1.57)
    elif i in (2,29,30):
        p.ship(18,12,11,c,1.56)
        if i==29:
            p.poly([(3,8),(9,5),(9,19),(3,16)],shade(c,.3),c,1.9)
        p.poly([(3,25),(25,25),(25,20),(38,29),(25,38),(25,34),(3,34)],GOLD)
    elif i in (5,27):
        p.line([(7,30),(30,7)],BLUE,6.5)
        p.poly([(18,9),(26,1),(38,11),(32,18)],BLUE)
        if i==5:
            for x,y in [(9,18),(16,25),(23,32)]:
                p.line([(x-5,y+4),(x+5,y-4)],BLUE,6)
        else:
            p.poly(polar(11,28,9,6),shade(BLUE,.28),BLUE,3)
            p.line([(7,33),(15,24)],BLUE,2.7)
    elif i==6:
        p.ship(15,18,17,c,-.73)
        for d in (-1,1):p.line([(29+8*d,21),(29-8*d,37)],RED,5)
    elif i in (7,13):
        for x in ([21,32] if i==7 else [8,19]):p.person(x,14 if i==7 else 24,12,GOLD)
        if i==13:
            p.line([(20,32),(30,25),(30,9)],BLUE,3)
            p.dot(30,9,6,shade(c,.3),c,2.3)
        else:p.ship(12,23,15,c)
    elif i in (8,10,14,15):
        p.line([(17,5),(35,25)],GOLD,6)
        if i in (8,10):
            p.dot(18,8,7,GOLD)
            p.line([(13,2),(19,9)],DARK,4.4)
        else:
            p.line([(35,18),(17,3)],GOLD,7)
        p.ship(15,24,14,c,-2.37 if i==8 else -.82 if i in (10,14) else 0)
    elif i==28:
        p.planet(16,15,12,TEAL)
        p.poly([(7,27),(24,27),(24,22),(38,30),(24,38),(24,34),(7,34)],GOLD)
    elif i==31:
        p.poly([(2,35),(10,15),(20,4),(30,15),(38,35),(27,35),(20,22),(13,35)],DULL,TEAL,2)
    else:
        if i in (20,21):
            p.line([(22+13*cos(j*.1),17+12*sin(j*.1)) for j in range(-15,17)],c if i==21 else GOLD,5.5)
            p.poly([(26,1),(16,6),(26,13)],c if i==21 else GOLD)
        if i in (18,19):p.dot(26,13,11,GOLD)
        if i==24:
            for x in [24,32]:p.person(x,11,8,GOLD)
        if i==25:
            p.line([(18,4),(30,14),(36,14)],GOLD,4)
            p.box(23,12,38,19,GOLD)
        if i==26:p.ship(26,12,11,GOLD,1.57)
        p.ship(20 if i in (1,16) else 14,24,14.6,c,-.83 if i in (12,18,26) else 0)
        if i==1:
            for x,y,r in [(9,7,5),(21,8,4),(31,10,3.2)]:
                p.line([(x-r,y-r),(x+r,y-r),(x-r,y+r),(x+r,y+r)],c,2.8)
        elif i==9:
            p.dot(29,9,6,CLEAR,c,3.1)
            p.box(21,10,37,22,c,None,1,2)
            p.dot(29,15,2,shade(c,.28))
        elif i==11:
            p.line([(22,10),(24,5),(28,4),(33,5),(35,9),(34,12),(29,16)],c,4.7)
            p.dot(29,21,2.4,c)
        elif i==12:
            p.dot(30,9,7,shade(c,.42),BLUE,2.5)
            p.line([(26,14),(21,21)],BLUE,3)
            p.line([(30,17),(30,29),(23,34)],GOLD,3)
        elif i in (16,17):
            p.person(20,12,11,GOLD)
            if i==16:p.line([(2,29),(37,29)],BLUE,3)
            else:
                p.dot(33,12,4,None,GOLD,2.2)
                p.line([(31,14),(23,19)],GOLD,2)

def army(p,i):
    c=WHITE
    if i==1:p.shield(20,20,17,c)
    elif i==2:
        for x,y in [(10,8),(30,8),(20,12)]:
            p.poly([(x-3,y),(x+3,y),(x+2,31),(x,37),(x-2,31)],c,DARK,1)
            p.line([(x-6,y+4),(x+6,y+4)],c,2.6)
    elif i==3:p.fist(20,20,18,c)
    elif i==4:
        for x,y in [(10,10),(30,10),(20,5)]:
            p.box(x-4,y+7,x+4,34,c,DARK,1,2)
            p.dot(x,y,4,c)
    elif i==5:
        for y in [4,15,26]:p.poly([(4,y+7),(20,y),(36,y+7),(36,y+14),(20,y+7),(4,y+14)],c)
    elif i==6:
        for d in [-1,1]:
            p.line([(20+13*d*cos(j*pi/16),3+j) for j in range(35)],c,3)
        for y in (4,8,16,20,24,32,36):
            r=10*abs(cos((y-3)*pi/16))
            p.line([(20-r,y),(20+r,y)],c,2)
    elif i==7:
        for x in (12,28):p.person(x,20,16,c)
        for y in (11,17,23,29,35):p.line([(19,y),(39,y)],DARK,2)
    elif i in (8,14):
        p.poly([(4,14),(10,4),(30,4),(36,14),(31,27),(20,37),(9,27)],c)
        for x,d in ((12,1),(28,-1)):
            p.line([(x-4*d,15),(x+4*d,23)],DARK,4)
            if i==14:p.line([(x,26),(x,36)],DARK,2.3)
        if i==14:p.line([(20,5),(20,21)],DARK,2.5)
    elif i==9:
        p.line([(20,3),(20,36)],c,4)
        p.line([(4,6),(8,23),(20,28),(32,23),(36,6)],c,3.5)
        for x in [5,20,35]:p.dot(x,6,4,c)
        p.line([(12,36),(28,36)],c,3)
    elif i in [10,11,12]:
        p.box(5,4,34,30,c,DARK,1,7)
        p.box(9,13,30,20,DARK,None,1,2)
        p.line([(10,16),(20,16)],TEAL,2)
        p.box(11,24,28,36,c,DARK,1,3)
        for x in (14,19,24):p.line([(x,26),(x,34)],DARK,1.6)
        if i==10:p.gear(10,27,10,PALE)
        if i==12:p.shield(29,27,10,TEAL)
    elif i==13:p.skull(20,20,18,c)
    elif i==15:p.flame(20,20,18,c)
    elif i==16:
        p.poly([(3,3),(18,11),(15,3),(32,12),(38,23),(34,37),(16,33),(4,22),(13,24)],c)
        p.dot(26,25,7,DARK)
        p.line([(12,15),(23,23)],DARK,2)
    elif i==17:
        p.flame(20,20,18,c)
        p.star(20,25,9,DARK)


def symbol(p,key,i):
    c=TEAL
    if key in ('building','module'):
        p.poly([(1,16),(20,4),(39,16),(35,18),(35,35),(5,35),(5,18)],WHITE)
        p.box(11,19,18,30,DARK)
        p.box(23,19,29,26,DARK)
        if key=='module':
            p.box(28,6,33,15,WHITE)
            p.box(22,22,30,24,WHITE)
    elif key=='defense':
        p.shield(20,20,17,WHITE)
        p.line([(10,11),(30,11)],DARK,2)

    elif key=='upgrade':p.arrow(20,20,17,WHITE)
    elif key=='yard':
        for y in (3,12):p.poly([(6,y+7),(20,y),(34,y+7),(34,y+14),(20,y+7),(6,y+14)],WHITE)
        p.star(20,29,11,WHITE)

    elif key=='colony':p.flag(19,20,17,WHITE)
    elif key=='hatchery':
        p.poly(polar(20,20,18,6),WHITE)
        p.poly([(11,25),(20,9),(29,25),(26,30),(14,30)],DARK)
        p.line([(14,23),(20,14),(26,23)],TEAL,2)
    elif key=='observation':p.eye(20,20,17,WHITE)
    elif key=='federation':
        p.dot(20,20,14,CLEAR,WHITE,2.7)
        for x,y in polar(20,20,14,7):p.star(x,y,5,WHITE)
        p.star(20,20,8,WHITE)
    elif key=='direction':
        c=[GOLD,'#82ef70',RED,TEAL][i-1]
        if i==1:p.line([(20,2),(20,38)],c,6)
        else:
            for x in [3,19]:p.line([(x,6),(x+14,20),(x,34)],c,5)
    elif key=='support':
        p.dot(11,10,6,'#5d94b7')
        p.box(2,17,20,35,'#356789',None,1,5)
        p.poly([(21,7),(36,8),(32,34),(18,32)],'#c9bd9f',DARK,1.5)
        for y in (13,19,25):
            p.line([(22,y),(31,y+1)],'#675f54',1.3)
        p.line([(19,32),(36,15)],WHITE,2.6)
    elif key=='invasion_check':
        p.dot(20,20,18,shade(GREEN,.18),GREEN)
        p.line([(9,19),(17,28),(31,11)],GREEN,4)
    elif key=='invasion':
        for x,y in ((10,20),(30,20),(20,17)):p.person(x,y,14,RED)
        p.line([(3,35),(37,35)],RED,2.6)
    elif key=='occupied':p.flag(20,20,17,RED)
    elif key=='blockade':p.ship(20,20,18,RED)
    elif key=='revolt':p.fist(20,20,18,RED)
    elif key=='shortage':
        p.poly([(2,34),(20,4),(38,34)],shade(RED,.34),RED,2)
        for d in [-1,1]:p.line([(20-6*d,18),(20+6*d,29)],RED,3)
    elif key=='network':
        p.line([(8,8),(32,32)],c,4)
        for x in (8,20,32):p.poly(polar(x,x,6,6),DARK,GREEN,2)
    elif key=='local':
        for x in (12,28):p.line([(x,3),(x,25),(20,33)],GOLD,4)
        p.line([(11,36),(29,36)],GOLD,2.8)
    elif key=='remote':
        for y,d in [(12,-1),(28,1)]:
            p.line([(20-17*d,y),(20+16*d,y)],TEAL,5)
            p.line([(20+8*d,y-8),(20+16*d,y),(20+8*d,y+8)],TEAL,4)
    elif key=='options':
        p.dot(20,20,19,'#30554e')
        p.gear(20,20,16,TEAL)
        p.dot(20,20,7,'#24433c')
    elif key=='colonies':p.saturn(20,20,13)
    elif key=='backplate':p.dot(20,20,19,(6,24,29,189),DULL,1.8)
    elif key=='fleet_status':
        if i==2:p.arrow(20,20,17,GOLD)
        else:
            p.poly([(14,3),(26,3),(26,14),(37,14),(37,26),(26,26),(26,37),
                    (14,37),(14,26),(3,26),(3,14),(14,14)],'#975c26',GOLD,3.5)
    elif key=='debug':p.skull(20,20,18,[RED,GOLD,'#887eff',GREEN][i-1])
    elif key=='mission':
        if i==1:
            p.dot(20,15,13,DARK,WHITE,3)
            p.dot(20,15,6,WHITE)
            p.line([(20,28),(20,38)],WHITE,4)
        elif i==2:
            for x,y in polar(20,20,14,6):p.dot(x,y,4,WHITE)
            p.gear(20,20,11,WHITE)
        elif i==3:
            p.dot(20,15,13,WHITE)
            for y in (30,35):p.line([(13,y),(27,y)],WHITE,3)
        elif i==4:
            p.dot(20,20,18,WHITE)
            p.poly([(20,2),(20,38),(38,20)],DARK)
        else:
            p.line([(20+cos(j*.2)*j*.26,20+sin(j*.2)*j*.26) for j in range(70)],WHITE,3.5)
    elif key=='war':
        if i==1:
            p.poly(polar(20,20,17,6),DARK,c,2)
            for x,y in polar(20,20,12,4,pi/4):
                p.line([(20,20),(x,y)],c,2)
                p.dot(x,y,3,c)
            p.dot(20,20,5,DARK,c)
        else:
            for x,y in polar(20,20,11,6):p.dot(x,y,7,DARK,c)
            p.eye(20,20,10,c)
    elif key=='war_state':
        if i==1:
            for x in [-1,1]:
                p.line([(20+16*x,4),(20-16*x,36)],WHITE,3.5)
                p.line([(20-17*x,21),(20-4*x,34)],GOLD,3)
        else:p.shield(20,20,17,PALE)

    elif key in ('sector','manage_sector','settings','disconnect'):
        c = [TEAL,'#a5fff6',GOLD][i-1]
        for x,y,r in [(12,16,9),(25,11,10),(21,26,12)]:
            p.poly([(x-r,y),(x-r*.48,y-r*.85),(x+r*.46,y-r*.86),(x+r,y),
                    (x+r*.3,y+r*.77),(x-r*.37,y+r*.77)],shade(c,.3),c,2.35)
            if key in ('manage_sector','settings') and y!=26:
                p.line([(x-3,y),(x+3,y)],c,1.8)
            else:p.dot(x,y,r*.23,shade(c,1.16))
        if key=='disconnect':p.line([(4,34),(36,6)],RED,5)
        if key=='settings':p.gear(29,28,10,'#e07925')
        if key=='manage_sector':
            p.line([(15,26),(27,26)],c,3)
            p.line([(21,20),(21,32)],c,3)

    else:raise KeyError(key)


def control(p,key,i,w,h):
    a,b=w/2,h/2
    c=[TEAL,'#94fff7','#ffab48',PALE][i-1]
    if key in ('regular','critical'):
        p.dot(a,b,20,'#173b34' if key=='regular' else '#8e2c27',TEAL if key=='regular' else RED,2)
    elif key=='radio':
        c=GOLD if i<4 else PALE
        p.dot(a,b,24,'#130f09',shade(c,.64),1.3)
        p.dot(a,b,22,None,c,5)
        p.dot(a,b,17,None,shade(c,.4),1.2)
        if i==2:p.dot(a,b,14,c,'#ffce8d',1.5)
        if i==3:p.dot(a,b,19,None,'#ffcf8e',2)
    elif key in ('next','previous'):
        d=1 if key=='next' else -1
        p.line([(a-7*d,b-15),(a+7*d,b),(a-7*d,b+15)],WHITE,4)
    elif key=='unobserve':
        p.eye(a,b,28,c)
        p.line([(a-28,b+19),(a+28,b-19)],c,4)
    elif key=='tab':
        p.box(1,1,w-1,h-1,(0,0,0,0) if i==1 else (*shade(c,.8),38),(*shade(c,.65),155),1.5,3)
        p.box(4,h-4,w-4,h-2,shade(c,.33 if i==1 else 1))
    elif key in ('start','middle'):
        p.box(0,0,w,h,MINT if w==1 else DULL)
        if w>1:p.line([(1,14),(1,1),(8,1)],TEAL,2)
    else:
        p.box(2,2,w-2,h-2,shade(c,[.13,.23,.36][i-1]),shade(c,.64),1,1)
        p.box(4,4,w-4,h-4,None,shade(c,.32),1,1)
        p.line([(3,5),(3,3),(w-3,3)],shade(c,.82),1)
        p.line([(4,h-4),(w-4,h-4)],shade(c,.53),1)
        if key in ('observer','tabbed'):
            if key=='observer':p.eye(31,b,21,c)
            else:
                p.dot(31,b,17,shade(c,.34),c,1.8)
                p.poly([(17,b-4),(22,b-12),(33,b-13),(31,b-5),(24,b-3),(29,b+1),(24,b+6),(19,b+2)],c)
                p.poly([(43,b-10),(46,b-3),(44,b+4),(36,b+12),(32,b+5),(34,b-3)],c)
            for y in [b-13,b,b+13]:
                p.dot(61,y,2,c)
                p.line([(68,y),(89,y)],c,2.6)
        elif key=='close':
            for d in (1,-1):p.line([(a-18*d,b-18),(a+18*d,b+18)],c,3.4)
        elif key=='reorder':
            for d in [1,-1]:
                p.line([(a-12*d,b-d*3),(a-7*d,b-d*9),(a+9*d,b-d*9)],c,3.8)
                p.poly([(a+2*d,b-15*d),(a+13*d,b-9*d),(a+2*d,b-3*d)],c)
        elif key=='below_last_moved':
            for y in (13,24,35):p.line([(24,y),(39,y)],c,3)
            p.line([(18,12),(11,12),(11,35),(17,35)],c,3)
            p.line([(12,29),(18,35),(12,41)],c,2.5)
        else:
            d=1 if key in ('up','top') else -1
            y=b+(3*d if key in ('top','bottom') else 0)
            p.poly([(a-12,y+d),(a,y-13*d),(a+12,y+d),(a+5,y+d),
                    (a+5,y+13*d),(a-5,y+13*d),(a-5,y+d)],shade(c,.39),c,2.1)
            if key in ('top','bottom'):p.line([(a-12,y-16*d),(a+12,y-16*d)],c,2.6)
# Each tuple is sea, land and highland, in game frame order.
BIOMES = [
    '6d5143 d29e60 ffe2ae', '694940 b17e54 e1c09b', '476666 8b9466 d1d1ac',
    '193864 88835f d6b67d', '175272 5f883e a79f5c', '0b3045 145567 509dac',
    '637992 c0d7e0 f7fafa', '346994 689957 b6b798', '274451 69919a b1c0be',
    '6a3a32 ad6948 d59569', '3c5422 709731 cacc46', '281a29 6c3121 ff652b',
    '505269 778594 e1eff3', '729fbc c5e6f9 f9fdff', '3e617e 8a6961 b38571',
    '38354f 67586a efebe6', '484554 8d8c94 c8c6c6', '5a4237 8c6f55 d9b890',
    '305f82 719f84 fffef2', '44797d bd9654 fff6af', '', '', '491b3e 973261 ed8caa',
    '', '493763 9e7660 f2ab4e', 'cc291e f9621a ffa533', 'ffbb21 ffe673 fff9d2',
    'e16212 fca933 ffe484','1578f9 5cd6ff f1fbff', '', '', '', 'c3da0c effe4c ffffa4'
]


# Desaturated land and water tones. The lighting and air are calculated on the sphere.
def mix(a,b,t):
    f=min(1,max(0,t))
    return tuple(x+(y-x)*f for x,y in zip(a,b))


def globe(p,i):
    sea,land,high = [tuple(bytes.fromhex(c)) for c in BIOMES[i-1].split()]
    star=i in (26,27,28,29,33)
    atmosphere = (93,159,210) if i in (3,4,5,6,7,8,19,20) else land
    # Orthographic sphere with a specular ocean, two layers of terrain and high cloud.
    for y in range(76):
        b=(y-37.5)/38
        for x in range(76):
            a=(x-37.5)/38
            z2=1-a*a-b*b
            if z2<=0:continue
            z=sqrt(z2)
            u,v=atan2(a,z)+i*1.6,asin(b)
            q=u+.093*sin(13*u+9*v)+.056*cos(18*v-7*u)
            t=v+.072*sin(16*u+2*v)+.034*cos(27*u-13*v)
            n=sin(4*q+2*sin(3*t))+cos(6*t-1.7*q)+.47*cos(13*q+14*t)+.29*sin(22*t-19*q)
            fleck=sin(44*u+21*v)*cos(29*v-12*u)+.52*sin(59*q-47*t)
            n+=.21*fleck
            if i==14:n=sin(18*v+1.5*a)+.46*cos(46*v+3*a)+.09*fleck
            if i in (1,2,9,10,13,17):n=.3+.5*n
            if i==6:n-=1
            day=max(0,.67*z-.56*a-.41*b)
            colour=mix(mix(sea,land,.55+1.25*n),high, .9*(n-.73))
            if star:
                colour=mix(colour, (255,255,240), (1-z)**3+.07*fleck)
                light=1.04+.05*n
            else:
                if i in (3,4,5,6,7,8,19,20):
                    cloud=sin(6*q+9*t+1.3*sin(7*q))+cos(20*t-4*q)+.38*fleck
                    cap=(abs(b)-.81)*7+.14*fleck
                    colour=mix(colour,(223,232,237),max(cap,(cloud-.87)*.68))
                    if n<-.2:
                        spec=max(0,z*.928-a*.302-b*.218)**81
                        colour=mix(colour,(234,245,255),spec*.78)
                else:
                    colour=mix(colour,land,.18)
                light=.18+.9*day+.043*fleck
            edge=(1-z)**2
            rgb=mix(tuple(k*light for k in colour),atmosphere,edge*.83)
            p.box(x*.5+1,y*.5+1,x*.5+1.5,y*.5+1.5,
                  tuple(max(0,min(255,round(k))) for k in rgb))
    if i in (15,25):
        for j in range(4):
            x,y=[(8,15),(19,18),(19,30),(29,20)][j]
            c=GOLD if i==25 else TEAL
            p.line([(x-4,y-3),(x,y),(x+5,y-3)],c,.8)
            p.dot(x,y,1.3,c)


def world(p,i):
    if i in (21,22,24):
        if i==21:
            p.line([(10,3),(5,11),(7,22),(18,32),(35,36)],BLUE,5)
            for x,y in [(10,5),(7,15),(13,25),(23,32),(35,36)]:p.dot(x,y,3,WHITE,DULL)
        elif i==22:
            for x,y in polar(20,20,16,6):
                p.line([(20,20),(x,y)],BLUE,3)
                p.dot(x,y,3,WHITE)
            p.dot(20,20,9,DARK,BLUE,2)
        else:
            p.planet(20,14,12,PALE)
            p.poly([(13,20),(28,19),(20,37)],BLUE,WHITE)
    elif i in (30,31,32,34,35):
        if i==32:
            p.dot(20,20,14,DARK,GOLD,2)
            p.line([(2,26),(20,21),(38,13)],WHITE,3)
        else:
            p.dot(20,20,15,'#123766',BLUE,1)
            if i==35:
                p.line([(1,18),(10,17),(29,23),(39,22)],TEAL,4)
            else:
                p.line([(4,36),(36,4)] if i==30 else [(20,2),(20,38)],BLUE,4)
                if i==31:
                    for x,y in [(12,11),(28,29)]:p.dot(x,y,9,None,WHITE,2.4)
                else:p.star(20,20,14,WHITE,4 if i==34 else 6)
    elif i==36:
        for y in [7,28]:
            p.line([(3,y),(10,y+6),(30,y+6),(37,y)],GOLD,3)
            p.dot(20,y+5,5,RED,PALE)
    elif i>=37:
        if i==46:
            p.poly([(15,2),(25,2),(27,20),(34,30),(20,38),(6,30),(13,20)],DULL,TEAL)
        else:
            family,tier=divmod(i-37,3)
            c=['#dbbb99','#92b1bf','#bbbca7'][family]
            accent=['#ffb973','#80d8ff','#c5db79'][family]
            p.poly([(3,36),(10,17),(21,5),(33,3),(38,10),(34,20),(6,38)],'#272a32',DARK,1.5)
            p.poly([(2,34),(10,17),(22,5),(24,12),(14,22)],c,DARK,1.3)
            p.poly([(7,38),(21,20),(32,12),(35,19),(23,29)],shade(c,.7),DARK,1)
            p.line([(4,34),(15,19),(26,10)],shade(c,1.24),1.15)
            p.line([(13,30),(26,17)],accent,1.5)
            p.dot(29,11,7,'#2a2d33',c,2)
            p.dot(29,11,3.2,shade(accent,.7),DARK,1)
            for j in range(tier+1):
                x,y=21-3*j,10+3*j
                p.line([(x-1,y-4),(x+2,y+2),(x+9,y+8)],c,1.5)
                p.line([(x-1,y-4),(x+1,y)],WHITE,.85)
    else:
        globe(p,i)

DESIGNATIONS = (
    'city mine grain energy alloy factory lab scope target capital '
    'flag ring ranch music prisoner bow skull '
    'dig ring_energy ring_leisure ring_trade ring_lab ring_red ring_target ring_alloy ring_factory ring_fuel '
    'stack planet_gear herd industry ring_industry ring_stack ring_food '
    'vortex atom beast band rocket bulb anvil works crown book mill '
    'capital_trade capital_factory capital_alloy capital_triangle explorer'
).split()


def badge(p,k,c):

    if k in ('alloy','stack'):
        if k=='stack':
            for y in [24,19,14]:
                p.poly([(3,y),(20,y-11),(37,y),(20,y+13)],'#556276',DARK,1.8)
                p.poly([(5,y),(20,y-10),(35,y),(20,y+10)],'#bec2c6')
                p.line([(11,y+3),(24,y-6)],'#eff4f5',1.8)
        else:
            badge(p,'industry',c)
            p.poly([(1,26),(11,18),(20,18),(23,27),(12,36),(4,35)],'#a12973',DARK,1.6)
            p.poly([(2,26),(12,18),(19,18),(10,27)],'#d565bc')
            p.poly([(10,27),(20,19),(21,26),(11,34)],'#2a6eaf')
    elif k in ('factory','works','industry','mill'):
        p.poly([(3,35),(3,15),(14,21),(14,13),(26,20),(27,5),(35,5),(36,35)],shade(c,.61),DARK,1.4)
        p.line([(4,33),(4,16),(14,22),(14,15),(26,21)],shade(c,1.1),1.4)
        p.line([(30,6),(30,23)],shade(c,1.2),1.2)
        p.line([(3,35),(35,35)],shade(c,.37),3)
        p.line([(2,10),(10,8),(17,9),(26,4)],c,2.1)
        if k=='factory':
            p.box(1,25,19,36,'#884527',DARK)
            p.box(3,29,18,32,'#cd7840')
            p.dot(10,24,6,'#d97a40',DARK,1.2)
            p.line([(13,22),(11,25),(8,25)],'#763821',1.4)
        if k=='works':p.gear(27,29,9,c)
        if k=='mill':
            p.dot(18,35,11,shade(c,.51),DARK,1.8)
            for q in range(5):p.line([(18,35),(18+10*cos(q*pi/4),35-10*sin(q*pi/4))],c,1.5)
            p.box(3,35,37,40,CLEAR)
    elif k=='fuel':
        p.dot(20,27,10,'#5e6679',DARK,1.5)
        p.flame(20,13,12,'#9dcadb')
        p.line([(9,36),(31,36)],'#b8bdc0',2.6)
    elif k=='lab':
        for x,y in [(4,17),(13,6)]:
            p.box(x,y,x+6,35,'#787a82',DARK,1.4,2)
            p.line([(x+2,y+3),(x+2,33)],'#c7c6cb',1)
        p.dot(29,29,9,'#4b4e55',DARK,1.6)
        p.poly([(22,16),(26,23),(33,18),(35,12),(31,3),(30,12),(27,16),(26,13)],'#79b8da',DARK,1)
        p.box(3,33,37,36,'#7c7f89')
    elif k in ('grain','food'):
        if k=='food':
            p.dot(15,23,12,'#64a937')
            p.dot(26,23,11,'#5f9d2e')
            p.line([(20,13),(24,5),(29,4)],'#c6e27b',3)
            p.line([(11,18),(13,16),(16,15)],'#bdd36d',1.5)
        else:
            for x,y in ((5,5),(17,2),(29,8)):
                p.line([(x+8,37),(x+1,y)],'#805932',2.1)
                for j in range(3):
                    u=x+j*2+2
                    v=y+j*8+8
                    for d in (-1,1):
                        p.poly([(u,v),(u+d*4,v-4),(u+d*5,v-9),(u+d,v-6)],shade(c,.8+.13*d-.08*j))
    elif k=='energy':
        p.poly([(20,2),(34,3),(24,15),(34,15),(10,38),(16,23),(6,23)],c)
    elif k=='red':
        p.poly([(4,12),(12,4),(28,4),(36,12),(20,37)],RED,DARK)
        p.poly([(15,13),(20,6),(25,13),(20,30)],DARK)
    elif k=='target':
        for r in [16,10,4]:p.dot(20,20,r,None,c,2)
        for x,y in polar(20,20,19,4):p.line([(20,20),(x,y)],c,1.8)
    elif k=='leisure':
        p.dot(20,20,17,None,c,3)
        for x in (13,27):p.dot(x,15,2.8,c)
        p.line([(11,23),(16,28),(24,28),(29,23)],c,3)
    elif k=='trade':p.trade(20,20,19,c)
    elif k=='triangle':p.poly([(3,35),(20,4),(37,35)],DARK,c,3)
    else:raise ValueError(k)


def designation(p,i):
    k=DESIGNATIONS[i-1]
    c='#ce9752' if 34<i<=45 or k=='grain' else '#858998'
    if k.startswith(('ring','capital')):
        if k.startswith('ring'):
            for x,y,r in [(20,8,17),(20,16,13),(20,24,8)]:
                p.poly([(x-r,y-4),(x+r,y-4),(x+r*.5,y+5),(x-r*.5,y+5)],'#235b35','#102e21',1.2)
                p.line([(x-r+2,y-2),(x+r-2,y-2)],'#548a4b',1.45)
            p.line([(20,27),(20,38)],'#35643f',4)
        else:
            p.banner(20,21,19,'#e97b13')
        if '_' in k:
            sub=k.split('_')[1]
            q=Pen()
            color=dict(energy=GOLD,lab=BLUE,leisure=TEAL,trade=TEAL,red=RED,target=RED,alloy='#f780eb',
                       factory='#ee9c43',food='#a4eb60',triangle=GOLD).get(sub,WHITE)
            badge(q,sub,color)
            x,y=(17,1) if k.startswith('ring') else (17,16)
            p.dot(x+11,y+11,11,DARK)
            p.image.alpha_composite(q.image.resize((S*22,S*22),Image.Resampling.BOX),(x*S,y*S))
    elif k=='city':
        for x,y,w in [(10,2,18),(3,16,14),(18,13,16)]:
            p.poly([(x,y+3),(x+w,y),(x+w,36),(x,38)],'#62676c',DARK,1.2)
            p.poly([(x,y+3),(x+4,y+4),(x+4,37),(x,38)],'#303844')
            for j in range(y+6,36,6):
                p.line([(x+4,j),(x+w-1,j-2)],'#262c35',3)
                p.line([(x+4,j-1),(x+w-1,j-3)],'#b4b9b8',1.5)
    elif k=='mine':
        p.line([(5,6),(34,35)],'#513422',6)
        p.line([(6,5),(35,34)],'#996c45',2)
        p.poly([(2,30),(6,19),(14,10),(23,4),(37,2),(22,10),(12,20)],'#756d69',DARK,1.2)
        p.line([(3,26),(8,16),(19,7),(32,3)],'#beb2aa',1.6)
    elif k=='energy':
        p.line([(4,34),(32,6)],'#653e24',7)
        p.line([(8,28),(32,5)],GOLD,2)
        p.line([(9,8),(34,33)],'#6b6876',7)
        p.dot(11,11,9,'#918f98')
        p.line([(11,10),(3,3)],DARK,5.8)
    elif k=='scope':
        p.line([(4,36),(36,36)],'#808286',3)
        p.line([(13,30),(25,30),(31,24),(31,17)],'#6b697a',5)
        p.line([(10,21),(26,4)],'#303343',10)
        p.line([(7,18),(22,2)],'#8a91a8',1.7)
        p.line([(4,26),(20,26)],'#978878',2)
        p.dot(27,14,5,'#515973',DARK,2)
    elif k=='flag':p.banner(20,21,19,'#ad3541')
    elif k in ('ranch','herd','beast'):
        for j in range(2 if k=='herd' else 1):
            x,y=18-j*3,17+j*9
            p.box(x-14,y-7,x+10,y+6,shade(c,.66),shade(c,.96),1,5)
            p.poly([(x+7,y-6),(x+15,y-10),(x+19,y-5),(x+13,y-2),(x+8,y+4)],c)
            for a in [-11,5]:p.line([(x+a,y),(x+a,y+13)],c,3)
            if k=='beast':p.dot(x+10,y-9,7,None,GOLD,2)
    elif k=='music':
        p.line([(11,30),(11,10),(32,4),(32,25)],'#455684',6)
        p.line([(9,28),(9,9),(29,3)],'#7c93ca',1)
        for x,y in [(8,31),(29,26)]:p.dot(x,y,6,'#496399')
    elif k=='prisoner':
        p.person(20,20,18,PALE)
        for x in (9,20,31):p.line([(x,5),(x,35)],DARK,3)
    elif k=='bow':
        p.line([(4,5),(24,9),(31,16),(35,36),(4,5)],GOLD,2)
        p.line([(3,37),(35,5)],GOLD,3)
    elif k=='skull':p.skull(20,20,18,'#cfb281')
    elif k=='dig':
        p.person(14,20,18,TEAL)
        p.line([(17,12),(34,34)],GOLD,3)
        p.poly([(27,34),(33,27),(38,37)],GOLD)
    elif k=='planet_gear':
        p.planet(16,18,12,BLUE)
        p.gear(27,25,12,WHITE)
    elif k=='vortex':
        p.dot(20,20,18,'#883d37')
        p.line([(20+cos(j*.25)*j*.32,20+sin(j*.25)*j*.32) for j in range(54)],GOLD,3)
    elif k=='atom':
        for a in (0,pi/3,2*pi/3):
            p.line([(20+17*cos(j*.1)*cos(a)-6*sin(j*.1)*sin(a),
                     20+17*cos(j*.1)*sin(a)+6*sin(j*.1)*cos(a)) for j in range(65)],GOLD,2)
        p.dot(20,20,3,GOLD)
    elif k=='band':
        p.dot(20,20,18,None,GOLD,4)
        p.dot(20,4,5,WHITE)
    elif k=='rocket':p.ship(20,20,18,c)
    elif k=='bulb':
        p.dot(20,16,14,GOLD)
        p.line([(22,6),(16,17),(24,15),(19,25)],DARK,3)
        for y in (32,36):p.line([(14,y),(26,y)],GOLD,2)
    elif k=='anvil':p.poly([(2,9),(38,9),(29,20),(22,20),(32,33),(7,33),(14,22)],GOLD)
    elif k=='crown':
        p.poly([(4,9),(14,20),(20,5),(26,20),(36,9),(32,32),(8,32)],GOLD)
        p.line([(7,35),(33,35)],GOLD,2)
    elif k=='book':
        for d in (-1,1):
            p.poly([(20,10),(20+16*d,5),(20+16*d,30),(20,35)],shade(GOLD,.4),GOLD,2)
            for y in [15,20,25]:p.line([(20+4*d,y),(20+12*d,y-3)],GOLD,2)
    elif k=='explorer':
        p.planet(19,21,13,BLUE)
        p.ship(25,15,12,TEAL,.82)
    elif k=='target':badge(p,k,'#c94339')
    else:badge(p,k,c)


# Open counters and a shared 16-pixel cap height, independent of locale.
DIGITS = {
    '0': [[(3,1.2),(7,1.2),(9,4),(9,12),(7,14.8),(3,14.8),(1,12),(1,4),(3,1.2)]],
    '1': [[(1,4),(4,1.2),(5,1.2),(5,14.8)],[(1,14.8),(9,14.8)]],
    '2': [[(1,4),(3,1.2),(7,1.2),(9,3),(9,6),(1,14),(1,14.8),(9.5,14.8)]],
    '3': [[(.8,2),(3,1.2),(7,1.2),(9,3.2),(9,6),(6,8),(3,8)],[(6,8),(9,10),(9,12.5),(7,14.8),(3,14.8),(1,13.5)]],
    '4': [[(7,15.8),(7,1.2),(6,1.2),(1,10),(1,10.5),(10.5,10.5)]],
    '5': [[(9,1.2),(1.5,1.2),(1,7.4),(6.8,7.4),(9,9.5),(9,12.5),(7,14.8),(3,14.8),(.8,13.5)]],
    '6': [[(8.5,1.2),(5,1.2),(1,5),(1,12),(3,14.8),(7,14.8),(9,12.5),(9,9.5),(7,7.5),(3,7.5),(1,9)]],
    '7': [[(0,1.2),(9,1.2),(9,2.5),(3,15.5)]],
    '8': [[(3,8),(1,6),(1,3),(3,1.2),(7,1.2),(9,3),(9,6),(7,8),(3,8),(1,10),(1,13),(3,14.8),(7,14.8),(9,13),(9,10),(7,8)]],
    '9': [[(1.5,14.8),(5,14.8),(9,11),(9,4),(7,1.2),(3,1.2),(1,3.5),(1,6.5),(3,8.5),(7,8.5),(9,7)]]
}


def level(p,i):
    for color,stroke in [('#040c11',5.15),('#e8e8e6',2.45)]:
        for j,digit in enumerate(str(i)):
            for path in DIGITS[digit]:
                p.line([((3 if i>=10 else 9)+12*j+x,3+y) for x,y in path],color,stroke)


SETS = dict(status=11, station=16, fleet=31, fleet_status=2, debug=4, army=17,
            planet=46, designation=50, direction=4, mission=5, war=2, war_state=2,
            manage_sector=3, settings=3)
for name in ('building module defense upgrade yard colony hatchery observation support invasion_check '
             'invasion occupied blockade revolt shortage network options colonies sector disconnect').split():
    SETS[name]=1

SMALL = ('federation','local','remote','backplate')
CONTROLS = {
    'close':(68,68,3), 'observer':(103,67,3), 'tabbed':(103,67,3),
    'unobserve':(108,72,1), 'radio':(58,58,4), 'previous':(39,39,1), 'next':(39,39,1),
    'tab':(135,52,3), 'regular':(43,43,1), 'critical':(43,43,1),
    'middle':(1,15,1), 'start':(10,15,1), 'reorder':(40,40,3),
    **{k:(50,50,3) for k in ('up','down','top','bottom','below_last_moved')}
}
SHAPES = {**{k:(40,40,n) for k,n in SETS.items()}, **CONTROLS,
          **{k:(28,28,1) for k in SMALL}, 'level':(28,22,50)}


def material(p, key, w, h, ink):
    """Light the procedural surfaces before resolving subpixels into one isolated frame."""
    # Two samples per axis keep the narrow edge light legible on a 40 px grid.
    surface = p.image.resize((2*w, 2*h), Image.Resampling.BOX, box=ink)
    if key == 'planet':
        return surface.resize((w,h), Image.Resampling.BOX)
    sample = surface.load()
    width, height = surface.size
    raised = Image.new('RGBA',surface.size)
    target = raised.load()
    control_frame = key in CONTROLS
    relief = .58 if key in ('army','mission','yard','hatchery','building','defense','upgrade') else 1
    for y in range(height):
        v = y / height
        for x in range(width):
            r,g,b,a = sample[x,y]
            if not a:
                continue
            # Chiselled light-facing edge, a narrow dark lower lip, and no outer bloom.
            top = sample[x-1,y-2] if x and y>1 else CLEAR
            bottom = sample[x+1,y+2] if x<width-1 and y<height-2 else CLEAR
            level = (r+2*g+b)*a/1020
            light = max(0,level-(top[0]+2*top[1]+top[2])*top[3]/1020)
            shadow = max(0,level-(bottom[0]+2*bottom[1]+bottom[2])*bottom[3]/1020)
            gain = 1.085-.19*v+.04*cos(8*v) - relief*shadow*.00135
            glint = min(83, light*.46)*relief
            if control_frame and max(r,g,b)<116:
                gain = .93 + .32*(1-v)
                glint *= .4
            rgb = tuple(min(255,round(q*gain+glint)) for q in (r,g,b))
            target[x,y] = (*rgb, a)
    return raised.resize((w,h),Image.Resampling.BOX)


def paint(key,i):
    w,h,_=SHAPES[key]
    if key in CONTROLS:
        p=Pen(w,h)
        control(p,key,i,w,h)
        return material(p,key,w,h,None)
    if key=='level':
        p=Pen(w,h)
        level(p,i)
        return p.image.resize((w,h),Image.Resampling.BOX)
    p=Pen()
    fn={'planet':world, 'designation':designation, 'station':station,
        'army':army, 'fleet':fleet, 'status':status}.get(key)
    if fn:
        fn(p,i)
    else:
        symbol(p,key,i)
    ink=p.image.getbbox()
    bw,bh=ink[2]-ink[0],ink[3]-ink[1]
    size=26 if w==28 else 38
    if key=='station' and i==2:
        tw,th=36,19
    else:
        tw,th=(round(size*x/max(bw,bh)) for x in (bw,bh))
    result=Image.new('RGBA',(w,h))
    result.paste(material(p,key,tw,th,ink),((w-tw)//2,(h-th)//2))
    return result
