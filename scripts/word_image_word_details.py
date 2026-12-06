"""Draw objects and diagrams used in the vocabulary examples."""

from math import cos, pi, sin

from word_image_measures import DIGITS, SEGMENTS
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_word_detail(name, box, dot, line, poly):
    if name in {'thermostat-celsius','calculus-board','centiliter-grid','coefficient-diagram','concentric-rings',
                'color-swatch-cue','continuous-gradient','convection-loop','electric-diode','wire-electricity'}:
        def digits(value, x, y, scale=.68):
            for column, char in enumerate(str(value)):
                for segment in DIGITS[char]:
                    line([(x+(column*25+dx)*scale,y+dy*scale) for dx,dy in SEGMENTS[segment]],INK,2)

        if name=='thermostat-celsius':
            for x,y,value,color in ((-40,22,0,BLUE),(15,-22,100,CORAL)):
                box(x-13,-52,x+2,36,WHITE,5)
                line([(x-6,35),(x-6,y)],color,6)
                dot(x-6,43,11,color)
                digits(value,x+8,y-9,.54)
                dot(x+(23 if value==0 else 44),y-19,4,WHITE)
        elif name=='calculus-board':
            def f(x):
                return 44-.014*(x+1)**2

            segment=[(x,f(x)) for x in range(-27,47,4)]
            poly([*segment,(segment[-1][0],49),(-27,49)],'#bcd7ce')
            line([(-66,49),(69,49)],INK,3)
            line([(-57,53),(-57,-55)],INK,3)
            line([(x,f(x)) for x in range(-47,64,3)],TEAL,4)
            tangent_x = 35
            slope = -.028*(tangent_x+1)
            line([(x, f(tangent_x)+slope*(x-tangent_x)) for x in (11,67)],CORAL,4)
            dot(tangent_x,f(tangent_x),4,GOLD)
        elif name=='centiliter-grid':
            box(-51,-55,51,54,'#d6e8e6',4)
            line([(-48,-54),(-36,-62),(-17,-62)],TEAL,3)
            for i in range(10):
                for j in range(10):
                    x,y=-50+10*i,-50+10*j
                    box(x,y,x+9,y+9,GOLD if (i,j)==(5,5) else '#c3dddb',0)
        elif name=='coefficient-diagram':
            digits(3,-29,-12,1.24)
            poly([(14,-14),(35,-14),(46,3),(34,20),(14,20),(5,4)],TEAL)
            line([(-26,34),(-40,30),(-42,0),(-38,-21),(-18,-25),(-5,-14),(-4,20),(-11,32),(-26,34)],CORAL,3)
            line([(-1,9),(1,9)],INK,3)
        elif name=='concentric-rings':
            for r,color in ((57,'#bad6d2'),(42,'#d6e5df'),(27,'#f1d497'),(13,CORAL)):
                dot(0,3,r,color)
            dot(0,3,4,INK)
        elif name in {'color-swatch-cue','continuous-gradient'}:
            colors = ((87,119,169),(93,162,148),(222,176,96),(195,101,110))
            for i in range(36 if name=='continuous-gradient' else 4):
                if name=='continuous-gradient':
                    position=i*(len(colors)-1)/35
                    j=min(int(position),len(colors)-2)
                    weight=position-j
                    rgb=tuple(round(a+(b-a)*weight) for a,b in zip(colors[j],colors[j+1],strict=True))
                    x=-61+i*3.4
                    line([(x,-22),(x,27)],rgb,4)
                else:
                    x=-63+i*33
                    box(x,-22,x+27,27,colors[i],4)
        elif name=='convection-loop':
            box(-64,-46,64,53,'#d0e6e5',6)
            for x in (-28,0,28):
                line([(x,45),(x-9,53),(x+9,61)],CORAL,3)
            line([(-32,29),(-42,6),(-31,-18),(-13,-30),(24,-30)],CORAL,5)
            line([(11,-40),(24,-30),(12,-21)],CORAL,4)
            line([(33,-22),(45,0),(37,23),(18,37),(-19,37)],BLUE,5)
            line([(-7,25),(-19,37),(-3,46)],BLUE,4)
        elif name=='electric-diode':
            line([(-66,5),(65,5)],TEAL,5)
            poly([(-26,-24),(-26,34),(22,5)],BLUE)
            line([(24,-24),(24,32)],INK,5)
            line([(25,-54),(25,-33)],CORAL,4)
            line([(16,-42),(25,-33),(34,-42)],CORAL,4)
        else:
            line([(-57,29),(-57,-32),(59,-32),(59,29),(-57,29)],TEAL,5)
            box(-22,17,25,41,TAN,3)
            dot(0,-30,16,GOLD)
            line([(-22,-52),(-32,-60)],GOLD,4)
            line([(22,-48),(32,-58)],GOLD,4)
    elif name in {'clear-eye','clouded-lens','chloroplast-cue','chromosome-cue','tooth-row','carbonate-group'}:
        if name in {'clear-eye','clouded-lens'}:
            dot(7,4,49,'#d0e2e2')
            poly([(-49,-12),(-25,-28),(-11,-15),(-13,20),(-28,31),(-47,18)],
                 '#eadfcc' if name=='clouded-lens' else '#b7d8e5')
            dot(-35,2,10,VIOLET if name=='clouded-lens' else TEAL)
            if name=='clouded-lens':
                for x,y in ((-26,-15),(-18,0),(-26,14)):
                    dot(x,y,4,WHITE)
        elif name=='chloroplast-cue':
            box(-53,-34,54,39,GREEN,23)
            for x in (-31,-2,27):
                for y in (-12,2,16):
                    line([(x-9,y),(x+9,y)],TEAL,5)
        elif name=='chromosome-cue':
            for x,y,size,color in ((-34,-21,20,VIOLET),(-10,-21,20,VIOLET),(17,17,15,BLUE),(37,17,15,BLUE)):
                line([(x-7,y-size),(x+7,y+size)],color,6)
                line([(x+7,y-size),(x-7,y+size)],color,6)
        elif name=='tooth-row':
            for x in (-54,-32,-10,12,34,56):
                root=33 if abs(x)==34 else 25
                color=GOLD if abs(x)==34 else WHITE
                poly([(x-11,-19),(x+10,-19),(x+10,7),(x,root),(x-10,7)],color)
        else:
            for x,y in ((-31,-32),(33,-32),(0,40)):
                line([(0,4),(x,y)],TEAL,5)
                dot(x,y,11,CORAL)
            dot(0,4,14,TEAL)
            for x,y in ((-61,5),(62,5)):
                dot(x,y,9,BLUE)
    elif name in {'coiled-wire','tube-with-lines','layers-material','concrete-sample','mixing-concrete','small-blocks'}:
        if name=='coiled-wire':
            for x in (-44,-22,0,22,44):
                line([(x+17*cos(j*pi/10),12+32*sin(j*pi/10)) for j in range(21)],TEAL,4)
            line([(-61,13),(-67,43)],TEAL,5)
            line([(61,13),(67,43)],TEAL,5)
        elif name=='tube-with-lines':
            box(-61,-26,63,32,'#bad8dc',12)
            for y,fill in ((-13,CORAL),(2,GOLD),(17,TEAL)):
                line([(-69,y),(70,y)],fill,5)
        elif name=='layers-material':
            for y,fill in ((24,TAN),(7,BLUE),(-10,'#aabeb9')):
                poly([(-56,y-17),(-15,y-35),(57,y-22),(56,y),(15,y+16),(-56,y+5)],fill)
                line([(-47,y-16),(14,y),(48,y-13)],WHITE,3)
        elif name=='concrete-sample':
            poly([(-61,1),(-34,-38),(43,-37),(64,-5),(50,41),(-45,44)],'#9aafae')
            for x,y,r in ((-27,-12,8),(22,-16,8),(-6,14,12),(19,27,7),(-36,25,6),(47,4,7)):
                poly([(x-r,y),(x,y-r),(x+r,y-2),(x+4,y+r)],TAN)
        elif name=='mixing-concrete':
            box(-61,0,-5,46,'#9aaead',6)
            poly([(-59,-1),(-39,-30),(-21,-29),(-5,-1)],'#bac6c1')
            poly([(3,7),(22,-34),(53,-23),(63,5),(42,38),(16,36)],CORAL)
            for x in (20,50):
                dot(x,42,9,INK)
        else:
            for x,y in ((-49,4),(-19,-18),(16,9)):
                poly([(x,y),(x+26,y-6),(x+41,y+4),(x+38,y+27),(x,y+24)],WHITE)
    elif name in {'painting-easel','woven-canvas','printer-cartridge','remote-cue','calculator-cue',
                  'passport-card','chord-keys','cup-trophy','podium-cue','restricted-sign','flammable-symbol'}:
        if name=='painting-easel':
            for x in (-51,47):
                line([(0,-56),(x,55)],TAN,8)
            box(-51,-42,45,29,WHITE,2)
            poly([(-43,21),(-1,-21),(33,20)],GREEN)
            dot(26,-28,8,GOLD)
            line([(23,43),(52,-24)],VIOLET,5)
        elif name=='woven-canvas':
            box(-64,-49,34,31,'#d5c2a6',3)
            for t in range(-47,29,10):
                line([(-63,t),(32,t)],'#ad8f75',2)
            for t in range(-60,31,10):
                line([(t,-48),(t,28)],'#a88e75',2)
            box(-6,-4,63,50,TAN,5)
            line([(11,-3),(11,-24),(42,-24),(42,-3)],TEAL,6)
        elif name=='printer-cartridge':
            box(-57,-25,22,45,BLUE,8)
            box(-46,-51,8,-6,WHITE,2)
            box(-43,18,6,29,INK,3)
            box(36,-9,62,23,VIOLET,4)
            line([(35,7),(23,7),(29,1)],CORAL,4)
        elif name in {'remote-cue','calculator-cue'}:
            width=28 if name=='remote-cue' else 39
            box(-width,-54,width,52,INK,10)
            box(-width+8,-44,width-8,-18,BLUE,4)
            for x in (-12,12):
                for y in (-4,12,31):
                    dot(x,y,6,WHITE)
        elif name=='passport-card':
            box(-33,-49,34,49,BLUE,6)
            dot(0,-5,19,GOLD)
            line([(-17,-5),(17,-5)],TEAL,2)
            line([(0,-23),(0,14)],TEAL,2)
        elif name=='chord-keys':
            for j in range(8):
                x=-64+j*16
                box(x,-22,x+15,39,GOLD if j in (0,2,4) else WHITE,1)
                if j in (0,1,3,4,5):
                    box(x+10,-22,x+21,8,INK,1)
        elif name in {'cup-trophy','podium-cue'}:
            if name=='podium-cue':
                for x,y,color in ((-59,29,BLUE),(-20,9,GOLD),(19,41,CORAL)):
                    box(x,y,x+40,58,color,2)
            poly([(-24,-35),(24,-35),(17,-6),(0,1),(-17,-6)],GOLD)
            line([(0,1),(0,15)],INK,4)
            line([(-17,15),(17,15)],TAN,5)
            for s in (-1,1):
                line([(s*24,-29),(s*38,-27),(s*35,-13),(s*18,-9)],GOLD,4)
        elif name=='restricted-sign':
            dot(0,0,43,CORAL)
            line([(-24,0),(24,0)],WHITE,7)
        else:
            poly([(-51,40),(0,-48),(51,40)],GOLD)
            poly([(-20,26),(-24,8),(-7,-11),(-3,-29),(18,-8),(25,17),(13,29)],CORAL)
    elif name in {'canal-route','waterfall-mass','roof-canopy','climbing-vine','sugarcane-stalks','clay-pot',
                  'charcoal-sticks','cave-entrance','chapel-cue','ancient-city','colonnade-view'}:
        if name=='canal-route':
            poly([(-66,-50),(-21,-50),(-21,55),(-66,55)],GREEN)
            poly([(21,-50),(66,-50),(66,55),(21,55)],GREEN)
            box(-20,-51,20,56,BLUE,2)
            poly([(-12,24),(-13,-11),(0,-29),(13,-11),(12,24)],TAN)
            line([(-14,43),(13,43)],WHITE,3)
        elif name=='waterfall-mass':
            poly([(-67,-28),(-31,-55),(27,-54),(66,-23),(66,34),(-66,34)],TAN)
            poly([(-40,-47),(30,-46),(27,-11),(38,42),(-44,42),(-34,1)],BLUE)
            for x in (-26,-3,19):
                line([(x,-33),(x-5,29)],WHITE,4)
            for x in (-44,-16,14,38):
                dot(x,41,11,'#d0e6e6')
        elif name=='roof-canopy':
            for x in (-51,51):
                line([(x,-2),(x,52)],TAN,6)
            poly([(-64,-12),(-30,-48),(43,-46),(65,-10)],CORAL)
            line([(-38,32),(38,32)],TEAL,6)
            for x in (-30,30):
                line([(x,32),(x,46)],TEAL,4)
        elif name in {'climbing-vine','sugarcane-stalks'}:
            for i,x in enumerate((-38,0,39)):
                if name=='sugarcane-stalks':
                    poly([(x-9,49),(x+8,-51),(x+19,-48),(x+2,52)],GREEN)
                    for y in (-26,0,27):
                        line([(x-2-y*.16,y),(x+9-y*.16,y+2)],TEAL,3)
                else:
                    line([(x,46),(x+18,10),(x-11,-13),(x+9,-43)],TEAL,5)
                    poly([(x,26),(x-19,15),(x-25,-2),(x-3,9)],GREEN)
                    poly([(x+3,-18),(x+25,-25),(x+26,-40),(x+10,-34)],GREEN)
        elif name=='clay-pot':
            poly([(-24,-53),(23,-53),(24,-27),(44,9),(43,37),(27,49),(-26,49),(-43,37),(-44,9),(-24,-27)],
                 '#c68667')
            for y in (-12,8,27):
                line([(-35,y),(36,y)],WHITE,3)
            line([(-10,-38),(12,-38)],GOLD,3)
        elif name=='charcoal-sticks':
            for x,y in ((-37,-22),(-13,17),(17,34)):
                poly([(x-18,y-10),(x+41,y-23),(x+61,y-5),(x+43,y+16),(x-10,y+17)],'#545d60')
                line([(x+6,y-3),(x+42,y-13)],'#899396',4)
        elif name=='cave-entrance':
            poly([(-62,42),(-38,-30),(-13,-55),(40,-20),(63,42)],TAN)
            poly([(-35,41),(-20,-4),(0,-19),(21,-7),(38,41)],INK)
        else:
            if name=='chapel-cue':
                box(-43,-7,43,44,TAN,4)
                poly([(-53,-3),(0,-48),(52,-3)],TEAL)
                line([(0,-51),(0,-64)],INK,4)
                line([(-9,-58),(9,-58)],INK,4)
                box(-11,14,11,43,BLUE,4)
            else:
                for x in (-47,-14,18,48):
                    box(x-6,-19,x+6,35,TAN,2)
                poly([(-61,-20),(0,-54),(61,-20)],'#b99572')
                line([(-63,42),(63,42)],TEAL,5)
                if name=='ancient-city':
                    box(-64,46,-25,58,'#c39c78',3)
                    box(28,46,62,58,'#c39c78',3)
    elif name in {'yellow-canary','rooster-cue','hooded-cobra','cod-fish','clam-shell','grazing-cattle','copied-sheep',
                  'lion-cue','meat-cut','horse-carriage','rail-carriage'}:
        if name in {'yellow-canary','rooster-cue'}:
            dot(-8,7,31,GOLD if name=='yellow-canary' else CORAL)
            dot(18,-15,23,GOLD if name=='yellow-canary' else TAN)
            poly([(32,-19),(55,-9),(34,0)],CORAL)
            dot(24,-19,3,INK)
            poly([(-38,16),(-59,0),(-46,29),(-25,31)],GOLD)
            line([(-51,43),(45,43)],TAN,5)
            line([(1,31),(-5,42),(8,42)],INK,3)
            if name=='rooster-cue':
                for x,y in ((4,-36),(16,-43),(30,-38)):
                    dot(x,y,7,CORAL)
        elif name=='hooded-cobra':
            poly([(-22,52),(-40,38),(-17,17),(-35,-12),(-26,-43),(0,-54),(26,-44),(35,-12),
                  (17,20),(1,37),(57,38),(64,53)],GREEN)
            box(-13,-42,13,-13,TEAL,8)
            for x in (-17,17):
                dot(x,-19,3,INK)
        elif name=='cod-fish':
            poly([(-54,3),(-34,-14),(-15,-18),(-6,-33),(1,-17),(17,-30),(22,-15),(33,-24),
                  (39,-10),(58,-22),(59,20),(38,11),(14,26),(-27,21)],BLUE)
            line([(-46,15),(-47,29)],TAN,3)
            dot(-35,-3,4,INK)
            line([(-33,15),(29,9)],WHITE,3)
        elif name=='clam-shell':
            poly([(-63,11),(-49,-11),(-27,-31),(0,-37),(33,-25),(53,-8),(63,12),(45,29),
                  (12,38),(-26,37),(-52,25)],'#e0b38c')
            for h,w in ((15,24),(22,39),(30,53)):
                arc=[(w*cos(i*pi/20),-26+h*sin(i*pi/20)+h) for i in range(21)]
                line(arc,'#9d755f',3)
            line([(-52,22),(-25,32),(13,32),(46,24)],WHITE,3)
        elif name in {'grazing-cattle','copied-sheep'}:
            for x in (-32,33):
                if name=='copied-sheep':
                    for dx,dy in ((-14,-9),(0,-16),(14,-7),(-3,8)):
                        dot(x+dx,dy,13,WHITE)
                    dot(x+18,8,11,INK)
                else:
                    box(x-27,-14,x+15,20,'#e2cfaf',11)
                    poly([(x-22,-12),(x-6,-14),(x+2,-3),(x-6,7),(x-22,2)],'#8a5946')
                    line([(x-26,-6),(x-34,18)],TAN,4)
                    dot(x+20,21,11,TAN)
                    box(x+16,24,x+34,31,'#d79e85',4)
                    line([(x+13,15),(x+9,6)],INK,3)
                    line([(x+25,14),(x+30,7)],INK,3)
                for dx in (-13,10):
                    line([(x+dx,17),(x+dx,34)],INK,3)
            if name=='copied-sheep':
                line([(-7,-38),(7,-38)],TEAL,3)
                line([(-7,-30),(7,-30)],TEAL,3)
            else:
                for x in (-48,-16,24,53):
                    line([(x,42),(x+4,29),(x+10,42)],GREEN,3)
        elif name=='lion-cue':
            dot(0,0,43,'#be8059')
            dot(0,0,30,GOLD)
            for x in (-15,15):
                dot(x,-6,3,INK)
            dot(0,7,5,INK)
            line([(-11,18),(0,21),(11,18)],TEAL,3)
        elif name=='meat-cut':
            poly([(-44,-12),(-10,-28),(32,-21),(53,3),(41,30),(-22,34),(-49,20)],CORAL)
            dot(6,10,13,WHITE)
        elif name=='rail-carriage':
            for x in (-63,-20,22):
                box(x,-20,x+40,26,VIOLET if x==-20 else BLUE,5)
                for dx in (5,18,30):
                    box(x+dx,-10,x+dx+8,4,WHITE,2)
                for dx in (9,29):
                    dot(x+dx,30,6,INK)
            line([(-66,44),(65,44)],TEAL,4)
        else:
            box(-59,-14,5,30,CORAL,6)
            box(-53,-22,-12,-12,TAN,4)
            dot(-44,32,14,INK)
            dot(-3,33,12,INK)
            line([(5,15),(22,15)],TAN,4)
            box(23,-9,59,13,TAN,5)
            poly([(46,-9),(49,-28),(63,-28),(70,-15),(58,-7)],TAN)
            for x in (29,54):
                line([(x,12),(x+2,35)],TAN,6)
    elif name in {'linked-words','nested-sentence','colon-punctuation','normal-face','long-nose-face','portrait-woman',
                  'vested-person','officeholder-cue','different-skin-tones','cloak-draped','walking-cane',
                  'callus-patch','position-hidden','telescope-cue'}:
        if name in {'linked-words','nested-sentence','colon-punctuation'}:
            for x in (-55,-23,27,51):
                box(x-10,-9,x+10,11,BLUE,3)
            if name=='linked-words':
                box(-10,-11,15,13,GOLD,2)
                line([(-11,29),(13,29)],TEAL,4)
            elif name=='nested-sentence':
                line([(-36,-23),(-37,30),(61,30),(61,-23)],CORAL,4)
            else:
                dot(1,-7,5,INK)
                dot(1,9,5,INK)
        elif name in {'normal-face','long-nose-face','portrait-woman','vested-person','officeholder-cue',
                      'different-skin-tones'}:
            portraits=((-39,'#8b5949'),(0,'#bd815f'),(39,'#e6b690')) if name=='different-skin-tones' else ((0,'#c89471'),)
            for x,skin in portraits:
                r=15 if name=='different-skin-tones' else 33
                robe=VIOLET if name=='vested-person' else TEAL
                box(x-r,-3+r,x+r,11+r,robe,7)
                if name=='portrait-woman':
                    dot(x-27,-8,17,INK)
                dot(x,-12,r,skin)
                dot(x+r*.26,-14,3,INK)
                line([(x-r*.38,-4),(x+r*.24,-2)],TEAL,2)
                if name=='long-nose-face':
                    poly([(x+14,-12),(x+61,0),(x+16,8)],skin)
            if name=='vested-person':
                line([(-24,-30),(0,-55),(24,-30)],GOLD,6)
            elif name=='officeholder-cue':
                box(13,25,29,39,WHITE,3)
        elif name=='cloak-draped':
            poly([(-28,-44),(26,-44),(34,-33),(60,52),(-61,52),(-34,-34)],VIOLET)
            line([(-30,-37),(0,-28),(28,-37)],GOLD,4)
            line([(0,-28),(0,48)],TEAL,3)
        elif name=='walking-cane':
            dot(-34,-34,17,TAN)
            line([(-33,-15),(-24,16),(-28,44),(-39,53)],TEAL,7)
            line([(-25,19),(-5,46),(9,47)],TEAL,7)
            line([(-29,-8),(-5,7),(26,8)],TEAL,6)
            line([(25,8),(30,-2),(40,3),(41,57)],TAN,6)
        elif name=='callus-patch':
            dot(0,0,37,'#e6b18a')
            for x,y,r in ((-14,-6,10),(12,-5,9),(5,14,12)):
                dot(x,y,r,'#d4a45e')
        elif name=='position-hidden':
            box(-37,6,37,38,TAN,4)
            poly([(-62,-10),(-22,-32),(9,-28),(62,-11),(57,7),(-58,7)],GREEN)
        else:
            line([(-42,17),(39,-35)],BLUE,15)
            line([(-2,-1),(-6,55),(-31,55)],INK,5)
            line([(31,-33),(49,-20)],GOLD,5)
    else:
        return False
    return True
