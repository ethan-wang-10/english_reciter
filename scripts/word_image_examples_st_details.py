"""Draw physical objects, diagrams, and settings for the S and T examples."""

from math import cos, pi, sin, sqrt

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_st(name, box, dot, line, poly):
    if name in {'four-petal-emblem','winged-figure','black-cat-path','silent-nod','sealed-envelope','small-bottle'}:
        if name=='four-petal-emblem':
            for x,y in ((-19,0),(19,0),(0,-19),(0,19)):
                dot(x,y,16,CORAL)
            dot(0,0,7,GOLD)
        elif name=='winged-figure':
            poly([(-7,17),(-31,-12),(-53,-19),(-49,6),(-35,18)],VIOLET)
            poly([(7,17),(31,-12),(53,-19),(49,6),(35,18)],VIOLET)
            poly([(-14,7),(14,7),(24,37),(-24,37)],VIOLET)
            dot(0,-9,14,TAN)
            line([(-14,-16),(-13,4)],INK,5)
        elif name=='black-cat-path':
            line([(-62,30),(61,31)],TAN,7)
            box(-34,-7,22,14,INK,8)
            dot(23,-9,13,INK)
            for x in (15,30):
                poly([(x-5,-13),(x,-28),(x+5,-13)],INK)
            line([(-34,3),(-49,-12),(-52,-26)],INK,7)
            for x in (-26,10):
                line([(x,10),(x,28)],INK,6)
        elif name=='silent-nod':
            dot(-20,-8,22,TAN)
            line([(-27,-6),(-11,-3)],INK,3)
            line([(42,-32),(42,4),(34,15)],TEAL,5)
            poly([(34,15),(31,2),(45,11)],CORAL)
        elif name=='sealed-envelope':
            box(-54,-28,55,31,TAN,4)
            line([(-53,-23),(0,14),(52,-23)],TEAL,4)
            dot(0,15,5,CORAL)
        else:
            box(-24,-16,24,40,'#b2cccf',8)
            box(-14,-35,14,-15,TEAL,3)
            box(-17,1,17,20,WHITE,3)
    elif name in {'dark-cavern','mental-iceberg','lower-layer-highlight','subway-cutaway',
                'terraced-hillside','tectonic-plates','barren-planet','green-planet'}:
        if name == 'dark-cavern':
            box(-63,-45,63,45,INK)
            poly([(2,16),(13,-20),(26,-29),(44,-23),(52,20)],'#505e60')
            line([(-34,34),(25,23),(58,35)],TEAL,3)
        elif name == 'mental-iceberg':
            box(-63,-3,63,45,BLUE,4)
            poly([(-25,-2),(7,-40),(34,-3)],WHITE)
            poly([(-25,-2),(34,-2),(29,27),(-9,41),(-39,21)],'#bddae1')
            line([(-62,-2),(62,-2)],TEAL,4)
        elif name in {'lower-layer-highlight','subway-cutaway'}:
            for y,c in ((-25,GREEN),(-8,TAN),(9,GOLD if name=='lower-layer-highlight' else '#957361'),(26,'#a4a098')):
                box(-60,y,60,y+17,c,2)
            if name == 'subway-cutaway':
                box(-32,10,33,34,INK,8)
                box(-18,16,17,30,BLUE,4)
                line([(-13,21),(11,21)],WHITE,4)
        elif name == 'terraced-hillside':
            poly([(-62,40),(-62,19),(-32,19),(-32,3),(-6,3),(-6,-12),(19,-12),(19,-29),(50,-29),(63,40)],GREEN)
            for y,x in ((27,-60),(11,-29),(-5,-2),(-21,23)):
                line([(x,y),(57,y)],TEAL,4)
        elif name == 'tectonic-plates':
            poly([(-59,-3),(-33,-3),(-12,-9),(0,-31),(12,-4),(0,9),(-59,25)],TAN)
            poly([(60,0),(23,0),(16,-5),(3,14),(-20,40),(60,29)],'#ac7c62')
            for d in (-1,1):
                line([(d*59,-23),(d*23,-23)],TEAL,4)
                poly([(d*19,-23),(d*29,-29),(d*29,-17)],CORAL)
        else:
            green = name=='green-planet'
            dot(0,0,44,BLUE if green else TAN)
            for x,y in ((-24,-11),(-6,17),(18,-22),(23,8)):
                if green:
                    poly([(x-10,y),(x-3,y-10),(x+11,y-6),(x+13,y+4),(x+3,y+10)],GREEN)
                else:
                    dot(x,y,6,'#a17b67')
    elif name in {'solid-to-vapor','weak-visual-stimulus','rings-around-center','same-scene-focus','org-chart','north-pole-globe',
                  'two-design-layers','designs-overlaid','cooperative-network','board-game-plan','tangent-circle',
                  'clocks-aligned','clocks-unmatched'}:
        if name == 'solid-to-vapor':
            box(-50,0,-20,31,BLUE,3)
            poly([(-12,15),(5,15),(5,22),(24,10),(5,-2),(5,5),(-12,5)],TEAL)
            for x in (29,39,50):
                line([(x,18),(x+2,1),(x-2,-11),(x+3,-28)],VIOLET,3)
        elif name == 'weak-visual-stimulus':
            box(-59,-34,59,34,'#e1e4d8')
            dot(-26,0,16,BLUE)
            for y in range(-9,10):
                half_width = sqrt(100-y*y)
                line([(34-half_width,y),(34+half_width,y)],'#d6ded2',2)
        elif name in {'same-scene-focus','rings-around-center'}:
            dot(0,0,12,GOLD)
            for a in range(8):
                q = a*pi/4
                dot(42*cos(q),34*sin(q),5,BLUE if name=='rings-around-center' else GOLD)
            if name=='same-scene-focus':
                line([(-31,-43),(-7,-17)],TEAL,5)
        elif name in {'org-chart','cooperative-network'}:
            nodes = ((0,-30),(-40,16),(40,16),(0,27))
            for p in nodes[1:]:
                line([nodes[0],p],TEAL,4)
            if name=='cooperative-network':
                line([nodes[1],nodes[3],nodes[2]],TEAL,4)
            for x,y in nodes:
                box(x-12,y-8,x+12,y+8,GOLD if y<0 else BLUE,3)
        elif name in {'two-design-layers','designs-overlaid'}:
            dot(-23 if name=='two-design-layers' else 1,-2,24,BLUE)
            x = 26 if name=='two-design-layers' else 8
            poly([(x,-26),(x-16,23),(x+22,23)],CORAL)
        elif name == 'board-game-plan':
            box(-53,-41,53,42,TAN)
            for x in range(-34,52,18):
                line([(x,-40),(x,41)],TEAL,2)
            for y in range(-23,41,18):
                line([(-51,y),(51,y)],TEAL,2)
            line([(-30,23),(0,23),(0,-14),(30,-14)],CORAL,4)
            for x,y in ((-30,23),(0,23),(0,-14),(30,-14)):
                dot(x,y,5,GOLD)
        elif name == 'tangent-circle':
            dot(-14,9,32,'#bcdadb')
            line([(-54,-23),(54,-23)],TEAL,4)
            dot(-14,-23,5,CORAL)
        elif name == 'north-pole-globe':
            dot(0,5,43,BLUE)
            for d in (-1,1):
                line([(0,-38),(d*16,-23),(d*29,4),(d*15,29),(0,48)],TEAL,3)
            line([(-43,5),(-22,12),(0,14),(22,12),(43,5)],TEAL,3)
            dot(0,-38,7,CORAL)
        else:
            for x in (-31,31):
                dot(x,2,25,WHITE)
                line([(x,2),(x,2-16)],TEAL,4)
                tip = (x+13,2) if x<0 or name=='clocks-aligned' else (x-12,12)
                line([(x,2),tip],CORAL,4)
    elif name in {'metal-stud','thumbtack-paper','wide-brim-sunhat','subscription-sheet','security-camera-view',
                  'prevention-ribbon','operating-room','hotel-suite','terracotta-vessel','road-tar',
                  'telegram-paper','railway-end-stop','airport-terminal','oil-tanker'}:
        if name == 'metal-stud':
            box(-60,-15,59,27,'#b78e71',5)
            for x in (-42,-12,18,46):
                dot(x,6,8,'#c7d6d1')
        elif name == 'thumbtack-paper':
            box(-37,-23,43,42,WHITE,4)
            line([(-6,-13),(-6,9)],INK,4)
            dot(-6,-15,12,CORAL)
        elif name == 'wide-brim-sunhat':
            poly([(-59,18),(-36,-6),(-14,-7),(-13,-32),(18,-32),(25,-7),(48,-4),(60,15),(31,23),(-28,24)],TAN)
            line([(-15,-10),(22,-10)],TEAL,6)
            dot(43,-32,10,GOLD)
        elif name in {'subscription-sheet','telegram-paper'}:
            for i in range(3):
                x = -58+i*24
                box(x,-25+i*8,x+42,23+i*8,WHITE,3)
                for y in (0,9):
                    line([(x+8,y+i*5),(x+33,y+i*5)],TEAL,3)
            if name=='subscription-sheet':
                box(12,-38,56,-8,CORAL,3)
                for x in (24,34,44):
                    dot(x,-22,3,WHITE)
            else:
                box(19,-18,61,19,BLUE,5)
                line([(19,-4),(42,-4)],INK,4)
        elif name == 'security-camera-view':
            line([(-44,-41),(-44,42)],TAN,12)
            line([(-43,-30),(-21,-13)],TEAL,6)
            poly([(-30,-17),(-13,-30),(8,-24),(22,-4),(1,11),(-16,3)],BLUE)
            line([(18,-4),(46,13)],TEAL,3)
            box(37,14,58,42,WHITE,3)
        elif name == 'prevention-ribbon':
            line([(-11,36),(18,-15),(15,-37),(-6,-44),(-19,-31),(-16,-16),(14,36)],'#746b9e',11)
            box(-60,9,-39,34,WHITE,4)
            poly([(-53,5),(-54,-11),(-46,-3),(-45,6)],GOLD)
        elif name in {'operating-room','hotel-suite'}:
            if name == 'operating-room':
                line([(18,-45),(18,-27),(-17,-27)],TEAL,4)
                box(-39,-28,5,-16,WHITE,5)
                for x in (-32,-18,-5):
                    line([(x,-13),(x,0)],GOLD,3)
                box(-47,12,50,25,BLUE,7)
                line([(0,24),(0,43)],INK,6)
            else:
                box(-62,-42,62,42,'#e7dece',4)
                line([(0,-41),(0,-9)],TEAL,4)
                line([(0,9),(0,42)],TEAL,4)
                box(-48,-30,-14,21,BLUE,6)
                box(-45,-25,-17,-14,WHITE,3)
                box(17,3,54,28,TEAL,5)
                dot(30,-20,6,TAN)
        elif name == 'terracotta-vessel':
            poly([(-25,-32),(25,-32),(18,-17),(37,3),(34,26),(20,39),(-18,39),(-33,28),(-36,4),(-17,-17)],'#b97258')
            line([(-23,-27),(23,-27)],TAN,4)
        elif name == 'road-tar':
            box(-60,-24,60,30,'#979d97',4)
            line([(-59,5),(-28,5)],WHITE,4)
            poly([(-11,7),(-5,-10),(19,-17),(38,-7),(53,-1),(53,14),(33,24),(2,20)],INK)
        elif name == 'railway-end-stop':
            for x in (-21,21):
                line([(x,39),(x,-24)],TEAL,5)
            for y in (-14,0,14,28):
                line([(-29,y),(29,y)],TAN,4)
            box(-32,-35,34,-22,CORAL,2)
            box(40,-38,56,42,'#a1adb0',2)
        elif name == 'airport-terminal':
            box(-61,-28,-16,42,BLUE,5)
            for y in (-15,2,19):
                line([(-54,y),(-26,y)],WHITE,4)
            box(-17,11,21,22,TAN,3)
            poly([(53,-22),(59,-12),(59,21),(53,34),(45,22),(46,-11)],WHITE)
            poly([(31,12),(51,-4),(64,13)],WHITE)
        else:
            poly([(-62,6),(61,6),(47,32),(-47,33)],CORAL)
            box(-47,-18,-29,6,WHITE,3)
            for x,y in ((-15,-5),(5,-4),(27,-5),(45,-4)):
                box(x-7,y-5,x+7,y+7,TAN,3)
            line([(-62,40),(61,40)],BLUE,4)
    elif name in {'tapir-profile','terrier-shape','termite-in-wood','heel-tendon','highlighted-tentacle',
                  'skin-sun-reddened','lemon-taste','thermometer-low-warmth'}:
        if name in {'tapir-profile','terrier-shape'}:
            is_tapir = name=='tapir-profile'
            color = '#a5a29b' if is_tapir else TAN
            box(-55,-14,26,19,color,12)
            dot(33,-10,18,color)
            dot(27,-26,7,color)
            poly([(34,-12),(55,-6),(62,5),(51,13),(37,7)],color)
            if is_tapir:
                line([(53,0),(58,13),(56,22)],color,9)
                box(-17,-12,10,17,'#d5d4c9',6)
            else:
                line([(-55,-8),(-62,-29)],TAN,7)
                line([(27,-19),(21,-1)],'#a97b5b',6)
            dot(40,-15,3,INK)
            for x in (-43,-22,7,25):
                line([(x,13),(x-2,33)],color,9)
        elif name == 'termite-in-wood':
            box(-61,-34,61,34,TAN)
            line([(-57,-21),(-20,-15),(-9,1),(26,19),(59,14)],'#9d6d52',7)
            for x,y in ((-23,-8),(24,12)):
                for off in (0,8,16):
                    dot(x+off,y,5,'#f1d599')
                for dx in (2,9,15):
                    line([(x+dx,y-6),(x+dx,y+6)],INK,2)
        elif name == 'heel-tendon':
            poly([(-21,-53),(16,-53),(5,-1),(5,19),(38,25),(45,38),(19,45),(-23,40),(-31,26),(-26,6)],TAN)
            line([(-19,-38),(-19,-21),(-23,2),(-27,24),(-21,34)],CORAL,7)
        elif name == 'highlighted-tentacle':
            poly([(-63,-3),(-42,-22),(-13,-19),(8,4),(-16,23),(-47,20)],VIOLET)
            for i,y in enumerate((-26,-14,0,14,26)):
                line([(5,4),(24,y-3),(39,y),(55,y+5)],CORAL if i==2 else VIOLET,6 if i==2 else 3)
        elif name == 'skin-sun-reddened':
            dot(-24,-12,22,TAN)
            box(-53,10,10,38,TEAL,6)
            dot(-40,-6,7,CORAL)
            dot(-8,-6,7,CORAL)
            dot(37,-26,12,GOLD)
        elif name == 'lemon-taste':
            dot(-22,-5,24,TAN)
            line([(-34,-8),(-28,-5),(-23,-9)],INK,3)
            line([(-20,7),(-11,13),(-9,5)],CORAL,4)
            dot(34,9,22,GOLD)
            for i in range(6):
                a = i*pi/3
                line([(34,9),(34+18*cos(a),9+18*sin(a))],WHITE,2)
        else:
            box(-9,-44,10,28,WHITE,8)
            dot(1,29,13,BLUE)
            line([(1,22),(1,-2)],BLUE,6)
            for y in (-33,-19,-4,11):
                line([(16,y),(27,y)],CORAL if y==-4 else TEAL,3)
    elif name in {'renewable-cycle','wave-rider','orchestra-concert'}:
        if name == 'wave-rider':
            poly([(-62,36),(-52,4),(-26,-29),(-3,-33),(14,-17),(-9,-11),(-19,6),(16,21),(63,18),(63,42)],BLUE)
            line([(1,21),(51,15)],GOLD,7)
            dot(21,-25,10,TAN)
            line([(21,-14),(24,4),(37,17)],TEAL,7)
            line([(24,4),(12,16)],TEAL,7)
            line([(8,-9),(35,-14),(46,-9)],TEAL,6)
        elif name == 'orchestra-concert':
            for i,x in enumerate((-48,-17,17,48)):
                dot(x,-19,8,TAN)
                box(x-10,-9,x+10,9,TEAL,4)
                if i<2:
                    dot(x+7,6,7,TAN)
                    line([(x+6,6),(x+15,-10)],GOLD,4)
                else:
                    box(x-10,7,x+10,14,GOLD,3)
            dot(0,26,8,TAN)
            line([(-19,36),(0,39),(19,29),(25,14)],TEAL,5)
        else:
            for phase in (0,2*pi/3,4*pi/3):
                arc = [(52*cos(phase+i*.09),36*sin(phase+i*.09)) for i in range(17)]
                line(arc,TEAL,5)
                x,y=arc[-1]
                poly([(x,y),(x+7,y+4),(x+2,y-7)],TEAL)
            dot(2,-11,11,GOLD)
            line([(2,30),(2,7)],GREEN,5)
            poly([(2,17),(-18,4),(-15,16)],GREEN)
            poly([(2,16),(21,2),(21,14)],GREEN)
    else:
        return False
    return True
