"""Draw the distinctive objects and diagrams for these example scenes."""

from math import atan2, cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_no(name, box, dot, line, poly):
    def arrow(a,b,color=CORAL):
        angle=atan2(b[1]-a[1],b[0]-a[0])
        line([a,b],color,4)
        line([(b[0]-10*cos(angle+.55),b[1]-10*sin(angle+.55)),b,
              (b[0]-10*cos(angle-.55),b[1]-10*sin(angle-.55))],color,3)

    def face(x,y,fill=TEAL):
        dot(x,y-15,11,TAN)
        box(x-11,y-3,x+11,y+24,fill,7)

    def polygon_points(sides,r,x=0,y=0):
        return [(x+r*cos(i*2*pi/sides-pi/2),y+r*sin(i*2*pi/sides-pi/2)) for i in range(sides)]

    if name in {'nonagon-outline','northwest-marked','oblique-line','graph-node-marked','no-less-baseline',
                'vertical-coordinate','energy-in-steps','different-kinds-and-counts','quotient-groups',
                'outward-arrows','floor-to-top','duration-comparison','tilt-board','place-value-counter'}:
        if name=='nonagon-outline':
            vertices=polygon_points(9,45)
            poly(vertices,'#c7ded8')
            for x,y in vertices:
                dot(x,y,3,CORAL)
        elif name=='northwest-marked':
            box(-60,-43,61,47,'#cfe2d7',5)
            box(-56,-40,-1,1,GOLD,3)
            line([(-56,2),(56,2)],TEAL,3)
            line([(0,-40),(0,44)],TEAL,3)
            arrow((-2,18),(-39,-28))
        elif name=='oblique-line':
            line([(-59,39),(61,39)],TEAL,4)
            line([(-51,34),(54,-35)],CORAL,6)
        elif name=='graph-node-marked':
            for x,y in ((-50,-32),(-50,21),(24,-33),(51,9),(25,35)):
                line([(0,4),(x,y)],TEAL,4)
                dot(x,y,6,BLUE)
            dot(0,4,12,GOLD)
        elif name=='no-less-baseline':
            line([(-62,13),(61,13)],TEAL,4)
            dot(-15,13,8,GOLD)
            arrow((-16,-5),(61,-5),CORAL)
            for x in (-48,-15,17,46):
                line([(x,6),(x,20)],INK,3)
        elif name=='vertical-coordinate':
            line([(-64,40),(60,40)],TEAL,3)
            line([(-36,46),(-36,-43)],TEAL,3)
            dot(36,-16,7,GOLD)
            arrow((29,-16),(-33,-16),CORAL)
            dot(-36,-16,5,CORAL)
        elif name=='energy-in-steps':
            for i,length in enumerate((48,63,81,100)):
                y=38-i*23
                line([(-54,y),(-54+length,y)],TEAL,5)
                dot(-54+length*.55,y,5,GOLD)
            arrow((61,39),(61,-32))
        elif name in {'different-kinds-and-counts','place-value-counter','quotient-groups'}:
            if name=='quotient-groups':
                for i,x in enumerate((-42,0,42)):
                    box(x-17,-29,x+17,29,GOLD if i==1 else '#d5e5de',5)
                    for dx,dy in ((-6,-12),(6,-12),(-6,12),(6,12)):
                        dot(x+dx,dy,4,BLUE)
            elif name=='place-value-counter':
                box(-63,-36,61,36,'#d7e7df',5)
                line([(-17,-32),(-17,32)],TEAL,4)
                dot(-41,1,7,GOLD)
                for i in range(10):
                    dot(-7+(i%5)*13,-10+(i//5)*21,4,BLUE)
                arrow((22,51),(-43,51),CORAL)
            else:
                poly([(-56,-25),(-41,-44),(-24,-25),(-24,-10),(-56,-10)],GOLD)
                dot(-41,18,13,BLUE)
                for i in range(5):
                    dot(9+(i%3)*18,-14+(i//3)*25,5,GOLD if i<3 else BLUE)
        elif name in {'outward-arrows','floor-to-top'}:
            box(-28,-22,29,31,'#c9ded8',5)
            if name=='outward-arrows':
                for a,b in (((-11,4),(-63,4)),((13,4),(66,4)),((0,-10),(0,-56)),((0,21),(0,57))):
                    arrow(a,b)
            else:
                dot(19,-36,10,GOLD)
                arrow((-57,31),(-57,-34))
                arrow((-55,-34),(5,-34))
        elif name=='duration-comparison':
            line([(-57,-17),(24,-17)],BLUE,6)
            line([(-57,21),(62,21)],TEAL,6)
            for x,y in ((-57,-17),(24,-17),(-57,21),(62,21)):
                dot(x,y,6,GOLD)
        else:
            line([(-57,5),(57,41)],TAN,8)
            poly([(-16,49),(0,23),(16,49)],TEAL)
            arrow((35,-19),(52,21))
    elif name in {'nebula-cloud','quasar-core','satellite-orbit','atom-center-mark','nuclear-particles',
                  'oxide-bond-model','ozone-atmosphere','osmosis-vessel','space-agency-us','sun-shadow'}:
        if name in {'nebula-cloud','quasar-core'}:
            box(-64,-49,65,48,'#384b63',7)
            for x,y in ((-48,-32),(-26,30),(-7,-29),(28,-33),(48,28),(54,-7)):
                dot(x,y,3,WHITE)
            for x,y,r,color in ((-26,-5,19,VIOLET),(-3,8,24,BLUE),(22,7,21,TEAL)):
                dot(x,y,r,color)
            if name=='quasar-core':
                dot(2,5,14,GOLD)
                line([(7,-4),(45,-37)],CORAL,7)
                line([(-3,15),(-30,38)],CORAL,6)
        elif name in {'atom-center-mark','nuclear-particles'}:
            if name=='atom-center-mark':
                dot(-5,2,47,'#dce9e3')
                dot(-5,2,29,'#d3e4dd')
                dot(28,-24,7,BLUE)
                dot(-36,32,5,BLUE)
            points=((-18,-7,CORAL),(1,-12,BLUE),(-20,16,BLUE),(5,11,CORAL))
            for x,y,fill in points:
                dot(x,y,11,fill)
                if fill==CORAL:
                    line([(x-4,y),(x+4,y)],WHITE,2)
                    line([(x,y-4),(x,y+4)],WHITE,2)
            arrow((58,-34),(13,-16) if name=='nuclear-particles' else (10,1),TEAL)
        elif name in {'oxide-bond-model','ozone-atmosphere'}:
            for x,y,fill in ((-33,19,CORAL),(0,-11,CORAL if name=='ozone-atmosphere' else BLUE),(34,18,CORAL)):
                dot(x,y,13,fill)
            line([(-23,10),(-7,-4)],TEAL,4)
            line([(8,-4),(24,10)],TEAL,4)
            if name=='ozone-atmosphere':
                line([(-54,41),(-20,32),(11,33),(54,43)],BLUE,5)
                arrow((54,-42),(48,-15),GOLD)
        elif name=='osmosis-vessel':
            box(-63,-40,63,45,'#bcdbe0',6)
            for y in range(-33,38,11):
                line([(0,y),(0,y+5)],TEAL,4)
            for x,y in ((-39,-13),(-35,20),(17,-19),(31,-8),(44,16),(27,31),(47,-27)):
                dot(x,y,5,GOLD)
            arrow((-48,34),(32,34))
        elif name=='satellite-orbit':
            dot(-13,3,35,BLUE)
            poly([(-38,-4),(-30,-23),(-8,-20),(3,-4),(-10,14),(-32,16)],GREEN)
            path=[(54*cos(i*pi/28),3+24*sin(i*pi/28)) for i in range(57)]
            for i in range(0,54,4):
                line(path[i:i+3],TEAL,3)
            box(43,-19,60,-5,GOLD,3)
        elif name=='space-agency-us':
            box(-52,-37,48,27,WHITE,3)
            for i in range(0,13,2):
                y=-35+i*4.7
                line([(-50,y),(46,y)],CORAL,3)
            box(-51,-37,-6,-7,BLUE,1)
            for x,y in ((-42,-30),(-24,-29),(-31,-18),(-14,-19)):
                dot(x,y,2,WHITE)
        else:
            dot(11,-18,22,GOLD)
            for x,y,r in ((-27,7,17),(-3,-5,23),(22,4,20),(42,11,16)):
                dot(x,y,r,'#d0dedb')
    elif name in {'observatory-dome','oceanarium-window','road-over-road','shoreline-offshore','storybook-ark',
                  'yacht-side','multiple-towers','desert-oasis','overgrown-ground','cactus-cue'}:
        if name=='observatory-dome':
            dot(-4,-3,34,'#b1c6ca')
            box(-51,2,51,42,TAN,5)
            line([(-7,-4),(31,-39)],TEAL,5)
        elif name=='oceanarium-window':
            box(-61,-44,62,43,BLUE,9)
            for x,y in ((-31,-16),(1,11),(35,-11)):
                poly([(x-12,y),(x+3,y-8),(x+15,y),(x+2,y+8)],GOLD)
            face(-47,38)
            face(38,38)
        elif name=='road-over-road':
            line([(-56,43),(54,-33)],TAN,17)
            line([(-63,-16),(-28,-16),(6,-13),(53,10),(63,10)],TEAL,13)
            for x in (-22,21):
                line([(x,-7),(x,40)],INK,5)
        elif name in {'shoreline-offshore','desert-oasis','overgrown-ground','cactus-cue'}:
            if name=='shoreline-offshore':
                box(-61,-42,61,46,BLUE,5)
                poly([(-61,-41),(-14,-41),(-23,2),(-8,39),(-60,43)],GREEN)
                line([(35,-15),(35,36)],TEAL,6)
                for x,y in ((22,-11),(47,-10),(35,-36)):
                    line([(35,-15),(x,y)],WHITE,4)
            elif name=='desert-oasis':
                box(-61,-42,61,43,'#dec295',6)
                poly([(-28,20),(-10,9),(23,11),(49,22),(31,38),(-10,36)],BLUE)
                for x,y in ((-30,-22),(31,-28)):
                    line([(x,y),(x,y+43)],TAN,6)
                    line([(x-21,y+8),(x,y),(x+23,y+6)],GREEN,7)
            else:
                poly([(-61,43),(-33,26),(31,26),(60,45)],TAN)
                for x in (-28,3,37):
                    line([(x,35),(x,-35 if name=='cactus-cue' else -13)],GREEN,9)
                    line([(x,12),(x-13,4),(x-13,-8)],TEAL,6)
        elif name=='multiple-towers':
            for x in (-40,0,40):
                line([(x-12,42),(x,-39),(x+12,42)],TEAL,4)
                line([(x-9,27),(x+8,27)],TAN,3)
        else:
            poly([(-64,13),(63,13),(46,35),(-49,35)],TAN)
            if name=='storybook-ark':
                box(-20,-19,39,13,WHITE,6)
                poly([(-37,-17),(6,-46),(48,-17)],CORAL)
                face(-46,1)
                for x in (4,27):
                    dot(x,-1,6,TAN)
            else:
                poly([(-42,13),(-40,-8),(24,-8),(48,13)],WHITE)
                poly([(-29,-8),(-24,-29),(13,-29),(30,-8)],WHITE)
                for x in (-32,-17,-2,13):
                    line([(x,2),(x+7,2)],BLUE,5)
                line([(-21,-19),(17,-19)],BLUE,6)
            line([(-64,47),(64,47)],BLUE,4)
    elif name in {'octopus-arms','orchid-blossom','oak-leaf-acorn','owl-face','ribbon-oarfish',
                  'ochre-sample','opal-stone','quartz-point','small-shade-difference'}:
        if name=='octopus-arms':
            for i,x in enumerate((-56,-40,-24,-8,8,24,40,56)):
                end_y=38+(i%2)*7
                line([(x*.34,10),(x*.63,24),(x,23),(x,end_y)],CORAL,8)
                dot(x,end_y-5,3,GOLD)
            dot(0,-12,32,CORAL)
            for x in (-11,11):
                dot(x,-12,3,INK)
        elif name=='orchid-blossom':
            for i in range(5):
                angle=i*2*pi/5
                dot(30*cos(angle),-3+24*sin(angle),18,'#c899b7')
            dot(0,2,12,GOLD)
            poly([(-18,1),(19,1),(24,27),(0,38),(-19,20)],VIOLET)
        elif name=='oak-leaf-acorn':
            poly([(-39,37),(-53,16),(-40,9),(-54,-6),(-34,-13),(-36,-30),(-18,-27),(-11,-47),
                  (3,-30),(19,-33),(15,-10),(34,-7),(23,12),(10,11),(3,33)],GREEN)
            line([(-43,37),(3,-28)],TEAL,4)
            dot(45,17,16,TAN)
            box(32,-3,56,9,'#977155',3)
        elif name=='owl-face':
            dot(0,6,43,TAN)
            for x in (-17,17):
                dot(x,-2,13,WHITE)
                dot(x,-2,5,INK)
            poly([(-8,11),(9,11),(0,25)],GOLD)
        elif name=='ribbon-oarfish':
            poly([(-64,4),(-40,-13),(33,-9),(64,7),(31,15),(-37,20)],'#bfd5db')
            line([(-55,-4),(-37,-19),(2,-14),(42,-11),(62,5)],CORAL,5)
            line([(-53,-7),(-58,-31),(-45,-15)],CORAL,3)
            dot(-46,2,4,INK)
        elif name in {'ochre-sample','small-shade-difference'}:
            palette=('#af8052','#bb885c') if name=='ochre-sample' else ('#9bb9b9','#a8c3c1')
            for x,color in zip((-46,10),palette,strict=True):
                box(x,-24,x+42,34,color,7)
        elif name=='opal-stone':
            poly(polygon_points(8,47),'#d6e1d6')
            for x,y,color in ((-21,-12,VIOLET),(19,0,BLUE),(1,23,GOLD),(-16,12,CORAL)):
                poly([(x-9,y),(x+1,y-9),(x+11,y),(x+1,y+5)],color)
        else:
            for x,y in ((-30,5),(1,-18),(28,5)):
                poly([(x-13,y+31),(x-13,y-5),(x,y-25),(x+13,y-5),(x+12,y+31)],'#c7dde2')
                line([(x,y-23),(x,y+28)],WHITE,3)
    elif name in {'yin-sign','yang-sign','folded-crane','folded-napkin','photo-negative','nutcracker-tool',
                  'pin-game','five-cradles','questionnaire-sheet','role-card','olympic-competition',
                  'unclothed-figure','protest-signs','long-reaching-hand'}:
        if name in {'yin-sign','yang-sign'}:
            dot(0,2,42,WHITE)
            vertices=[(41*cos(-pi/2+i*pi/24),2+41*sin(-pi/2+i*pi/24)) for i in range(25)]
            poly([*vertices,(0,43),(0,-39)],INK)
            dot(0,-19,20,INK)
            dot(0,23,20,WHITE)
            dot(0,-19,5,WHITE)
            dot(0,23,5,INK)
            if name=='yin-sign':
                arrow((60,-43),(29,-23))
            else:
                arrow((-62,38),(-27,18))
        elif name in {'folded-crane','folded-napkin'}:
            if name=='folded-crane':
                poly([(-64,-23),(-21,-10),(7,-25),(46,-43),(61,-32),(41,-23),(26,10),(49,29),
                      (1,38),(-20,13),(-50,19)],BLUE)
                line([(-21,-10),(26,10),(1,38)],WHITE,3)
            else:
                dot(29,7,30,WHITE)
                poly([(-63,26),(-29,-31),(0,-16),(-29,38)],VIOLET)
                line([(-32,-23),(-56,22),(-32,31)],WHITE,3)
        elif name=='photo-negative':
            for x,paper,ink in ((-34,WHITE,INK),(35,INK,WHITE)):
                box(x-25,-25,x+25,32,paper,4)
                poly([(x-16,15),(x,-12),(x+16,15)],ink)
                dot(x+13,-13,4,ink)
        elif name=='nutcracker-tool':
            line([(-58,-31),(21,1),(60,22)],TEAL,8)
            line([(-58,32),(21,-1),(61,-22)],BLUE,8)
            dot(5,1,15,TAN)
        elif name=='pin-game':
            for col,x in enumerate((-27,1,29)):
                for row,y in enumerate((-28,-1,26)):
                    box(x-6,y-12,x+6,y+10,GOLD if (col,row)==(2,2) else WHITE,5)
            dot(-51,40,11,BLUE)
        elif name=='five-cradles':
            for i,(x,y) in enumerate(((-40,-16),(0,-18),(41,-18),(-20,23),(22,23))):
                box(x-14,y-2,x+14,y+21,GOLD if i==4 else TAN,6)
                dot(x-4,y,6,WHITE)
        elif name in {'questionnaire-sheet','role-card'}:
            box(-55,-42,55,46,WHITE,6)
            for y in (-20,2,24):
                line([(-28,y),(32,y)],TEAL,4)
                box(-44,y-5,-34,y+6,BLUE,2)
        elif name=='olympic-competition':
            for x,y,fill in ((-33,-11,BLUE),(0,-11,INK),(33,-11,CORAL),(-16,11,GOLD),(16,11,GREEN)):
                points=[(x+18*cos(i*pi/24),y+18*sin(i*pi/24)) for i in range(49)]
                line(points,fill,4)
        elif name=='unclothed-figure':
            dot(0,-34,16,'#c8c5b5')
            poly([(-19,-14),(-29,9),(-15,26),(-13,51),(13,51),(15,26),(29,9),(18,-14)],'#c8c5b5')
        elif name=='protest-signs':
            for x in (-38,1,40):
                line([(x,-6),(x,44)],INK,4)
                box(x-16,-37,x+16,-5,WHITE,4)
                line([(x-9,-22),(x+9,-22)],CORAL,4)
        else:
            line([(-63,23),(-42,3),(-12,7),(26,-9),(45,-11)],TAN,13)
            arrow((16,32),(63,16),TEAL)
    else:
        return False
    return True
