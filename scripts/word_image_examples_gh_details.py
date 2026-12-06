"""Draw physical objects and diagrams used by the vocabulary scenes."""

from math import cos, pi, sin

from word_image_measures import DIGITS, SEGMENTS
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_gh(name, box, dot, line, poly):
    def loc_arrow(a, b, color=CORAL):
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = (dx*dx+dy*dy)**.5
        ux,uy = dx/length,dy/length
        line([a,b],color,4)
        line([(b[0]-10*ux+6*uy,b[1]-10*uy-6*ux),b,
              (b[0]-10*ux-6*uy,b[1]-10*uy+6*ux)],color,3)

    def vessel(x,y,w,fill):
        poly([(x-w,y),(x+w,y),(x+w*.65,y+19),(x-w*.6,y+19)],fill)

    def person_icon(x,y,size=1,fill=TEAL):
        dot(x,y-12*size,10*size,TAN)
        box(x-12*size,y,x+12*size,y+27*size,fill,6)

    if name in {'triangle-hypotenuse','two-equal-parts','one-in-hundred','hectare-square','wide-difference-chart',
                'warming-globe','internal-balance','horizon-line','gravity-between','planet-and-moons'}:
        if name=='triangle-hypotenuse':
            poly([(-46,-42),(-46,41),(51,41)],'#d0e2dd')
            line([(-45,-42),(51,41)],CORAL,6)
            line([(-46,23),(-30,23),(-30,41)],TEAL,4)
        elif name=='two-equal-parts':
            for x in (-31,31):
                box(x-24,-30,x+24,41,BLUE,4)
        elif name=='one-in-hundred':
            for i in range(10):
                for j in range(10):
                    x,y=-50+10*i,-47+10*j
                    box(x,y,x+9,y+9,GOLD if (i,j)==(4,5) else '#c8deda',0)
        elif name=='hectare-square':
            box(-49,-42,28,35,GREEN,0)
            for x in (-40,-22,-5,12):
                line([(x,-38),(x,31)],'#b2c596',3)
            for x,y in ((-33,43),(36,-11)):
                for column,char in enumerate('100'):
                    for key in DIGITS[char]:
                        line([(x+(column*25+px)*.37,y+py*.37) for px,py in SEGMENTS[key]],INK,2)
        elif name=='wide-difference-chart':
            line([(-61,45),(58,45)],TEAL,4)
            box(-43,11,-14,42,BLUE,2)
            box(11,-42,39,42,GOLD,2)
            loc_arrow((52,10),(52,-43))
        elif name=='internal-balance':
            line([(-62,-44),(-62,50),(64,50)],TEAL,3)
            line([(-59,-7),(-37,-29),(-14,7),(12,-21),(38,-36),(61,-13)],BLUE,4)
            line([(-59,26),(-34,27),(-8,24),(14,27),(37,26),(62,25)],CORAL,4)
        elif name=='warming-globe':
            dot(-33,5,35,BLUE)
            poly([(-58,-3),(-49,-19),(-26,-18),(-17,-3),(-29,8),(-31,23),(-50,15)],GREEN)
            line([(2,47),(63,47),(63,-41)],TEAL,3)
            line([(9,38),(18,25),(34,29),(43,4),(55,-17)],CORAL,4)
            loc_arrow((43,4),(55,-17))
        elif name=='horizon-line':
            box(-66,-41,65,47,'#d6e6e4',6)
            dot(13,6,18,GOLD)
            poly([(-65,8),(64,8),(64,48),(-65,48)],GREEN)
            line([(-65,8),(64,8)],TEAL,4)
        elif name=='gravity-between':
            dot(-45,7,20,BLUE)
            dot(43,7,25,TAN)
            loc_arrow((-24,8),(-3,8))
            loc_arrow((17,22),(-4,22))
        else:
            dot(-8,6,30,TAN)
            for y in (-10,3,16):
                line([(-30,y),(15,y)],GOLD,5)
            for x,y in ((-59,27),(-43,-23),(33,-19),(56,22)):
                dot(x,y,5,BLUE)
    elif name in {'highlighted-gene','dna-double-line','plant-inheritance','evolution-apelike','glycerol-chain',
                  'branched-glucose','hadron-cluster','alkaline-ion','red-cell-icon','red-cell-carrier','red-cell-broken'}:
        if name in {'highlighted-gene','dna-double-line'}:
            for i,x in enumerate(range(-59,60,8)):
                dy=24*cos(x*pi/46)
                line([(x,-dy),(x,dy)],GOLD if name=='highlighted-gene' and 6<=i<=10 else '#a5c7c2',5)
            for s,col in ((-1,BLUE),(1,TEAL)):
                line([(x,s*24*cos(x*pi/46)) for x in range(-64,65,2)],col,4)
        elif name=='plant-inheritance':
            for x,y in ((-36,-2),(35,11)):
                line([(x,y-20),(x,y+28)],TEAL,5)
                poly([(x,y+5),(x-16,y-11),(x-24,y-7),(x-17,y+7)],GREEN)
                poly([(x,y+11),(x+17,y-4),(x+29,y+2),(x+17,y+14)],GREEN)
                dot(x,y-23,9,GOLD)
            loc_arrow((-15,42),(17,42))
        elif name=='evolution-apelike':
            line([(-40,40),(-14,18),(-14,-5),(-41,-18)],TEAL,5)
            line([(-14,18),(28,18),(44,-15)],TEAL,5)
            person_icon(44,-28,.82)
            dot(-43,-27,18,TAN)
            dot(-54,-26,9,'#95745e')
        elif name in {'glycerol-chain','branched-glucose'}:
            if name=='glycerol-chain':
                for x in (-39,0,39):
                    line([(x,16),(x,-20)],TEAL,5)
                    dot(x,-23,8,CORAL)
                line([(-39,17),(39,17)],TEAL,5)
                for x in (-39,0,39):
                    dot(x,17,10,BLUE)
            else:
                line([(-60,22),(60,22)],TEAL,5)
                line([(-25,23),(-25,-9),(20,-9),(20,-40),(53,-40)],TEAL,5)
                for x,y in ((-60,22),(-25,22),(10,22),(45,22),(-25,-9),(20,-9),(20,-40),(53,-40)):
                    dot(x,y,8,GOLD)
        elif name=='hadron-cluster':
            for x in (-35,35):
                dot(x,7,28,'#d4e0cf')
                for dx,dy,color in ((0,-11,CORAL),(-12,11,BLUE),(12,10,GOLD)):
                    dot(x+dx,dy+7,7,color)
        elif name=='alkaline-ion':
            dot(-48,4,15,BLUE)
            line([(-53,4),(-43,4)],WHITE,3)
            line([(-48,-1),(-48,9)],WHITE,3)
            dot(6,4,18,CORAL)
            line([(22,3),(41,3)],TEAL,6)
            dot(42,3,11,WHITE)
            line([(-18,-32),(-27,-32),(-27,35),(-18,35)],TEAL,4)
            line([(52,-32),(59,-32),(59,35),(52,35)],TEAL,4)
            line([(61,-43),(71,-43)],CORAL,4)
        else:
            if name=='red-cell-broken':
                poly([(-53,0),(-33,-27),(-7,-33),(0,-10),(-13,3),(2,14),(-2,36),(-36,31)],CORAL)
                for x,y in ((14,-22),(25,12),(43,-5),(53,31)):
                    dot(x,y,5,CORAL)
            else:
                dot(-8,5,38,'#c96b66')
                dot(-7,5,19,'#e8a297')
                if name=='red-cell-carrier':
                    for x,y in ((30,-18),(47,-18),(40,14),(57,14)):
                        dot(x,y,8,BLUE)
                    line([(26,35),(58,35)],TEAL,4)
    elif name in {'galleon-ship','hull-highlight','rim-of-boat','control-at-stern','hatch-on-deck','hovercraft-body',
                  'rotor-in-air','glider-outline','space-telescope','cart-and-box','suitcase-cue','gallon-jug'}:
        if name in {'galleon-ship','hull-highlight','rim-of-boat','control-at-stern','hatch-on-deck','hovercraft-body'}:
            line([(-65,42),(65,42)],BLUE,5)
            vessel(0,12,59,TEAL if name=='hovercraft-body' else TAN)
            if name=='galleon-ship':
                for x,y in ((-38,-30),(-4,-52),(31,-37)):
                    line([(x,y),(x,13)],INK,4)
                    poly([(x-12,y+5),(x+14,y+5),(x+14,y+26),(x-9,y+26)],WHITE)
                box(-55,-4,-34,12,CORAL,3)
            elif name in {'hull-highlight','rim-of-boat'}:
                if name=='hull-highlight':
                    line([(-59,12),(-38,29),(37,29),(57,13)],CORAL,6)
                else:
                    line([(-57,11),(56,11)],CORAL,7)
            elif name=='control-at-stern':
                line([(-41,10),(-49,-21),(-13,-20)],TEAL,6)
                loc_arrow((17,-37),(-14,-23))
            elif name=='hatch-on-deck':
                box(-25,-3,23,13,INK,4)
                poly([(-24,-3),(-19,-37),(27,-34),(23,-3)],BLUE)
            else:
                box(-45,23,44,36,INK,6)
                box(-19,-11,25,12,BLUE,4)
                line([(0,38),(0,53)],TEAL,3)
        elif name in {'glider-outline','rotor-in-air','space-telescope'}:
            if name=='glider-outline':
                poly([(-65,4),(-13,-3),(-8,-49),(3,-45),(9,-5),(64,-1),
                      (61,9),(11,8),(13,37),(-13,37),(-12,8),(-64,15)],'#c4dce1')
            elif name=='rotor-in-air':
                line([(-60,-29),(60,-29)],TEAL,6)
                line([(3,-29),(3,-9)],TEAL,4)
                box(-37,-9,28,19,BLUE,15)
                poly([(26,-4),(56,-18),(58,-8),(27,12)],TAN)
                line([(-28,29),(25,29)],INK,4)
            else:
                dot(-41,28,23,BLUE)
                poly([(-61,21),(-51,8),(-32,12),(-27,23),(-45,24),(-43,43),(-53,38)],GREEN)
                for x in (-8,36):
                    box(x,-47,x+24,26,BLUE,3)
                    for y in (-30,-10,10):
                        line([(x+2,y),(x+22,y)],TEAL,2)
                box(13,-23,41,8,'#bccacc',7)
                dot(27,-22,10,INK)
                for x,y in ((-26,52),(-9,48),(9,40),(28,30),(44,14)):
                    dot(x,y,2.5,TEAL)
        elif name=='gallon-jug':
            box(-63,-28,-12,42,'#c1d9d6',9)
            box(-54,-46,-30,-27,TEAL,4)
            line([(-52,-14),(-31,-14),(-31,8)],INK,5)
            for y in (4,12):
                line([(-7,y),(4,y)],TEAL,3)
            for x,y in ((16,-14),(43,-14),(16,22),(43,22)):
                box(x,y,x+18,y+24,BLUE,4)
        elif name=='cart-and-box':
            line([(-42,-44),(-17,-38),(-4,36),(53,36)],TEAL,8)
            box(3,-19,45,32,TAN,4)
            dot(-4,45,12,INK)
        else:
            box(-50,-22,50,44,TAN,8)
            line([(-19,-23),(-19,-41),(19,-41),(19,-22)],INK,5)
            for x in (-28,29):
                line([(x,-20),(x,41)],TEAL,4)
    elif name in {'gable-wall','art-gallery','hallway-perspective','pointed-cathedral','temple-cue','bunk-room',
                  'haunted-house','living-environment','fence-gap','grass-hill','winter-bear-den','horst-block'}:
        if name=='gable-wall':
            box(-51,1,51,48,TAN,3)
            poly([(-58,1),(0,-47),(58,1)],GOLD)
            line([(-64,3),(0,-51),(64,3)],TEAL,6)
            box(-9,18,9,47,BLUE,2)
        elif name in {'art-gallery','hallway-perspective','bunk-room'}:
            box(-65,-48,66,47,'#dfd8c5',5)
            line([(-65,46),(-22,13),(17,13),(65,46)],TEAL,4)
            if name=='art-gallery':
                for x,y,color in ((-55,-32,GOLD),(-19,-28,TEAL),(18,-37,BLUE)):
                    box(x,y,x+32,y+26,WHITE,2)
                    poly([(x+4,y+23),(x+16,y+7),(x+27,y+23)],color)
            elif name=='hallway-perspective':
                for x,y in ((-57,-27),(37,-31),(-28,-16),(14,-19)):
                    box(x,y,x+19,y+36,TAN,2)
            else:
                for y in (-28,15):
                    box(-47,y,40,y+16,BLUE,4)
                    box(-42,y-9,-15,y+7,WHITE,5)
                line([(38,-30),(38,43)],TEAL,5)
        elif name in {'pointed-cathedral','temple-cue'}:
            box(-42,-2,42,45,TAN,4)
            for x in (-30,0,30):
                if name=='pointed-cathedral':
                    poly([(x-10,33),(x-10,2),(x,-31),(x+10,2),(x+10,33)],TEAL)
                else:
                    box(x-5,-14,x+5,42,WHITE,2)
            poly([(-49,-14),(0,-49),(50,-14)],BLUE)
        elif name=='fence-gap':
            line([(-66,18),(-20,18)],TAN,8)
            line([(23,18),(66,18)],TAN,8)
            for x in (-55,-36,-22,25,41,57):
                line([(x,-21),(x,44)],TEAL,6)
            loc_arrow((2,36),(2,-23))
        elif name in {'grass-hill','living-environment','winter-bear-den','haunted-house'}:
            poly([(-66,46),(-58,25),(-37,6),(0,-7),(29,5),(55,27),(65,47)],GREEN)
            if name=='winter-bear-den':
                poly([(-63,44),(-41,2),(-15,-41),(15,-29),(58,27),(59,45)],TAN)
                poly([(-41,1),(-12,-41),(16,-29),(33,-8),(3,-14),(-14,2)],WHITE)
                dot(2,28,19,INK)
                dot(10,35,11,'#a88164')
            elif name=='haunted-house':
                poly([(-44,42),(-44,-4),(-12,-34),(26,-6),(26,42)],VIOLET)
                box(-33,6,-18,25,GOLD,3)
                box(37,-8,59,29,WHITE,14)
                dot(45,3,2,INK)
                dot(53,3,2,INK)
            else:
                for x,y in ((-41,22),(-13,8),(18,13),(41,22)):
                    line([(x,y+10),(x-5,y),(x,y+4),(x+6,y-5)],TEAL,3)
                if name=='living-environment':
                    box(13,35,57,48,BLUE,3)
                    dot(-23,-14,17,TEAL)
                    line([(-23,1),(-22,29)],TAN,5)
        else:
            for x,y,r in ((-65,-11,-14),(-18,-31,21),(28,-13,65)):
                poly([(x,y),(r,y),(r,48),(x,48)],TAN)
                line([(x+1,y+15),(r-1,y+15)],TEAL,4)
            line([(-13,-34),(-21,45)],CORAL,4)
            line([(28,-34),(23,45)],CORAL,4)
    elif name in {'cattle-and-fly','running-dog','hound-profile','wolf-under-moon','camel-hump','hatched-chick',
                  'whole-egg','fish-in-net','gorgon-face','hairy-patch','tight-mouth','glove-shape','nuts-in-hand'}:
        if name in {'running-dog','hound-profile','wolf-under-moon','camel-hump'}:
            body=TAN if name in {'hound-profile','camel-hump'} else '#97aeb3'
            box(-47,-5,28,21,body,12)
            if name=='camel-hump':
                poly([(-27,-5),(-17,-36),(6,-42),(16,-9)],body)
                loc_arrow((-33,-45),(-13,-28))
            neck_y=-23 if name in {'camel-hump','wolf-under-moon'} else 1
            line([(22,5),(35,neck_y)],body,11)
            dot(43,neck_y,11,body)
            dot(48,neck_y-3,2,INK)
            line([(35,neck_y-7),(32,neck_y-18)],INK,5)
            for x,end in ((-36,-52),(-16,-22),(6,18),(22,47)):
                line([(x,17),(end,39)],INK,5)
            line([(-46,3),(-58,-9),(-65,-19)],INK,4)
            if name=='wolf-under-moon':
                dot(51,-44,12,GOLD)
        elif name=='cattle-and-fly':
            box(-63,3,0,29,TAN,11)
            dot(-4,15,14,'#d4bc9a')
            for x in (-48,-17):
                line([(x,27),(x,46)],INK,4)
            dot(41,-14,13,INK)
            dot(27,-26,10,'#c8e0e1')
            dot(54,-27,10,'#c8e0e1')
            dot(36,-19,5,CORAL)
        elif name in {'whole-egg','hatched-chick'}:
            poly([(-28,12),(-26,-17),(-15,-40),(0,-48),(18,-37),(28,-13),(28,21),
                  (16,43),(-11,42)],'#e4d5b9')
            if name=='hatched-chick':
                dot(1,-9,22,GOLD)
                poly([(17,-13),(37,-7),(18,3)],CORAL)
                dot(8,-14,3,INK)
                line([(-25,10),(-11,2),(0,19),(10,6),(26,12)],WHITE,5)
        elif name=='fish-in-net':
            poly([(-48,-34),(47,-34),(35,36),(-33,36)],'#cae0e1')
            for x in (-31,-14,4,21,38):
                line([(x,-30),(x*.78,30)],TEAL,2)
            for x,y in ((-22,-9),(15,5),(-1,22)):
                poly([(x-12,y),(x+2,y-7),(x+15,y),(x+2,y+8)],BLUE)
        elif name=='gorgon-face':
            dot(0,3,29,TAN)
            for x,y,z in ((-39,-28,-53),(-15,-36,-27),(12,-37,9),(37,-30,48)):
                line([(x*.6,-15),(x,y),(z,y-14)],TEAL,8)
                dot(z,y-14,7,GREEN)
            for x in (-11,11):
                dot(x,-3,3,INK)
        elif name=='hairy-patch':
            box(-53,-17,54,39,'#dfa67d',17)
            for x in (-39,-20,-1,17,37):
                line([(x,21),(x+4,0),(x+9,-23)],INK,3)
        elif name=='tight-mouth':
            dot(0,7,43,TAN)
            for x in (-14,14):
                line([(x-7,-7),(x+6,-11)],INK,4)
            line([(-14,29),(-5,13),(9,23),(16,13)],INK,4)
        elif name=='glove-shape':
            poly([(-30,45),(-37,16),(-59,-1),(-49,-13),(-28,5),(-38,-40),(-25,-46),
                  (-14,-8),(-14,-48),(0,-51),(4,-8),(12,-42),(25,-39),(22,-4),(39,-31),
                  (49,-25),(39,13),(31,45)],BLUE)
        else:
            poly([(-57,30),(-31,16),(-16,20),(0,12),(23,17),(48,4),(58,20),(27,39),(-16,45)],TAN)
            for x,y in ((-25,6),(-8,-4),(10,3),(28,-4)):
                dot(x,y,8,'#b0805e')
    elif name in {'fruit-and-vegetable-stall','grocery-stall','kitchen-gadgets','coffee-grinder','heating-radiator',
                  'hydraulic-pistons','hot-vent','groove-cutaway','gourd-shape','herbal-sprigs','gypsum-rock','small-axe'}:
        if name in {'fruit-and-vegetable-stall','grocery-stall'}:
            box(-56,10,56,48,TAN,4)
            poly([(-62,-15),(-50,-42),(50,-42),(62,-15)],CORAL)
            for x in (-51,51):
                line([(x,-15),(x,10)],TEAL,5)
            for x,color in ((-30,GREEN),(0,CORAL),(30,GOLD)):
                if name=='grocery-stall':
                    box(x-11,-9,x+11,10,color,2)
                else:
                    dot(x,2,10,color)
        elif name=='kitchen-gadgets':
            line([(-48,-38),(-32,31)],TAN,7)
            dot(-45,-29,14,GOLD)
            box(-10,-26,22,24,BLUE,4)
            line([(42,-36),(53,25),(30,35)],TEAL,6)
        elif name=='coffee-grinder':
            box(-30,-5,29,38,TAN,4)
            dot(0,-13,23,BLUE)
            line([(0,-14),(0,-39),(35,-39)],INK,5)
            for x,y in ((-53,-6),(-53,12),(43,29),(53,39),(45,47)):
                dot(x,y,5,'#87614d')
        elif name=='heating-radiator':
            for x in (-46,-25,-3,19,41):
                box(x,-16,x+15,38,'#aebfc1',5)
                line([(x+7,-24),(x+4,-39),(x+9,-48)],CORAL,3)
            line([(-57,29),(62,29)],TEAL,6)
        elif name=='hydraulic-pistons':
            for x,w,y in ((-56,39,7),(8,49,-9)):
                box(x,-35,x+w,42,'#bcd9dd',4)
                box(x+3,y,x+w-3,y+9,TAN,2)
                line([(x+w/2,-49),(x+w/2,y)],INK,5)
            line([(-18,30),(8,30)],BLUE,7)
        elif name=='hot-vent':
            box(-66,-58,66,52,'#bbdade',6)
            poly([(-64,45),(-29,14),(32,15),(65,45)],TAN)
            poly([(-15,21),(-13,-13),(15,-13),(24,21)],INK)
            for x in (-16,1,19):
                line([(x,-15),(x+10,-26),(x-3,-42),(x+10,-51)],CORAL,4)
            for x in (-51,43):
                line([(x,-26),(x+8,-31),(x+16,-26)],WHITE,3)
        elif name=='groove-cutaway':
            poly([(-61,-12),(-29,-28),(64,-28),(38,-10),(37,37),(-61,44)],TAN)
            poly([(-21,-13),(-7,-20),(36,-18),(2,-5),(-3,17),(-16,18)],'#7f6556')
        elif name=='gourd-shape':
            dot(1,23,36,'#d2b776')
            box(-12,-31,12,2,'#d2b776',12)
            dot(0,-25,22,'#cfb975')
            line([(1,-46),(7,-56),(27,-53)],TEAL,4)
        elif name=='herbal-sprigs':
            for x,y in ((-44,17),(-19,31),(12,17)):
                line([(x,y),(x+15,y-43)],TEAL,5)
                poly([(x+1,y-6),(x-8,y-27),(x+13,y-32),(x+13,y-9)],GREEN)
            box(20,11,54,40,'#c6d9be',5)
            line([(53,18),(64,19),(64,29),(55,32)],TEAL,4)
        elif name=='gypsum-rock':
            poly([(-62,22),(-37,-35),(-12,-21),(7,-37),(24,3),(-4,34),(-41,42)],'#ecdfcd')
            box(28,-20,62,38,WHITE,3)
        else:
            line([(-35,52),(17,-28)],TAN,8)
            poly([(4,-32),(29,-45),(55,-23),(40,-7),(13,-10)],'#93aab3')
    elif name in {'guitar-performer','harp-performer','speaks-with-hands','hiker-on-trail','hieroglyph-panel',
                  'dynasty-record','homonym-pair','hyphen-joins','locked-computer','chip-board','machine-panel'}:
        if name in {'guitar-performer','harp-performer','speaks-with-hands','hiker-on-trail'}:
            person_icon(-32,-3,1.25)
            if name=='guitar-performer':
                dot(4,26,18,TAN)
                dot(18,19,14,TAN)
                line([(10,24),(53,-21)],INK,7)
            elif name=='harp-performer':
                poly([(4,41),(9,-46),(58,-5),(60,41)],TAN)
                for x,z in ((18,-32),(28,-25),(38,-18),(48,-9)):
                    line([(x,z),(x,38)],TEAL,3)
            elif name=='speaks-with-hands':
                line([(-28,19),(-7,1),(8,-18)],TAN,8)
                line([(-21,31),(20,24),(32,10)],TAN,8)
                for x,y in ((38,-35),(48,-19),(55,1)):
                    line([(x,y),(x+10,y+2)],CORAL,3)
            else:
                box(-58,-9,-40,26,VIOLET,6)
                line([(-31,27),(-11,45),(5,46)],TEAL,6)
                line([(4,48),(19,32),(41,35),(61,15)],TAN,5)
        elif name in {'hieroglyph-panel','dynasty-record'}:
            box(-63,-48,63,49,'#d2bd97',7)
            if name=='hieroglyph-panel':
                for x,y,c in ((-43,-28,GREEN),(4,-14,TEAL),(33,-27,BLUE)):
                    poly([(x-9,y+18),(x,y-8),(x+17,y+10),(x+4,y+22)],c)
                line([(-53,26),(-37,20),(-22,29),(-5,23),(15,28),(38,21)],TEAL,4)
            else:
                dot(-28,6,26,'#92afa5')
                dot(-28,6,11,'#bed0bd')
                box(13,-24,47,28,TAN,3)
                line([(20,14),(40,14)],TEAL,4)
        elif name in {'homonym-pair','hyphen-joins'}:
            for x in (-55,-35,26,47):
                box(x-9,-12,x+9,10,BLUE,2)
            if name=='hyphen-joins':
                line([(-11,-1),(10,-1)],CORAL,5)
            else:
                box(-14,-44,15,-22,GOLD,3)
                poly([(-59,24),(-43,14),(-30,28),(-16,16),(-2,25),(-28,41)],VIOLET)
                line([(19,41),(53,20)],TAN,8)
        elif name=='locked-computer':
            box(-61,-46,57,34,TEAL,7)
            box(-54,-39,51,27,'#c2dedd',3)
            box(-18,-12,25,23,GOLD,4)
            line([(-11,-11),(-11,-26),(17,-26),(17,-12)],INK,4)
            line([(36,-25),(48,-13)],CORAL,4)
            line([(48,-25),(36,-13)],CORAL,4)
        else:
            box(-61,-41,61,45,TEAL,7)
            for x,y,r in ((-38,-19,7),(5,8,13),(33,-20,10),(40,25,6),(-34,26,8)):
                dot(x,y,r,GOLD if name=='machine-panel' else BLUE)
    elif name=='robe-and-gown':
        for x,color in ((-34,VIOLET),(35,TEAL)):
            poly([(x-14,-42),(x+13,-42),(x+30,-22),(x+22,1),(x+13,-3),
                  (x+21,48),(x-22,48),(x-13,-2),(x-22,1),(x-29,-21)],color)
            line([(x-12,-40),(x,-23),(x+12,-40)],GOLD,4)
            line([(x,0),(x,44)],WHITE,3)
    elif name in {'broken-sound-lines','broken-heart-icon','big-heart-light','fog-lines','splashing-drops',
                  'care-package','dice-cue'}:
        if name=='broken-sound-lines':
            line([(-57,11),(-42,11),(-32,-23),(-20,32),(-11,-3),(3,22),(18,-27),(28,27),(38,8),(63,8)],
                 VIOLET,5)
        elif name in {'broken-heart-icon','big-heart-light'}:
            poly([(0,-12),(-25,-36),(-48,-27),(-54,-3),(-35,22),(0,44),(37,21),(55,-3),
                  (47,-26),(26,-35)],CORAL)
            if name=='broken-heart-icon':
                line([(0,-13),(-12,5),(8,14),(-1,42)],WHITE,5)
            else:
                for x,y in ((-53,-35),(48,-34),(58,20),(-57,21)):
                    loc_arrow((x*.72,y*.7),(x,y),GOLD)
        elif name=='fog-lines':
            for y in (-19,0,21):
                line([(-61,y),(-27,y-9),(9,y+6),(63,y-1)],'#aac7c6',6)
        elif name=='splashing-drops':
            for x,y in ((-40,11),(-12,27),(19,5),(43,23)):
                poly([(x,y-19),(x-8,y-1),(x,y+10),(x+9,y-1)],BLUE)
        elif name=='care-package':
            box(-51,-29,49,42,TAN,7)
            box(-11,-31,10,34,WHITE,3)
            line([(-29,6),(29,6)],CORAL,7)
        else:
            for x,y in ((-34,-26),(24,11)):
                box(x-23,y-23,x+23,y+23,WHITE,7)
                for dx,dy in ((-11,-11),(0,0),(12,11)):
                    dot(x+dx,y+dy,4,TEAL)
    elif name=='small-pebbles':
        for x,y,r in ((-42,10,11),(-9,24,12),(11,-14,9),(44,13,10),(-34,-27,8),(31,36,7)):
            poly([(x-r,y),(x-r*.6,y-r),(x+r*.5,y-r*.77),(x+r,y+3),(x,y+r)],TAN)
    else:
        return False
    return True
