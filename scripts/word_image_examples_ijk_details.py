"""Draw objects and diagrams for the vocabulary examples."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_ijk(name, box, dot, line, poly):
    def arrow(a,b,fill=TEAL):
        dx=b[0]-a[0]
        dy=b[1]-a[1]
        length=(dx*dx+dy*dy)**.5
        ux,uy=dx/length,dy/length
        line([a,b],fill,4)
        line([(b[0]-9*ux+6*uy,b[1]-9*uy-6*ux),b,
              (b[0]-9*ux-6*uy,b[1]-9*uy+6*ux)],fill,3)

    def check(x,y,size=1):
        line([(x-7*size,y),(x-1*size,y+7*size),(x+10*size,y-7*size)],TEAL,3)

    def figure(x,y,fill=TEAL):
        dot(x,y-15,10,TAN)
        box(x-11,y-3,x+11,y+24,fill,5)

    if name in {'idempotent-operation','repeated-exact','constant-heat-reading','equal-time-steps',
                'inside-box-arrows','integer-line','fourth-marker','track-stops','road-crossing-lines'}:
        if name=='idempotent-operation':
            for i,x in enumerate((-52,0,53)):
                box(x-15,-16,x+15,17,WHITE,4)
                if i:
                    check(x,0)
                if i<2:
                    arrow((x+19,0),(x+34,0))
            line([(-8,23),(-8,33),(61,33),(61,23)],CORAL,3)
        elif name=='repeated-exact':
            for x in (-37,38):
                box(x-25,-33,x+24,38,'#d5e4df',5)
                dot(x-10,-15,7,CORAL)
                dot(x+10,-15,7,BLUE)
                box(x-13,5,x+12,22,GOLD,3)
        elif name=='constant-heat-reading':
            line([(-35,-42),(-35,44),(63,44)],TEAL,3)
            line([(-34,-11),(59,-11)],CORAL,5)
            dot(-56,27,9,CORAL)
            line([(-56,25),(-56,-31)],CORAL,5)
        elif name in {'equal-time-steps','integer-line','fourth-marker','track-stops'}:
            line([(-64,13),(63,13)],TEAL,4)
            for i,x in enumerate((-50,-25,0,25,50)):
                line([(x,7),(x,19)],INK,2)
                dot(x,13,5,GOLD if i==(3 if name=='fourth-marker' else 2) else BLUE)
            if name=='equal-time-steps':
                for x in (-50,-25,0,25):
                    line([(x+3,-11),(x+22,-11)],CORAL,3)
            elif name=='integer-line':
                dot(0,-18,6,WHITE)
                line([(23,-20),(33,-20)],CORAL,3)
                line([(28,-25),(28,-15)],CORAL,3)
                line([(-32,-20),(-22,-20)],CORAL,3)
        elif name=='inside-box-arrows':
            box(-30,-27,31,32,'#d0e0d8',4)
            for a,b in (((-65,5),(-17,5)),((65,5),(18,5)),((1,-55),(1,-13)),((0,56),(0,19))):
                arrow(a,b,CORAL)
        else:
            line([(-65,8),(64,8)],TAN,16)
            line([(7,-51),(7,53)],TAN,16)
            dot(7,8,9,CORAL)
            arrow((45,-32),(13,2),CORAL)
    elif name in {'identity-card','book-index','overlapped-lines','infinitive-mark','idiom-pair','historic-work-lives',
                  'educational-example','top-level-list','docs-group','flipped-frame','impressionist-painting'}:
        if name in {'identity-card','book-index','docs-group','top-level-list'}:
            box(-60,-37,62,45,'#c7ddda',9)
            if name=='identity-card':
                figure(-35,5)
                for y in (-20,-4,15,29):
                    line([(-12,y),(47,y)],TEAL,3)
                check(43,17)
            else:
                line([(-5,-35),(-5,42)],TAN,5)
                for y in (-21,-6,12,27):
                    line([(-51,y),(-16,y)],TEAL,3)
                    line([(7,y),(48,y)],TEAL,3)
                if name=='book-index':
                    arrow((8,-5),(-33,27),CORAL)
        elif name=='overlapped-lines':
            for a,b in (((-45,-24),(45,14)),((-47,11),(48,-16)),((-40,31),(45,23))):
                line([a,((a[0]+b[0])*.5,a[1]-11),b],TEAL,5)
        elif name=='infinitive-mark':
            box(-25,-10,40,28,BLUE,5)
            box(-55,-9,-31,27,GOLD,5)
            arrow((-50,-28),(-12,-28))
        elif name=='idiom-pair':
            line([(-57,-26),(57,-26)],TEAL,5)
            box(-52,-9,-15,38,TAN,7)
            line([(-44,13),(-18,13)],WHITE,6)
            poly([(9,39),(36,-6),(62,39)],GOLD)
            figure(37,12)
        elif name=='historic-work-lives':
            line([(-65,33),(62,33)],TEAL,4)
            for x,y,color in ((-49,-4,TAN),(-3,-16,BLUE),(43,-1,VIOLET)):
                box(x-15,y-13,x+14,y+22,color,4)
                line([(x-8,y),(x+8,y)],WHITE,3)
                dot(x,32,4,GOLD)
        elif name=='educational-example':
            figure(-43,15)
            box(-16,-36,63,24,'#abcdc7',5)
            poly([(0,13),(20,-16),(42,13)],GOLD)
            arrow((-21,27),(16,9))
        elif name=='flipped-frame':
            box(-58,-36,56,43,WHITE,4)
            poly([(-35,-20),(7,28),(43,-20)],GREEN)
            dot(37,23,8,GOLD)
        else:
            box(-66,-47,65,48,'#d8ded2',4)
            palette=(TEAL,GREEN,GOLD,VIOLET,'#a7c5d4',CORAL)
            for y in range(-36,46,12):
                for x in range(-55,57,12):
                    color=palette[((x+57)//12+(y+36)//12*2)%len(palette)]
                    if y<0 and (x < -30 or x > 26):
                        color='#a7c5d4'
                    line([(x,y),(x+8,y-4)],color,7)
    elif name in {'igneous-sample','immersed-material','impermeable-layer','impurities-in-water','gas-particles-still',
                  'water-and-oil','ion-pair','iridescent-bubble','volcano-inactive','irrigated-field',
                  'wood-with-knots','ivory-tusk'}:
        if name in {'igneous-sample','volcano-inactive'}:
            poly([(-64,41),(-33,-12),(-16,-39),(13,-39),(32,-8),(63,42)],TAN)
            line([(-17,-38),(14,-38)],TEAL,4)
            if name=='igneous-sample':
                for x,y,r in ((-33,22,7),(-11,5,5),(19,17,9),(28,32,5),(1,29,6)):
                    dot(x,y,r,CORAL if y%2 else WHITE)
        elif name in {'immersed-material','impurities-in-water','gas-particles-still','water-and-oil'}:
            poly([(-49,-42),(48,-42),(38,49),(-39,49)],'#daeae7')
            if name!='gas-particles-still':
                poly([(-45,-9),(43,-9),(35,47),(-35,47)],'#9ac7d2')
            if name=='immersed-material':
                box(-20,9,21,40,TAN,3)
                arrow((0,-39),(0,-4),CORAL)
            elif name=='water-and-oil':
                poly([(-46,-31),(45,-31),(43,-9),(-44,-9)],GOLD)
            else:
                for x,y in ((-27,4),(17,14),(-17,32),(28,29),(3,-14)):
                    dot(x,y,4,TEAL if name=='gas-particles-still' else TAN)
        elif name=='impermeable-layer':
            box(-65,17,63,29,'#b1c3c4',4)
            for x,y in ((-38,-14),(0,-28),(35,-8)):
                poly([(x,y-14),(x-7,y),(x,y+8),(x+7,y)],BLUE)
            arrow((51,-31),(51,11),CORAL)
        elif name=='ion-pair':
            dot(-35,4,27,BLUE)
            dot(36,4,27,CORAL)
            for x in (-35,36):
                line([(x-9,4),(x+9,4)],WHITE,6)
            line([(-35,-5),(-35,13)],WHITE,6)
        elif name=='iridescent-bubble':
            dot(0,2,47,'#deebdf')
            for offset,color in ((0,BLUE),(.4,VIOLET),(.8,CORAL),(1.2,GOLD)):
                line([(40*cos(offset+i*pi/32),2+40*sin(offset+i*pi/32)) for i in range(11)],color,5)
        elif name=='irrigated-field':
            box(-64,-50,64,49,GREEN,4)
            line([(-56,-47),(-56,46)],BLUE,8)
            for y in (-30,-1,29):
                line([(-57,y),(48,y)],BLUE,5)
                for x in (-25,0,25,50):
                    line([(x,y+15),(x+4,y+6)],TEAL,3)
        elif name=='wood-with-knots':
            box(-65,-27,65,31,TAN,5)
            for x,y in ((-38,-7),(5,12),(38,-10)):
                dot(x,y,9,'#9a7057')
                dot(x,y,4,'#ba8d67')
        else:
            poly([(-52,31),(-23,33),(2,26),(13,10),(19,-30),(33,-36),(34,-14),(24,24),(3,45)],
                 '#e8dcc0')
            box(42,14,64,43,'#e8dcc0',3)
    elif name in {'defense-against-illness','medical-imaging','nurse-injection','insulin-and-glucose','empty-balloon-and-full',
                  'filament-lamp','oil-lantern','pottery-kiln','pry-bar-tool','street-kiosk'}:
        if name=='defense-against-illness':
            figure(-43,7)
            poly([(-10,-28),(49,-28),(46,10),(19,42),(-6,10)],BLUE)
            check(20,3,1.2)
        elif name=='medical-imaging':
            box(-65,-46,48,41,'#638d99',7)
            box(-57,-38,40,32,'#b8d4d9',4)
            for s in (-1,1):
                poly([(-7,-24),(-7+s*24,-23),(-7+s*33,15),(-7+s*18,22),(-7+s*6,8)],WHITE)
            line([(-8,-22),(-8,23)],TEAL,3)
        elif name=='nurse-injection':
            figure(-48,10)
            box(-21,13,46,37,TAN,10)
            line([(-8,-28),(23,8)],TEAL,7)
            line([(-18,-36),(-2,-18)],BLUE,7)
            line([(24,9),(27,14)],INK,3)
        elif name=='insulin-and-glucose':
            box(-61,-17,-15,19,VIOLET,8)
            arrow((-16,5),(11,5))
            dot(39,5,25,'#c6dcbf')
            for x,y in ((24,-27),(38,-27),(18,19),(38,5)):
                dot(x,y,5,GOLD)
        elif name=='empty-balloon-and-full':
            poly([(-62,15),(-45,1),(-26,12),(-28,24),(-61,33)],CORAL)
            arrow((-23,2),(0,2))
            dot(32,4,31,CORAL)
            line([(33,36),(19,51)],TEAL,3)
        elif name in {'filament-lamp','oil-lantern'}:
            if name=='filament-lamp':
                dot(0,-12,33,'#f2dc9a')
                box(-14,14,13,45,'#82aaa4',5)
                line([(-14,14),(-10,-10),(-1,-17),(9,-9),(13,14)],CORAL,4)
            else:
                box(-33,-16,33,31,'#d1ded7',11)
                dot(0,7,12,GOLD)
                box(-38,31,38,46,TAN,4)
                line([(-18,-18),(-18,-41),(17,-41),(17,-18)],TEAL,4)
        elif name=='pottery-kiln':
            box(-61,-44,61,46,TAN,12)
            box(-48,-31,48,42,INK,9)
            for x in (-22,23):
                poly([(x-15,33),(x-19,1),(x-10,-12),(x+9,-12),(x+18,1),(x+16,33)],CORAL)
        elif name=='pry-bar-tool':
            line([(-52,31),(-30,14),(37,-21),(57,-21),(61,-31)],BLUE,8)
            line([(-42,22),(-25,28),(-14,29)],TEAL,5)
        elif name=='street-kiosk':
            box(-54,-17,55,46,TAN,4)
            poly([(-60,-13),(-50,-43),(47,-43),(61,-13)],CORAL)
            box(-36,-6,36,23,'#9fbfbe',5)
            line([(-40,27),(40,27)],TEAL,6)
    elif name in {'cluttered-corner','dense-jungle','gifts-overflow','keeper-by-enclosure','land-inland','mouse-pests',
                  'pipe-road-network','ritual-symbol-star','star-to-star-route','stars-shine','timezone-clocks','crisscross-pattern'}:
        if name in {'cluttered-corner','gifts-overflow'}:
            for x,y,color in ((-49,15,TAN),(-3,2,BLUE),(35,-29,CORAL),(19,24,VIOLET)):
                box(x-14,y-13,x+14,y+13,color,5)
                if name=='gifts-overflow':
                    line([(x,y-12),(x,y+13)],GOLD,4)
        elif name=='dense-jungle':
            for x,y in ((-48,-25),(-11,-40),(27,-31),(51,-16)):
                line([(x,y+4),(x,48)],TAN,6)
                poly([(x-19,y+12),(x-4,y-18),(x+18,y+10),(x+8,y+25)],GREEN)
            line([(-58,-6),(-24,9),(5,32),(26,22),(44,5)],TEAL,5)
        elif name=='keeper-by-enclosure':
            figure(-49,10)
            box(-24,-37,62,44,'#dbe8df',4)
            for x in (-15,1,18,35,51):
                line([(x,-34),(x,41)],TEAL,3)
            dot(21,18,13,TAN)
            dot(31,11,8,TAN)
        elif name=='land-inland':
            box(-66,-45,66,48,'#b8d6db',6)
            poly([(-61,-41),(25,-41),(29,-17),(19,7),(28,27),(37,44),(-61,44)],GREEN)
            dot(-33,4,10,GOLD)
            arrow((-20,9),(14,9),CORAL)
        elif name=='mouse-pests':
            for x,y in ((-40,-7),(15,-17),(40,23)):
                dot(x,y,12,'#a58f80')
                dot(x-8,y-10,5,TAN)
                line([(x+10,y+4),(x+17,y+11),(x+26,y+8)],TEAL,3)
        elif name=='pipe-road-network':
            for y,col in ((-30,TEAL),(1,BLUE),(31,GOLD)):
                line([(-63,y),(-8,y),(5,y-10),(61,y-10)],col,6)
            for x in (-34,31):
                box(x-11,-47,x+11,-32,TAN,3)
        elif name in {'ritual-symbol-star','star-to-star-route','stars-shine'}:
            for x,y,r in (((-26,0,25),(26,4,24)) if name=='star-to-star-route' else ((13,1,36),)):
                if name=='ritual-symbol-star':
                    for off in (-pi/2,pi/2):
                        points=[(x+r*cos(off+i*2*pi/3),y+r*sin(off+i*2*pi/3)) for i in range(3)]
                        line([*points,points[0]],BLUE,4)
                else:
                    poly([(x+(r if i%2==0 else r*.42)*cos(i*pi/5-pi/2),
                           y+(r if i%2==0 else r*.42)*sin(i*pi/5-pi/2)) for i in range(10)],GOLD)
            if name=='star-to-star-route':
                line([(-19,20),(0,33),(24,22)],TEAL,3)
            elif name=='ritual-symbol-star':
                figure(-41,14)
        elif name=='timezone-clocks':
            for x,dx,dy in ((-34,-10,-17),(36,12,8)):
                dot(x,7,24,WHITE)
                line([(x,7),(x,7-16)],BLUE,3)
                line([(x,7),(x+dx,7+dy)],TEAL,5)
            poly([(-19,-36),(-2,-34),(-7,-50),(0,-50),(11,-34),(31,-32),(30,-27),
                  (10,-27),(1,-15),(-5,-15),(-2,-27),(-19,-28)],TEAL)
            arrow((-17,44),(19,44),CORAL)
        else:
            for x in (-44,-17,11,38):
                line([(x,-39),(x,45)],TEAL,7)
            for y in (-27,0,27):
                line([(-58,y),(60,y)],GOLD,5)
    else:
        return False
    return True
