"""Draw recognizable details for instruments, organisms, and diagrams."""

from math import atan2, cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_p(name, box, dot, line, poly):
    def arrow(a,b,color=CORAL):
        r=atan2(b[1]-a[1],b[0]-a[0])
        line([a,b],color,4)
        line([(b[0]-10*cos(r+.54),b[1]-10*sin(r+.54)),b,
              (b[0]-10*cos(r-.54),b[1]-10*sin(r-.54))],color,3)

    def person(x,y,fill=TEAL):
        dot(x,y-13,10,TAN)
        box(x-12,y-1,x+12,y+24,fill,6)

    if name in {'prism-rays','periscope-cutaway','penumbra-light','acidity-scale','precession-axis',
                'orbital-rings','photon-dot','arrangements-of-three','proportion-diagram','controls-with-settings',
                'active-filter','many-holes','edge-mark'}:
        if name=='prism-rays':
            poly([(-36,26),(2,-39),(39,29)],'#c8e1df')
            line([(-64,-10),(-16,0),(23,4)],'#e6bb67',7)
            line([(-64,-10),(-16,0),(23,4)],WHITE,3)
            for y,fill in ((-9,CORAL),(1,GOLD),(11,GREEN),(22,BLUE),(33,VIOLET)):
                line([(23,4),(63,y)],fill,4)
        elif name=='periscope-cutaway':
            line([(-61,-28),(-9,-28),(-9,28),(47,28)],BLUE,8)
            line([(-19,-39),(1,-19)],TEAL,5)
            line([(-19,18),(1,38)],TEAL,5)
            arrow((-62,-27),(-11,-27),GOLD)
            arrow((-9,-25),(-9,27),GOLD)
            arrow((-8,28),(59,28),GOLD)
        elif name=='penumbra-light':
            line([(-59,-24),(-59,24)],GOLD,12)
            dot(-6,0,13,INK)
            poly([(2,-11),(61,-37),(61,38),(2,14)],'#a9bcb9')
            poly([(2,-5),(61,-11),(61,12),(2,5)],'#626e78')
            line([(62,-46),(62,47)],TEAL,4)
        elif name=='acidity-scale':
            fills=('#c96b56','#d88a61','#e8ad5c','#f2cd67','#79a56c','#629fa7','#7c84b0','#9675ac','#705587')
            for i,fill in enumerate(fills):
                x=-63+14*i
                box(x,-17,x+13,19,fill,1)
            arrow((-2,44),(-2,22))
        elif name in {'precession-axis','orbital-rings'}:
            dot(0,18,27,'#b0d0d5')
            if name=='precession-axis':
                line([(0,38),(0,-45)],TEAL,4)
                line([(-12,30),(35,-42)],CORAL,5)
                path=[(36*cos(i*pi/20),-36+11*sin(i*pi/20)) for i in range(41)]
                line(path,BLUE,4)
                arrow((23,-44),(35,-38),CORAL)
            else:
                for w,h in ((46,24),(60,37)):
                    line([(w*cos(i*pi/24),17+h*sin(i*pi/24)) for i in range(49)],TEAL,3)
        elif name in {'photon-dot','arrangements-of-three','proportion-diagram'}:
            if name=='photon-dot':
                for x in (-52,-19,15,49):
                    dot(x,0,8,GOLD)
                arrow((-52,26),(58,26),TEAL)
            elif name=='arrangements-of-three':
                for y,order in ((-26,(BLUE,GOLD,CORAL)),(2,(GOLD,CORAL,BLUE)),(31,(CORAL,BLUE,GOLD))):
                    for x,color in zip((-30,0,30),order,strict=True):
                        dot(x,y,7,color)
            else:
                for y,count in ((-26,2),(19,4)):
                    for i in range(count):
                        dot(-48+i*10,y,4,BLUE)
                    for i in range(count*2):
                        dot(16+(i%4)*12,y+(i//4)*12,4,GOLD)
                arrow((-4,-25),(-4,21))
        elif name=='controls-with-settings':
            box(-63,-42,-9,41,'#c0d7d3',6)
            for x,y in ((-50,-14),(-35,18),(-20,-5)):
                line([(x,-34),(x,32)],TEAL,3)
                dot(x,y,5,GOLD)
            line([(3,29),(23,8),(43,19),(62,-17)],CORAL,4)
        elif name in {'active-filter','many-holes'}:
            box(-48,-31,47,31,'#d7e2d2',7)
            for x in (-34,-13,9,31):
                for y in (-18,5,22):
                    dot(x,y,4,WHITE)
            if name=='active-filter':
                arrow((-65,44),(59,44),TEAL)
        else:
            line([(-61,23),(29,23),(29,44)],TAN,8)
            dot(26,-1,14,GOLD)
            arrow((60,-26),(29,-10))
    elif name in {'pancreas-organ','placenta-diagram','blood-plasma-tube','historic-antibiotic','hot-particle-cloud',
                  'plankton-water','pregnant-figure','pore-close-up','pollen-between-flowers','pale-face'}:
        if name=='pancreas-organ':
            poly([(-43,-39),(-19,-43),(-1,-19),(17,-2),(2,19),(-26,22),(-50,6)],'#e2ac97')
            line([(-42,19),(-16,34),(8,26),(29,13),(50,14)],GOLD,12)
            arrow((61,-22),(33,11),TEAL)
        elif name=='placenta-diagram':
            dot(-1,2,45,'#e7c9bd')
            dot(-20,-14,11,TAN)
            line([(-20,-2),(-13,17),(1,24),(14,12)],TAN,10)
            line([(4,12),(22,25),(34,8)],TEAL,4)
            line([(27,-21),(36,-8),(35,9)],CORAL,10)
        elif name=='blood-plasma-tube':
            box(-23,-48,23,46,'#c3dae0',13)
            box(-19,-12,18,15,GOLD,3)
            box(-19,15,18,21,'#e4d8c9',1)
            box(-19,21,18,40,CORAL,5)
            arrow((62,-14),(21,-4),TEAL)
        elif name=='historic-antibiotic':
            dot(-33,8,24,'#bdd8c1')
            for x,y,r in ((-43,-4,5),(-29,1,7),(-34,16,5)):
                dot(x,y,r,GREEN)
            box(6,-6,59,20,'#c5dcdc',12)
            line([(34,-4),(34,18)],TEAL,3)
        elif name=='hot-particle-cloud':
            box(-64,-40,64,40,'#dba58f',15)
            for i,(x,y) in enumerate(((-44,-19),(-21,18),(1,-19),(21,18),(41,-18),(48,12))):
                dot(x,y,7,GOLD if i%2==0 else BLUE)
                line([(x-3,y),(x+3,y)],INK,2)
                if i%2==0:
                    line([(x,y-3),(x,y+3)],INK,2)
        elif name=='plankton-water':
            box(-65,-42,64,42,'#bddde2',7)
            for i,(x,y) in enumerate(((-49,-21),(-29,18),(-8,-13),(8,21),(29,-24),(53,10))):
                dot(x,y,7,(GREEN,GOLD,VIOLET)[i%3])
                line([(x-9,y),(x+9,y)],TEAL,2)
        elif name=='pregnant-figure':
            dot(-14,-37,14,TAN)
            poly([(-30,-17),(-10,-18),(2,-7),(24,3),(39,20),(31,40),(-22,40),(-32,16)],VIOLET)
            line([(-8,-9),(7,12),(24,21)],TAN,6)
        elif name=='pore-close-up':
            box(-64,-21,62,34,'#e1ad87',14)
            for x in (-38,-10,18,44):
                dot(x,6,4,'#9c775f')
            dot(18,-13,8,BLUE)
            arrow((53,-40),(24,-13),TEAL)
        elif name=='pollen-between-flowers':
            for x in (-41,40):
                for i in range(5):
                    r=i*2*pi/5
                    dot(x+14*cos(r),13+14*sin(r),9,CORAL)
                dot(x,13,7,GOLD)
            for x in (-21,-3,13,29):
                dot(x,-17+(x%3)*3,4,GOLD)
        else:
            dot(0,3,38,'#ecdbc1')
            for x in (-12,12):
                dot(x,-8,3,INK)
            line([(-11,13),(11,13)],TAN,3)
    elif name in {'pangolin-scales','platypus-profile','puma-profile','partridge-bird','prehensile-tail',
                  'northern-lights','pleiades-dots','pueblo-houses','pantheon-front','park-pavilion','pavement-sidewalk'}:
        if name=='pangolin-scales':
            poly([(-62,27),(-45,13),(-24,-12),(3,-31),(32,-26),(45,-16),(60,-4),
                  (42,11),(31,31),(-22,26)],'#b39172')
            for x,y in ((-39,18),(-18,3),(-9,16),(4,-14),(12,2),(22,14),(27,-12)):
                line([(x-6,y-7),(x,y),(x+7,y-6)],INK,3)
            dot(46,-8,3,INK)
        elif name in {'platypus-profile','puma-profile','partridge-bird','prehensile-tail'}:
            if name=='platypus-profile':
                box(-35,-17,24,25,TAN,17)
                dot(30,-4,17,TAN)
                box(38,-4,64,10,GOLD,5)
                poly([(-34,6),(-59,-9),(-65,5),(-46,19),(-32,15)],'#9e7960')
                line([(-19,20),(-33,37)],TEAL,6)
            elif name=='puma-profile':
                box(-43,-6,24,28,TAN,14)
                dot(28,-19,14,TAN)
                dot(31,-33,7,TAN)
                line([(-38,5),(-54,-5),(-64,-26)],TEAL,5)
                for x in (-29,17):
                    line([(x,23),(x-4,43)],INK,6)
            elif name=='partridge-bird':
                dot(-9,12,28,'#9d7f69')
                dot(19,-8,17,'#d7ac83')
                poly([(32,-14),(53,-8),(33,-3)],GOLD)
                for x in (-21,-11,-1):
                    line([(x,-3),(x+2,15)],WHITE,3)
                dot(22,-12,3,INK)
            else:
                line([(-61,19),(63,19)],TAN,9)
                line([(58,-42),(36,-33),(13,-17),(1,10),(4,28),(19,37),(31,31),(31,18)],TEAL,9)
        elif name in {'northern-lights','pleiades-dots'}:
            box(-62,-43,61,43,'#384d63',6)
            if name=='northern-lights':
                for y,color in ((-17,'#8bc8a2'),(-7,'#69b5a6'),(5,'#7da1b9')):
                    line([(x,y+13*sin(x*pi/50)) for x in range(-56,58,4)],color,4)
            else:
                for x,y,r in ((-43,-6,4),(-24,-14,5),(-20,21,5),(-7,4,4),(10,-13,7),(22,11,5),(41,-18,4)):
                    dot(x,y,r,WHITE)
        elif name in {'pueblo-houses','pantheon-front','park-pavilion'}:
            if name=='pueblo-houses':
                for x,y,w in ((-62,16,123),(-42,-9,96),(-23,-35,72)):
                    box(x,y,x+w,y+25,TAN,3)
                    for dx in (9,w-23):
                        box(x+dx,y+6,x+dx+11,y+19,TEAL,2)
            else:
                if name=='pantheon-front':
                    dot(12,-6,42,'#bdc9c6')
                for x in (-42,-15,14,40):
                    line([(x,-11),(x,39)],TAN,6)
                poly([(-62,-10),(-1,-44),(61,-10)],BLUE)
                line([(-64,42),(64,42)],TEAL,5)
        else:
            box(-64,-33,64,43,'#b7cfcd',6)
            line([(-62,17),(58,17)],TAN,8)
            person(34,-5)
    elif name in {'memo-pad','paragraph-page','poem-stanzas','sentence-end-mark','referential-pronoun','pigment-palette',
                  'buyer-rights','parquet-floor','paper-pulp','pastry-layer','large-serving-platter'}:
        if name in {'memo-pad','paragraph-page','poem-stanzas','sentence-end-mark','referential-pronoun','buyer-rights'}:
            box(-55,-42,56,45,WHITE,6)
            if name=='memo-pad':
                line([(-48,-33),(48,-33)],CORAL,6)
            if name=='referential-pronoun':
                box(-43,-14,-7,10,BLUE,4)
                box(19,-14,40,10,GOLD,3)
                arrow((32,20),(-23,20),TEAL)
            else:
                for j,y in enumerate((-20,-9,9,23,34)):
                    start=-31 if name=='paragraph-page' and j in (0,2) else -41
                    length=48 if name=='poem-stanzas' else 77
                    line([(start,y),(start+length-(j%2)*10,y)],TEAL,3)
                if name=='sentence-end-mark':
                    dot(48,33,5,CORAL)
                if name=='buyer-rights':
                    dot(43,-23,7,GOLD)
        elif name=='pigment-palette':
            box(-64,-30,63,36,TAN,12)
            for x,y,fill in ((-41,-8,CORAL),(-7,6,BLUE),(24,-11,GOLD),(39,17,GREEN)):
                dot(x,y,11,fill)
        elif name=='parquet-floor':
            for i in range(4):
                for j in range(4):
                    x,y=-61+30*i,-43+20*j
                    poly([(x,y),(x+14,y-9),(x+31,y+5),(x+17,y+14)],TAN if (i+j)%2==0 else '#be9171')
        elif name=='paper-pulp':
            poly([(-61,-9),(62,-9),(45,41),(-42,41)],'#d5cab1')
            for x in (-40,-23,-6,11,30,46):
                line([(x,6),(x+8,0)],TEAL,3)
        elif name=='pastry-layer':
            poly([(-51,12),(-23,-29),(23,-28),(52,14),(32,41),(-34,40)],TAN)
            for y in (8,17,28):
                line([(-38,y),(39,y)],GOLD if y!=17 else CORAL,4)
        else:
            box(-63,-21,62,33,WHITE,20)
            for x,y,fill in ((-32,-2,GREEN),(6,4,GOLD),(32,5,CORAL)):
                dot(x,y,10,fill)
    elif name in {'paddle-canoe','propeller-wheel','plumbing-pipes','pneumatic-cylinder','hinge-axis','button-pressed',
                  'ship-round-window','vehicle-passenger','string-puppet','materials-shape-shift'}:
        if name=='paddle-canoe':
            poly([(-63,11),(61,11),(45,33),(-47,33)],TAN)
            line([(-24,-25),(44,27)],TEAL,6)
            box(39,21,61,34,BLUE,5)
            line([(-61,45),(62,45)],BLUE,4)
        elif name=='propeller-wheel':
            for i in range(3):
                a=i*2*pi/3
                coordinates=[(p*cos(a)-q*sin(a),p*sin(a)+q*cos(a))
                             for p,q in ((3,-6),(14,-29),(50,-42),(56,-25),(39,-7),(9,7))]
                poly(coordinates,BLUE)
            dot(0,0,13,GOLD)
        elif name=='plumbing-pipes':
            poly([(-49,-32),(49,-32),(30,-10),(-29,-10)],BLUE)
            line([(0,-7),(0,20),(14,34),(34,33),(39,7),(60,7)],TEAL,10)
        elif name=='pneumatic-cylinder':
            box(-48,-22,48,24,'#c3dde0',7)
            line([(-61,-18),(-61,-36),(-36,-36),(-36,-22)],TEAL,5)
            box(3,-17,14,19,TAN,3)
            line([(15,2),(62,2)],INK,6)
            arrow((-34,2),(-7,2))
        elif name=='hinge-axis':
            poly([(-38,-35),(22,-24),(22,38),(-38,44)],TAN)
            line([(-38,-40),(-38,48)],TEAL,8)
            arrow((40,-34),(-31,-20))
        elif name=='button-pressed':
            box(-33,12,34,30,BLUE,6)
            box(-22,-1,23,16,CORAL,6)
            line([(2,-42),(2,-4)],TAN,13)
            arrow((47,-36),(47,11))
        elif name=='ship-round-window':
            dot(0,0,46,TAN)
            dot(0,0,36,'#a7ced7')
            line([(-31,9),(-6,15),(23,8),(33,8)],WHITE,4)
        elif name=='vehicle-passenger':
            box(-63,-27,62,38,'#b9d5d8',10)
            person(-36,-1)
            dot(-47,14,8,GOLD)
            for x in (2,39):
                person(x,-1,VIOLET)
        elif name=='string-puppet':
            line([(-54,-44),(56,-44)],TEAL,7)
            person(0,-2,VIOLET)
            for x,y in ((-21,13),(20,11),(-12,36),(13,37)):
                line([(x,-40),(x,y)],BLUE,3)
            for x,y in ((-21,13),(20,11),(-12,36),(13,37)):
                dot(x,y,5,TAN)
        else:
            box(-58,-29,-16,25,BLUE,5)
            arrow((-10,1),(13,1),TEAL)
            poly([(25,-25),(58,-11),(61,18),(40,40),(20,27)],BLUE)
    elif name in {'kneepad-object','clothespin-grip','pendant-chain','pinch-fingers','pint-cups','person-face-down',
                  'wig-on-display','retired-person-and-pay','bell-cue'}:
        if name=='kneepad-object':
            line([(-49,-28),(-4,-4),(22,42)],TAN,20)
            box(-23,-15,14,15,BLUE,12)
        elif name=='clothespin-grip':
            line([(-64,16),(63,16)],TEAL,5)
            box(7,14,54,45,VIOLET,4)
            line([(-24,-40),(7,-3),(19,22)],TAN,8)
            line([(21,-41),(9,-3),(5,22)],GOLD,8)
        elif name=='pendant-chain':
            line([(-55,-37),(-38,-15),(-20,0),(0,10),(25,1),(44,-18),(56,-37)],GOLD,5)
            poly([(-13,17),(0,8),(13,17),(0,40)],VIOLET)
        elif name=='pinch-fingers':
            line([(-60,-14),(-28,-13),(-14,-2),(4,-4)],TAN,15)
            line([(-56,32),(-28,23),(-5,10),(4,8)],TAN,14)
            for x,y in ((14,2),(26,-11),(40,7)):
                dot(x,y,4,GOLD)
        elif name=='pint-cups':
            for y in (-23,19):
                for x in (-45,-16,14,43):
                    box(x-10,y-10,x+9,y+12,BLUE,3)
        elif name=='person-face-down':
            line([(-62,28),(62,28)],TAN,6)
            box(-26,-5,35,20,TEAL,9)
            dot(46,8,12,TAN)
            line([(-30,12),(-53,20)],BLUE,8)
        elif name=='wig-on-display':
            dot(-4,-5,34,'#b9a49a')
            for x,y in ((-32,-13),(-20,-28),(6,-30),(26,-15),(28,7)):
                dot(x,y,12,'#e0d9c7')
            line([(0,17),(0,47)],TEAL,6)
        elif name=='retired-person-and-pay':
            dot(-34,-13,20,'#e3b894')
            line([(-47,-29),(-20,-29)],WHITE,5)
            box(-58,7,-12,40,VIOLET,7)
            for x,y in ((20,14),(39,21),(51,3)):
                dot(x,y,11,GOLD)
        else:
            poly([(-39,21),(-22,-16),(0,-35),(21,-16),(39,21)],GOLD)
            dot(0,25,9,TAN)
    else:
        return False
    return True
