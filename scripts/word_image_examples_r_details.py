"""Draw details for these motion and transaction examples."""

from math import atan2, cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_r(name, box, dot, line, poly):
    def arrow(a,b,fill=TEAL):
        angle=atan2(b[1]-a[1],b[0]-a[0])
        line([a,b],fill,4)
        line([(b[0]-12*cos(angle+.52),b[1]-12*sin(angle+.52)),b,
              (b[0]-12*cos(angle-.52),b[1]-12*sin(angle-.52))],fill,3)

    def wheel(x,y,r):
        dot(x,y,r,INK)
        dot(x,y,r*.4,'#bdcfcd')

    if name in {'airport-runway','racing-cars','roller-coaster','wooden-raft','defensive-wall','power-plant-reactor',
                'stone-arch','moving-reference-view','looped-orbit-path'}:
        if name=='airport-runway':
            poly([(-67,45),(-23,-43),(23,-43),(65,45)],'#91a8af')
            for y in (-35,-18,0,22):
                line([(0,y),(0,y+10)],WHITE,4)
            poly([(-19,-6),(-6,-6),(-4,-36),(5,-36),(6,-6),(28,-6),(29,1),(8,1),
                  (14,19),(-10,19),(-6,1),(-21,1)],BLUE)
        elif name=='racing-cars':
            for y,fill in ((-19,CORAL),(24,TEAL)):
                line([(-64,y+17),(64,y+17)],TAN,4)
                x=-48 if y<0 else -14
                box(x,y-6,x+60,y+10,fill,6)
                poly([(x+15,y-8),(x+23,y-21),(x+40,y-21),(x+48,y-8)],fill)
                for off in (14,47):
                    wheel(x+off,y+11,8)
        elif name=='roller-coaster':
            line([(-64,30),(-43,16),(-22,-37),(0,-41),(19,-19),(36,29),(62,28)],TEAL,8)
            for x,y in ((-41,13),(-22,-37),(2,-39),(23,-12),(39,27)):
                line([(x,y),(x,49)],TAN,5)
            box(-19,-47,13,-32,CORAL,5)
            for x in (-11,7):
                wheel(x,-30,4)
        elif name=='wooden-raft':
            for y in (-21,-7,8,24):
                box(-58,y,60,y+15,TAN,5)
                line([(-50,y+5),(47,y+5)],'#9e7359',2)
            for x in (-31,32):
                line([(x,-20),(x,40)],TEAL,6)
            line([(-62,51),(64,51)],BLUE,4)
        elif name in {'defensive-wall','stone-arch'}:
            box(-61,-15,62,49,TAN,5)
            if name=='defensive-wall':
                for x in (-53,-27,0,27,53):
                    box(x-9,-31,x+9,-10,TAN,1)
                for y in (6,25):
                    line([(-58,y),(58,y)],TEAL,3)
            else:
                poly([(-32,48),(-32,8),(-20,-13),(0,-19),(22,-12),(34,8),(34,48)],'#daebe4')
        elif name=='power-plant-reactor':
            box(-62,12,61,43,TAN,4)
            dot(-28,5,28,'#abc4c7')
            box(-58,6,-1,40,'#abc4c7',5)
            box(12,-23,28,40,TEAL,5)
            line([(27,0),(43,-12),(59,-9)],CORAL,4)
        elif name=='moving-reference-view':
            for y in (-26,18):
                line([(-63,y+17),(61,y+17)],TAN,5)
                dot(25,y,8,GOLD)
                if y<0:
                    arrow((-27,y),(14,y))
                else:
                    box(-45,y-7,-16,y+10,BLUE,4)
                    arrow((-9,y),(17,y))
        else:
            line([(-62,21),(-45,1),(-19,-17),(14,-22),(18,1),(-4,16),(-26,5),
                  (-18,-12),(16,-9),(45,7),(62,17)],BLUE,4)
            arrow((15,7),(-16,11),CORAL)
    elif name in {'shop-with-refund','repayment-for-expense','money-transfer','form-signed-with-warning','scored-stars',
                  'rhyming-lines','rune-stone','read-only-chip','red-tints'}:
        if name in {'shop-with-refund','repayment-for-expense','money-transfer'}:
            if name=='shop-with-refund':
                box(26,-13,62,29,TAN,4)
                poly([(20,-13),(29,-32),(61,-32),(65,-13)],CORAL)
                dot(-46,-12,11,TAN)
                box(-57,1,-35,28,BLUE,5)
                arrow((23,6),(-22,6),TEAL)
                dot(-1,-13,7,GOLD)
            elif name=='repayment-for-expense':
                box(-60,-34,-22,37,WHITE,4)
                for y in (-20,-4,10,24):
                    line([(-55,y),(-28,y)],TEAL,3)
                box(26,-29,63,37,BLUE,4)
                arrow((-12,-18),(20,-18),CORAL)
                arrow((21,24),(-13,24),TEAL)
                dot(3,22,6,GOLD)
            else:
                for x in (-59,21):
                    box(x,-27,x+38,36,BLUE,5)
                    for y in (-9,8,21):
                        line([(x+5,y),(x+33,y)],WHITE,3)
                arrow((-16,4),(16,4),TEAL)
                dot(0,-15,7,GOLD)
        elif name in {'form-signed-with-warning','rhyming-lines'}:
            box(-56,-39,57,42,WHITE,6)
            for y in (-20,-4,13,30):
                line([(-47,y),(45,y)],TEAL,3)
                if name=='rhyming-lines':
                    line([(27,y),(44,y)],CORAL,5)
            if name=='form-signed-with-warning':
                poly([(18,-4),(55,36),(-20,36)],GOLD)
                line([(18,7),(18,20)],INK,4)
                dot(18,26,3,INK)
        elif name=='scored-stars':
            for x,fill in ((-47,GOLD),(-23,GOLD),(0,GOLD),(23,WHITE),(47,WHITE)):
                poly([(x+(12 if i%2==0 else 5)*cos(i*pi/5-pi/2),
                       4+(12 if i%2==0 else 5)*sin(i*pi/5-pi/2)) for i in range(10)],fill)
        elif name=='rune-stone':
            poly([(-57,36),(-50,-29),(-18,-46),(21,-43),(54,-24),(62,37)],'#aebfb9')
            for x in (-35,-5,28):
                line([(x,-24),(x,28)],TEAL,4)
                line([(x,-17),(x+14,-7),(x,-1)],TEAL,3)
                line([(x,13),(x+16,1)],TEAL,3)
        elif name=='read-only-chip':
            box(-25,-30,25,35,TEAL,7)
            for x in (-17,-4,10,21):
                line([(x,-42),(x,-30)],GOLD,5)
                line([(x,36),(x,48)],GOLD,5)
            arrow((29,0),(63,0),BLUE)
            line([(-57,-9),(-45,3)],CORAL,5)
            line([(-45,-9),(-57,3)],CORAL,5)
        else:
            box(-55,-24,-8,34,'#dbbbb0',7)
            box(6,-24,57,34,'#d49886',7)
    elif name in {'rattlesnake-shape','lizard-outline','fish-eggs','reef-shallow-water','roots-under-soil','tree-resin-drop',
                  'ripple-rings','water-level-lower','matching-signal'}:
        if name in {'rattlesnake-shape','lizard-outline'}:
            line([(-59,23),(-36,-18),(-15,-13),(-25,26),(8,33),(32,8),(43,-12)],GREEN,12)
            if name=='rattlesnake-shape':
                for x,y in ((-58,21),(-64,28),(-67,35)):
                    dot(x,y,5,TAN)
            else:
                for x,y in ((-26,0),(-26,23),(19,27),(29,15)):
                    line([(x,y),(x-9,y+15)],TEAL,4)
            dot(49,-21,13,TEAL)
            dot(53,-25,3,INK)
        elif name=='fish-eggs':
            box(-60,-32,60,37,WHITE,15)
            for x,y in ((-36,-10),(-14,-9),(9,-10),(32,-10),(-25,10),(-3,12),(22,11),(40,8)):
                dot(x,y,9,'#dfa263')
                dot(x+2,y-3,2,WHITE)
        elif name=='reef-shallow-water':
            box(-62,-46,62,51,BLUE,6)
            line([(-61,-28),(59,-28)],WHITE,3)
            poly([(-60,43),(-38,-6),(-17,5),(0,-16),(19,7),(31,-8),(56,41)],TAN)
            for x,y in ((-25,9),(9,14),(25,21)):
                line([(x,y+14),(x,y-8),(x+8,y-12)],CORAL,5)
        elif name=='roots-under-soil':
            box(-63,-2,63,52,TAN,4)
            line([(0,-48),(0,18)],TEAL,6)
            poly([(0,-26),(-31,-37),(-37,-29),(-25,-18)],GREEN)
            for x,y in ((-44,39),(-21,47),(18,39),(45,45)):
                line([(0,11),(x*.5,y-14),(x,y)],TEAL,4)
        elif name=='tree-resin-drop':
            box(-54,-45,-1,44,TAN,4)
            line([(-35,-35),(-32,-5),(-39,32)],'#a87659',4)
            poly([(11,-8),(24,-22),(26,-3),(42,19),(33,37),(16,33),(6,18)],GOLD)
        elif name=='ripple-rings':
            box(-63,-41,62,46,'#b8d7dd',6)
            for r in (15,30,49):
                line([(r*cos(i*pi/24),14+r*.37*sin(i*pi/24)) for i in range(49)],TEAL,3)
            poly([(0,-34),(-9,-17),(0,-9),(9,-17)],BLUE)
        elif name=='water-level-lower':
            box(-61,-34,61,43,'#d0e1dc',4)
            box(-56,12,57,39,BLUE,2)
            line([(-49,-15),(48,-15)],TEAL,3)
            arrow((44,-11),(44,10),CORAL)
        else:
            poly([(-56,-18),(-19,-18),(-15,-3),(4,6),(20,-4),(22,-18),(58,-18),(58,37),(-56,37)],GREEN)
            poly([(-15,-28),(14,-28),(12,-13),(1,-3),(-12,-11)],GOLD)
    elif name in {'reel-spool','relay-baton','whistle-cue','paint-roller-tool','robot-arm-joints','sacred-box','low-frequency-wave'}:
        if name=='reel-spool':
            box(-34,-31,37,31,BLUE,8)
            box(-43,-39,-25,39,TAN,4)
            box(28,-39,45,39,TAN,4)
            for y in (-21,-9,3,15,24):
                line([(-25,y),(26,y)],TEAL,3)
            line([(38,0),(55,2),(64,19)],GOLD,4)
        elif name=='relay-baton':
            line([(-62,29),(-40,16),(-21,9)],TAN,13)
            line([(62,-30),(39,-17),(14,-7)],TAN,13)
            line([(-34,-15),(37,13)],CORAL,10)
        elif name=='whistle-cue':
            dot(3,9,24,BLUE)
            box(-57,-7,-11,18,TEAL,5)
            dot(3,9,9,WHITE)
            for y in (-31,-2,27):
                line([(34,y),(58,y-6)],CORAL,4)
        elif name=='paint-roller-tool':
            box(-51,-28,45,-9,BLUE,8)
            line([(44,-21),(55,-5),(9,8),(0,22),(0,48)],INK,6)
            box(-8,27,8,52,TAN,5)
        elif name=='robot-arm-joints':
            line([(-40,39),(-18,2),(16,-23),(38,-8)],TEAL,13)
            for x,y in ((-40,38),(-18,2),(16,-23)):
                dot(x,y,10,GOLD)
            line([(39,-9),(47,0),(59,15),(49,21)],INK,4)
            line([(40,-7),(41,8),(39,16)],INK,4)
        elif name=='sacred-box':
            box(-55,-15,55,41,TAN,9)
            box(-57,-26,57,-9,GOLD,6)
            dot(0,12,12,VIOLET)
            for x in (-37,37):
                line([(x,-10),(x,37)],TEAL,4)
        else:
            line([(x,19*sin(x*pi/57)) for x in range(-60,62,3)],VIOLET,7)
    else:
        return False
    return True
