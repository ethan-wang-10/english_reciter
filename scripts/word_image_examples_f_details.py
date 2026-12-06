"""Draw the objects and visual distinctions used by the additional examples."""

from math import cos, pi, sin

from word_image_measures import DIGITS, SEGMENTS
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_f(name, box, dot, line, poly):
    if name in {'factor-tiles','fahrenheit-scale','two-week-calendar','daily-habit-loop','document-template',
                'bottom-notes','perspective-board','location-court','fading-waves','continuous-wave','fugue-voices'}:
        if name=='factor-tiles':
            box(-66,-37,-34,-5,BLUE,1)
            for y in (7,24):
                box(-66,y,-34,y+12,TEAL,1)
                box(-29,y,-17,y+12,GOLD,1)
            box(-28,-37,-16,-5,TEAL,1)
            line([(-14,14),(3,14),(-6,6)],CORAL,4)
            box(10,-31,42,1,BLUE,1)
            box(42,-31,54,1,TEAL,1)
            box(54,-31,66,1,TEAL,1)
            box(10,1,42,13,TEAL,1)
            box(42,1,54,13,GOLD,1)
            box(54,1,66,13,GOLD,1)
        elif name=='fahrenheit-scale':
            box(-51,-51,-24,28,'#d8e5e1',7)
            line([(-38,25),(-38,-7)],BLUE,7)
            dot(-38,35,13,BLUE)
            line([(-24,-7),(-1,-7)],TEAL,3)
            for column,char in enumerate('32'):
                for segment in DIGITS[char]:
                    line([(2+(column*25+dx)*.94,-18+dy*.94) for dx,dy in SEGMENTS[segment]],INK,3)
            dot(49,-19,5,WHITE)
            box(36,23,57,43,'#bddde0',4)
        elif name in {'two-week-calendar','daily-habit-loop'}:
            box(-65,-36,65,42,WHITE,6)
            line([(-62,-21),(63,-21)],CORAL,5)
            for y in (-7,22):
                for i,x in enumerate(range(-51,53,17)):
                    dot(x,y,5,GOLD if name=='two-week-calendar' or i in (2,4,6) else '#c7d7d3')
        elif name in {'document-template','bottom-notes'}:
            box(-53,-56,53,54,WHITE,6)
            line([(-36,-39),(35,-39)],TEAL,6)
            for y in (-18,-4,9,21):
                line([(-39,y),(33,y)],BLUE,3)
            line([(-41,32),(42,32)],CORAL,3)
            for x,y in ((-38,42),(-15,43),(7,40)):
                line([(x,y),(x+12,y)],TEAL,3)
            if name=='bottom-notes':
                line([(26,11),(44,23),(44,44),(25,44)],CORAL,3)
        elif name=='perspective-board':
            box(-60,-37,61,41,'#c5dbd6',6)
            line([(-53,33),(47,-31)],TEAL,3)
            line([(56,32),(47,-31)],TEAL,3)
            for x,y,w in ((-29,21,53),(24,-10,25)):
                line([(x,y),(x+w,y)],CORAL,5)
        elif name=='location-court':
            box(-55,-33,55,40,GREEN,5)
            box(-45,-25,45,32,GREEN,1)
            line([(-44,3),(45,3)],WHITE,3)
            dot(0,3,8,GOLD)
        elif name=='fugue-voices':
            for x,y,color in ((-55,-37,BLUE),(-24,-2,VIOLET),(6,33,CORAL)):
                line([(-63,y),(62,y)],'#bdcfcc',2)
                for j,offset in enumerate((4,-5,-12,0)):
                    a,b=x+14*j,y+offset
                    dot(a,b,4,color)
                    line([(a+4,b),(a+4,b-13)],color,3)
        else:
            colors=('#669eb8','#89b2ba','#b7cfd0') if name=='fading-waves' else (BLUE,BLUE,BLUE)
            for i,color in enumerate(colors):
                cy=-29+i*26
                line([(x,cy+8*sin(x*pi/25)) for x in range(-56,58,3)],color,4-i*.8)
    elif name in {'fault-rock-layers','frame-supports','bridge-cue','farmhouse-cue','fresco-wall','stacked-firewood',
                  'figurine-shelf','fir-tree','fungus-body'}:
        if name=='fault-rock-layers':
            for y,color in ((-37,'#b48366'),(-11,'#d9bc93'),(15,'#8ca99d')):
                poly([(-65,y),(-11,y),(-21,y+24),(-65,y+24)],color)
                poly([(8,y+19),(64,y+19),(64,y+43),(-2,y+43)],color)
            line([(17,-48),(-29,57)],CORAL,4)
        elif name=='frame-supports' or name=='bridge-cue':
            anchors=[(-63,34),(-37,-18),(1,-29),(39,-16),(64,35)]
            line(anchors,TEAL,5)
            line([(-62,35),(64,35)],TAN,6)
            for i,x in enumerate((-44,-17,16,46)):
                y=(-3,-22,-24,-4)[i]
                line([(x,y),(x,33)],TAN,4)
        elif name=='farmhouse-cue':
            poly([(-47,41),(-47,-3),(-4,-32),(32,-4),(32,41)],TAN)
            poly([(-56,-3),(-3,-40),(43,-4),(24,-4),(-4,-26),(-44,-3)],CORAL)
            box(-14,14,12,40,TEAL,3)
            for x in (34,48,63):
                line([(x,17),(x,47)],INK,4)
            line([(34,25),(66,25)],TAN,4)
        elif name=='fresco-wall':
            box(-59,-47,59,51,'#dab997',5)
            box(-51,-39,37,43,'#e6d8b9',5)
            poly([(-45,36),(-17,-18),(11,11),(31,-2),(36,38)],GREEN)
            dot(12,-21,10,GOLD)
            line([(43,39),(57,-9)],TEAL,6)
        elif name=='stacked-firewood':
            for x,y in ((-39,21),(1,21),(42,21),(-22,-4),(19,-4),(0,-29)):
                box(x-17,y-16,x+42,y+16,TAN,6)
                dot(x-8,y,12,'#e0bf91')
                dot(x-8,y,5,'#a97556')
        elif name=='figurine-shelf':
            line([(-65,48),(65,48)],TAN,6)
            for x,y,r,color in ((-34,-6,11,'#bbd0c6'),(1,-24,14,'#aebfc2'),(37,-5,10,'#c7b1cb')):
                dot(x,y,r,color)
                poly([(x-14,37),(x-11,y+10),(x+11,y+10),(x+15,37)],color)
        elif name=='fir-tree':
            line([(0,17),(0,53)],TAN,7)
            for y,w in ((26,58),(8,46),(-9,33),(-27,20)):
                poly([(-w,y),(0,y-36),(w,y)],GREEN)
            for x,y in ((-17,-7),(20,11),(6,-30)):
                box(x-3,y-12,x+3,y+4,TAN,4)
        else:
            box(-12,-17,13,36,'#ddc6a5',9)
            poly([(-54,-16),(-41,-38),(-19,-52),(17,-51),(41,-37),(56,-16)],CORAL)
            for x,y in ((-41,44),(-14,55),(20,52),(46,45)):
                line([(0,31),(x*.5,39),(x,y)],TEAL,3)
    elif name in {'cat-profile','cat-family','finch-cue','birds-in-v','nest-cue','flea-profile','single-cell-tail',
                  'faun-character','ship-formation','flattened-dough','risen-dough','pie-slice-cut','foam-on-liquid'}:
        if name in {'cat-profile','cat-family'}:
            cats=[(0,2,27,TAN)] if name=='cat-profile' else [(-35,7,21,'#b79077'),(34,7,23,GOLD)]
            for x,y,r,color in cats:
                poly([(x-r,y-4),(x-r+4,y-r-14),(x-5,y-r),(x+6,y-r),
                      (x+r-4,y-r-14),(x+r,y-4),(x+r*.7,y+r),(x-r*.7,y+r)],color)
                for dx in (-7,7):
                    dot(x+dx,y-1,2,INK)
        elif name in {'finch-cue','birds-in-v','nest-cue'}:
            if name=='finch-cue':
                dot(-9,12,29,'#b99b76')
                dot(16,-13,22,'#a98b75')
                poly([(29,-20),(50,-6),(29,3)],GOLD)
                dot(22,-17,3,INK)
                line([(-39,45),(41,45)],TAN,5)
            elif name=='birds-in-v':
                for x,y in ((0,-35),(-21,-14),(21,-14),(-42,8),(42,8),(-61,29),(61,29)):
                    line([(x-13,y),(x-5,y+4),(x,y+1),(x+7,y+4),(x+13,y)],TEAL,4)
            else:
                poly([(-53,-7),(52,-7),(35,25),(-35,25)],TAN)
                line([(-37,9),(39,9)],TEAL,3)
        elif name in {'flea-profile','single-cell-tail'}:
            if name=='flea-profile':
                dot(-3,-4,26,'#b08367')
                dot(-33,-12,12,TAN)
                for x,y in ((-14,13),(4,16),(18,8)):
                    line([(x,y),(x+18,y+13),(x+6,y+38),(x+27,y+39)],INK,4)
            else:
                box(-60,-26,24,27,'#b4ccb8',25)
                for x,y in ((-43,-10),(-20,5),(6,-9)):
                    dot(x,y,5,BLUE)
                line([(27,0),(39,-8),(52,4),(50,18),(58,36),(69,29)],TEAL,5)
        elif name=='faun-character':
            dot(0,-32,15,TAN)
            for s in (-1,1):
                line([(s*11,-44),(s*17,-56)],CORAL,5)
                line([(s*11,8),(s*23,27),(s*14,47),(s*24,48)],TAN,9)
            box(-22,-15,22,14,VIOLET,8)
        elif name=='ship-formation':
            for x,y in ((-35,20),(1,-6),(45,-31)):
                poly([(x-24,y),(x+23,y),(x+14,y+16),(x-15,y+16)],BLUE)
                line([(x,y-19),(x,y)],INK,3)
            line([(-63,39),(67,39)],TEAL,4)
        elif name in {'flattened-dough','risen-dough'}:
            size=-30 if name=='risen-dough' else -7
            poly([(-58,18),(-46,size+10),(-26,size),(9,size),(38,size+7),(56,17),(29,34),
                  (-33,34)],'#e2c59e')
            if name=='risen-dough':
                for x,y in ((-27,5),(0,13),(18,0),(35,17)):
                    dot(x,y,5,WHITE)
        elif name=='pie-slice-cut':
            poly([(-60,16),(-31,-28),(22,-35),(58,-8),(12,26)],'#d3a377')
            poly([(-60,17),(12,27),(58,-8),(54,10),(13,43),(-58,33)],CORAL)
            line([(-55,29),(12,37),(54,1)],GOLD,5)
        else:
            box(-59,4,58,51,'#b9d8dd',7)
            for x,y,r in ((-41,3,11),(-24,-8,14),(-5,-1,15),(17,-13,15),(38,-4,13),(48,7,10)):
                dot(x,y,r,WHITE)
    elif name in {'forceps-tool','finger-moves-dust','seatbelt-open','seatbelt-closed','optical-fiber',
                  'fibers-cue','trumpet-sound','flute-player','fricative-mouth'}:
        if name=='forceps-tool':
            line([(-57,-23),(19,2),(47,18)],TEAL,8)
            line([(-57,26),(16,23),(47,18)],BLUE,8)
            dot(54,18,5,GOLD)
        elif name=='finger-moves-dust':
            line([(-61,28),(-42,7),(-18,8),(0,-11),(15,-18)],TAN,16)
            line([(18,-18),(45,-26),(64,-29)],TEAL,3)
            dot(52,-30,5,GOLD)
        elif name in {'seatbelt-open','seatbelt-closed'}:
            open_belt=name=='seatbelt-open'
            line([(-62,22),(-30,5)],BLUE,11)
            line([(61,-16),(25,-1)],BLUE,11)
            box(-41,-11,-5,20,TEAL,5)
            box(10 if open_belt else -8,-11,38,20,TAN,4)
            box(-37,-6,-26,6,CORAL,3)
            if open_belt:
                line([(7,28),(-6,30),(1,36)],CORAL,3)
        elif name in {'optical-fiber','fibers-cue'}:
            if name=='optical-fiber':
                box(-62,-29,63,29,'#c3dbe2',7)
                line([(-59,-18),(61,-18)],BLUE,3)
                line([(-59,18),(61,18)],BLUE,3)
                line([(-59,-6),(-43,18),(-19,-18),(5,18),(29,-18),(53,18),(61,6)],GOLD,4)
            else:
                for y in (-24,0,24):
                    line([(-61,y),(-29,y+8),(6,y-1),(35,y-4),(63,y+4)],GREEN,6)
        elif name=='trumpet-sound':
            line([(-61,-19),(-32,-19),(-24,-6),(12,-6)],TAN,8)
            poly([(6,-10),(36,-34),(36,19),(5,-2)],GOLD)
            for y in (-22,1,21):
                line([(46,y),(65,y*1.25)],CORAL,4)
        elif name=='flute-player':
            dot(-31,-22,23,TAN)
            box(-44,6,-3,54,TEAL,7)
            line([(-16,-6),(62,-6)],BLUE,8)
            for x in (-2,12,26,40,53):
                dot(x,-6,3,WHITE)
            line([(-18,22),(6,9),(16,-5)],TAN,5)
            line([(-4,28),(25,9),(34,-4)],TAN,5)
        else:
            poly([(-60,-34),(-27,-28),(-6,-18),(7,-13),(6,-3),(-5,1),(-22,2),(-57,15)],TAN)
            poly([(-60,38),(-29,25),(-7,11),(7,12),(8,22),(-19,42),(-60,48)],TAN)
            for y in (2,13,24):
                line([(14,y),(39,y+5),(63,y+3)],BLUE,3)
    elif name in {'blank-face','face-freckles','child-with-frown','curling-lock','mentor-gesture','worried','playing',
                  'fission-nucleus','duck-side'}:
        if name in {'blank-face','face-freckles','child-with-frown','worried'}:
            dot(0,1,42,TAN)
            if name!='blank-face':
                for x in (-14,14):
                    dot(x,-8,3,INK)
                line([(-10,17),(0,12),(11,17)],TEAL,3)
            if name=='face-freckles':
                for x,y in ((-24,4),(-16,1),(-9,7),(8,6),(16,3),(18,10),(24,6)):
                    dot(x,y,2,'#906757')
            elif name=='child-with-frown':
                line([(-25,-28),(-6,-21)],INK,5)
                line([(7,-21),(25,-28)],INK,5)
        elif name=='curling-lock':
            line([((43-i*.75)*cos(i*pi/13), (43-i*.75)*sin(i*pi/13)) for i in range(46)],'#826055',7)
        elif name=='mentor-gesture':
            for x,y,r,col in ((-29,-12,17,TEAL),(24,14,13,BLUE)):
                dot(x,y,r,TAN)
                box(x-r,y+r,x+r,y+r+19,col,6)
            line([(-22,13),(-6,1),(12,2)],TAN,5)
        elif name=='playing':
            dot(-37,-16,13,TAN)
            line([(-37,-1),(-30,16),(-45,36)],TEAL,7)
            line([(-29,18),(-5,23),(4,13)],TEAL,6)
            dot(26,16,11,WHITE)
        elif name=='duck-side':
            dot(-10,15,24,'#d8cfb2')
            dot(20,-7,16,'#d9e1cc')
            poly([(27,-14),(55,-7),(49,1),(28,3)],GOLD)
            dot(23,-12,2,INK)
        else:
            for x,y,fill in ((-12,-21,CORAL),(12,-19,BLUE),(-27,3,BLUE),(0,2,CORAL),(27,3,BLUE),
                             (-11,24,BLUE),(14,23,CORAL)):
                dot(x,y,12,fill)
    else:
        return False
    return True
