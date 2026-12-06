"""Additional physical objects and diagrams for the U through W entries."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_uvw(name, box, dot, line, poly):
    if name == 'shoe-over-object':
        poly([(-51,-12),(-36,-35),(-21,-36),(-10,-23),(18,-18),(38,-15),(49,-4),(45,4),(-52,4)],TEAL)
        line([(-51,6),(46,6)],INK,4)
        box(-8,26,10,42,GOLD,3)
    elif name == 'painted-and-real-fruit':
        box(-62,-39,0,35,TAN,4)
        box(-55,-32,-7,27,WHITE,3)
        for x,y,r in ((-31,3,16),(33,9,21)):
            dot(x,y,r,'#bc706b')
            dot(x-4,y-4,4,'#dec19c')
            line([(x,y-r),(x+3,y-r-10),(x+9,y-r-11)],TEAL,4)
    elif name == 'waltz-pair':
        for d,c in ((-1,TEAL),(1,VIOLET)):
            dot(d*22,-26,12,TAN)
            line([(d*22,-13),(d*13,10),(d*28,31)],c,8)
            line([(d*13,10),(d*5,30)],c,8)
            line([(d*17,-10),(d*8,-16),(0,-10)],TAN,6)
        for x in (-15,0,15):
            dot(x,43,3,GOLD)
    elif name in {'un-emblem', 'globe-west-highlight', 'compass-west', 'vega-lyra',
                'rainbow-beyond-violet', 'equal-tone-pair', 'vector-arrow-grid', 'vertical-plumb',
                'simple-voltmeter', 'power-light', 'urea-structure', 'same-family-shapes'}:
        if name in {'un-emblem', 'globe-west-highlight'}:
            dot(0, 0, 37, BLUE)
            if name == 'globe-west-highlight':
                poly([(0,-36),(-21,-28),(-37,0),(-21,28),(0,36)],GOLD)
            for y in (-16,0,16):
                x = 35 if y == 0 else 31
                line([(-x,y),(0,y+5),(x,y)],WHITE,3)
            for d in (-1,1):
                line([(0,-36),(d*18,-19),(d*22,0),(d*18,20),(0,36)],WHITE,3)
                if name == 'un-emblem':
                    line([(0,47),(d*32,40),(d*47,21),(d*48,-6)],TEAL,4)
                    for x,y in ((34,34),(42,24),(47,11),(49,-1)):
                        poly([(d*x,y),(d*(x+11),y-11),(d*(x+12),y-2)],GREEN)
        elif name == 'compass-west':
            dot(0,0,44,'#daebe4')
            for i in range(8):
                q = i*pi/4
                line([(35*cos(q),35*sin(q)),(41*cos(q),41*sin(q))],TEAL,3)
            poly([(-48,0),(9,-10),(18,0),(9,10)],CORAL)
            dot(0,0,4,WHITE)
        elif name == 'vega-lyra':
            box(-61,-43,61,43,'#364c62',5)
            stars = ((-31,-27),(3,-13),(21,7),(29,27),(48,11))
            line([*stars[:3],stars[3],stars[4],stars[2],stars[1]],'#a2bec5',3)
            for x,y in stars:
                dot(x,y,8 if x<0 else 4,GOLD)
            line([(-42,-27),(-31,-38),(-20,-27),(-31,-16),(-42,-27)],CORAL,2)
        elif name == 'rainbow-beyond-violet':
            for i,c in enumerate(('#c16e66','#c19057','#d5b964','#8ca36d',BLUE,VIOLET)):
                x = -55+i*15
                box(x,-22,x+13,23,c,2)
            for y in (-16,-5,6,17):
                line([(43,y),(58,y)],VIOLET,3)
        elif name == 'equal-tone-pair':
            for y,c in ((-20,TEAL),(23,CORAL)):
                line([(-58+i*3,y+11*sin(i*pi/6)) for i in range(39)],c,4)
        elif name == 'vector-arrow-grid':
            for x in range(-55,57,14):
                line([(x,-40),(x,40)],'#b6cfca',2)
            for y in range(-40,42,13):
                line([(-55,y),(56,y)],'#b6cfca',2)
            line([(-33,25),(32,-24)],TEAL,5)
            poly([(39,-30),(20,-25),(34,-13)],CORAL)
        elif name == 'vertical-plumb':
            line([(-50,-38),(51,-38)],TAN,7)
            line([(0,-36),(0,29)],TEAL,4)
            poly([(-12,20),(12,20),(0,44)],BLUE)
        elif name == 'simple-voltmeter':
            box(-48,-38,49,31,'#d8e5db',6)
            for i in range(7):
                q = (i+1)*pi/8
                line([(40*cos(q),8-31*sin(q)),(35*cos(q),8-25*sin(q))],TEAL,3)
            line([(0,10),(24,-14)],CORAL,4)
            dot(0,10,4,INK)
            for x,c in ((-23,BLUE),(23,CORAL)):
                line([(x,30),(x,44)],c,4)
        elif name == 'power-light':
            for x,d in ((-32,0),(32,1)):
                dot(x,-6,14,'#dec88d' if d==0 else GOLD)
                box(x-7,7,x+7,20,TEAL,3)
                for a in range(3+4*d):
                    q = (a+1)*pi/(4+4*d)
                    line([(x+19*cos(q),-6-19*sin(q)),(x+25*cos(q),-6-25*sin(q))],GOLD,3)
        elif name == 'urea-structure':
            line([(-5,-8),(-5,-31)],TEAL,4)
            line([(5,-8),(5,-31)],TEAL,4)
            dot(0,-35,9,CORAL)
            for d in (-1,1):
                line([(0,3),(d*31,17),(d*47,5)],TEAL,5)
                line([(d*31,17),(d*46,32)],TEAL,4)
                dot(d*31,17,9,BLUE)
                dot(d*49,5,6,WHITE)
                dot(d*46,32,6,WHITE)
            dot(0,4,9,INK)
        else:
            for x,y,tip in ((-40,10,-19),(0,10,-26),(40,10,-12)):
                poly([(x-14,y+12),(x-14,y-4),(x,tip),(x+14,y-4),(x+14,y+12)],BLUE if x!=40 else TEAL)
    elif name in {'surface-and-undercurrent','upstream-arrow','waterspout-funnel','small-surface-wave',
                  'dark-exposure-pair','clear-road-distance','fog-road-distance','weeping-willow','pulled-plant-roots'}:
        if name in {'surface-and-undercurrent','small-surface-wave','waterspout-funnel','upstream-arrow'}:
            box(-64,-42,64,43,'#d9e6e2',5)
            if name == 'upstream-arrow':
                line([(-12,-40),(-4,-19),(-21,-1),(6,18),(23,41)],BLUE,14)
                line([(31,23),(20,5),(19,-25)],CORAL,5)
                poly([(19,-38),(11,-23),(28,-24)],CORAL)
            elif name == 'waterspout-funnel':
                line([(-59,26),(60,26)],BLUE,5)
                for x,y in ((-27,-29),(-8,-35),(16,-31),(31,-26)):
                    dot(x,y,13,'#a0b1ad')
                poly([(-27,-26),(35,-26),(19,-9),(5,5),(0,26),(-5,9),(-3,-5)],'#a7b9be')
                for x,y in ((-9,26),(-4,20),(4,23),(10,27)):
                    dot(x,y,3,BLUE)
            elif name == 'small-surface-wave':
                line([(-60,14),(-24,14),(-17,11),(-7,4),(6,6),(17,13),(59,14)],BLUE,5)
            else:
                box(-63,-2,63,42,BLUE,3)
                line([(-48,22),(-15,25),(22,20),(53,20)],WHITE,5)
                poly([(52,20),(40,13),(39,28)],WHITE)
        elif name in {'clear-road-distance','fog-road-distance','dark-exposure-pair'}:
            if name == 'dark-exposure-pair':
                for x,sky,land in ((-32,'#b5d4d6',GREEN),(32,'#455562','#456664')):
                    box(x-26,-29,x+26,33,sky,3)
                    poly([(x-24,29),(x-12,-6),(x+1,8),(x+13,-12),(x+24,29)],land)
            else:
                fog = name == 'fog-road-distance'
                box(-63,-41,63,43,'#c1c9c8' if fog else '#b7d8d5',5)
                poly([(-49,42),(-8,-5),(8,-5),(48,42)],'#7e8e8d')
                line([(0,2),(0,16)],WHITE,4)
                line([(0,22),(0,38)],WHITE,4)
                if fog:
                    for y in (-7,2,12):
                        line([(-58,y),(56,y)],'#cbd4cf',7)
        else:
            line([(0,34),(0,-10),(-20,-24)],TAN,9)
            if name == 'weeping-willow':
                for x,y in ((-43,-15),(-23,-29),(0,-34),(23,-27),(43,-15)):
                    line([(0,-21),(x,y),(x+3,14),(x-1,29)],GREEN,9)
                line([(-59,39),(60,39)],BLUE,4)
            else:
                for x,y in ((-19,-28),(19,-21)):
                    poly([(0,-8),(x-7,y),(x+7,y),(x+13,y+10)],GREEN)
                for x in (-23,-12,13,23):
                    line([(0,24),(x/2,35),(x,48)],TAN,4)
    elif name in {'vasa-galleon','four-wheel-wagon','air-vent-grille','veneer-cross-section','velvet-folds',
                  'unmade-bed','empty-chair-marker','triangular-doorstop','helmet-visor','video-call-screen','winch-drum',
                  'candle-wick-focus','coiled-whip','whisky-glass','vinegar-cruet','sample-cup','paper-money','wrinkled-cloth'}:
        if name == 'vasa-galleon':
            poly([(-57,10),(28,11),(52,-7),(53,24),(15,36),(-43,34)],'#946c59')
            for x,y in ((-30,-27),(-5,-47),(23,-37)):
                line([(x,y),(x,17)],TAN,4)
                for offset in (4,20):
                    poly([(x-12,y+offset),(x+14,y+offset),(x+11,y+offset+13),(x-11,y+offset+13)],WHITE)
            for y in (6,16,26):
                dot(43,y,4,GOLD)
        elif name == 'four-wheel-wagon':
            box(-52,-21,37,10,TAN,3)
            line([(36,3),(60,-8)],TEAL,5)
            for x,y in ((-34,17),(16,17),(-26,28),(26,28)):
                dot(x,y,11,'#9c7762')
                line([(x-8,y),(x+7,y)],WHITE,2)
        elif name == 'air-vent-grille':
            box(-54,-32,24,32,'#b8cdca',4)
            for y in (-20,-7,7,20):
                line([(-48,y),(17,y)],TEAL,5)
            for y in (-14,5,22):
                line([(30,y),(42,y+2),(58,y-2)],BLUE,3)
        elif name in {'veneer-cross-section','velvet-folds','wrinkled-cloth'}:
            box(-59,-28,58,32,TAN if name=='veneer-cross-section' else VIOLET,4)
            if name == 'veneer-cross-section':
                box(-58,-30,57,-20,GOLD,2)
                line([(-54,-10),(5,-9),(53,-12)],TEAL,3)
            else:
                for i,x in enumerate((-46,-25,-4,17,37)):
                    line([(x,-25),(x+8,-9),(x-2,9),(x+6,27)],'#dab7c6' if i%2 else '#766e98',6)
        elif name == 'unmade-bed':
            box(-60,-28,61,37,TAN)
            box(-53,-23,-26,31,WHITE,5)
            poly([(-22,-22),(43,-29),(54,-7),(43,6),(61,35),(-13,31),(-24,14)],BLUE)
            line([(-17,-13),(22,-10),(29,5),(52,14)],WHITE,3)
        elif name == 'empty-chair-marker':
            for x in (-40,0,40):
                box(x-13,1,x+13,27,GOLD if x==0 else BLUE,4)
                line([(x-12,26),(x-12,40),(x+12,40),(x+12,27)],TEAL,3)
                if x:
                    dot(x,-12,9,TAN)
        elif name == 'triangular-doorstop':
            box(-39,-40,44,19,BLUE,3)
            poly([(-43,38),(31,15),(31,38)],TAN)
            line([(-62,39),(61,39)],TEAL,3)
        elif name == 'helmet-visor':
            dot(-3,-5,36,TEAL)
            poly([(-6,-27),(43,-24),(39,5),(25,21),(-4,16)],'#acd1d8')
            line([(7,-15),(33,-13)],WHITE,4)
        elif name == 'video-call-screen':
            for x in (-32,32):
                box(x-25,-29,x+25,32,TEAL,5)
                box(x-20,-23,x+20,21,WHITE,4)
                dot(x,-8,7,TAN)
                box(x-10,0,x+10,12,BLUE,4)
            line([(-7,6),(7,6)],CORAL,4)
        elif name == 'winch-drum':
            box(-53,20,52,38,TAN,3)
            box(-33,-22,32,16,TEAL,6)
            for x in (-22,-11,0,11,23):
                line([(x,-18),(x,11)],GOLD,5)
            line([(20,12),(44,11),(61,24)],TAN,5)
        elif name == 'candle-wick-focus':
            box(-18,-2,18,41,WHITE,3)
            line([(0,2),(0,-16)],INK,6)
            poly([(0,-44),(-12,-20),(0,-13),(12,-22)],GOLD)
            line([(9,-6),(33,-13)],CORAL,4)
        elif name == 'coiled-whip':
            line([(-57,25),(-20,25)],TAN,10)
            line([(-20,25),(-8,12),(-16,-10),(0,-30),(29,-31),(51,-12),(49,15),(31,29),(8,19),(7,2),(20,-10),(34,-6)],'#785d58',5)
        elif name == 'paper-money':
            for x,y in ((-9,-13),(7,13)):
                box(x-41,y-16,x+41,y+16,'#bbd5b0',4)
                dot(x,y,8,GREEN)
        else:
            labels = {
                'whisky-glass': (-32,-25,32,38,'#c38c5d'),
                'vinegar-cruet': (-26,-13,27,41,'#a87864'),
                'sample-cup': (-30,-18,30,37,'#e2c56b'),
            }
            x1,y1,x2,y2,color = labels[name]
            box(x1,y1,x2,y2,'#d1e4df',8)
            box(x1+4,4,x2-4,y2-4,color,5)
            if name == 'vinegar-cruet':
                box(-10,-38,11,-11,TEAL,3)
            elif name == 'sample-cup':
                box(x1-2,y1-7,x2+2,y1+2,WHITE,3)
    elif name in {'umbilical-diagram','arm-vein','arm-injection','virus-icon','viper-coiled','short-tailed-vole','duck-shape',
                  'wings-up','wings-down','elderly-person','violet-flower','violin-player','floating-astronaut','victorian-terrace'}:
        if name == 'umbilical-diagram':
            dot(1,1,44,'#dbbbb0')
            dot(-17,-9,13,TAN)
            poly([(-18,3),(-8,4),(9,17),(-3,27),(-21,18)],TAN)
            line([(3,15),(13,6),(22,13),(32,4)],CORAL,6)
            dot(34,3,6,'#ad706e')
        elif name in {'arm-vein','arm-injection'}:
            line([(-54,23),(-22,7),(13,5),(50,-20)],TAN,21)
            if name == 'arm-vein':
                line([(-49,24),(-23,8),(15,6),(45,-15)],BLUE,4)
                line([(-17,8),(-5,0),(4,-5)],BLUE,3)
            else:
                box(4,-38,18,-16,BLUE,3)
                line([(11,-17),(11,3)],TEAL,3)
        elif name == 'virus-icon':
            dot(0,0,26,VIOLET)
            for i in range(9):
                q=i*2*pi/9
                line([(26*cos(q),26*sin(q)),(38*cos(q),38*sin(q))],TEAL,4)
                dot(39*cos(q),39*sin(q),3,TEAL)
        elif name == 'viper-coiled':
            line([(-54,14),(-39,30),(11,36),(40,23),(40,7),(10,-2),(-15,5),(-24,19),(3,23),(28,11),(28,-10)],GREEN,12)
            poly([(13,-10),(26,-29),(50,-15),(30,-5)],GREEN)
            dot(31,-17,3,INK)
        elif name in {'short-tailed-vole','duck-shape'}:
            vole = name=='short-tailed-vole'
            dot(-16,12,24,TAN if vole else WHITE)
            dot(12,-2,15,TAN if vole else WHITE)
            poly([(14,-6),(41,2),(14,10)],TAN if vole else GOLD)
            dot(15,-8,3,INK)
            if vole:
                dot(3,-15,7,TAN)
                line([(-38,21),(-55,27)],TEAL,5)
            else:
                for x in (-24,-4):
                    line([(x,28),(x,39),(x+8,40)],GOLD,4)
        elif name in {'wings-up','wings-down'}:
            d = -1 if name=='wings-up' else 1
            dot(0,0,11,BLUE)
            for side in (-1,1):
                poly([(0,5),(side*21,16*d),(side*53,36*d),(side*32,3*d),(side*9,-7*d)],BLUE)
            poly([(0,-12),(-6,-27),(6,-27)],TEAL)
        elif name == 'elderly-person':
            dot(-15,-17,18,TAN)
            line([(-32,-21),(-22,-34),(-6,-34),(2,-22)],'#aab7b6',7)
            box(-40,0,10,36,TEAL,8)
            line([(33,38),(33,-1),(20,-3)],TAN,5)
        elif name == 'violet-flower':
            line([(0,9),(0,43)],TEAL,5)
            for i in range(5):
                q = (i/5-.25)*2*pi
                dot(17*cos(q),-10+15*sin(q),13,VIOLET)
            dot(0,-10,5,GOLD)
        elif name == 'violin-player':
            dot(-18,-27,13,TAN)
            box(-34,-12,0,39,TEAL,7)
            dot(4,-6,11,TAN)
            line([(5,-8),(40,-15)],TAN,5)
            line([(-10,30),(34,-36)],GOLD,4)
        elif name == 'floating-astronaut':
            dot(-20,-26,15,WHITE)
            box(-29,-32,-10,-18,BLUE,5)
            poly([(-28,-14),(-39,9),(8,30),(19,13)],WHITE)
            for x,y in ((-42,-7),(15,-10),(-17,31),(24,35)):
                line([(-14,7),(x,y)],BLUE,6)
            box(34,-15,48,1,GOLD,4)
            dot(52,21,4,TEAL)
        else:
            for x in (-42,0,42):
                box(x-20,-22,x+20,39,'#ad7968',3)
                poly([(x-20,-21),(x,-42),(x+20,-21)],TEAL)
                for dx in (-9,9):
                    box(x+dx-5,-14,x+dx+5,1,WHITE,2)
                box(x-12,9,x+12,27,BLUE,3)
    else:
        return False
    return True
