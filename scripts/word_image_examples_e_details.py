"""Draw distinguishing details for the vocabulary pictures."""

from math import cos, pi, sin, sqrt

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_more_detail(name, box, dot, line, poly):
    if name in {'equal-angle-figure','equal-sided-figure','equal-distance-figure','euclid-diagram',
                'same-quantity-two-forms','part-of-pie','focus-center','infinity-mark','exact-clock'}:
        if name in {'equal-angle-figure','equal-sided-figure'}:
            points=[(0,-57),(50,50*sqrt(3)-57),(-50,50*sqrt(3)-57)]
            poly(points,'#d3e3de')
            for i,(x,y) in enumerate(points):
                if name=='equal-angle-figure':
                    start=(pi/3,pi,-pi/3)[i]
                    line([(x+17*cos(start+j*pi/30),y+17*sin(start+j*pi/30)) for j in range(11)],CORAL,4)
                else:
                    a,b=points[(i+1)%3]
                    dx,dy=(a-x)/100,(b-y)/100
                    cx,cy=(x+a)/2,(y+b)/2
                    line([(cx-8*dy,cy+8*dx),(cx+8*dy,cy-8*dx)],CORAL,4)
        elif name=='equal-distance-figure':
            dot(0,4,48,'#dae9e3')
            for i in range(3):
                angle=i*2*pi/3-pi/2
                x,y=48*cos(angle),4+48*sin(angle)
                line([(0,4),(x,y)],TEAL,4)
                dot(x,y,5,GOLD)
            dot(0,4,5,CORAL)
        elif name=='euclid-diagram':
            for y in (-29,10,49):
                line([(-63,y),(64,y)],TEAL,4)
            line([(17,-56),(17,57)],BLUE,4)
            for y in (-29,10):
                line([(17,y-13),(29,y-13),(29,y)],CORAL,3)
        elif name=='same-quantity-two-forms':
            for y in (-16,17):
                for x in (-61,-48,-35):
                    dot(x,y,5,BLUE)
            for x,y in ((47,-25),(30,-7),(47,-7),(64,-7),(35,20),(57,20)):
                dot(x,y,5,GOLD)
            line([(-10,-6),(11,-6)],TEAL,4)
            line([(-10,7),(11,7)],TEAL,4)
        elif name in {'part-of-pie','focus-center'}:
            dot(0,7,45,'#cbe1db')
            if name=='part-of-pie':
                poly([(0,7),(0,-38),(19,-34),(35,-21),(43,-6),(45,7)],GOLD)
            else:
                dot(0,7,30,BLUE)
                dot(0,7,12,GOLD)
        elif name=='infinity-mark':
            points=[(62*sin(i*pi/25),44*sin(i*pi/25)*cos(i*pi/25)) for i in range(51)]
            line(points,TEAL,6)
        else:
            dot(0,4,45,'#dce8de')
            for a,b in ((0,-34),(37,4),(0,41),(-38,4)):
                dot(a,b,3,INK)
            line([(0,4),(0,-34)],CORAL,4)
            line([(0,4),(27,4)],TEAL,7)
    elif name in {'charge-leaves','eeg-monitor','electrodes-pair','exhaust-emission','eye-at-telescope',
                  'extrusion-nozzle','ether-structure','elastic-sample','empty-battery'}:
        if name=='charge-leaves':
            box(-48,-19,48,54,'#d2e4e5',12)
            dot(0,-40,12,GOLD)
            line([(0,-28),(0,13)],TEAL,5)
            line([(0,13),(-23,43)],TAN,5)
            line([(0,13),(23,43)],TAN,5)
        elif name=='eeg-monitor':
            dot(-38,-9,24,TAN)
            for x,y in ((-53,-23),(-43,-31),(-28,-21)):
                dot(x,y,4,BLUE)
                line([(x,y),(x,y-13),(6,y-13),(6,0)],TEAL,2)
            box(5,-12,64,42,TEAL,6)
            box(12,-6,57,32,'#c4ddd9',3)
            line([(14,14),(23,20),(29,5),(34,26),(41,11),(54,14)],CORAL,3)
        elif name=='electrodes-pair':
            box(-56,1,56,47,'#b9d9e0',7)
            for x,fill in ((-28,CORAL),(29,TEAL)):
                line([(x-18,-50),(x,-34),(x,13)],fill,6)
                box(x-8,11,x+8,37,TAN,4)
                dot(x,32,4,GOLD)
        elif name=='exhaust-emission':
            box(-61,-17,1,18,TEAL,5)
            dot(-45,26,10,INK)
            line([(-14,14),(4,23),(26,23)],INK,5)
            for i in range(3):
                x=29+i*13
                line([(x,16-i*2),(x+6,9-i*5),(x+11,13-i*7)],BLUE,4)
            line([(20,42),(57,42),(48,34)],CORAL,3)
        elif name=='eye-at-telescope':
            poly([(-65,10),(-49,-7),(-36,10),(-50,22)],WHITE)
            dot(-50,9,5,BLUE)
            poly([(-28,0),(48,-32),(59,-9),(-22,21)],TEAL)
            line([(-25,10),(-20,22)],GOLD,6)
            line([(-19,-35),(-23,-5),(-15,-15)],CORAL,4)
        elif name=='extrusion-nozzle':
            poly([(-65,-38),(-14,-38),(9,-15),(9,15),(-14,32),(-65,32)],'#b9ccca')
            box(6,-6,62,8,VIOLET,3)
            line([(23,27),(59,27),(51,19)],TEAL,4)
        elif name=='ether-structure':
            line([(-62,15),(-34,-12),(0,14),(37,-12),(62,15)],TEAL,5)
            dot(0,14,12,CORAL)
            for x,y in ((-62,15),(-34,-12),(37,-12),(62,15)):
                dot(x,y,8,BLUE)
        elif name=='elastic-sample':
            for y,step in ((-41,7),(5,13),(49,7)):
                x=-4*step
                line([(x+i*step,y+(8 if i%2 else -8)) for i in range(9)],VIOLET,5)
            line([(-54,-19),(53,-19)],CORAL,3)
            line([(-44,-28),(-54,-19),(-44,-10)],CORAL,3)
            line([(43,-28),(53,-19),(43,-10)],CORAL,3)
        else:
            box(-57,-22,52,26,WHITE,6)
            box(53,-9,64,13,INK,4)
            box(-50,-16,-41,19,CORAL,4)
    elif name=='equal-trip-fuel':
        for y,color,count in ((-27,BLUE,4),(24,TEAL,2)):
            line([(-56,y+19),(62,y+19)],'#9dafae',4)
            box(11,y-15,47,y+7,color,5)
            box(34,y-26,62,y+1,color,5)
            for x in (21,52):
                dot(x,y+7,6,INK)
            for i in range(count):
                x=-57+i*14
                poly([(x,y-9),(x-5,y+1),(x,y+8),(x+5,y+1)],GOLD)
    elif name=='equal-treatment':
        line([(-56,-6),(56,-6)],TAN,6)
        line([(0,-6),(0,42),(-19,42),(19,42)],TEAL,5)
        for x,fill in ((-40,BLUE),(40,VIOLET)):
            line([(x,-7),(x,21)],INK,3)
            poly([(x-19,20),(x+19,20),(x+12,31),(x-12,31)],fill)
            box(x-9,3,x+9,18,GOLD,3)
            dot(x,-32,12,TAN)
    elif name in {'echo-wave','stream-eddy','mixed-ecosystem','spider-web-trap','elm-leaf','eucalyptus-leaves',
                  'species-branches','fossil-shape','horse-rider'}:
        if name=='echo-wave':
            poly([(37,-54),(53,-42),(49,-13),(63,7),(43,47),(34,37)],TAN)
            dot(-47,3,10,TAN)
            line([(-47,16),(-47,38)],TEAL,8)
            line([(-29,-7),(24,-25),(15,-29)],CORAL,4)
            line([(23,2),(-29,22),(-21,11)],BLUE,4)
        elif name=='stream-eddy':
            box(-64,-50,64,54,'#b0d7dd',8)
            poly([(-27,-49),(4,-33),(15,-12),(0,4),(-32,1)],TAN)
            coords=[((23-i*.72)*cos(i*pi/11)+22,(23-i*.72)*sin(i*pi/11)+23) for i in range(28)]
            line(coords,TEAL,4)
            line([(44,1),(58,3),(49,11)],WHITE,4)
        elif name=='mixed-ecosystem':
            poly([(-66,24),(-36,9),(3,22),(47,4),(65,22),(60,49),(-63,49)],BLUE)
            poly([(-51,25),(-42,-9),(-25,-44),(-10,-5),(-4,20)],GREEN)
            poly([(22,39),(42,28),(52,36),(61,29),(62,44),(51,39),(42,44)],GOLD)
            poly([(9,-13),(20,-28),(34,-24),(44,-22),(34,-16),(15,-6)],TAN)
            for a,b in (((-19,2),(8,-8)),((12,-4),(25,20))):
                line([a,b],TEAL,3)
        elif name=='spider-web-trap':
            for i in range(8):
                angle=i*pi/4
                line([(0,0),(58*cos(angle),58*sin(angle))],TEAL,3)
            for radius in (18,36,56):
                line([(radius*cos(j*pi/4),radius*sin(j*pi/4)) for j in range(9)],'#b0c9c5',3)
            dot(20,-13,7,TAN)
            dot(14,-16,5,BLUE)
            dot(25,-17,5,BLUE)
        elif name in {'elm-leaf','eucalyptus-leaves'}:
            line([(-56,45),(48,-43)],TEAL,5)
            if name=='elm-leaf':
                poly([(-43,34),(-45,15),(-33,8),(-38,-5),(-22,-14),(-22,-25),(0,-31),
                      (7,-39),(46,-46),(33,-20),(29,-5),(11,3),(9,15),(-10,21),(-19,31)],GREEN)
                line([(-44,33),(42,-42)],TEAL,4)
                for x,y in ((-20,11),(-3,-3),(13,-17)):
                    line([(x-6,y-15),(x,y),(x+16,y+5)],TEAL,2)
            else:
                poly([(-39,26),(-31,1),(-16,-26),(8,-50),(-1,-16),(-19,12)],GREEN)
                poly([(-9,11),(18,-7),(51,-13),(65,-13),(39,7),(12,25)],TEAL)
                for x,y in ((-35,34),(-21,38)):
                    dot(x,y,8,TAN)
        elif name=='species-branches':
            line([(-61,35),(-25,35),(-25,-18),(4,-18)],TEAL,5)
            line([(-25,35),(29,35),(29,11),(59,11)],TEAL,5)
            line([(4,-37),(4,3),(46,3)],BLUE,5)
            line([(4,-37),(47,-37)],TEAL,5)
            for x,y in ((46,-37),(46,3),(59,11),(-61,35)):
                dot(x,y,7,GREEN)
        elif name=='fossil-shape':
            poly([(-59,44),(-49,-29),(-13,-48),(43,-37),(61,24),(39,52)],'#c4ae91')
            coords=[((38-i*.6)*cos(i*pi/13),(36-i*.6)*sin(i*pi/13)+3) for i in range(46)]
            line(coords,'#8d6e56',5)
        else:
            box(-49,-3,29,29,TAN,10)
            poly([(11,-2),(21,-27),(50,-28),(62,-10),(47,3),(28,11)],TAN)
            for a,b in ((-39,-55),(-20,-12),(17,29),(23,46)):
                line([(a,25),(b,47)],TEAL,5)
            dot(-6,-50,11,BLUE)
            line([(-5,-36),(1,-14),(20,9)],TEAL,6)
            line([(0,-29),(36,-20)],TEAL,5)
    elif name in {'ballot-box','bottle','etched-plate','food-tube','gland-flow','green-gem','jewel-ornament','mummy-at-rest',
                  'lean-face','heart-outline-only','heavy-sample','exclamation-mark','plus-pile','mirror-shape',
                  'professional-tools','two-name-tags','knotted-thread','vanilla-essence'}:
        if name=='ballot-box':
            box(-53,-6,53,51,BLUE,8)
            line([(-31,-4),(32,-4)],INK,5)
            poly([(-25,-46),(24,-46),(21,-7),(-27,-7)],WHITE)
            line([(-11,-30),(-3,-20),(13,-33)],TEAL,4)
        elif name=='bottle' or name=='vanilla-essence':
            box(-40,-27,13,49,TAN if name=='vanilla-essence' else BLUE,9)
            box(-28,-46,1,-25,TEAL,4)
            box(-33,-7,5,22,WHITE,3)
            if name=='vanilla-essence':
                line([(21,42),(38,14),(52,-29)],'#845643',7)
                line([(36,44),(51,21),(58,-19)],'#845643',6)
        elif name=='etched-plate':
            box(-63,-34,33,39,'#bdd6d5',4)
            for x in (-42,-18,6):
                line([(x,12),(x+21,-19)],TEAL,3)
            line([(53,-35),(25,20)],CORAL,6)
        elif name in {'food-tube','gland-flow'}:
            box(-34,-42,18,35,'#daa58e',15)
            if name=='food-tube':
                line([(-7,-52),(-4,21),(28,37)],TEAL,8)
                dot(-6,-18,6,GOLD)
                dot(31,39,16,CORAL)
                line([(59,0),(11,0)],BLUE,4)
            else:
                dot(-26,-7,15,CORAL)
                dot(12,-8,15,CORAL)
                line([(-14,-3),(-1,-3)],CORAL,6)
                for y in (-24,0,21):
                    line([(25,y),(51,y+3),(44,y-5)],BLUE,4)
        elif name in {'green-gem','jewel-ornament'}:
            poly([(-54,5),(-26,-31),(25,-31),(56,5),(27,35),(-24,35)],'#95c1a2')
            for x,y in ((-26,-31),(25,-31),(27,35),(-24,35)):
                line([(x,y),(0,4)],TEAL,3)
            if name=='jewel-ornament':
                for x,y in ((0,-27),(-40,5),(40,5),(0,30)):
                    dot(x,y,6,GOLD)
        elif name=='mummy-at-rest':
            poly([(-53,-42),(46,-42),(62,5),(27,46),(-33,46),(-65,6)],'#c7a88a')
            dot(-39,3,13,TAN)
            box(-26,-15,48,19,'#e1ca9d',17)
            for x in (-13,1,16,31):
                line([(x,-11),(x+6,15)],TAN,4)
        elif name=='lean-face':
            poly([(-28,-44),(23,-44),(31,-15),(16,28),(0,42),(-17,28),(-30,-12)],'#d9aa84')
            for x in (-15,15):
                dot(x,-13,3,INK)
                line([(x,-1),(x*.58,12)],TAN,3)
        elif name=='heart-outline-only':
            poly([(0,-12),(-24,-37),(-47,-29),(-56,-9),(-42,15),(0,44),(41,15),(55,-9),
                  (46,-31),(24,-36)],WHITE)
        elif name=='heavy-sample':
            poly([(-55,11),(-36,-35),(27,-36),(55,12),(39,32),(-41,31)],'#a5b6ba')
            line([(-30,4),(31,4)],WHITE,5)
        elif name=='exclamation-mark':
            line([(0,-44),(0,14)],CORAL,10)
            dot(0,31,7,CORAL)
        elif name=='plus-pile':
            box(-58,-23,-12,23,BLUE,2)
            box(13,-23,59,23,TEAL,2)
            line([(-7,1),(8,1)],GOLD,4)
            line([(0,-7),(0,9)],GOLD,4)
        elif name=='mirror-shape':
            dot(0,0,38,'#c7e1e3')
            line([(-15,11),(16,-20)],WHITE,5)
            line([(-20,48),(20,48)],TEAL,6)
        elif name=='professional-tools':
            line([(-48,38),(7,-34)],TEAL,9)
            dot(6,-35,11,BLUE)
            line([(25,46),(50,-30)],TAN,8)
            line([(33,-34),(55,-28)],CORAL,9)
        elif name=='two-name-tags':
            for x,y,fill in ((-35,-11,BLUE),(22,3,TAN)):
                box(x-25,y-15,x+25,y+16,fill,4)
                line([(x-15,y),(x+14,y)],WHITE,4)
        else:
            line([(-61,-26),(-21,-8),(11,26),(39,25),(47,-7),(25,-33),(-3,-25),(-13,13),
                  (22,30),(59,-24)],VIOLET,5)
    else:
        return False
    return True
