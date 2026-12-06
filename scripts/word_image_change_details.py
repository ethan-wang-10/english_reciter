"""Draw objects and diagrams for changes in motion, material, and setting."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_change_detail(name, box, dot, line, poly):
    if name in {'decagon-outline','triangle-sample','data-table','group-of-twelve','equal-groups',
                'division-number','offset-route','detour-topic','axis-cube','steep-drop-cue','stair-drop-cue'}:
        if name in {'decagon-outline','triangle-sample'}:
            sides=10 if name=='decagon-outline' else 3
            points=[(44*cos(i*2*pi/sides-pi/2),44*sin(i*2*pi/sides-pi/2)) for i in range(sides)]
            poly(points,'#b6d1cd')
            if sides==10:
                for x,y in points:
                    dot(x,y,3,CORAL)
        elif name=='data-table':
            box(-57,-42,56,47,'#c4dbd5',4)
            for x in (-29,0,29):
                line([(x,-41),(x,46)],TEAL,2)
            for y in (-20,2,24):
                line([(-56,y),(55,y)],TEAL,2)
            box(1,3,28,23,GOLD,1)
        elif name in {'group-of-twelve','equal-groups','division-number'}:
            if name=='division-number':
                for x in (-53,-24,-42,-15):
                    dot(x,15,5,TEAL)
                    dot(x,29,5,TEAL)
                    dot(x,43,5,TEAL)
                dot(5,17,3,INK)
                dot(5,37,3,INK)
                line([(-1,27),(11,27)],INK,3)
                for x in (34,46,58):
                    dot(x,28,5,GOLD)
                line([(27,14),(65,14),(65,42),(27,42),(27,14)],CORAL,3)
            else:
                for i,x in enumerate((-46,0,46)):
                    if name=='equal-groups':
                        box(x-18,-32,x+18,40,'#d9e6e2',5)
                    for dx,dy in ((-7,-16),(7,-16),(-7,12),(7,12)):
                        dot(x+dx,dy,5,(BLUE,GOLD,TEAL)[i] if name=='equal-groups' else BLUE)
        elif name in {'offset-route','detour-topic'}:
            line([(-55,32),(-27,-15),(5,-27),(39,5),(59,-17)],BLUE,4)
            dot(-55,32,6,TEAL)
            dot(59,-17,6,CORAL)
            if name=='offset-route':
                line([(-54,31),(56,-16)],CORAL,4)
                line([(42,-14),(56,-16),(48,-6)],CORAL,4)
            else:
                line([(-53,31),(2,35),(27,45),(58,36)],CORAL,5)
                line([(44,34),(58,36),(47,45)],CORAL,4)
        elif name=='axis-cube':
            front=[(-37,-26),(24,-26),(24,31),(-37,31)]
            poly(front,BLUE)
            poly([(24,-26),(49,-48),(49,12),(24,31)],TEAL)
            poly([(-37,-26),(-11,-48),(49,-48),(24,-26)],'#b6d4d8')
            for p,q in (((-51,39),(26,39)),((58,-47),(58,33)),((25,49),(57,23))):
                line([p,q],CORAL,4)
        else:
            line([(-62,-45),(-62,53),(62,53)],INK,3)
            if name=='steep-drop-cue':
                coords=[(-58,-29),(-26,-28),(-7,-23),(13,42),(57,43)]
            else:
                coords=[(-58,-34),(-30,-26),(-8,-15),(13,2),(36,13),(59,23)]
            line(coords,CORAL,5)
            for x,y in coords:
                dot(x,y,4,GOLD)
    elif name in {'spotted-dog','horse-head','storybook-devil','dry-fruit','drying-sachet','waste-bag'}:
        if name=='spotted-dog':
            box(-57,-3,22,31,WHITE,13)
            dot(28,-12,24,WHITE)
            poly([(10,-26),(6,5),(20,11),(24,-27)],INK)
            box(35,-4,61,14,WHITE,7)
            dot(53,1,5,INK)
            for x,y,r in ((-41,9,6),(-17,20,9),(2,4,6),(39,-19,3)):
                dot(x,y,r,INK)
            for x in (-39,11):
                line([(x,29),(x,48)],INK,5)
            line([(-56,6),(-67,-4),(-69,-16)],INK,4)
        elif name=='horse-head':
            poly([(-24,39),(-30,-3),(-16,-35),(1,-31),(23,-9),(39,17),(34,39)],TAN)
            poly([(-21,-28),(-28,-49),(-10,-36),(-4,-49),(8,-29)],TAN)
            line([(-23,-18),(-29,21)],TEAL,7)
            dot(1,-15,4,INK)
            dot(27,21,3,INK)
        elif name=='storybook-devil':
            dot(0,10,38,'#e2a08c')
            poly([(-36,-11),(-44,-47),(-15,-25)],CORAL)
            poly([(35,-11),(44,-47),(15,-25)],CORAL)
            for s in (-1,1):
                line([(s*7,2),(s*21,-5)],INK,4)
                dot(s*14,7,3,INK)
            line([(-12,29),(0,22),(13,29)],INK,4)
        elif name=='dry-fruit':
            poly([(-52,-9),(-41,-32),(-15,-33),(7,-19),(33,-28),(52,-11),(47,19),(23,39),(-19,35),(-46,17)],
                 '#b88166')
            for x,y in ((-30,-11),(-4,8),(24,-6),(5,23)):
                line([(x-7,y-7),(x,y),(x+10,y-4)],'#895b46',4)
        elif name=='drying-sachet':
            box(-43,-38,42,42,'#dcd9ca',5)
            for x,y in ((-19,-8),(9,-15),(22,14),(-6,19)):
                dot(x,y,5,BLUE)
            line([(-38,-28),(38,-28)],TEAL,3)
            line([(-38,31),(38,31)],TEAL,3)
        else:
            poly([(-15,-29),(-30,-45),(-3,-46),(19,-36),(6,-24),(34,-4),(51,25),(40,44),
                  (-42,44),(-47,14)],TEAL)
            line([(-19,-21),(14,-21)],GOLD,4)
    elif name in {'anatomy-diagram','rounded-joint','separated-joint','cell-types','co2-cue','oxygen-pair'}:
        if name=='anatomy-diagram':
            dot(0,-42,13,TAN)
            poly([(-24,-26),(26,-26),(41,5),(30,41),(-31,41),(-40,5)],'#d9b5a1')
            box(-19,-16,20,34,'#d7e6e1',8)
            for x,y,r,col in ((-7,-3,8,CORAL),(7,-3,8,CORAL),(0,17,10,TAN)):
                dot(x,y,r,col)
        elif name in {'rounded-joint','separated-joint'}:
            box(-53,-17,-8,21,'#e7c7a8',9)
            dot(-4,1,21,'#e7c7a8')
            y=33 if name=='separated-joint' else 1
            poly([(10,y-24),(25,y-24),(57,y-13),(57,y+14),(26,y+26),(10,y+23),
                  (21,y+7),(21,y-7)],'#cad7d0')
        elif name=='cell-types':
            dot(-36,13,15,CORAL)
            dot(-36,13,7,TAN)
            line([(1,32),(6,9),(25,-14),(32,-34)],TEAL,7)
            dot(26,-15,9,TEAL)
            for x,y in ((25,-25),(39,-6),(44,-29)):
                line([(26,-15),(x,y)],TEAL,4)
        else:
            line([(-48,4),(48,4)],TEAL,5)
            for x in (-43,43):
                dot(x,4,16,CORAL)
            if name=='co2-cue':
                dot(0,4,20,TEAL)
    elif name in {'solution-dark','solution-light','distillation-diagram','drizzle-cloud','faucet-drip','smoke-alarm',
                  'fuel-can','key-on-hook','voice-mic','hard-disk','shirt-front-insert','dashboard-cue'}:
        if name in {'solution-dark','solution-light'}:
            poly([(-47,-44),(47,-44),(36,47),(-37,47)],'#cde2e1')
            poly([(-42,-8),(42,-8),(34,43),(-34,43)],('#9970b0' if name=='solution-dark' else '#d3bede'))
            for x,y in ((-22,3),(19,3),(2,16),(-21,26),(24,29)):
                if name=='solution-dark' or x in (-22,19):
                    dot(x,y,3,VIOLET)
        elif name=='distillation-diagram':
            dot(-38,20,25,'#d4dad0')
            box(-46,-30,-28,0,WHITE,4)
            line([(-38,-26),(-38,-43),(-5,-44),(38,1)],TEAL,6)
            line([(-10,-39),(36,4)],BLUE,11)
            box(32,3,61,51,'#c1dfe0',6)
            dot(46,23,6,BLUE)
        elif name=='drizzle-cloud':
            for x,y,r in ((-32,-11,17),(-9,-24,23),(16,-18,20),(39,-9,17)):
                dot(x,y,r,'#cad8d9')
            line([(-41,1),(43,1)],'#cad8d9',15)
            for x,y in ((-28,25),(1,38),(26,25)):
                line([(x,y),(x-4,y+12)],BLUE,3)
        elif name=='faucet-drip':
            line([(-51,2),(-51,-38),(12,-38),(20,-24),(20,-6)],TEAL,13)
            line([(-37,-52),(-12,-52)],TAN,8)
            line([(-24,-53),(-24,-39)],INK,4)
            for y in (15,43):
                poly([(20,y-5),(13,y+6),(20,y+10),(27,y+6)],BLUE)
            line([(-12,55),(53,55)],BLUE,3)
        elif name=='smoke-alarm':
            box(-48,-29,48,-4,'#d1dbd6',9)
            dot(-29,-17,4,CORAL)
            for x in (-2,11,24):
                line([(x,-19),(x,-10)],TEAL,2)
            for x in (-25,1,28):
                line([(x,45),(x+10,31),(x+1,22),(x+7,9)],'#849d9e',4)
        elif name=='fuel-can':
            box(-35,-36,40,47,TEAL,9)
            line([(-19,-37),(-19,-52),(9,-52),(9,-37)],INK,5)
            poly([(3,-12),(-10,9),(-7,22),(10,23),(17,10)],GOLD)
        elif name=='key-on-hook':
            line([(0,-51),(17,-47),(24,-35),(14,-23),(7,-14)],INK,7)
            dot(7,-13,13,GOLD)
            dot(7,-13,5,WHITE)
            line([(7,0),(7,37),(19,44)],TAN,11)
            line([(6,16),(18,16)],TAN,7)
            line([(-8,40),(-27,51)],TEAL,3)
        elif name=='voice-mic':
            box(-17,-58,20,13,BLUE,16)
            for y in (-44,-31,-18):
                line([(-9,y),(13,y)],WHITE,3)
            line([(0,14),(0,48),(-23,48),(23,48)],INK,5)
        elif name=='hard-disk':
            box(-60,-48,61,49,TEAL,7)
            dot(-14,1,38,'#a9bdc1')
            dot(-14,1,8,WHITE)
            line([(39,33),(17,26),(-1,8)],GOLD,5)
            dot(40,32,9,TAN)
        elif name=='shirt-front-insert':
            poly([(-28,-43),(26,-43),(46,-12),(39,50),(-38,50),(-44,-11)],'#d9e5e0')
            poly([(-28,-43),(-25,-13),(1,-25),(23,-13),(26,-43)],WHITE)
            for y in (-8,9,26,42):
                dot(0,y,3,TEAL)
        else:
            box(-66,-35,65,37,'#829eaa',18)
            for x,y,r in ((-38,3,16),(0,0,25),(40,6,15)):
                dot(x,y,r,'#bed6d7')
                line([(x,y),(x+r*.53,y-r*.55)],CORAL,4)
    elif name == 'drought-ground':
        box(-65,18,65,55,'#cf9874',2)
        dot(42,-36,17,GOLD)
        for x in (-43,-5,35):
            line([(x,15),(x-8,2),(x+5,-12),(x-9,-25)],TEAL,4)
            line([(x-7,-19),(x-27,-14)],TAN,4)
            line([(x+3,-10),(x+15,-5)],TAN,4)
        for x in (-48,-13,23):
            line([(x,21),(x+8,36),(x-8,52)],'#957257',3)
            line([(x+8,36),(x+20,41),(x+22,47)],'#957257',3)
    elif name == 'deeper-channel':
        box(-66,-22,65,55,BLUE,3)
        poly([(-67,-17),(-43,-17),(-31,19),(-5,39),(26,39),(44,22),(52,-18),
              (65,-18),(64,56),(-65,56)],TAN)
        for x in range(-35,43,12):
            line([(x,12),(x+6,12)],WHITE,2)
        line([(-14,-35),(-14,22)],CORAL,4)
        line([(-25,10),(-14,22),(-4,10)],CORAL,3)
    elif name in {'building-dome','delta-river','embankment-wall','road-drain','stairs-profile','stairs-to-cell',
                  'inside-dim','dentil-trim','drilling-tower','small-dinghy','wheelchair-ramp','pool-dive',
                  'dance-floor','drum-player','eyes-half-closed'}:
        if name=='building-dome':
            dot(0,-8,45,'#b5c9c5')
            box(-56,3,56,49,TAN,4)
            for x in (-38,-13,13,38):
                box(x-6,16,x+6,45,WHITE,1)
            line([(-57,48),(57,48)],TEAL,5)
        elif name=='delta-river':
            box(-65,-55,65,55,'#b8dddd',5)
            poly([(-64,-54),(64,-54),(65,-9),(40,16),(19,36),(-7,40),(-31,26),(-64,16)],GREEN)
            line([(6,-54),(-11,-19),(-7,2)],BLUE,9)
            for x,y in ((-41,18),(-7,40),(38,18)):
                line([(-9,-7),(-3,10),(x,y)],BLUE,6)
        elif name in {'embankment-wall','road-drain'}:
            box(-66,7,67,53,'#b8d4d3',3)
            if name=='embankment-wall':
                poly([(-66,41),(-44,29),(-8,-29),(10,-30),(40,47),(66,47),(67,56),(-66,56)],TAN)
                line([(37,28),(62,28)],WHITE,4)
                line([(38,40),(57,40)],WHITE,4)
            else:
                line([(-66,-13),(66,-13)],INK,8)
                box(-15,-19,21,-5,BLUE,3)
                line([(0,-6),(0,25),(54,25)],BLUE,13)
                line([(28,25),(67,25)],WHITE,3)
        elif name in {'stairs-profile','stairs-to-cell'}:
            line([(-61,-33),(-34,-33),(-34,-13),(-10,-13),(-10,8),(14,8),(14,29),(43,29)],TAN,7)
            if name=='stairs-to-cell':
                box(32,-6,65,43,INK,3)
                for x in (40,49,57):
                    line([(x,-2),(x,39)],BLUE,4)
            else:
                line([(-63,44),(62,44)],TEAL,4)
        elif name=='inside-dim':
            box(-63,-49,64,51,'#526477',5)
            dot(36,-27,10,'#a69878')
            box(-43,8,9,37,'#899390',4)
            line([(-54,39),(53,39)],INK,3)
        elif name=='dentil-trim':
            box(-67,-23,68,8,TAN,2)
            for x in (-57,-38,-19,0,19,38,57):
                box(x-6,5,x+6,27,'#dfb28c',2)
            line([(-64,-14),(64,-14)],WHITE,3)
        elif name=='drilling-tower':
            poly([(-44,48),(-11,-58),(11,-58),(43,48)],'#c0d3cc')
            for y,w in ((-31,19),(-7,26),(20,35),(44,41)):
                line([(-w,y),(w,y)],TEAL,3)
                if y<44:
                    line([(-w,y),(w+5,y+21)],TEAL,3)
            line([(0,-53),(0,54)],CORAL,5)
        elif name=='small-dinghy':
            poly([(-55,9),(-36,-18),(34,-18),(57,9),(35,29),(-34,31)],'#aed3d6')
            line([(-42,8),(42,9)],TEAL,8)
            line([(-38,41),(41,-34)],TAN,5)
            line([(-51,-23),(51,33)],TAN,5)
        elif name=='wheelchair-ramp':
            dot(-29,17,24,BLUE)
            dot(-20,-41,11,TAN)
            line([(-25,-25),(-26,-2),(4,1),(16,23)],TEAL,7)
            line([(-60,47),(47,23),(64,23)],TAN,5)
        elif name=='pool-dive':
            box(-64,26,66,55,BLUE,3)
            line([(-63,-29),(-23,-29)],TEAL,7)
            dot(22,4,10,TAN)
            line([(10,-3),(-18,-28),(-33,-32)],TEAL,7)
            line([(28,13),(38,26)],TEAL,4)
            for x,y in ((17,23),(46,22),(56,24)):
                line([(x,y),(x+5,y-8)],WHITE,3)
        elif name=='dance-floor':
            box(-64,-50,64,55,'#566880',9)
            dot(0,-28,18,'#d9d8da')
            for x,y,fill in ((-41,-28,GOLD),(37,-22,CORAL),(-25,32,VIOLET),(24,27,BLUE)):
                dot(x,y,5,fill)
            for x in (-27,28):
                dot(x,10,10,TAN)
                line([(x,22),(x,44)],GOLD,5)
                line([(x,26),(x-14,17)],CORAL,4)
                line([(x,27),(x+11,13)],CORAL,4)
        elif name=='drum-player':
            dot(0,-34,14,TAN)
            line([(0,-20),(0,17)],TEAL,9)
            for x in (-36,36):
                line([(0,-10),(x,-23)],TAN,6)
                line([(x,-23),(x+9,3)],INK,4)
                box(x-18,8,x+18,46,CORAL,6)
                dot(x,8,14,GOLD)
        else:
            dot(0,0,40,TAN)
            for x in (-14,14):
                line([(x-6,-6),(x+6,-6)],TEAL,3)
            line([(-9,19),(0,16),(8,19)],INK,3)
    else:
        return False
    return True
