"""Additional objects and diagrams used by the B and C vocabulary."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_bc(name, box, dot, line, poly):
    if name == 'gentle-simmer':
        poly([(-49,0),(49,0),(38,34),(-37,34)],BLUE)
        line([(-49,0),(-60,-5)],TEAL,5)
        line([(49,0),(60,-5)],TEAL,5)
        for x,y in ((-13,-4),(3,-8),(20,-2)):
            dot(x,y,3,WHITE)
    elif name == 'cream-ribbon':
        poly([(-62,16),(-10,16),(-19,39),(-50,39)],BLUE)
        dot(2,-16,17,'#e3d2ad')
        line([(15,-21),(57,-39)],TAN,7)
        line([(-5,-8),(-10,3),(-19,13),(-31,20),(-35,16)],'#ddc298',8)
    elif name == 'rolled-strip':
        line([(-59,12),(-28,12),(-7,6),(5,-18),(23,-26),(45,-17),(48,2),(32,13),(20,8),(18,-4),(27,-10)],TEAL,9)
    elif name == 'wild-animal-remains':
        line([(-57,33),(59,33)],GREEN,4)
        for x in (-53,-43,38,49):
            line([(x,31),(x-5,18),(x+2,23)],TEAL,3)
        poly([(-38,23),(-37,8),(-19,-6),(8,0),(13,11),(36,14),(41,28),(-29,30)],'#a99886')
        line([(24,20),(29,21)],INK,3)
    elif name in {'baboon-profile','bison-outline','caribou-profile','arena-bull','cow-head','crab-shell-joints',
                'bluebird-on-fence','metallic-fly','mosquito-outline','vulture-circling','chicken-coop','betel-and-nut'}:
        if name in {'baboon-profile','bison-outline','caribou-profile','arena-bull','cow-head'}:
            color = '#9a7a67' if name in {'bison-outline','arena-bull','cow-head'} else '#a9a198'
            box(-47,-6,19,19,color,9)
            dot(24,-5,17,color)
            if name == 'baboon-profile':
                box(25,-4,50,12,'#b79e85',6)
                line([(-44,-4),(-58,-18),(-50,-36)],TEAL,5)
            else:
                for d in (-1,1):
                    line([(24+d*7,-14),(24+d*16,-26),(24+d*14,-34)],TAN,5)
                    if name == 'caribou-profile':
                        line([(24+d*15,-27),(24+d*23,-37)],TAN,4)
                if name=='bison-outline':
                    dot(-13,-7,22,'#8d7060')
            dot(31,-9,3,INK)
            for x in (-32,-15,3,17):
                line([(x,15),(x,32)],color,6)
            if name=='arena-bull':
                line([(-60,42),(59,42)],TAN,4)
                poly([(-63,-36),(-43,-30),(-36,-14),(-60,-19)],CORAL)
        elif name == 'crab-shell-joints':
            box(-30,-14,31,21,CORAL,12)
            for d in (-1,1):
                for y in (4,14,23):
                    line([(d*25,y),(d*43,y+11),(d*54,y+10)],CORAL,5)
                line([(d*25,3),(d*40,-23)],CORAL,6)
                poly([(d*42,-18),(d*32,-32),(d*42,-39),(d*49,-30),(d*52,-41),(d*59,-34),(d*57,-22)],CORAL)
                dot(d*12,-10,4,INK)
        elif name in {'bluebird-on-fence','vulture-circling','chicken-coop'}:
            if name == 'vulture-circling':
                poly([(-61,-10),(-35,-26),(-13,-20),(0,-6),(16,-21),(43,-24),(61,-10),(38,-4),(15,-3),
                      (9,13),(-8,13),(-16,-2),(-40,-3)],'#76675e')
                dot(0,-5,6,TAN)
                line([(-56,35),(-21,31),(14,35),(56,30)],GREEN,4)
            else:
                dot(-7,5,21,BLUE if name=='bluebird-on-fence' else WHITE)
                dot(8,4,13,CORAL if name=='bluebird-on-fence' else TAN)
                dot(12,-15,12,BLUE if name=='bluebird-on-fence' else WHITE)
                poly([(20,-17),(33,-12),(22,-6)],GOLD)
                dot(11,-16,3,INK)
                line([(-48,30),(51,30)],TAN,7)
                if name=='chicken-coop':
                    line([(-54,29),(-54,-16),(0,-43),(53,-16),(53,29)],TEAL,5)
                    for x in (-40,-24,39):
                        line([(x,-1),(x,28)],TAN,3)
        elif name in {'metallic-fly','mosquito-outline'}:
            mosquito = name=='mosquito-outline'
            box(-7,-7,7,24,TEAL,6) if mosquito else dot(0,12,17,TEAL)
            dot(0,-13,7,'#4d9c87')
            for d in (-1,1):
                poly([(d*2,-5),(d*20,-31),(d*42,-23),(d*43,-9),(d*26,0)],'#bfdbd7')
                for y in (0,9,17):
                    line([(d*4,y),(d*19,y+5),(d*(43 if mosquito else 25),y+11)],INK,3)
            if mosquito:
                line([(0,-18),(0,-35)],INK,3)
        else:
            poly([(-56,-8),(-43,-28),(-26,-21),(-12,-28),(0,-8),(-28,35)],GREEN)
            line([(-28,-15),(-28,34)],TEAL,4)
            dot(32,8,21,TAN)
            for x,y in ((22,-2),(30,5),(37,-2),(39,13),(30,18)):
                line([(x-4,y),(x,y-2),(x+4,y)],'#95745f',3)
    elif name in {'bentley-front','mercedes-front','museum-bomber','museum-rear-label','historical-projectile',
                  'passenger-deck-ship','museum-cruiser','boxing-athlete','roman-unit-leader','bicycle-rider',
                  'broad-body-outline','crouching-person','covered-body','mythic-fire-figure'}:
        if name in {'bentley-front','mercedes-front'}:
            color = TEAL if name=='bentley-front' else BLUE
            box(-60,-12,60,35,color,9)
            poly([(-45,-12),(-28,-31),(28,-31),(46,-12)],'#c9d9d8')
            box(-19,-8,19,28,INK,4)
            if name=='bentley-front':
                for x in range(-15,19,7):
                    line([(x,-3),(x,24)],WHITE,2)
                for x in (-50,-34,34,50):
                    dot(x,7,7,GOLD)
            else:
                dot(0,7,10,WHITE)
                for a in (-pi/2,pi/6,5*pi/6):
                    line([(0,7),(9*cos(a),7+9*sin(a))],TEAL,3)
                for d in (-1,1):
                    line([(d*25,5),(d*47,2)],GOLD,6)
        elif name in {'museum-bomber','museum-rear-label','historical-projectile','museum-cruiser','passenger-deck-ship'}:
            box(-64,-41,64,43,'#dbe5df',5)
            if name=='museum-bomber':
                poly([(-61,7),(-13,-3),(-9,-27),(5,-27),(17,-3),(54,4),(61,15),(16,15),
                      (3,30),(-12,30),(-13,16),(-58,19)],BLUE)
                for x in (-34,-21,24,36):
                    dot(x,10,5,TEAL)
            elif name=='museum-rear-label':
                poly([(-56,3),(40,-10),(58,-5),(55,1),(-11,14),(-36,29),(-58,26)],'#7f9797')
                box(-29,-5,-12,14,GOLD,3)
            elif name=='historical-projectile':
                poly([(-20,22),(-20,-6),(0,-28),(20,-6),(20,22)],TAN)
                box(-35,21,35,31,TEAL,4)
            else:
                poly([(-61,17),(61,17),(47,34),(-49,34)],TEAL)
                if name=='passenger-deck-ship':
                    for i in range(3):
                        box(-41+i*7,-10-i*9,39-i*7,14-i*8,WHITE,3)
                    for x in (-33,-19,-5,9,23):
                        dot(x,8,3,BLUE)
                else:
                    box(-18,-3,25,16,TAN,3)
                    box(-7,-18,12,0,WHITE,3)
                    line([(2,-19),(2,-34)],TEAL,4)
                line([(-60,39),(59,39)],BLUE,3)
        elif name in {'boxing-athlete','roman-unit-leader','broad-body-outline','crouching-person','mythic-fire-figure'}:
            if name=='mythic-fire-figure':
                box(-61,-42,62,43,'#62525a',5)
                for x in (-50,0,48):
                    poly([(x-10,39),(x-9,14),(x,5),(x+9,-12),(x+11,40)],CORAL)
                poly([(-39,25),(-17,-16),(18,-16),(40,25),(16,33),(-14,33)],INK)
                dot(0,-23,13,INK)
            else:
                dot(-6,0 if name=='crouching-person' else -28,13,TAN)
                w=26 if name=='broad-body-outline' else 14
                box(-6-w,13 if name=='crouching-person' else -12,-6+w,21,TEAL,9)
                if name=='crouching-person':
                    line([(-7,18),(27,12),(38,36),(13,37)],BLUE,7)
                else:
                    for d in (-1,1):
                        line([(-6+d*8,20),(-6+d*11,40)],BLUE,7)
                if name=='boxing-athlete':
                    for x,y in ((17,-13),(-30,-10)):
                        line([(-6,-1),(x,y)],TAN,7)
                        dot(x,y,9,CORAL)
                    for y in (23,34):
                        line([(-59,y),(-27,y)],TAN,3)
                        line([(24,y),(57,y)],TAN,3)
                elif name=='roman-unit-leader':
                    line([(-23,-36),(-10,-45),(9,-38)],CORAL,7)
                    box(22,-16,51,28,TAN,4)
        elif name=='bicycle-rider':
            for x in (-38,37):
                dot(x,23,18,'#dbe5df')
            line([(-38,23),(-21,-3),(6,27),(37,23),(18,-12)],TEAL,5)
            line([(-38,23),(8,24),(16,-6),(-21,-3)],TEAL,4)
            dot(-7,-35,9,TAN)
            line([(-7,-24),(-19,-5),(3,2),(7,22)],BLUE,7)
            line([(-8,-23),(17,-14)],TAN,5)
        else:
            box(-60,23,59,32,TEAL,4)
            poly([(-55,23),(-51,7),(-35,0),(-20,8),(21,5),(53,19),(54,23)],WHITE)
            for x in (-42,42):
                line([(x,29),(x,40)],INK,4)
    elif name in {'military-lodging','bastille-towers','battlefield-memorial','opera-face-and-costume','bible-cover',
                  'two-rings-pairs','christ-icon','teacher-with-bamboo-book','correggio-dome','foundation-corner',
                  'county-boundary','castaway-island','glacier-crevasse'}:
        if name=='military-lodging':
            for x in (-42,0,42):
                box(x-17,-1,x+17,32,TAN,3)
                poly([(x-19,0),(x,-22),(x+19,0)],TEAL)
            line([(36,-18),(36,-42),(59,-42)],TEAL,4)
        elif name=='bastille-towers':
            box(-59,-3,59,35,TAN,4)
            for x in (-47,-16,16,47):
                box(x-10,-28,x+10,38,'#ae9177',3)
                for d in (-1,1):
                    box(x+d*6-3,-35,x+d*6+3,-26,TAN,2)
        elif name=='battlefield-memorial':
            line([(-60,35),(-33,30),(13,36),(60,31)],GREEN,5)
            box(-20,-7,20,29,'#b3bab0',4)
            poly([(-20,-6),(0,-25),(20,-6)],'#b3bab0')
            for x in (-43,43):
                line([(x,24),(x,-33)],TEAL,4)
                poly([(x,-32),(x+16,-24),(x,-17)],CORAL if x<0 else BLUE)
        elif name=='opera-face-and-costume':
            dot(-24,-2,36,WHITE)
            for d in (-1,1):
                poly([(-24+d*6,-23),(-24+d*27,-7),(-24+d*16,15),(-24+d*3,8)],CORAL)
                dot(-24+d*12,-7,4,INK)
            line([(-37,19),(-25,23),(-10,19)],INK,4)
            for x,y,c in ((39,-30,GOLD),(43,-11,BLUE),(46,9,CORAL)):
                poly([(x-13,y+8),(x+12,y-13),(x+12,y+9)],c)
        elif name=='bible-cover':
            box(-31,-38,31,40,'#a47c66',7)
            line([(2,-22),(2,23)],GOLD,5)
            line([(-17,-9),(20,-9)],GOLD,5)
        elif name=='two-rings-pairs':
            for y in (-17,19):
                dot(-11,y,13,GOLD)
                dot(12,y,13,GOLD)
                dot(-11,y,6,WHITE)
                dot(12,y,6,WHITE)
        elif name=='christ-icon':
            dot(-4,-12,30,GOLD)
            dot(-5,-9,16,TAN)
            box(-24,10,16,35,VIOLET,5)
            line([(42,-28),(42,28)],TAN,5)
            line([(25,-9),(58,-9)],TAN,5)
        elif name=='teacher-with-bamboo-book':
            dot(-32,-15,14,TAN)
            box(-51,1,-14,34,TEAL,7)
            for x in (5,14,23,32,41,50):
                box(x,-18,x+8,25,TAN,2)
            for y in (-7,14):
                line([(5,y),(58,y)],TEAL,3)
        elif name=='correggio-dome':
            for r,c in ((47,TAN),(39,'#bfaaa0'),(31,BLUE),(23,VIOLET),(15,GOLD)):
                dot(0,2,r,c)
            for q in (.25,1.65,3.0,4.7,5.7):
                x,y=31*cos(q),2+31*sin(q)
                dot(x,y,7,'#e3d6bd')
        elif name=='foundation-corner':
            poly([(-52,-22),(-9,-10),(-9,40),(-52,24)],TAN)
            poly([(-9,-10),(49,-25),(49,23),(-9,40)],'#b7a087')
            poly([(-24,22),(-9,27),(9,22),(10,36),(-9,42),(-24,36)],GOLD)
        elif name=='county-boundary':
            box(-60,-39,60,39,'#b6d0a8',4)
            poly([(-43,-14),(-24,-33),(12,-28),(37,-8),(43,22),(10,31),(-29,20)],GOLD)
            for x,y in ((-26,-9),(8,-7),(13,15)):
                dot(x,y,4,BLUE)
        elif name=='castaway-island':
            box(-64,-39,64,43,BLUE,6)
            poly([(-58,20),(-28,2),(7,0),(30,9),(52,31),(-52,34)],TAN)
            poly([(-25,15),(-6,-15),(13,15)],TEAL)
            line([(30,19),(37,-20),(49,-23)],GREEN,6)
        else:
            box(-61,-37,61,39,'#b5d4df',4)
            poly([(-8,-36),(15,-36),(3,-11),(17,7),(8,19),(24,37),(3,37),(-17,12),(-9,4),(-22,-10)],'#588398')
    elif name in {'cells-with-cilia','ciliate-organism','collagen-fibers','coral-branches','bark-cross-section',
                  'four-carbon-chain','eclipse-corona','corrosion-warning','paired-trend-scatter','matching-pair-rows',
                  'independent-melody-lines','shrinking-clock-ticks','verb-form-changes','trail-crossings','clay-wedge-marks'}:
        if name in {'cells-with-cilia','ciliate-organism'}:
            if name=='ciliate-organism':
                box(-45,-24,45,26,BLUE,19)
                for d in (-1,1):
                    for x in range(-37,39,12):
                        line([(x,d*23),(x+3,d*33)],TEAL,3)
                    for y in (-10,8):
                        line([(d*44,y),(d*54,y-3)],TEAL,3)
                dot(5,5,10,TEAL)
            else:
                for x in (-38,0,38):
                    box(x-16,-3,x+16,38,BLUE,5)
                    for a in (-11,-5,2,9):
                        line([(x+a,0),(x+a+2,-18)],TEAL,3)
        elif name in {'collagen-fibers','independent-melody-lines'}:
            for i,y in enumerate((-21,1,24) if name=='collagen-fibers' else (-20,22)):
                line([(-59+3*j,y+(5 if name=='collagen-fibers' else 10)*sin(j*.42+i*.77)) for j in range(40)],
                     (TEAL,BLUE,CORAL)[i],5)
                if name=='independent-melody-lines':
                    for x in (-32,1,33):
                        dot(x,y+10*sin((x+59)/3*.42+i*.77),4,GOLD)
        elif name == 'coral-branches':
            line([(-59,39),(59,39)],BLUE,4)
            for d,c in ((-1,CORAL),(1,'#ad7b94')):
                line([(d*13,38),(d*16,-2),(d*9,-27)],c,9)
                line([(d*15,15),(d*35,2),(d*40,-15)],c,7)
                line([(d*35,2),(d*51,-3),(d*56,-16)],c,5)
        elif name=='bark-cross-section':
            for r,c in ((43,'#856454'),(34,TAN),(26,'#dbc39e'),(17,TAN),(8,'#dbc39e')):
                dot(0,0,r,c)
            line([(44,0),(62,-15)],CORAL,4)
        elif name=='four-carbon-chain':
            coords=((-45,5),(-15,-9),(15,5),(45,-9))
            line(coords,TEAL,5)
            for x,y in coords:
                dot(x,y,8,INK)
                for d in (-1,1):
                    line([(x,y),(x,d*33)],TEAL,3)
                    dot(x,d*33,5,WHITE)
            for d in (-1,1):
                x,y = coords[0 if d<0 else -1]
                line([(x,y),(x+d*13,y)],TEAL,3)
                dot(x+d*13,y,5,WHITE)
        elif name=='eclipse-corona':
            box(-62,-41,62,43,'#374757',5)
            for i in range(18):
                q=i*pi/9
                line([(22*cos(q),22*sin(q)),((36+i%4)*cos(q),(36+i%4)*sin(q))],GOLD,3)
            dot(0,0,28,GOLD)
            dot(0,0,24,INK)
        elif name=='corrosion-warning':
            box(-55,10,54,33,'#b6c5c3',3)
            for x,y in ((-15,21),(-4,17),(4,26),(16,21)):
                dot(x,y,4,'#8a7365')
            poly([(0,-40),(-12,-20),(-7,-10),(8,-10),(13,-20)],BLUE)
            poly([(40,-33),(29,-15),(52,-15)],GOLD)
        elif name=='paired-trend-scatter':
            line([(-54,-38),(-54,35),(57,35)],TEAL,4)
            for x,y in ((-44,23),(-28,14),(-24,21),(-12,8),(0,3),(7,-6),(14,-8),(24,-11),(33,-20),(43,-24),(50,-29)):
                dot(x,y,4,CORAL)
        elif name=='matching-pair-rows':
            for x,c in ((-42,BLUE),(0,GOLD),(42,VIOLET)):
                box(x-10,-32,x+10,-13,c,3)
                line([(x,-11),(x,11)],c,4)
                dot(x,23,10,c)
        elif name=='shrinking-clock-ticks':
            for x,n in ((-40,5),(0,3),(40,1)):
                dot(x,4,17,'#d2e1d9')
                for i in range(n):
                    q=(i-2)*pi/3
                    dot(x+11*cos(q),4+11*sin(q),2,GOLD)
                line([(x,4),(x,0)],TEAL,3)
        elif name=='verb-form-changes':
            for y,c in ((-24,BLUE),(0,GOLD),(24,VIOLET)):
                box(-49,y-7,8,y+7,TEAL,3)
                box(11,y-7,40,y+7,c,3)
        elif name=='trail-crossings':
            line([(-59,-26),(-24,-14),(15,17),(57,28)],TEAL,5)
            line([(-59,28),(-18,17),(18,-18),(55,-29)],CORAL,5)
            line([(-29,42),(-26,7),(-7,-19),(7,-41)],BLUE,4)
        else:
            box(-57,-36,57,36,'#b98d71',5)
            for y,x in ((-18,-38),(0,-43),(19,-35)):
                for i in range(4):
                    a=x+i*23
                    poly([(a,y-5),(a+7,y),(a+19,y),(a+6,y+3)],'#775c50')
    elif name in {'clavichord-keys','conditioner-bottle-hair','cosmetic-brush-face','cord-phone',
                  'cordless-phone','creaky-hinge','bottle-cork','window-curtains','heat-waves'}:
        if name=='clavichord-keys':
            box(-60,-8,60,37,TAN,4)
            poly([(-61,-10),(-48,-37),(56,-37),(59,-9)],'#b28b73')
            for y in (-32,-25,-18):
                line([(-42,y),(31,y)],GOLD,3)
            for x in range(-51,53,12):
                box(x,0,x+10,28,WHITE,2)
        elif name in {'conditioner-bottle-hair','cosmetic-brush-face'}:
            dot(26,-9,22,TAN)
            line([(7,-15),(12,-26),(32,-27),(44,-14),(48,24)],'#836b61',8)
            dot(33,-10,3,INK)
            if name=='conditioner-bottle-hair':
                box(-56,-10,-21,36,BLUE,6)
                line([(-39,-12),(-39,-25),(-21,-25)],TEAL,5)
            else:
                line([(-44,29),(1,3)],TEAL,6)
                poly([(-8,7),(2,-5),(11,-10),(10,1),(6,10)],VIOLET)
        elif name in {'cord-phone','cordless-phone'}:
            box(-17,-36,17,36,TEAL,7)
            box(-12,-25,12,-7,BLUE,3)
            for y in (2,13,24):
                dot(-5,y,2,WHITE)
                dot(5,y,2,WHITE)
            if name=='cord-phone':
                line([(13,33),(31,34),(34,21),(23,15),(34,8),(43,13),(45,34),(59,34)],INK,4)
        elif name=='creaky-hinge':
            box(-47,-32,47,38,TAN,3)
            box(-10,-16,10,19,TEAL,3)
            for y in (-10,0,11):
                dot(0,y,3,WHITE)
            for x in (18,28,38):
                line([(x,-21),(x+8,-31),(x+5,-40)],CORAL,3)
        elif name=='bottle-cork':
            box(-26,2,26,44,BLUE,8)
            box(-11,-19,11,6,BLUE,3)
            box(-13,-37,13,-14,TAN,4)
            for x,y in ((-7,-32),(-3,-24),(7,-29),(3,-18)):
                dot(x,y,2,'#9b725e')
        elif name=='window-curtains':
            box(-52,-34,52,35,'#c0dbd8',3)
            line([(-54,-32),(54,-32)],TEAL,5)
            for d in (-1,1):
                poly([(d*14,-27),(d*48,-28),(d*48,36),(d*30,38),(d*17,32)],VIOLET)
                line([(d*33,-25),(d*31,32)],WHITE,3)
        else:
            for x in (-25,0,25):
                line([(x,31),(x-5,15),(x+4,1),(x-4,-12),(x,-33)],CORAL,5)
    else:
        return False
    return True
