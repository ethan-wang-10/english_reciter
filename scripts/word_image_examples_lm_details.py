"""Draw the textures, objects, and diagrams specific to the examples."""

from math import atan2, cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_lm(name, box, dot, line, poly):
    def arrow(a,b,color=TEAL):
        angle = atan2(b[1]-a[1], b[0]-a[0])
        line([a,b],color,4)
        line([(b[0]-11*cos(angle+.55),b[1]-11*sin(angle+.55)),b,
              (b[0]-11*cos(angle-.55),b[1]-11*sin(angle-.55))],color,3)

    def person(x,y,color=TEAL):
        dot(x,y-16,11,TAN)
        box(x-13,y-4,x+13,y+26,color,6)

    if name in {'rocky-earth-shell','straight-line-relation','near-sight-diagram','pressure-gauge',
                'light-shadow-panel','thin-light-beam','methane-molecule','lipid-group','metabolism-flow',
                'magnetic-metal','microscopic-life','water-under-pebbles'}:
        if name=='rocky-earth-shell':
            dot(-9,3,49,'#a4c3be')
            dot(-9,3,44,GOLD)
            dot(-9,3,35,TAN)
            dot(-9,3,17,CORAL)
            arrow((60,-27),(32,-12))
        elif name=='straight-line-relation':
            line([(-56,-43),(-56,46),(64,46)],TEAL,4)
            line([(-51,32),(57,-32)],CORAL,5)
            for x,y in ((-45,28),(-21,14),(6,-2),(30,-16),(52,-29)):
                dot(x,y,5,GOLD)
        elif name=='near-sight-diagram':
            poly([(-66,4),(-49,-12),(-32,4),(-49,21)],WHITE)
            dot(-49,4,5,INK)
            box(-13,-22,13,22,BLUE,4)
            for r,col in ((25,'#d8e4e1'),(17,'#c4d8d6'),(8,'#a9c4c3')):
                dot(50,4,r,col)
        elif name=='pressure-gauge':
            line([(-48,-48),(-48,29),(-31,40),(8,40),(21,28),(21,-42)],'#8bb8b3',12)
            line([(-48,17),(-48,29),(-31,40),(8,40),(21,28),(21,-8)],TEAL,7)
            for x,y in ((-48,17),(21,-8)):
                line([(x-4,y),(x+4,y)],CORAL,3)
            for y in (-19,-1,18,35):
                line([(37,y),(55,y)],INK,3)
        elif name in {'light-shadow-panel','thin-light-beam'}:
            box(-58,-12,-33,14,INK,4)
            dot(-32,0,8,GOLD)
            if name=='thin-light-beam':
                line([(-27,0),(54,0)],CORAL,4)
                dot(58,0,8,GOLD)
            else:
                poly([(-29,-4),(58,-42),(58,42),(-29,4)],'#efd58b')
                box(-5,-9,13,28,TAN,5)
                poly([(13,-9),(56,-2),(56,35),(13,29)],'#a2aa9d')
        elif name=='methane-molecule':
            for x,y in ((-43,-25),(46,-18),(-30,33),(37,32)):
                line([(0,2),(x,y)],TEAL,5)
                dot(x,y,10,WHITE)
            dot(0,2,19,INK)
        elif name=='lipid-group':
            dot(-43,-6,22,GOLD)
            for y in (-26,3,32):
                line([(-14,y),(-1,y-8),(12,y),(25,y-8),(41,y),(59,y-8)],TEAL,5)
        elif name=='metabolism-flow':
            for x,y in ((-48,-18),(-35,9),(-52,32)):
                dot(x,y,9,GOLD)
            arrow((-21,9),(11,9))
            dot(39,8,24,'#b6d0a9')
            line([(44,-18),(56,-36),(44,-38),(60,-52)],CORAL,4)
        elif name=='magnetic-metal':
            box(-57,-14,6,20,BLUE,7)
            box(-23,-14,6,20,CORAL,7)
            for x,y in ((30,-23),(47,-3),(37,19),(57,34)):
                line([(x,y),(x-10,y+6)],INK,4)
        elif name=='microscopic-life':
            dot(-8,2,38,'#c9dfd9')
            line([(19,31),(49,54)],TEAL,9)
            for x,y,r in ((-29,-10,8),(3,-16,7),(-13,18,9)):
                box(x-r,y-4,x+r,y+5,GREEN,4)
        else:
            box(-56,-20,58,40,'#c7e1e4',6)
            for x,y,r in ((-36,20,8),(-11,27,9),(19,17,8),(37,27,6)):
                dot(x,y,r,TAN)
    elif name in {'civil-satellite-launch','passenger-ocean-liner','plane-touchdown','fleet-route','minibus-outline',
                  'mine-rock-and-cart','weaving-loom','door-latch','loose-screw-icon','boot-laces',
                  'classic-desktop','mainframe-cabinets','microwave-meal'}:
        if name=='civil-satellite-launch':
            poly([(-19,27),(-18,-13),(-4,-47),(9,-15),(10,29)],BLUE)
            poly([(-13,27),(-5,51),(5,27)],GOLD)
            box(28,-44,60,-22,TEAL,3)
            line([(44,-51),(44,-17)],TAN,4)
        elif name=='passenger-ocean-liner':
            poly([(-64,15),(63,15),(53,36),(-49,36)],BLUE)
            box(-40,-13,45,15,WHITE,4)
            box(-20,-28,25,-13,TAN,4)
            for x in range(-32,41,14):
                dot(x,0,4,TEAL)
            line([(-65,46),(65,46)],TEAL,4)
        elif name=='plane-touchdown':
            poly([(-61,-15),(-31,-11),(-12,-39),(-1,-37),(-11,-8),(64,-4),(54,9),
                  (15,9),(-6,27),(-17,26),(-9,9),(-49,6)],BLUE)
            for x in (-36,28):
                dot(x,27,6,INK)
            line([(-65,38),(61,38)],TEAL,7)
            arrow((50,-40),(50,-15),CORAL)
        elif name in {'fleet-route','minibus-outline','mine-rock-and-cart'}:
            if name=='mine-rock-and-cart':
                poly([(-67,42),(-41,-41),(-6,-30),(17,23),(65,37),(63,49)],TAN)
                for x,y in ((-38,13),(-26,-12),(-11,21)):
                    dot(x,y,5,GOLD)
            box(-19,-6,54,23,TEAL,7)
            for x in (-6,39):
                dot(x,28,9,INK)
            if name=='minibus-outline':
                for x in (-12,9,31):
                    box(x,-1,x+14,11,'#c1dde2',3)
            elif name=='fleet-route':
                for y in (-31,46):
                    arrow((-61,y),(57,y),BLUE)
        elif name=='weaving-loom':
            box(-57,-40,57,44,TAN,3)
            box(-48,-32,49,34,'#d0e2df',2)
            for x in range(-39,44,12):
                line([(x,-30),(x,34)],TEAL,3)
            for y in (12,23,33):
                line([(-45,y),(44,y)],VIOLET,4)
            arrow((-55,0),(56,0),CORAL)
        elif name in {'door-latch','loose-screw-icon','boot-laces'}:
            if name=='door-latch':
                box(-62,-36,-3,43,TAN,3)
                box(10,-36,58,43,TEAL,3)
                box(-33,-5,26,12,BLUE,5)
                arrow((-41,-23),(31,-23),CORAL)
            elif name=='loose-screw-icon':
                box(-44,15,54,37,TAN,3)
                line([(0,-30),(0,7)],TEAL,12)
                line([(-23,-30),(22,-30)],INK,6)
                for y in (-18,-6,4):
                    line([(-10,y),(10,y-6)],WHITE,3)
            else:
                for x in (-19,19):
                    box(x-16,-40,x+16,42,TAN,5)
                    for y in (-23,0,23):
                        dot(x,y,5,INK)
                for y in (-21,1):
                    line([(-19,y),(19,y+22)],VIOLET,5)
                    line([(19,y),(-19,y+22)],VIOLET,5)
        elif name in {'classic-desktop','mainframe-cabinets'}:
            if name=='classic-desktop':
                box(-43,-48,42,41,'#d7cdb5',9)
                box(-31,-35,29,12,'#9cbbbc',7)
                line([(-19,30),(17,30)],INK,5)
            else:
                for x in (-62,-24,15,45):
                    box(x,-50,x+24,41,'#a2b7bb',5)
                    for y in (-36,-16,5,28):
                        line([(x+5,y),(x+17,y)],TEAL,3)
        else:
            box(-62,-40,62,39,'#91aeb8',8)
            box(-51,-30,31,28,'#c2dddd',6)
            dot(-10,7,13,GOLD)
            dot(46,-16,7,WHITE)
            dot(46,9,6,CORAL)
    elif name=='floating-performer':
        poly([(-37,39),(0,29),(37,39),(0,49)],'#cbd9d3')
        dot(-5,-39,13,TAN)
        line([(-5,-25),(0,-5),(23,-8)],VIOLET,11)
        line([(-5,-23),(-29,-19),(-41,-29)],TEAL,6)
        line([(2,-6),(20,9),(40,3)],TEAL,6)
        line([(-51,57),(54,57)],TAN,5)
    elif name in {'stair-landing','mezzanine-section','seated-lap','limbs-marked','running-track-loop','mosaic-tiles',
                  'hedge-maze','magazine-spread','margin-page','lottery-number-card','lyric-score','mordent-notes',
                  'more-than-half','moon','quiet-meditation'}:
        if name in {'stair-landing','mezzanine-section'}:
            box(-63,-40,63,43,'#d6e1d9',5)
            if name=='stair-landing':
                line([(-55,27),(-39,27),(-39,16),(-20,16),(-20,5),(24,5),(24,-9),(38,-9),
                      (38,-21),(54,-21)],TAN,7)
                line([(-20,5),(24,5)],CORAL,8)
            else:
                line([(-58,28),(59,28)],TEAL,5)
                line([(-58,-21),(62,-21)],TEAL,5)
                line([(-6,4),(56,4)],GOLD,9)
        elif name in {'seated-lap','limbs-marked','quiet-meditation'}:
            person(-3,-18)
            if name=='seated-lap':
                line([(-12,6),(-12,21),(36,22),(36,51)],GOLD,12)
                arrow((52,-1),(25,20),CORAL)
            elif name=='limbs-marked':
                for s in (-1,1):
                    line([(-3+s*8,-14),(-3+s*33,7)],CORAL,9)
                    line([(-3+s*6,8),(-3+s*25,41)],BLUE,9)
            else:
                line([(-14,9),(-45,33),(-26,42),(27,41),(43,32),(14,9)],VIOLET,7)
        elif name=='running-track-loop':
            box(-63,-30,64,39,'#c28572',21)
            box(-48,-19,48,28,GREEN,15)
            line([(-36,-24),(29,-24),(51,-14),(58,5),(46,24),(29,32),(-33,32),(-55,16),(-55,-6)],
                 WHITE,3)
            arrow((-13,-24),(15,-24),GOLD)
        elif name=='mosaic-tiles':
            for i in range(8):
                for j in range(6):
                    x,y=-59+i*15,-38+j*15
                    color=(BLUE,GREEN,CORAL,GOLD)[(i//2+j//2)%4]
                    box(x,y,x+13,y+13,color,1)
        elif name=='hedge-maze':
            box(-62,-45,64,48,'#d9e6d2',4)
            for coords in (((-48,-33),(38,-33),(38,9),(15,9),(15,-15),(-28,-15),(-28,28)),
                           ((-52,-12),(-51,31),(45,31),(45,46)),((9,-30),(9,-21)),((62,-17),(51,-17),(51,10))):
                line(coords,GREEN,6)
        elif name in {'magazine-spread','margin-page','lyric-score','mordent-notes'}:
            box(-61,-44,62,47,WHITE,5)
            if name=='magazine-spread':
                box(-53,-38,-6,-6,BLUE,2)
                box(9,-34,52,8,GREEN,2)
                line([(0,-39),(0,43)],TAN,5)
                for y in (10,21,35):
                    line([(-47,y),(-9,y)],TEAL,3)
            elif name=='margin-page':
                for y in range(-31,36,12):
                    line([(-40,y),(20,y)],TEAL,3)
                line([(34,-38),(34,39)],CORAL,5)
            else:
                for y in (-20,-10,0,10,20):
                    line([(-53,y),(52,y)],'#b5c6be',2)
                points=[(-38,1),(-14,-9),(10,8),(37,-5)] if name=='lyric-score' else [(-28,5),(-4,16),(20,5)]
                for x,y in points:
                    dot(x,y,4,TEAL)
                    line([(x+4,y),(x+4,y-18)],TEAL,3)
                if name=='lyric-score':
                    for x in range(-46,50,16):
                        line([(x,33),(x+9,33)],CORAL,3)
        elif name in {'lottery-number-card','more-than-half'}:
            box(-61,-31,63,40,'#dbe6d4',5)
            for i,x in enumerate((-42,-25,-8,9,26,43)):
                dot(x,3,6,GOLD if i<4 else BLUE)
            if name=='lottery-number-card':
                for x in (-40,-1,37):
                    dot(x,-24,9,TAN)
        else:
            coords=[(39*cos(i*pi/28-pi/2),39*sin(i*pi/28-pi/2)) for i in range(57)]
            poly([p for p in coords[:29]]+[(15,20),(13,-16),(1,-33)],GOLD)
    elif name in {'larva-cycle','laurel-branch','lawn-trim','lichen-rock','moss-on-rock','maple-leaf','marble-sample',
                  'meandering-river','mirage-desert','lace-work','linen-panel','miniskirt-outline','ledge-shelf'}:
        if name=='larva-cycle':
            dot(-53,20,7,WHITE)
            for x in (-25,-13,-1,11):
                dot(x,15+(x%3)*2,7,GREEN)
            for x,y in ((39,5),(56,4),(39,21),(55,20)):
                dot(x,y,9,GOLD)
            line([(48,-4),(48,30)],TEAL,3)
        elif name in {'laurel-branch','maple-leaf'}:
            line([(-40,47),(35,-43)],TAN,5)
            if name=='maple-leaf':
                poly([(-40,27),(-49,-7),(-25,-3),(-28,-35),(-4,-17),(9,-51),(18,-18),
                      (46,-27),(29,-4),(49,10),(16,22),(11,34),(-4,21)],CORAL)
            else:
                for x,y in ((-23,22),(-8,9),(7,-10),(24,-29)):
                    poly([(x,y),(x-18,y-11),(x-18,y-25),(x+3,y-15)],GREEN)
                    poly([(x,y),(x+22,y+3),(x+29,y-8),(x+6,y-12)],TEAL)
        elif name in {'lawn-trim','lichen-rock','moss-on-rock','marble-sample'}:
            box(-61,-27,62,40,GREEN if name=='lawn-trim' else '#c3b4a0',7)
            for x in range(-49,51,16):
                if name=='lawn-trim':
                    h=9 if x<0 else 22
                    line([(x,7),(x+4,7-h),(x+8,6)],TEAL,3)
                elif name=='marble-sample':
                    line([(x-8,-22),(x,-1),(x+14,21),(x+18,34)],'#91878b',3)
                else:
                    dot(x,-4+(x%4)*6,9,GREEN if name=='moss-on-rock' else '#c1cb9c')
        elif name in {'meandering-river','mirage-desert'}:
            box(-65,-44,64,46,'#e0c295' if name=='mirage-desert' else '#c7d7b1',5)
            line([(-58,25),(-34,12),(-15,-5),(3,20),(20,28),(48,4),(57,-24)],BLUE,8)
            if name=='mirage-desert':
                dot(33,-24,13,GOLD)
                line([(-57,15),(-29,12),(2,20),(36,16),(56,21)],TAN,8)
        elif name in {'lace-work','linen-panel','miniskirt-outline'}:
            poly([(-47,-40),(47,-40),(57,41),(-56,41)],TAN if name!='miniskirt-outline' else VIOLET)
            if name=='lace-work':
                for x in range(-45,50,15):
                    dot(x,32,6,WHITE)
                    dot(x,16,4,WHITE)
            elif name=='linen-panel':
                for y in range(-31,38,10):
                    line([(-43,y),(42,y)],'#a98b6b',3)
                for x in range(-39,42,9):
                    line([(x,-34),(x,34)],'#b59673',2)
            else:
                for x in (-17,19):
                    line([(x,40),(x,58)],TAN,6)
        else:
            box(-62,-37,-16,37,TAN,4)
            box(-18,-1,56,18,TEAL,3)
            loc=(-5,-16)
            arrow((42,-35),loc,CORAL)
    elif name in {'deep-sea-light','lobster-pincer','maggot-fruit','magpie-profile','mantis-profile','elephant-handler',
                  'mite-under-lens','snake-sheds','mule-load','little-food','woman-couple','moustache-face','mosque-outline'}:
        if name=='deep-sea-light':
            box(-64,-42,64,45,INK,7)
            poly([(-53,8),(-21,-11),(18,-11),(42,8),(19,20),(-26,20)],BLUE)
            dot(49,-17,11,GOLD)
        elif name=='lobster-pincer':
            for y,r in ((-7,18),(17,14),(38,11)):
                dot(0,y,r,CORAL)
            for s in (-1,1):
                line([(s*11,3),(s*31,-13),(s*42,-21)],CORAL,7)
                poly([(s*29,-16),(s*35,-34),(s*43,-47),(s*50,-36),(s*41,-26),
                      (s*52,-28),(s*59,-44),(s*64,-30),(s*53,-13)],CORAL)
                line([(s*7,-24),(s*23,-51)],TEAL,3)
                for y in (4,15,26):
                    line([(s*12,y),(s*25,y+10)],CORAL,3)
        elif name=='maggot-fruit':
            dot(-21,7,31,'#b2835a')
            line([(-24,-40),(-19,-22)],TEAL,5)
            for x,y in ((25,-14),(35,8),(42,31)):
                line([(x-13,y+5),(x-3,y),(x+11,y+5)],'#e6d5ab',8)
        elif name in {'magpie-profile','mantis-profile'}:
            if name=='magpie-profile':
                dot(-1,-2,22,INK)
                dot(20,-22,16,INK)
                poly([(29,-26),(51,-17),(31,-9)],TAN)
                line([(-11,9),(-51,35)],TEAL,10)
                box(-9,-7,10,12,WHITE,5)
            else:
                line([(-30,25),(16,-7),(26,-35)],GREEN,10)
                poly([(12,-28),(31,-48),(42,-29)],TEAL)
                dot(31,-34,3,GOLD)
                for x,y in ((-21,20),(-3,10),(8,3)):
                    line([(x,y),(x+15,y+14),(x+34,y+12)],TEAL,4)
                for x,y in ((25,-21),(32,-25)):
                    line([(x,y),(x+14,y+18),(x+30,y+5),(x+15,y-6)],GREEN,5)
        elif name in {'elephant-handler','mule-load'}:
            box(-50,-14,28,24,TAN,13)
            dot(37,-2,17,'#a1b4bb' if name=='elephant-handler' else TAN)
            for x in (-40,-15,13):
                line([(x,21),(x,42)],TEAL,7)
            if name=='elephant-handler':
                line([(48,1),(47,29),(54,41)],BLUE,8)
                person(-62,-16)
            else:
                box(-39,-26,-8,2,VIOLET,4)
                box(-8,-27,17,4,BLUE,4)
                line([(35,-16),(29,-36)],TEAL,5)
        elif name=='mite-under-lens':
            dot(0,0,46,'#d3e5dd')
            dot(0,4,24,TAN)
            for s in (-1,1):
                for y in (-12,-2,9,20):
                    line([(s*18,y),(s*33,y-9),(s*39,y+1)],INK,3)
        elif name=='snake-sheds':
            line([(-61,25),(-52,6),(-26,-6),(0,19),(18,26),(36,22)],'#c1a488',11)
            line([(7,6),(24,-14),(36,-19),(51,-15),(63,-29)],GREEN,12)
        elif name=='little-food':
            dot(0,5,42,WHITE)
            dot(-9,6,9,GOLD)
            dot(10,14,6,GREEN)
        elif name=='woman-couple':
            person(-35,9,VIOLET)
            person(35,9,CORAL)
            poly([(0,-19),(-12,-30),(-23,-20),(-17,-6),(0,10),(18,-5),(23,-21),(12,-30)],CORAL)
        elif name=='moustache-face':
            dot(0,3,41,TAN)
            for x in (-13,13):
                dot(x,-8,3,INK)
            poly([(-30,18),(-25,9),(-12,11),(0,6),(11,11),(25,8),(31,19),
                  (16,22),(0,17),(-13,22)],INK)
        else:
            box(-39,1,44,45,TAN,4)
            dot(4,-4,27,TEAL)
            box(-8,17,16,46,BLUE,6)
            line([(-48,-34),(-48,41)],INK,6)
    else:
        return False
    return True
