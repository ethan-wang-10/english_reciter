"""Objects and symbols for the final set of exact illustration bindings."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_tail(name, box, dot, line, poly):
    if name in {'museum-dagger','museum-firearm','museum-sidearm','museum-missile','museum-sabre',
                'museum-scimitar','sheathed-display','renault-front','rolls-royce-front'}:
        if name in {'renault-front','rolls-royce-front'}:
            box(-60,-15,60,36,TEAL if name=='renault-front' else '#425962',8)
            poly([(-44,-16),(-31,-34),(29,-34),(45,-16)],'#b8d3d5')
            if name=='renault-front':
                poly([(0,-11),(14,9),(0,29),(-14,9)],WHITE)
                poly([(0,-1),(7,9),(0,19),(-7,9)],INK)
                for d in (-1,1):
                    line([(d*22,7),(d*48,1),(d*51,15)],GOLD,4)
            else:
                box(-17,-17,17,32,'#a6b8b8',3)
                for x in (-11,-5,1,7,13):
                    line([(x,-11),(x,26)],INK,2)
                dot(0,-22,4,SILVER)
                line([(-9,-19),(0,-22),(9,-19)],SILVER,3)
                for x in (-41,41):
                    box(x-11,0,x+11,12,WHITE,3)
        else:
            box(-64,-42,64,42,'#dbe5de',5)
            if name in {'museum-firearm','museum-sidearm'}:
                if name=='museum-firearm':
                    poly([(-57,10),(-41,-7),(49,-14),(56,-7),(-13,4),(-32,22),(-54,24)],TEAL)
                    line([(-54,21),(-27,12)],TAN,6)
                else:
                    poly([(-36,-14),(44,-14),(44,-4),(7,-2),(-6,23),(-29,23),(-23,-5),(-36,-6)],TEAL)
            elif name=='museum-missile':
                poly([(-53,-9),(32,-9),(55,0),(32,9),(-53,9)],SILVER)
                poly([(-49,-4),(-43,-18),(-29,-18),(-34,-5),(-31,17),(-44,17)],TEAL)
            else:
                curves = {
                    'museum-dagger': ((-16,-4),(39,-8),(51,0),(39,8),(-16,4)),
                    'museum-sabre': ((-16,6),(13,5),(43,-8),(57,-20),(51,-4),(24,10),(-16,15)),
                    'museum-scimitar': ((-16,13),(10,13),(36,-2),(57,-29),(50,-8),(38,8),(13,24),(-16,24)),
                    'sheathed-display': ((-16,4),(41,-8),(52,-6),(42,2),(-16,16)),
                }
                poly(curves[name], SAND if name=='sheathed-display' else SILVER)
                line([(-48,4),(-17,4)],TAN,7)
                line([(-17,-6),(-17,14)],TEAL,4)
                if name=='sheathed-display':
                    poly([(-15,-16),(39,-28),(50,-26),(41,-21),(-15,-8)],SILVER)
                    line([(-35,-12),(-13,-12)],TAN,5)
    elif name in {'dobermann-profile','mastiff-profile','pitbull-profile','mink-on-bank','hare-outline','kea-parrot',
                  'mamba-profile','beetle-and-dung','small-school-fish','rudd-with-red-fins'}:
        if name in {'dobermann-profile','mastiff-profile','pitbull-profile','mink-on-bank'}:
            if name=='mink-on-bank':
                box(-49,5,39,24,'#806453',9)
                dot(40,4,13,'#806453')
                dot(33,-6,5,TAN)
                line([(-47,12),(-57,17),(-63,29)],'#806453',8)
                line([(-63,40),(61,40)],BLUE,4)
            else:
                slim = name=='dobermann-profile'
                coat = INK if slim else TAN if name=='pitbull-profile' else '#a98772'
                box(-49,-12 if slim else -17,16,16,coat,9)
                dot(21,-13,17 if slim else 20,coat)
                box(20,-11,50 if slim else 43,0, '#a77b65',5)
                for x in (-37,-22,-2,13):
                    line([(x,13),(x,41 if slim else 34)],TAN if slim else coat,6)
                poly([(14,-17),(11,-37 if slim else -24),(26,-28),(25,-17)],coat)
                dot(30,-19,3,INK)
                line([(-46,-8),(-58,-21)],coat,5)
        elif name=='hare-outline':
            dot(-19,14,24,TAN)
            dot(11,2,15,TAN)
            for d in (-1,1):
                line([(10,-8),(11+d*9,-39)],TAN,9)
            dot(15,-1,3,INK)
            dot(-41,12,6,WHITE)
        elif name=='kea-parrot':
            dot(-8,9,23,'#9ca272')
            dot(11,-17,14,GREEN)
            poly([(19,-23),(34,-17),(26,-3),(18,-8)],INK)
            poly([(-19,14),(-7,-7),(11,8),(-9,26)],CORAL)
            line([(-60,36),(60,36)],TAN,5)
        elif name=='mamba-profile':
            line([(-60,26),(-17,19),(23,24),(61,26)],TAN,9)
            line([(-54,5),(-32,13),(-12,22),(9,19),(17,2),(15,-12),(38,-21)],GREEN,10)
            poly([(33,-25),(56,-26),(62,-16),(40,-12)],GREEN)
            dot(49,-20,3,INK)
        elif name=='beetle-and-dung':
            dot(-18,6,16,TEAL)
            dot(-18,-11,7,TEAL)
            for d in (-1,1):
                for y in (-2,7,16):
                    line([(-18+d*11,y),(-18+d*22,y+6)],INK,3)
            dot(33,12,21,'#a2886d')
        else:
            is_school = name=='small-school-fish'
            centers = ((-38,-15),(7,-18),(34,7),(-11,13),(21,29)) if is_school else ((0,0),)
            s=.51 if is_school else 1
            for x,y in centers:
                poly([(x-40*s,y),(x-21*s,y-12*s),(x+16*s,y-8*s),(x+31*s,y-14*s),(x+31*s,y+13*s),
                      (x+15*s,y+6*s),(x-19*s,y+13*s)],'#bfd1cb' if is_school else '#d8bd81')
                dot(x-26*s,y-3*s,3*s,INK)
                if not is_school:
                    poly([(10,6),(19,18),(-1,11)],CORAL)
                    poly([(21,-7),(42,-17),(38,13),(21,7)],CORAL)
    elif name in {'eu-star-emblem','romani-flag-symbol','czech-name-card','software-four-tiles','mainframe-computer-room',
                  'homo-lineage','ancient-roman-text','three-initials-placeholder','rise-and-fall-pitch','game-opponent-score',
                  'target-score-card','fracking-rock-diagram'}:
        if name=='eu-star-emblem':
            box(-62,-39,62,39,'#455c8a',4)
            for i in range(12):
                q=i*pi/6-pi/2
                x,y=28*cos(q),28*sin(q)
                poly([(x+(4.5 if j%2==0 else 2)*cos(j*pi/5-pi/2),y+(4.5 if j%2==0 else 2)*sin(j*pi/5-pi/2)) for j in range(10)],GOLD)
        elif name=='romani-flag-symbol':
            box(-59,-35,59,35,BLUE,3)
            box(-58,0,58,34,GREEN,2)
            dot(0,0,19,CORAL)
            dot(0,0,14,BLUE)
            for i in range(16):
                a=i*pi/8
                line([(0,0),(17*cos(a),17*sin(a))],CORAL,2)
        elif name=='czech-name-card':
            box(-61,-27,-2,15,WHITE,3)
            box(-60,-6,-3,14,CORAL,2)
            poly([(-61,-26),(-33,-6),(-61,14)],BLUE)
            box(8,-31,59,30,'#d9e4da',4)
            dot(24,-10,9,TAN)
            box(15,1,34,16,TEAL,3)
            line([(38,-3),(52,-3)],TEAL,3)
        elif name=='software-four-tiles':
            box(-59,-41,60,33,TEAL,5)
            box(-53,-35,54,22,WHITE,3)
            for x,y,c in ((-21,-26,CORAL),(2,-26,GREEN),(-21,-3,BLUE),(2,-3,GOLD)):
                box(x,y,x+18,y+18,c,2)
            line([(0,34),(0,43)],TEAL,5)
        elif name=='mainframe-computer-room':
            for x in (-42,-7,28):
                box(x-13,-35,x+13,37,BLUE,4)
                for y in (-23,1,22):
                    line([(x-7,y),(x+7,y)],WHITE,3)
            box(26,12,62,33,TAN,2)
            for x in range(32,57,6):
                dot(x,22,1,TEAL)
        elif name=='homo-lineage':
            for x,y,c in ((-37,7,TAN),(35,-6,BLUE)):
                dot(x,y-4,21,c)
                poly([(x+8,y-7),(x+22,y+2),(x+16,y+13),(x,y+16)],c)
                dot(x+7,y-7,4,INK)
            line([(-9,29),(2,29),(12,16),(36,16)],TEAL,4)
        elif name=='ancient-roman-text':
            box(-51,-37,51,39,'#ac9c86',4)
            for y in (-16,11):
                for x in (-31,-11,11,31):
                    line([(x-5,y+7),(x,y-6),(x+5,y+7)],TEAL,3)
        elif name=='three-initials-placeholder':
            for y in (-22,0,22):
                box(-59,y-6,-47,y+6,BLUE,3)
                line([(-43,y),(-21,y)],TEAL,3)
            line([(-12,0),(7,0)],TEAL,4)
            for x in (17,33,49):
                box(x,-9,x+12,9,GOLD,3)
        elif name=='rise-and-fall-pitch':
            line([(-59,25),(-33,11),(-15,-17),(4,-24),(23,-3),(41,9),(58,18)],TEAL,5)
            for x,y in ((-59,25),(-15,-17),(4,-24),(58,18)):
                dot(x,y,4,GOLD)
        elif name in {'game-opponent-score','target-score-card'}:
            if name=='game-opponent-score':
                box(-61,-16,9,22,TEAL,13)
                for x in (-44,-12):
                    dot(x,3,6,GOLD)
                box(16,-29,61,35,WHITE,4)
                for y in (-15,-5,4,14):
                    line([(26,y),(48,y)],TEAL,3)
            else:
                for r,c in ((37,BLUE),(28,WHITE),(18,BLUE),(8,GOLD)):
                    dot(-24,0,r,c)
                for x,y in ((-20,1),(-31,-8),(-30,12)):
                    dot(x,y,2,CORAL)
                box(22,-28,62,32,WHITE,4)
                for y in (-16,-2,12,24):
                    line([(31,y),(51,y)],TEAL,3)
        else:
            for y,c in ((-41,'#b9c39b'),(-21,TAN),(2,'#9f7965'),(24,'#a7a394')):
                box(-62,y,62,y+19,c,2)
            for d in (-1,1):
                line([(0,12),(d*17,5),(d*23,13),(d*43,2)],TEAL,4)
                line([(d*17,5),(d*22,-10)],TEAL,4)
    elif name in {'french-court-heiress','historical-fashion-pair','electric-hazard-memorial','holocaust-remembrance',
                  'party-donkey-ballot','authoritarian-history-symbol','fort-wall','matterhorn-peak','bullfighter-scene',
                  'purgatory-story-scene','funeral-pyre-symbol','reclining-person','competitive-misdirection',
                  'enclosed-room-disinfection','unrestrained-revelry','labor-and-capital-diagram'}:
        if name in {'french-court-heiress','historical-fashion-pair'}:
            for x in (-27,24):
                dot(x,-22,11,TAN)
                poly([(x-9,-8),(x+9,-8),(x+22,37),(x-23,37)],VIOLET if x<0 else TEAL)
                if x<0:
                    for y in (8,20,29):
                        dot(x,y,3,GOLD)
            if name=='french-court-heiress':
                poly([(-45,-37),(-42,-47),(-33,-43),(-27,-49),(-20,-43),(-11,-47),(-13,-36)],GOLD)
        elif name in {'electric-hazard-memorial','holocaust-remembrance','funeral-pyre-symbol'}:
            for x in (-41,-15,10):
                box(x-5,9,x+5,35,WHITE,3)
                poly([(x,3),(x-4,-6),(x,-14),(x+4,-7)],GOLD)
            if name=='holocaust-remembrance':
                poly([(38,-38),(20,-6),(57,-6)],BLUE)
                poly([(38,8),(20,-25),(57,-25)],BLUE)
                poly([(38,-24),(45,-18),(41,-10),(34,-10),(31,-17)],WHITE)
            elif name=='electric-hazard-memorial':
                poly([(40,-38),(17,1),(63,1)],GOLD)
                line([(45,-28),(36,-14),(43,-15),(35,-2)],INK,4)
            else:
                for x,y in ((33,25),(51,25),(42,15)):
                    box(x-9,y-5,x+9,y+5,TAN,3)
        elif name in {'party-donkey-ballot','authoritarian-history-symbol'}:
            if name=='party-donkey-ballot':
                box(-57,0,3,31,BLUE,4)
                dot(1,-2,13,BLUE)
                for x in (-7,6):
                    line([(x,-7),(x,-22)],BLUE,7)
                for x in (-46,-11):
                    line([(x,28),(x,39)],BLUE,6)
                box(27,-26,61,33,WHITE,4)
                line([(36,9),(41,14),(54,1)],TEAL,4)
            else:
                box(-60,-39,60,39,'#d4ddd6',4)
                dot(0,-24,9,TAN)
                box(-13,-12,13,5,TEAL,4)
                for x in (-40,-20,0,20,40):
                    dot(x,23,6,TAN)
                    line([(x,9),(0,6)],CORAL,3)
        elif name=='fort-wall':
            box(-60,-6,60,38,'#b5a791',4)
            for x in (-46,46):
                box(x-13,-22,x+13,39,TAN,3)
            for x in (-51,-37,-12,12,37,51):
                box(x-4,-14 if abs(x)<25 else -28,x+4,-5 if abs(x)<25 else -19,TAN,2)
            box(-13,15,13,40,TEAL,7)
        elif name=='matterhorn-peak':
            poly([(-63,37),(-41,19),(-28,-6),(-16,-31),(1,-39),(18,-16),(36,16),(61,35)],'#7c9da2')
            poly([(-25,-11),(-16,-31),(1,-39),(18,-16),(3,-24),(-4,-12),(-17,-20)],WHITE)
            line([(1,-37),(8,-8),(19,10),(36,33)],TEAL,4)
        elif name=='bullfighter-scene':
            dot(-8,-27,12,TAN)
            box(-24,-13,8,21,GOLD,5)
            line([(-18,19),(-20,39)],TEAL,6)
            line([(1,18),(0,39)],TEAL,6)
            line([(1,-8),(21,0)],TAN,6)
            poly([(20,-1),(50,6),(58,36),(23,26)],CORAL)
        elif name=='purgatory-story-scene':
            line([(-58,33),(-32,33),(-32,17),(-6,17),(-6,0),(18,0),(18,-16),(44,-16)],TAN,8)
            dot(43,-31,12,GOLD)
            dot(-35,2,7,TAN)
            line([(-35,10),(-37,24)],TEAL,6)
        elif name=='reclining-person':
            line([(-51,-23),(-17,18),(50,18)],TAN,9)
            line([(-20,20),(-20,38)],TEAL,5)
            line([(42,20),(42,38)],TEAL,5)
            dot(-37,-22,11,TAN)
            line([(-29,-13),(-12,6),(17,10),(40,10)],BLUE,8)
        elif name=='competitive-misdirection':
            line([(-62,35),(61,35)],TAN,5)
            dot(-20,-21,11,TAN)
            line([(-19,-9),(-22,14),(-44,27)],TEAL,7)
            line([(-22,14),(-3,27),(6,28)],TEAL,7)
            line([(9,-1),(36,-13),(47,-13)],CORAL,4)
            line([(9,-1),(29,14),(50,17)],TEAL,4)
            dot(50,17,7,GOLD)
        elif name=='enclosed-room-disinfection':
            box(-58,-34,58,36,'#c8dbd4',4)
            box(28,-30,54,33,TEAL,4)
            for y in (-17,0,17):
                line([(-48,y),(-25,y-2),(-9,y+1),(13,y-3)],WHITE,5)
            poly([(42,-15),(32,3),(53,3)],GOLD)
        elif name=='unrestrained-revelry':
            box(-60,-39,60,39,'#465768',5)
            for x,y,c in ((-39,-13,CORAL),(-12,1,VIOLET),(16,-20,GOLD),(42,4,BLUE)):
                dot(x,y,6,TAN)
                box(x-8,y+6,x+8,y+21,c,3)
        else:
            box(-55,-2,-15,33,TAN,4)
            line([(-47,-2),(-47,-19),(-34,-19)],TEAL,6)
            for x,y in ((-5,-17),(13,-7)):
                dot(x,y,8,TAN)
                line([(x,y+8),(x,y+23)],TEAL,6)
            for x,y in ((41,-6),(48,5),(40,16)):
                dot(x,y,8,GOLD)
    else:
        return False
    return True


SILVER = '#a4bbbb'
SAND = '#bc9a82'
