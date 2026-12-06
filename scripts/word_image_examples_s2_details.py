"""Draw concrete objects and diagrams from the second set of S entries."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_s2(name, box, dot, line, poly):
    if name in {'uniform-solution', 'subtle-shade-step', 'chosen-detail', 'fleet-formation',
                'hidden-observer', 'vine-choked-tree', 'vacant-bowl'}:
        if name == 'uniform-solution':
            box(-30,-37,29,40,'#c5dade',6)
            box(-26,-3,25,36,'#78a9bf',4)
            line([(-19,-30),(-19,31)],WHITE,3)
        elif name == 'subtle-shade-step':
            box(-56,-21,-9,24,'#acc9c5',4)
            box(9,-21,56,24,'#93b8b6',4)
        elif name == 'chosen-detail':
            for x in (-45,-15,15,45):
                dot(x,5,6,GOLD if x==15 else BLUE)
            line([(15,-44),(15,-14)],TEAL,5)
            poly([(15,-7),(8,-20),(22,-20)],TEAL)
        elif name == 'fleet-formation':
            for x,y in ((0,-36),(-24,-11),(24,-11),(-48,19),(48,19)):
                poly([(x,y-14),(x+3,y+1),(x+13,y+6),(x+13,y+12),(x,y+7),(x-13,y+12),(x-13,y+6),(x-3,y+1)],BLUE)
        elif name == 'hidden-observer':
            dot(-38,-12,13,TAN)
            box(-57,4,-26,29,TEAL,7)
            box(-24,-30,-12,46,TAN,4)
            line([(-35,-15),(-3,-19)],TEAL,7)
            dot(40,0,9,TAN)
            box(27,9,53,32,BLUE,6)
        elif name == 'vine-choked-tree':
            line([(0,43),(0,-10)],TAN,13)
            poly([(-40,-5),(-16,-36),(0,-26),(14,-41),(35,-12),(24,7),(-32,8)],'#a0a26e')
            line([(-15,42),(12,28),(-12,20),(11,10),(-5,-2),(16,-18)],TEAL,5)
            poly([(22,25),(34,19),(43,26),(29,33)],TAN)
        else:
            poly([(-51,2),(51,2),(37,24),(20,35),(-20,35),(-37,24)],TAN)
            line([(-50,2),(51,2)],TEAL,5)
    elif name.startswith('compass-south'):
        direction = {'compass-southeast': pi/4, 'compass-south': pi/2, 'compass-southwest': 3*pi/4}[name]
        dot(0, 0, 49, '#daebe4')
        for i in range(8):
            x, y = cos(i*pi/4), sin(i*pi/4)
            line([(x*36, y*36), (x*44, y*44)], TEAL, 3)
        poly([(0,-51),(-9,-30),(9,-30)], TEAL)
        x, y = cos(direction), sin(direction)
        poly([(48*x,48*y),(-12*y,12*x),(-14*x,-14*y),(12*y,-12*x)], CORAL)
        dot(0,0,4,WHITE)
    elif name in {'city-in-smog', 'fireplace-smoke', 'smoker-profile', 'steamed-window', 'starry-sky', 'outer-space'}:
        if name == 'city-in-smog':
            box(-64,-44,64,47,'#b7b6aa')
            for x,y,w in ((-55,-9,18),(-32,-25,23),(-8,-2,17),(15,-17,20),(39,-31,17)):
                box(x,y,x+w,42,'#919c98',2)
            for y in (-6,8,24):
                line([(-57,y),(-28,y+2),(-6,y-1),(20,y+3),(56,y)],'#c6c4b9',7)
        elif name in {'fireplace-smoke','smoker-profile'}:
            if name == 'fireplace-smoke':
                box(-52,5,28,45,'#966a5d')
                box(-37,10,13,42,INK)
                poly([(-26,37),(-17,21),(-8,29),(0,18),(5,36)],GOLD)
            else:
                dot(-32,-4,24,TAN)
                poly([(-13,-16),(3,-6),(-11,4)],TAN)
                line([(-10,7),(24,4)],TAN,5)
                line([(20,4),(25,4)],CORAL,4)
            for dx in (0,12):
                line([(19+dx,0),(27+dx,-12),(19+dx,-22),(31+dx,-37),(23+dx,-49)],'#8b938e',4)
        elif name == 'steamed-window':
            box(-61,-44,62,42,'#bacfd0')
            line([(0,-40),(0,39)],TEAL,4)
            line([(-57,6),(58,6)],TEAL,4)
            for x,y in ((-40,-26),(-23,-10),(22,-24),(39,14),(-36,22),(20,25)):
                dot(x,y,4,BLUE)
                line([(x,y),(x,y+8)],BLUE,3)
        else:
            box(-64,-47,64,47,'#334b66')
            for x,y,r in ((-50,-36,3),(-26,-13,2),(-10,-33,3),(19,-29,2),(45,-9,3),(-54,15,2),
                          (-29,22,2),(-11,33,3),(20,12,2),(53,33,2),(9,37,3),(54,-34,2)):
                dot(x,y,r,GOLD)
            if name == 'outer-space':
                dot(-35,-8,15,TEAL)
                dot(28,15,10,CORAL)
                line([(14,19),(44,11)],TAN,3)
    elif name in {'astronaut-suit','orbital-spacecraft','sonar-echo','ship-right-side','steamship-funnel',
                  'planing-speedboat','distress-beacon','stagecoach-wheels','horse-stable'}:
        if name == 'astronaut-suit':
            box(-30,-14,29,24,WHITE,9)
            dot(0,-31,22,WHITE)
            box(-15,-43,15,-23,BLUE,8)
            for d in (-1,1):
                line([(d*23,-2),(d*46,15),(d*55,4)],'#b8c8c7',9)
                line([(d*14,22),(d*18,44),(d*27,48)],'#b8c8c7',12)
            box(-10,-2,11,10,CORAL,3)
        elif name == 'orbital-spacecraft':
            for d in (-1,1):
                box(min(d*64,d*24),-17,max(d*64,d*24),17,BLUE,3)
                for x in (d*35,d*48):
                    line([(x,-13),(x,14)],WHITE,3)
                line([(d*24,0),(d*13,0)],INK,5)
            box(-18,-24,18,26,TAN,9)
            line([(0,-21),(19,-42),(41,-42)],TEAL,4)
            line([(-63,46),(-28,36),(9,33),(42,34),(62,40)],TEAL,5)
        elif name == 'ship-right-side':
            poly([(-32,44),(-32,-9),(0,-45),(32,-9),(32,44)],'#c2d4d1')
            poly([(0,42),(0,-43),(31,-9),(31,42)],CORAL)
            line([(0,-37),(0,41)],WHITE,3)
            poly([(0,-61),(-9,-50),(9,-50)],TEAL)
        elif name in {'steamship-funnel','planing-speedboat'}:
            line([(-63,36),(-32,34),(13,38),(64,33)],BLUE,5)
            if name == 'steamship-funnel':
                poly([(-61,7),(61,7),(47,31),(-44,32)],TEAL)
                box(-45,-15,28,7,WHITE,3)
                box(-16,-35,1,-13,CORAL,3)
                box(9,-31,23,-14,CORAL,3)
                dot(-40,14,14,TAN)
                for x,y in ((-8,-41),(3,-49),(19,-52)):
                    dot(x,y,5,'#98a5a0')
            else:
                poly([(-48,23),(-18,5),(43,-4),(64,-18),(51,15),(15,26)],TEAL)
                poly([(-16,3),(0,-13),(28,-13),(41,-4)],WHITE)
                line([(-64,26),(-42,26),(-60,30)],WHITE,4)
        elif name in {'sonar-echo','distress-beacon'}:
            poly([(-58,-16),(6,-16),(-7,0),(-43,0)],TEAL)
            box(-43,-30,-19,-17,WHITE,3)
            if name == 'sonar-echo':
                line([(-23,2),(-5,33),(25,3)],CORAL,4)
                line([(-35,3),(-5,47),(41,5)],BLUE,4)
                dot(-6,37,7,GOLD)
                line([(-62,45),(65,45)],TEAL,3)
            else:
                poly([(26,-16),(62,-16),(53,-6),(32,-6)],BLUE)
                for x in (-4,8,20):
                    line([(x,-44),(x+7,-36),(x,-28)],CORAL,4)
                line([(-63,14),(63,14)],BLUE,4)
        elif name == 'stagecoach-wheels':
            box(-60,-26,3,13,CORAL)
            box(-47,-20,-12,-4,WHITE,3)
            for x in (-45,-4):
                dot(x,25,13,TAN)
                line([(x-9,25),(x+9,25)],INK,2)
                line([(x,17),(x,34)],INK,2)
            line([(3,6),(42,6)],TEAL,4)
            box(29,-8,57,10,TAN,5)
            dot(59,-12,8,TAN)
            for x in (34,52):
                line([(x,7),(x-2,26)],INK,3)
        else:
            box(-57,-43,57,42,TAN,3)
            box(-40,-33,39,30,'#5c5b54',2)
            poly([(-23,-11),(-23,-33),(-11,-22),(13,-24),(25,-33),(31,-8),(18,11),(-6,18),(-22,10)],TAN)
            dot(-12,-13,3,INK)
            dot(17,-13,3,INK)
            for y in (17,30):
                line([(-42,y),(42,y)],'#b58c70',7)
    elif name in {'fruit-smoothie','blue-cheese-wedge','spice-bowls','starch-granules','cloth-in-basin',
                  'sponge-press','wire-joints','needle-seam','paint-daub','spinning-spindle','ore-and-ingot'}:
        if name == 'fruit-smoothie':
            poly([(-34,-31),(31,-31),(21,42),(-22,42)],'#b8789a')
            line([(4,14),(14,-47),(34,-47)],TEAL,6)
            for x,y in ((40,27),(54,35),(44,42),(-47,35)):
                dot(x,y,7,VIOLET)
            line([(-59,22),(-52,34),(-39,38)],GOLD,6)
        elif name == 'blue-cheese-wedge':
            poly([(-62,23),(-45,-29),(56,-6),(58,30),(-45,38)],'#e6cf99')
            for x,y in ((-35,-16),(-19,-12),(-2,9),(10,-6),(29,7),(45,13),(-26,24)):
                line([(x-5,y+2),(x,y-3),(x+4,y+2)],TEAL,3)
        elif name in {'spice-bowls','starch-granules'}:
            if name == 'starch-granules':
                dot(-29,-4,25,TAN)
                dot(-39,-13,3,INK)
                dot(-14,-2,3,INK)
            bowls = ((-43,14,GOLD),(0,-11,CORAL),(43,14,TAN)) if name == 'spice-bowls' else ((29,15,WHITE),)
            for x,y,c in bowls:
                box(x-21,y-10,x+21,y+17,c,9)
                for dx,dy in ((-9,1),(-5,6),(0,-5),(7,1),(3,5)):
                    dot(x+dx,y+dy,2,GOLD if c == WHITE else INK)
        elif name == 'cloth-in-basin':
            poly([(-60,-15),(59,-15),(44,33),(-44,33)],BLUE)
            poly([(-40,-17),(-15,-32),(19,-30),(39,-13),(25,10),(-22,4)],VIOLET)
            line([(-46,-11),(-22,-7),(3,-10),(26,-7),(46,-11)],WHITE,4)
        elif name == 'sponge-press':
            poly([(-51,-8),(-19,-8),(-11,2),(16,2),(28,-8),(49,-8),(52,32),(-49,34)],GOLD)
            for x,y in ((-36,6),(-22,23),(-6,16),(12,23),(30,8),(40,23)):
                dot(x,y,3,'#c09156')
            line([(-34,-33),(-10,-23),(15,-9)],TAN,12)
            line([(35,-34),(23,-17),(16,-9)],TAN,12)
        elif name == 'wire-joints':
            line([(-58,15),(1,15),(57,15)],TEAL,8)
            dot(0,15,10,'#dbddcf')
            line([(-1,7),(30,-36),(53,-41)],TAN,8)
        elif name == 'needle-seam':
            box(-62,-9,61,38,VIOLET,4)
            for x in range(-48,39,15):
                line([(x,6),(x+9,11)],WHITE,4)
            line([(34,9),(49,-33)],TEAL,4)
            line([(47,-29),(65,-11),(63,7),(51,14),(34,9)],GOLD,3)
        elif name == 'paint-daub':
            poly([(-58,20),(-39,2),(-14,5),(6,-14),(22,-8),(21,21),(4,32),(-45,36)],CORAL)
            line([(17,0),(51,-34)],TAN,9)
            box(7,-3,27,12,TEAL,3)
        elif name == 'spinning-spindle':
            line([(-50,30),(51,-29)],TAN,6)
            for x in range(-26,24,8):
                line([(x,-19),(x+17,23)],VIOLET,7)
            line([(-9,16),(-37,-6),(-57,-3)],VIOLET,3)
        else:
            poly([(-62,17),(-50,-4),(-21,-12),(-7,17),(-19,38),(-54,37)],'#929991')
            poly([(-2,28),(19,8),(54,9),(63,24),(43,37),(4,36)],GOLD)
            for x,y in ((3,-15),(24,-23),(39,-12)):
                poly([(x-4,y+5),(x,y-8),(x+5,y+4)],CORAL)
    elif name in {'ceiling-dripstone','floor-dripstone','narrow-land-strip','river-source','soil-layers','flower-stigma',
                  'stem-highlight','spore-cloud','young-tree-propped','preserved-specimen','squid-swimming',
                  'fish-eggs','mouse-sound','bee-near-finger','water-solid-liquid-gas'}:
        if name in {'ceiling-dripstone','floor-dripstone'}:
            d = 1 if name == 'ceiling-dripstone' else -1
            box(-63,-44,63,44,'#d4c3b6',5)
            for x,h in ((-44,26),(-14,58),(22,40),(49,27)):
                poly([(x-11,-39*d),(x+11,-39*d),(x+3,(h-37)*d)],TAN)
            line([(-59,-40*d),(60,-40*d)],TEAL,4)
        elif name in {'narrow-land-strip','river-source','soil-layers'}:
            box(-62,-44,62,44,BLUE,6)
            if name == 'narrow-land-strip':
                poly([(-61,-29),(-30,-13),(6,-4),(42,1),(61,-11),(61,7),(40,14),(6,9),(-33,10),(-61,-4)],GREEN)
            elif name == 'river-source':
                poly([(-61,39),(-49,-20),(-32,-43),(-13,-10),(12,-31),(53,36)],GREEN)
                line([(-29,-21),(-10,-10),(-19,3),(1,20),(12,38)],BLUE,8)
                dot(-29,-21,6,WHITE)
            else:
                for y,c in ((-34,GREEN),(-16,TAN),(3,'#ac8062'),(23,'#867b73')):
                    box(-58,y,58,y+19,c,2)
        elif name in {'flower-stigma','stem-highlight','young-tree-propped','preserved-specimen'}:
            if name == 'preserved-specimen':
                box(-48,-43,49,45,'#c2e1df',5)
                poly([(-29,22),(-22,-12),(17,-30),(28,-10),(9,11)],GREEN)
                line([(-41,30),(18,-18)],TEAL,4)
            else:
                line([(0,43),(0,-25)],TEAL if name=='stem-highlight' else GREEN,7)
                for d in (-1,1):
                    poly([(0,19),(d*30,-1),(d*37,4),(d*27,17)],GREEN)
                if name == 'young-tree-propped':
                    line([(23,42),(23,-25)],TAN,6)
                    line([(0,1),(23,1)],CORAL,5)
                else:
                    for x,y in ((-15,-27),(0,-34),(15,-27),(-9,-14),(9,-14)):
                        dot(x,y,10,CORAL)
                    dot(0,-25,6,GOLD)
                    if name == 'flower-stigma':
                        line([(0,4),(0,-36)],TEAL,5)
                        dot(0,-40,8,GOLD)
        elif name == 'spore-cloud':
            poly([(-52,-13),(-33,-35),(2,-43),(35,-33),(52,-13)],TAN)
            box(-7,-12,7,39,WHITE,3)
            for x,y in ((-38,-3),(-25,4),(-44,16),(-18,24),(25,7),(40,0),(35,20),(51,28),(-27,39),(21,33)):
                dot(x,y,2,GOLD)
        elif name in {'fish-eggs','squid-swimming','mouse-sound','bee-near-finger'}:
            if name == 'fish-eggs':
                poly([(-44,-7),(-9,-25),(27,-15),(47,-30),(47,3),(23,-3),(-8,7)],BLUE)
                dot(-31,-9,3,INK)
                for x,y in ((-12,16),(4,24),(19,17),(6,39),(26,31),(41,39)):
                    dot(x,y,5,GOLD)
            elif name == 'squid-swimming':
                poly([(-63,-4),(-40,-27),(-12,-16),(12,2),(-10,18),(-42,25)],VIOLET)
                poly([(-60,-5),(-45,-36),(-26,-19),(-27,16),(-49,35)],BLUE)
                dot(4,0,4,INK)
                for i,y in enumerate(range(-20,23,7)):
                    line([(9,0),(24,y),(41,y-4),(54,y+2+i)],VIOLET,3)
            elif name == 'mouse-sound':
                dot(-22,16,23,'#a6afaa')
                dot(-10,-5,10,'#d4a699')
                poly([(-17,3),(14,19),(-9,29)],'#a6afaa')
                dot(-10,12,3,INK)
                line([(-42,24),(-55,28),(-62,17)],TEAL,3)
                for x in (25,37,49):
                    line([(x,10),(x+5,17),(x,25)],CORAL,3)
            else:
                line([(-63,35),(-33,20),(11,20),(26,12)],TAN,13)
                dot(23,12,3,CORAL)
                dot(36,-20,11,GOLD)
                dot(48,-27,6,GOLD)
                dot(33,-32,6,WHITE)
                line([(30,-23),(40,-15)],INK,3)
        else:
            box(-61,-9,-32,23,'#b8d9e0',3)
            poly([(0,-19),(-14,6),(-10,20),(11,20),(15,6)],BLUE)
            for i in (0,11,22):
                line([(27+i,24),(29+i,11),(25+i,-1),(32+i,-16)],VIOLET,3)
    elif name in {'character-sequence','complex-workflow','simple-workflow','hidden-flaw','room-with-axes',
                  'technical-drawing','spectrum-viewer','speed-over-limit','uneven-pulses','repeated-sound-pauses',
                  'framework-highlight','building-floor-highlight','storage-shelves','stanza-lines','striped-cloth'}:
        if name in {'complex-workflow','simple-workflow'}:
            coords = ((-56,11),(-33,-27),(-10,21),(15,-22),(40,24),(56,-10)) if name == 'complex-workflow' else ((-55,4),(0,4),(55,4))
            line(coords,TEAL,5)
            for x,y in coords:
                dot(x,y,7,GOLD)
        elif name in {'speed-over-limit','uneven-pulses','repeated-sound-pauses'}:
            if name == 'speed-over-limit':
                dot(0,0,40,WHITE)
                for i in range(9):
                    q=(.85+.16*i)*pi
                    line([(28*cos(q),28*sin(q)),(36*cos(q),36*sin(q))],TEAL if i<6 else CORAL,4)
                line([(0,0),(28,17)],CORAL,6)
            else:
                line([(-59,20),(60,20)],TEAL,3)
                for x,h,w in ((-51,23,12),(-17,40,9),(12,26,13),(40,31,15)):
                    line([(x-w,20),(x,20-h),(x+w,20)],CORAL,4)
        elif name in {'room-with-axes','technical-drawing','hidden-flaw'}:
            if name == 'room-with-axes':
                line([(-55,18),(-28,44),(45,44),(59,13),(59,-33),(-27,-33),(-55,18)],TEAL,4)
                line([(-27,-33),(-28,44)],TEAL,3)
                for p in ((31,21),(-44,27),(-27,-12)):
                    line([(-28,43),p],CORAL,5)
                    dot(*p,4,GOLD)
            elif name == 'technical-drawing':
                box(-33,-26,34,21,'#c4dcd8',4)
                dot(0,-3,14,WHITE)
                line([(-36,38),(37,38)],TEAL,3)
                for x in (-36,37):
                    line([(x,29),(x,45)],CORAL,4)
                line([(47,-27),(47,21)],TEAL,3)
            else:
                box(-48,-36,49,31,'#bdd8d8',6)
                poly([(17,6),(49,7),(49,30),(12,30)],TAN)
                line([(18,11),(29,16),(23,23),(36,29)],CORAL,4)
        elif name == 'spectrum-viewer':
            poly([(-12,-29),(-12,28),(24,8)],'#b9d9dc')
            line([(-58,7),(-13,7)],TEAL,5)
            for i,c in enumerate((CORAL,TAN,GOLD,GREEN,BLUE,VIOLET)):
                line([(23,7),(59,-27+10*i)],c,4)
        elif name in {'framework-highlight','building-floor-highlight','storage-shelves'}:
            box(-53,-44,53,45,'#d6e5de',2)
            if name == 'building-floor-highlight':
                box(-52,-8,52,11,GOLD,2)
            for y in (-31,-9,13,35):
                line([(-52,y),(52,y)],TEAL,4)
            for x in (-39,-12,12,39):
                if name == 'storage-shelves':
                    for y in (-19,4,26):
                        box(x-8,y-8,x+8,y+6,TAN,2)
                else:
                    line([(x,-42),(x,41)],TEAL,3)
        elif name in {'stanza-lines','character-sequence'}:
            box(-60,-44,61,43,WHITE)
            if name == 'stanza-lines':
                for y in (-31,-22,-14,1,10,19,33):
                    line([(-43,y),(12+y/5,y)],TEAL,3)
            else:
                for i,c in enumerate((TEAL,BLUE,VIOLET,CORAL)):
                    x = -35+23*i
                    box(x-6,-12,x+6,12,c,3)
                for x in (-50,47):
                    line([(x,-26),(x-3,-19),(x-7,-17)],INK,3)
        else:
            box(-55,-33,56,33,'#e4d5c0')
            for x in (-40,-19,2,23,44):
                line([(x+4,-29),(x+4,29)],VIOLET,7)
    elif name in {'sleeper-snoring','crying-profile','squinting-face','tiptoe-person','tipsy-person','long-stride-person',
                  'stocky-person','teenage-boy','running-sprint','male-athlete','female-athlete','weight-lifter','standing-statue',
                  'male-spokesperson','female-spokesperson','representative-at-mic','high-voice-singer','solo-musician',
                  'sorority-meeting','wealth-based-greeting'}:
        if name == 'sleeper-snoring':
            box(-62,6,64,36,BLUE,6)
            dot(-34,4,14,TAN)
            line([(-35,-1),(-29,0)],INK,2)
            dot(-22,4,3,CORAL)
            for x,y in ((-8,-14),(8,-24),(24,-32)):
                line([(x,y+10),(x+4,y),(x+11,y-1)],TEAL,4)
        elif name in {'squinting-face','crying-profile'}:
            dot(-10,-7,34,TAN)
            for x in (-25,4):
                line([(x-7,-11),(x,-8),(x+7,-11)],INK,4)
                if name == 'crying-profile':
                    line([(x,-1),(x+2,17),(x-4,27)],BLUE,5)
            line([(-26,20),(-8,12),(3,19)],CORAL,4)
            if name == 'squinting-face':
                dot(57,-7,5,GOLD)
                line([(33,-7),(45,-7)],TEAL,3)
        elif name in {'male-spokesperson','female-spokesperson','representative-at-mic','high-voice-singer','solo-musician'}:
            dot(-15,-22,14,TAN)
            if name in {'female-spokesperson','high-voice-singer'}:
                line([(-28,-28),(-28,-6),(-23,2)],INK,6)
            box(-34,-5,4,34,TEAL,7)
            if name == 'solo-musician':
                dot(-6,12,13,TAN)
                line([(1,9),(32,-16)],GOLD,6)
            elif name == 'high-voice-singer':
                for x,y in ((13,7),(29,-13),(50,-33)):
                    dot(x,y,4,VIOLET)
                    line([(x+2,y),(x+2,y-14),(x+8,y-11)],VIOLET,3)
            else:
                line([(23,-3),(23,34)],INK,4)
                line([(23,-3),(9,-10)],TEAL,7)
                for x in (37,52):
                    dot(x,-29,6,TAN)
                    line([(x,-22),(x,-7)],BLUE,7)
        elif name in {'sorority-meeting','wealth-based-greeting'}:
            for i,x in enumerate((-42,0,42)):
                dot(x,-17,10,TAN)
                box(x-10,-5,x+10,23,VIOLET if i==2 else TEAL,4)
                if name=='sorority-meeting':
                    line([(x-8,-18),(x-8,-5)],INK,4)
            if name == 'sorority-meeting':
                poly([(0,20),(16,26),(12,39),(0,46),(-12,39),(-16,26)],GOLD)
            else:
                line([(4,6),(23,13),(37,6)],TAN,6)
                dot(42,6,4,GOLD)
        else:
            scale = .76 if name=='teenage-boy' else 1
            is_run = name in {'running-sprint','male-athlete','female-athlete','long-stride-person','tiptoe-person','tipsy-person'}
            color = '#b7b2a6' if name=='standing-statue' else VIOLET if name=='female-athlete' else TEAL
            dot(-5,-37*scale,13*scale,TAN if name!='standing-statue' else color)
            w = 24 if name=='stocky-person' else 12
            box(-w,-22*scale,w,13,color,6)
            legs = ((-25,37),(29,34)) if is_run else ((-11,41),(11,41))
            for i,(x,y) in enumerate(legs):
                line([((i*2-1)*6,11),(x,y)],color,8)
                line([(x,y),(x+(-8 if i==0 else 8),y)],INK,4)
            if name=='weight-lifter':
                line([(-11,-11),(-32,-18),(-33,-40)],TAN,7)
                line([(11,-11),(32,-18),(33,-40)],TAN,7)
                line([(-56,-42),(56,-42)],INK,4)
                for x in (-46,46):
                    box(x-7,-53,x+7,-32,BLUE,3)
            if name in {'running-sprint','male-athlete','female-athlete'}:
                for y in (-9,7,21):
                    line([(-58,y),(-33,y)],CORAL,3)
            if name=='female-athlete':
                line([(-15,-43),(-27,-37),(-32,-32)],INK,6)
            if name=='standing-statue':
                box(-28,42,28,50,color,3)
            if name=='teenage-boy':
                line([(37,-44),(37,42)],TEAL,4)
                for y in range(-39,36,11):
                    line([(36,y),(47,y)],TEAL,2)
    elif name in {'market-stall', 'steeple-spire', 'display-spear', 'ornate-hall',
                  'sturdy-bridge', 'fountain-jet', 'spirit-silhouette', 'starting-line',
                  'engine-moving', 'calendar-offset', 'calendar-overlap'}:
        if name == 'market-stall':
            box(-49,-4,48,39,TAN)
            box(-55,-26,55,-7,WHITE,4)
            for x in (-48,-27,-6,15,36):
                line([(x,-25),(x,-7)],CORAL,7)
            for x in (-31,-12,8,27):
                dot(x,17,6,GREEN if x<1 else GOLD)
        elif name == 'steeple-spire':
            box(-46,7,46,42,TAN)
            box(-18,-13,18,40,BLUE)
            poly([(-23,-12),(0,-56),(23,-12)],TEAL)
            box(-5,13,5,32,WHITE,3)
        elif name == 'display-spear':
            box(-62,-36,62,36,'#e3d9c8',4)
            line([(-49,19),(32,-13)],TAN,6)
            poly([(24,-10),(38,-26),(57,-26),(42,-12)],'#a5bcb9')
        elif name == 'ornate-hall':
            box(-61,-43,61,43,'#d7c1a4',4)
            for x in (-41,0,41):
                dot(x,-15,14,GOLD)
                line([(x-13,-14),(x-13,38)],GOLD,6)
                line([(x+13,-14),(x+13,38)],GOLD,6)
            dot(0,-19,8,WHITE)
            for y in (24,31,39):
                line([(-24,y),(24,y)],GOLD,4)
        elif name == 'sturdy-bridge':
            box(-62,-10,62,4,TAN,4)
            for x in (-46,0,45):
                box(x-6,4,x+7,35,TEAL,3)
            dot(2,-23,13,BLUE)
            line([(-63,37),(61,37)],TEAL,4)
        elif name == 'fountain-jet':
            box(-15,27,16,43,TAN,5)
            for d in (-1,1):
                line([(0,27),(d*6,-18),(d*19,-36),(d*36,-30),(d*49,-3)],BLUE,5)
                dot(d*51,8,4,BLUE)
        elif name == 'spirit-silhouette':
            for x,y,c in ((24,-24,'#acd3d9'),(-19,-4,TAN)):
                dot(x,y,15,c)
                poly([(x-24,y+41),(x-16,y+18),(x+15,y+17),(x+24,y+41)],c if x>0 else TEAL)
        elif name == 'starting-line':
            box(-59,-20,58,37,'#bb8d7b',5)
            for y in (-4,16):
                line([(-56,y),(52,y)],WHITE,3)
            line([(12,-19),(12,36)],WHITE,6)
        elif name == 'engine-moving':
            poly([(-51,27),(-51,-19),(18,-19),(18,-4),(44,-4),(44,26)],BLUE)
            for x in (-33,-8,17):
                dot(x,11,8,TAN)
            line([(-10,-22),(-10,-32),(30,-32)],TEAL,5)
        else:
            box(-57,-41,57,41,WHITE,6)
            for y in (-23,-4,16):
                line([(-51,y),(53,y)],TEAL,3)
            box(-35,-18,-5,-6,CORAL,3)
            x = 17 if name=='calendar-offset' else -35
            box(x,2,x+30,14,BLUE,3)
    else:
        return False
    return True
