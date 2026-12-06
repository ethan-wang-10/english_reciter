"""Draw the anatomy, geometry, and concrete objects for these examples."""

from math import cos, pi, sin, sqrt

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_s1(name, box, dot, line, poly):
    def circle(cx,cy,r):
        return [(cx+r*cos(i*pi/24),cy+r*sin(i*pi/24)) for i in range(49)]

    if name in {'secant-triangle','semicircle-outline','semicolon-mark','single-point-curve','split-group',
                'discovery-spark','short-notes'}:
        if name=='secant-triangle':
            line(circle(-19,12,34),BLUE,3)
            line([(-60,12),(60,12)],TEAL,3)
            line([(15,-43),(15,47)],TEAL,3)
            endpoint=(15,12-34/sqrt(3))
            line([(-19,12),endpoint],CORAL,5)
            dot(*endpoint,5,GOLD)
        elif name=='semicircle-outline':
            vertices=[(46*cos(i*pi/24),25-46*sin(i*pi/24)) for i in range(25)]
            poly(vertices,'#c8ddd8')
            line([(-46,25),(46,25)],CORAL,5)
        elif name=='semicolon-mark':
            for x in (-54,-30,31,55):
                box(x-8,-7,x+9,11,BLUE,3)
            dot(1,-10,5,CORAL)
            dot(1,9,5,CORAL)
            line([(3,11),(-1,20)],CORAL,3)
        elif name=='single-point-curve':
            line([(-58,43),(-58,-38),(60,-38)],TEAL,3)
            for y in range(-41,44,11):
                line([(0,y),(0,y+5)],CORAL,3)
            for direction in (-1,1):
                line([(direction*x,4+direction*315/x) for x in range(8,61,3)],BLUE,4)
        elif name=='split-group':
            for x,y in ((-40,-14),(-40,17),(34,-14),(34,17)):
                dot(x,y,9,BLUE if x<0 else GOLD)
            line([(0,-39),(0,43)],CORAL,4)
        elif name=='discovery-spark':
            for i in range(8):
                angle=i*pi/4
                line([(12*cos(angle),12*sin(angle)),(39*cos(angle),39*sin(angle))],GOLD,5)
            dot(0,0,8,WHITE)
        else:
            for a,b in (((-48,-14),(-17,-36)),((-32,10),(-5,-7)),((0,31),(38,13)),((12,-22),(53,-16))):
                line([a,b],TEAL,6)
    elif name in {'closed-fluid-sac','skin-oil-gland','saliva-mouth','serum-and-clot','settled-sediment',
                  'food-safety-symbol','salmon-fish-slice','sardine-tin'}:
        if name=='closed-fluid-sac':
            poly([(-52,-19),(-17,-34),(34,-28),(55,3),(44,30),(10,43),(-37,29)],'#c5e0dd')
            poly([(-41,4),(-15,2),(27,-3),(45,8),(34,25),(4,35),(-36,23)],BLUE)
        elif name=='skin-oil-gland':
            box(-62,-2,61,36,'#e3b38b',4)
            line([(-9,-39),(3,30)],INK,7)
            for x,y in ((12,5),(20,13),(25,5),(31,12)):
                dot(x,y,8,GOLD)
            line([(20,11),(5,16)],TEAL,4)
        elif name=='saliva-mouth':
            poly([(-62,-26),(-29,-29),(3,-10),(34,-4),(47,12),(19,35),(-8,29),(-51,39)],TAN)
            line([(-34,16),(0,17),(34,12)],CORAL,6)
            for x,y in ((5,0),(17,9),(30,2)):
                dot(x,y,4,BLUE)
        elif name in {'serum-and-clot','settled-sediment'}:
            box(-39,-48,40,47,'#d1e3e2',12)
            if name=='serum-and-clot':
                box(-34,-22,34,31,GOLD,2)
                poly([(-32,29),(-13,21),(8,27),(27,20),(32,30),(22,41),(-25,42)],'#985650')
            else:
                box(-34,-22,34,42,'#acd1d9',2)
                for x,y,r in ((-27,32,7),(-8,37,6),(7,31,7),(24,36,6)):
                    dot(x,y,r,TAN)
        elif name=='food-safety-symbol':
            dot(-29,9,26,WHITE)
            dot(-27,10,11,GOLD)
            for x,y in ((9,-20),(30,19),(51,-14)):
                box(x-10,y-4,x+10,y+5,GREEN,4)
            poly([(37,2),(61,36),(13,36)],CORAL)
            line([(37,12),(37,24)],WHITE,3)
            dot(37,29,2,WHITE)
        elif name=='salmon-fish-slice':
            poly([(-64,-7),(-41,-23),(-11,-14),(13,-25),(13,9),(-13,3),(-41,11)],'#aac8ce')
            dot(-52,-9,3,INK)
            for x in (-40,-29,-20):
                dot(x,-15,2,TEAL)
            poly([(18,23),(39,-1),(59,-5),(66,9),(49,32),(28,36)],CORAL)
            line([(28,19),(48,16),(60,7)],WHITE,4)
        else:
            box(-65,-23,63,27,'#a9bdbe',13)
            for y in (-13,2,17):
                poly([(-47,y),(-26,y-6),(28,y-5),(43,y-9),(43,y+7),(29,y+4),(-25,y+5)],BLUE)
                dot(-38,y,2,INK)
    elif name in {'salamander-shape','scarab-emblem','seaweed-strands','sequoia-trunk','turtle-shell','low-shrubs'}:
        if name=='salamander-shape':
            line([(-60,21),(-40,-3),(-26,4),(-12,21),(13,12),(38,-13)],'#5b716d',13)
            dot(48,-19,13,'#5b716d')
            for x,y in ((-32,4),(-18,16),(1,15),(20,3),(34,-9)):
                dot(x,y,4,GOLD)
            for x,y in ((-23,2),(-19,16),(14,7),(25,-5)):
                line([(x,y),(x-8,y+15),(x-16,y+20)],INK,4)
        elif name=='scarab-emblem':
            dot(0,4,36,'#6fa5a6')
            dot(0,-28,15,TEAL)
            line([(0,-17),(0,36)],INK,4)
            for s in (-1,1):
                for y in (-19,-1,17):
                    line([(s*21,y),(s*46,y-10)],TEAL,4)
        elif name=='seaweed-strands':
            box(-64,-43,65,46,'#b8d9de',5)
            for x,h in ((-41,56),(-12,65),(19,53),(43,70)):
                line([(x,38),(x-8,19),(x+11,1),(x-5,38-h)],TEAL,8)
        elif name=='sequoia-trunk':
            poly([(-29,47),(-16,-46),(18,-46),(30,47)],'#b88168')
            for x in (-15,-4,7,17):
                line([(x,-45),(x+5,43)],'#986e57',3)
            dot(49,24,6,TAN)
            line([(49,30),(49,48)],BLUE,5)
        elif name=='turtle-shell':
            dot(-10,4,38,'#9bc493')
            dot(46,10,13,GREEN)
            line([(-47,13),(24,13)],TEAL,4)
            line([(-12,-27),(-12,13)],TEAL,4)
        else:
            for x,y,r in ((-47,17,17),(-21,5,22),(7,14,21),(32,7,19),(51,18,16)):
                dot(x,y,r,GREEN)
            line([(-62,42),(63,42)],TAN,4)
    elif name in {'city-skyline','stone-sarcophagus','mechanical-shaft','shallow-area','shallow-razor',
                  'shawl-draped','sew-button','ski-person','spaceplane-side'}:
        if name=='city-skyline':
            for x,y,w in ((-61,-8,23),(-35,-27,23),(-9,-51,20),(14,-19,23),(40,-38,21)):
                box(x,y,x+w,40,BLUE,2)
                for yy in range(y+9,35,12):
                    line([(x+7,yy),(x+w-7,yy)],WHITE,2)
        elif name=='stone-sarcophagus':
            poly([(-61,-8),(-42,-28),(54,-28),(63,-10),(41,21),(-61,22)],'#bab6a7')
            poly([(-61,22),(41,21),(63,-10),(60,13),(43,38),(-60,39)],TAN)
            for x in (-38,-15,7,29):
                line([(x,24),(x,37)],TEAL,3)
        elif name=='mechanical-shaft':
            line([(-53,23),(49,-21)],TEAL,15)
            dot(-49,23,17,BLUE)
            dot(46,-21,20,BLUE)
            for x,y in ((-49,23),(46,-21)):
                dot(x,y,6,WHITE)
        elif name=='shallow-area':
            box(-62,-35,62,45,BLUE,5)
            poly([(-63,40),(-33,10),(5,9),(37,30),(64,40)],TAN)
            line([(-58,-14),(55,-14)],WHITE,4)
        elif name=='shallow-razor':
            box(-35,-42,35,-22,BLUE,6)
            line([(0,-21),(0,42)],TEAL,12)
            line([(-22,-33),(22,-33)],WHITE,3)
        elif name=='shawl-draped':
            dot(0,-28,19,TAN)
            poly([(-36,-1),(36,-1),(57,40),(23,48),(3,9),(-17,47),(-56,40)],VIOLET)
        elif name=='sew-button':
            box(-60,-21,59,40,VIOLET,5)
            dot(-9,4,19,TAN)
            for x,y in ((-17,-1),(-2,-2),(-13,11),(-1,10)):
                dot(x,y,3,WHITE)
            line([(-8,8),(36,-40)],TEAL,6)
            line([(35,-38),(52,-21),(47,0),(28,12)],CORAL,4)
        elif name=='ski-person':
            dot(-17,-29,12,TAN)
            line([(-14,-17),(-2,6),(19,18),(34,29)],TEAL,8)
            line([(-2,7),(-18,21),(-9,32)],BLUE,7)
            line([(-43,32),(47,53)],TAN,5)
            line([(-39,41),(50,58)],CORAL,4)
        else:
            poly([(-63,4),(-42,-10),(-18,-9),(45,-5),(57,9),(46,19),(-51,23)],WHITE)
            poly([(-33,-9),(-47,-36),(-32,-36),(-10,-9)],BLUE)
            poly([(-20,19),(-9,36),(21,32),(43,18)],TEAL)
    else:
        return False
    return True
