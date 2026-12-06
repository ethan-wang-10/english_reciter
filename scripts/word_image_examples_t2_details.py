"""Objects and instructional diagrams for the later T vocabulary."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_t2(name, box, dot, line, poly):
    if name in {'large-grid-one-cell','ceramic-tile-grid','color-gradient-step','type-layout',
                'three-year-interval','downturn-valley','ball-flight-arc','topographic-contours','tributary-map',
                'tropical-latitudes','open-trench','tundra-treeless'}:
        if name == 'large-grid-one-cell':
            box(-61,-40,61,40,WHITE)
            for i in range(40):
                for j in range(25):
                    x,y = -57+i*2.92,-36+j*3
                    line([(x,y),(x+1.5,y)],CORAL if (i,j)==(16,12) else '#9ab6b4',2)
            dot(-10.3,0,2,CORAL)
        elif name == 'ceramic-tile-grid':
            for x in (-44,-15,14,43):
                for y in (-27,1,29):
                    box(x-13,y-13,x+13,y+13,BLUE if (x+y)%2 else TEAL,2)
                    line([(x-8,y-8),(x-1,y-8)],WHITE,3)
        elif name == 'color-gradient-step':
            for i,c in enumerate(('#b97686','#be899c','#ba9db1','#a9afbb','#8eb8bc','#6ca6a6')):
                box(-61+i*20,-19,-42+i*20,22,c,2)
        elif name == 'type-layout':
            box(-49,-43,50,42,WHITE)
            for x,y,w,h in ((-37,-28,16,17),(-16,-28,12,17),(1,-28,21,17),(-37,1,7,8),
                            (-26,1,13,8),(-9,1,9,8),(4,1,17,8),(-37,18,9,8),(-24,18,9,8),(-11,18,14,8),(7,18,17,8)):
                box(x,y,x+w,y+h,TEAL if y<0 else BLUE,2)
        elif name == 'three-year-interval':
            line([(-58,10),(58,10)],TEAL,4)
            for x in (-52,-17,17,52):
                dot(x,10,7 if abs(x)==52 else 4,GOLD if abs(x)==52 else BLUE)
            line([(-52,-6),(-52,-27),(52,-27),(52,-6)],CORAL,4)
        elif name in {'downturn-valley','ball-flight-arc'}:
            if name == 'downturn-valley':
                coords = [(-59,9),(-32,-22),(-7,30),(24,19),(47,-26),(60,-14)]
                line(coords,TEAL,5)
                dot(-7,30,7,CORAL)
            else:
                for x in range(-57,59,9):
                    y = .016*x*x-32
                    dot(x,y,2,TEAL)
                dot(51,9,10,CORAL)
                line([(-60,39),(63,39)],TAN,4)
        elif name == 'topographic-contours':
            for i in range(5):
                a,b = 58-9*i,40-6*i
                line([(a*cos(j*pi/16)+2*i,b*sin(j*pi/16)-2*i+4*cos(j*pi/8)) for j in range(33)],TEAL if i<4 else CORAL,3)
        elif name == 'tributary-map':
            line([(-19,-44),(-9,-15),(-13,17),(3,43)],BLUE,13)
            line([(60,-16),(36,-9),(18,9),(-13,15)],TEAL,7)
            dot(-13,15,5,GOLD)
        elif name == 'tropical-latitudes':
            dot(0,1,44,'#a6cdd3')
            for y in (-14,14):
                line([(-40,y),(40,y)],CORAL,4)
            line([(-43,0),(43,0)],GOLD,6)
            line([(12,11),(13,-8)],GREEN,5)
            poly([(13,-8),(29,-11),(27,-24),(15,-19),(-2,-23),(0,-13)],GREEN)
        elif name == 'open-trench':
            box(-63,-20,63,42,TAN)
            poly([(-16,-21),(-7,28),(10,28),(19,-21)],'#f4eddf')
            for y in (-5,12,28):
                line([(-62,y),(-16+(y+20)/5,y)],'#aa8665',3)
                line([(16-(y+20)/6,y),(63,y)],'#aa8665',3)
        else:
            box(-63,-43,63,43,'#dfe5e0')
            poly([(-62,9),(-34,-22),(-20,-5),(3,-28),(29,9),(52,-15),(61,13)],WHITE)
            box(-62,17,62,42,'#b4bd96',2)
            for x in (-44,-27,-6,12,29,51):
                line([(x-5,34),(x,27),(x+6,34)],TEAL,3)
    elif name in {'heat-to-motion','loose-nut','tightened-nut','turning-wrench','paired-coils',
                  'gear-edge','first-domino','falling-dominoes','opaque-layer','transparent-layer',
                  'items-original-order','items-swapped','pocket-shape','overwritten-page',
                  'slow-dripping-edge','three-identical-blocks'}:
        if name == 'heat-to-motion':
            box(-42,-24,16,29,'#acced3',4)
            line([(-12,-22),(-12,26)],TEAL,8)
            line([(-11,2),(45,2)],TEAL,7)
            poly([(59,3),(44,-7),(44,13)],CORAL)
            for x in (-57,-48):
                line([(x,25),(x-2,14),(x+2,5),(x,-6)],CORAL,4)
        elif name in {'loose-nut','tightened-nut','turning-wrench'}:
            if name=='turning-wrench':
                dot(-23,0,9,BLUE)
                line([(-22,-2),(43,30)],TEAL,11)
                line([(-34,31),(-53,10),(-49,-17),(-26,-33),(3,-25)],CORAL,4)
                poly([(4,-25),(-9,-27),(-1,-35)],CORAL)
            else:
                line([(-59,4),(59,4)],BLUE,12)
                for x in (-40,-29,-18,-7,4,15,26,37):
                    line([(x,-1),(x+3,9)],WHITE,3)
                box(27,-18,34,24,TAN,2)
                x = 9 if name=='tightened-nut' else -28
                box(x,-17,x+17,21,GOLD,3)
        elif name == 'paired-coils':
            line([(-43,-29),(43,-29),(43,30),(-43,30),(-43,-29)],TEAL,10)
            for d,c in ((-1,CORAL),(1,BLUE)):
                for y in range(-17,25,7):
                    line([(d*28,y),(d*53,y+5)],c,5)
        elif name == 'gear-edge':
            dot(0,0,34,TEAL)
            for i in range(12):
                a=i*pi/6
                poly([(r*cos(a+t),r*sin(a+t)) for r,t in ((32,-.13),(45,-.12),(45,.12),(32,.13))],TEAL)
            dot(0,0,13,WHITE)
        elif name in {'first-domino','falling-dominoes'}:
            for i,x in enumerate((-45,-23,0,23,46)):
                lean = name=='falling-dominoes' or i==0
                coords = ((x-8,28),(x+9,-6),(x+16,-2),(x+2,28)) if lean else ((x-6,28),(x-6,-7),(x+6,-7),(x+6,28))
                poly(coords,CORAL if i==0 else BLUE)
            line([(-62,32),(61,32)],TEAL,4)
        elif name in {'opaque-layer','transparent-layer'}:
            dot(0,0,24,GOLD)
            if name=='opaque-layer':
                box(-34,-28,34,32,TAN,4)
            else:
                line([(-34,31),(-34,-28),(34,-28),(34,31),(-34,31)],TEAL,4)
                line([(-25,-13),(-9,-22)],BLUE,3)
        elif name in {'items-original-order','items-swapped'}:
            x = 34 if name=='items-swapped' else -34
            box(x-14,-13,x+14,15,BLUE,3)
            dot(-x,1,14,GOLD)
        elif name=='pocket-shape':
            poly([(-32,-23),(32,-23),(32,21),(0,35),(-32,21)],BLUE)
            line([(-27,-16),(26,-16)],WHITE,3)
        elif name=='overwritten-page':
            box(-47,-46,47,46,WHITE,4)
            for y in range(-33,40,11):
                line([(-37,y),(-26,y-4),(15,y),(35,y-3)],TEAL,3)
            dot(-34,-33,4,GOLD)
            dot(35,34,4,GOLD)
        elif name=='slow-dripping-edge':
            box(-61,-33,14,-12,BLUE,5)
            line([(13,-19),(20,-11),(21,-3)],TEAL,4)
            for y in (2,20,36):
                dot(22,y,3,BLUE)
        else:
            for x in (-42,0,42):
                box(x-18,-17,x+19,19,GOLD,5)
    elif name in {'door-sill','royal-chair','box-office-window','toll-booth','museum-torpedo','tow-boat-rope',
                  'hitched-trailer','overhead-bus','ship-upper-sail','torch-lit-path','treasure-chest','government-vault'}:
        if name == 'door-sill':
            box(-46,-42,46,36,TAN,4)
            box(-30,-35,30,30,BLUE,3)
            box(-49,26,49,42,GOLD,4)
        elif name == 'royal-chair':
            box(-29,-42,29,23,CORAL,9)
            box(-46,9,46,32,GOLD,5)
            box(-31,29,32,41,TEAL,3)
            dot(0,-27,7,GOLD)
        elif name in {'box-office-window','toll-booth'}:
            box(-54,-37,6,39,TAN,3)
            box(-45,-24,-5,11,BLUE,3)
            dot(-25,-11,8,TAN)
            line([(-48,15),(-1,15)],TEAL,5)
            if name=='toll-booth':
                line([(7,21),(60,21)],CORAL,6)
                dot(33,4,8,GOLD)
            else:
                line([(-12,6),(30,18)],TAN,8)
                box(22,10,44,25,WHITE,3)
        elif name == 'museum-torpedo':
            box(-63,-30,63,31,'#d7e4df',5)
            poly([(-49,-7),(30,-7),(49,0),(31,8),(-49,8)],'#7e9c9c')
            poly([(-42,-2),(-38,-16),(-26,-15),(-21,2),(-30,15),(-42,15)],TEAL)
        elif name in {'tow-boat-rope','ship-upper-sail'}:
            if name=='tow-boat-rope':
                for x,y in ((-39,7),(36,1)):
                    poly([(x-23,y),(x+24,y),(x+12,y+17),(x-15,y+17)],BLUE)
                line([(-16,7),(13,1)],TAN,5)
            else:
                poly([(-56,19),(54,19),(43,34),(-39,34)],TEAL)
                for x,y in ((-34,-27),(2,-48),(33,-33)):
                    line([(x,y-2),(x,20)],TAN,4)
                    poly([(x+1,y+5),(x+19,y+14),(x+1,y+27)],GOLD if x==2 else WHITE)
            line([(-62,39),(63,39)],BLUE,4)
        elif name in {'hitched-trailer','overhead-bus'}:
            box(-60,0,16 if name=='hitched-trailer' else 59,26,TEAL,5)
            for x in (-41,-19,3):
                box(x-8,3,x+8,14,WHITE,2)
            for x in (-43,4):
                dot(x,26,7,INK)
            if name=='hitched-trailer':
                line([(16,19),(29,19)],CORAL,4)
                box(28,-4,62,21,TAN,4)
                dot(49,24,6,INK)
            else:
                line([(-16,0),(-36,-34)],TEAL,4)
                line([(14,0),(-6,-34)],TEAL,4)
                line([(-58,-34),(61,-34)],INK,3)
        elif name == 'torch-lit-path':
            box(-62,-43,61,43,'#455965',5)
            poly([(-27,-13),(56,-18),(56,34),(-25,0)],GOLD)
            line([(-33,-10),(-36,28)],TAN,8)
            poly([(-47,-13),(-38,-39),(-27,-25),(-21,-13),(-30,-5)],CORAL)
        elif name == 'treasure-chest':
            box(-57,0,56,37,TAN,6)
            poly([(-56,-1),(-45,-23),(40,-23),(56,0)],'#a78569')
            for x,y,c in ((-36,-4,GOLD),(-18,1,GOLD),(2,-9,BLUE),(21,-9,GOLD),(37,-2,CORAL)):
                dot(x,y,8,c)
            box(-12,16,11,27,GOLD,3)
        else:
            box(-61,-43,60,43,'#a9b7b9',4)
            dot(-18,0,30,BLUE)
            dot(-18,0,11,TEAL)
            for x,y in ((26,-13),(43,-13),(26,6),(43,6),(26,25),(43,25)):
                box(x-6,y-4,x+6,y+4,GOLD,2)
    elif name in {'tigress-and-cub','tusk-elephant','toddler-first-steps','tobacco-leaf','plant-transfer','foot-tickled',
                  'pins-and-needles','skin-ointment','tumor-cells','tumor-smaller','two-instrument-tones'}:
        if name == 'tigress-and-cub':
            for x,y,s in ((-29,-9,1),(31,19,.62)):
                box(x-28*s,y-13*s,x+25*s,y+14*s,GOLD,9)
                dot(x+17*s,y-14*s,14*s,GOLD)
                for dx in (-17,-4,8):
                    line([(x+dx*s,y-11*s),(x+(dx+4)*s,y+1*s)],INK,4)
                line([(x-26*s,y),(x-40*s,y-10*s)],GOLD,5)
                dot(x+21*s,y-15*s,2,INK)
        elif name == 'tusk-elephant':
            dot(-18,2,31,'#a0b4b5')
            dot(16,-11,27,'#a0b4b5')
            dot(25,-17,3,INK)
            line([(38,-7),(51,8),(45,31),(53,38)],TEAL,10)
            for d in (-1,1):
                poly([(29,0),(32+d*10,5),(52+d*6,12),(38,15)],WHITE)
            for x in (-32,-7):
                line([(x,21),(x,42)],TEAL,8)
        elif name == 'toddler-first-steps':
            for x,y,s in ((-32,-18,1),(23,8,.67)):
                dot(x,y-15*s,10*s,TAN)
                box(x-9*s,y-4*s,x+9*s,y+22*s,TEAL if x<0 else GOLD,4)
                line([(x-20*s,y),(x,y+4*s),(x+20*s,y)],TAN,5)
                line([(x-13*s,y+35*s),(x,y+21*s),(x+13*s,y+34*s)],BLUE,5)
        elif name in {'tobacco-leaf','plant-transfer'}:
            for x in (-29,29):
                color = TAN if name=='tobacco-leaf' and x>0 else GREEN
                poly([(x-22,12),(x-16,-19),(x+19,-35),(x+22,-9),(x+8,9)],color)
                line([(x-23,17),(x+15,-27)],TEAL,4)
                if name=='plant-transfer':
                    poly([(x-24,14),(x+20,14),(x+13,38),(x-15,38)],TAN if x<0 else BLUE)
                else:
                    line([(x-10,3),(x-12,-12)],TEAL,3)
                    line([(x+2,-9),(x+15,-9)],TEAL,3)
        elif name in {'pins-and-needles','skin-ointment','foot-tickled'}:
            line([(-55,30),(-21,12),(19,12),(34,3)],TAN,14)
            if name=='pins-and-needles':
                for x,y in ((13,-9),(27,-16),(42,-14),(45,1)):
                    line([(x,y),(x+3,y-7)],CORAL,3)
            elif name=='skin-ointment':
                box(-12,-33,36,-15,WHITE,4)
                line([(13,7),(28,7)],TEAL,6)
            else:
                line([(17,3),(42,-27)],TEAL,4)
                poly([(32,-13),(32,-26),(56,-40),(49,-21)],GOLD)
        elif name in {'tumor-cells','tumor-smaller'}:
            for x,y in ((-42,-17),(-20,-22),(6,-19),(31,-23),(46,-2),(-39,16),(-15,21),(10,23),(34,18)):
                dot(x,y,8,'#a5c6cb')
            growth = ((-5,-5),(4,-3),(14,1),(22,7),(15,12),(4,9),(-7,6)) if name=='tumor-cells' else ((8,3),(14,6))
            for x,y in growth:
                dot(x,y,7,'#c98384')
        else:
            for y in (-19,22):
                line([(-26+i*2.45,y+10*sin(i*.5)*(1 if y<0 else .7+.4*sin(i*.7))) for i in range(36)],TEAL if y<0 else CORAL,4)
            dot(-51,-20,9,TAN)
            line([(-44,-24),(-33,-36)],TAN,4)
            line([(-59,18),(-38,18)],GOLD,7)
            poly([(-42,14),(-32,11),(-32,25),(-42,22)],GOLD)
    else:
        return False
    return True
