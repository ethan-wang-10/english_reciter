"""Physical objects and diagrams in the illustrated A vocabulary."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_detail_a(name, box, dot, line, poly):
    if name == 'object-on-peak':
        poly([(-59,39),(-59,20),(-32,20),(-32,0),(-11,0),(-11,-21),(23,-21),(23,-1),(42,-1),(42,18),(58,18),(58,39)],TAN)
        dot(6,-33,11,BLUE)
    elif name in {'two-bordered-areas','territory-absorbed'}:
        combined = name=='territory-absorbed'
        box(-59,-37,59,37,'#acc9a4',5)
        poly([(-20,-35),(8,-35),(9,-12),(24,10),(15,35),(-22,35),(-13,12),(-24,-13)],'#acc9a4' if combined else '#d1a783')
        if combined:
            line([(-21,-35),(-24,-13),(-13,12),(-22,34)],GREEN,3)
            line([(8,-35),(9,-12),(24,10),(15,34)],GREEN,3)
            box(-56,-33,56,33,None,5)
    elif name in {'shoulder-abduction','alveolar-ridge','prosthetic-leg','anatomy-torso','artery-cross-section',
                'red-cell-comparison','acupuncture-symbol','antibody-binding','amoeba-cell','autism-support-spectrum'}:
        if name == 'shoulder-abduction':
            for x in (-32,32):
                dot(x,-28,10,TAN)
                box(x-13,-16,x+13,27,TEAL,5)
                line([(x+10,-13),(x+26,-13 if x>0 else 14)],CORAL,8)
                line([(x-11,-13),(x-19,14)],TAN,8)
        elif name == 'alveolar-ridge':
            poly([(-59,-28),(-15,-29),(29,-14),(50,7),(35,34),(-20,40),(-60,27)],TAN)
            poly([(-30,-8),(13,-13),(35,2),(30,21),(-28,23)],'#9d6162')
            for x,y in ((13,-7),(22,-4),(29,0)):
                box(x-4,y-4,x+4,y+4,WHITE,2)
            dot(8,-11,5,GOLD)
        elif name == 'prosthetic-leg':
            box(-25,-44,14,-25,TAN,7)
            poly([(-26,-25),(14,-25),(8,-7),(-16,-7)],BLUE)
            line([(-3,-7),(4,29),(29,35)],TEAL,8)
            line([(4,30),(35,38)],INK,5)
        elif name in {'anatomy-torso','artery-cross-section'}:
            if name == 'anatomy-torso':
                poly([(-17,-43),(17,-43),(23,-32),(53,-23),(46,4),(34,6),(33,45),(-33,45),(-34,6),(-47,4),(-53,-23),(-23,-32)],TAN)
                dot(-17,-4,13,'#c18fa1')
                dot(17,-4,13,'#c18fa1')
                dot(6,13,9,CORAL)
                box(-24,27,24,37,GOLD,4)
            else:
                poly([(-15,18),(-32,0),(-34,-16),(-25,-25),(-12,-22),(0,-11),(12,-22),(25,-25),(34,-16),(32,0),(15,18),(0,29)],CORAL)
                line([(0,-13),(0,-34),(13,-46)],CORAL,8)
                line([(0,-34),(-16,-39),(-26,-47)],CORAL,5)
                line([(21,8),(48,4),(60,-11)],CORAL,7)
        elif name == 'red-cell-comparison':
            for x,count in ((-31,7),(31,3)):
                box(x-26,-36,x+26,39,'#e3c8ba',8)
                points = ((-12,-20),(9,-14),(-6,0),(14,6),(-12,18),(10,24),(1,12))
                for dx,y in points[:count]:
                    dot(x+dx,y,6,CORAL)
        elif name == 'acupuncture-symbol':
            box(-57,-7,58,30,'#dec2a8',8)
            for x in (-37,-8,21):
                line([(x,9),(x+9,-35)],TEAL,3)
        elif name == 'antibody-binding':
            for x,y in ((-44,-1),(-7,-18),(25,-1)):
                line([(x,y+18),(x,y),(x-13,y-12)],TEAL,5)
                line([(x,y),(x+13,y-12)],TEAL,5)
            dot(36,19,11,CORAL)
            dot(24,26,7,GOLD)
        elif name == 'amoeba-cell':
            poly([(-58,7),(-46,-6),(-42,-22),(-22,-15),(-14,-37),(6,-29),(14,-19),(42,-34),(52,-19),
                  (39,-3),(62,14),(43,33),(27,25),(12,38),(-15,29),(-48,38),(-44,22)],'#a8c8ac')
            for x,y,r in ((-13,5,13),(15,13,6),(-31,17,5),(30,-10,6)):
                dot(x,y,r,TEAL)
        else:
            for i,x in enumerate((-40,0,40)):
                dot(x,-25,9,TAN)
                box(x-12,-12,x+12,11,(TEAL,BLUE,VIOLET)[i],4)
                box(x-13,23,x+13,38,WHITE,3)
                for j in range(i+1):
                    dot(x-8+j*8,30,2,GOLD)
    elif name in {'altair-eagle','andromeda-stars','south-pole-globe','globe-opposite-points','aurora-curtains',
                  'observatory-telescope','cup-wind-gauge','weather-high-pressure','altitude-gauge',
                  'amino-group-diagram','ammonia-molecule','amperage-diagram','electrolytic-anode'}:
        if name in {'altair-eagle','andromeda-stars','aurora-curtains'}:
            box(-62,-43,62,44,'#364c62',5)
            if name == 'aurora-curtains':
                for dy,c in ((0,'#9fc8a1'),(7,'#80ae9f'),(15,'#9584ab')):
                    line([(-59+i*3,-17+dy+12*sin(i*.20)) for i in range(40)],c,6)
                for x,y in ((-48,29),(-17,-33),(19,31),(42,-30),(51,22)):
                    dot(x,y,2,GOLD)
            else:
                points = ((-49,15),(-17,-20),(0,-4),(18,15),(41,-4),(54,22)) if name=='altair-eagle' else ((-48,19),(-24,-7),(1,5),(26,-11),(51,-26),(48,15))
                line(points,'#adc4c5',3)
                for x,y in points:
                    dot(x,y,5 if abs(x)>10 else 8,GOLD)
        elif name in {'south-pole-globe','globe-opposite-points'}:
            dot(0,0,42,BLUE)
            for d in (-1,1):
                line([(0,-41),(d*21,-17),(d*22,12),(0,41)],WHITE,3)
            line([(-41,0),(0,6),(41,0)],WHITE,3)
            if name == 'south-pole-globe':
                poly([(-28,28),(-11,31),(0,26),(16,30),(26,29),(0,43)],WHITE)
                dot(0,41,5,CORAL)
            else:
                line([(-29,-29),(29,29)],CORAL,4)
                for d in (-1,1):
                    dot(d*29,d*29,6,GOLD)
        elif name == 'observatory-telescope':
            dot(-15,16,28,BLUE)
            box(-46,15,16,39,TEAL,4)
            line([(-20,17),(43,-41)],WHITE,12)
            line([(7,-8),(26,-26)],TEAL,10)
            dot(50,-37,5,GOLD)
        elif name == 'cup-wind-gauge':
            line([(0,-12),(0,42)],TEAL,6)
            for x,y in ((-42,0),(11,-32),(43,6)):
                line([(0,-5),(x,y)],TEAL,4)
                poly([(x-10,y),(x+12,y),(x+8,y+9),(x-6,y+9)],BLUE)
        elif name == 'weather-high-pressure':
            for r in (16,30,44):
                line([(r*cos(i*pi/16),.79*r*sin(i*pi/16)) for i in range(33)],TEAL,3)
            dot(0,0,7,GOLD)
            poly([(47,7),(52,22),(39,16)],CORAL)
            poly([(-47,-7),(-52,-22),(-39,-16)],CORAL)
        elif name == 'altitude-gauge':
            dot(-26,-3,29,WHITE)
            line([(-26,-3),(-10,-22)],CORAL,5)
            for y,w in ((-29,6),(14,5)):
                line([(-26-w,y),(-26+w,y)],TEAL,3)
            line([(21,37),(21,-27)],TEAL,4)
            poly([(21,-41),(12,-24),(30,-24)],GOLD)
            line([(19,-27),(57,-27)],BLUE,3)
        elif name in {'amino-group-diagram','ammonia-molecule'}:
            for x,y in ((-31,25),(31,25),(0,-34)):
                line([(0,0),(x,y)],TEAL,5)
                dot(x,y,8,INK if x==0 and name=='amino-group-diagram' else WHITE)
            dot(0,0,12,BLUE)
        elif name == 'electrolytic-anode':
            box(-46,-8,46,43,'#c0d8da',4)
            for x,c in ((-23,CORAL),(23,TEAL)):
                line([(x,27),(x,-33),(0,-33)],c,5)
            box(-10,-40,10,-26,TAN,3)
            dot(-22,23,4,GOLD)
        else:
            line([(-46,-27),(46,-27),(46,29),(-46,29),(-46,-27)],TEAL,4)
            box(12,-33,29,-21,TAN,3)
            dot(-15,-27,16,WHITE)
            line([(-15,-27),(-7,-34)],CORAL,4)
    elif name in {'camera-with-accessories','camera-aperture','animation-frames','gray-value-step','one-acre-field',
                  'exact-and-rounded','adjacent-name-pair','same-vowel-mark','noun-and-modifier','across-main-path',
                  'level-frame','tilted-frame','skimming-tire'}:
        if name == 'camera-with-accessories':
            box(-61,-20,15,24,TEAL,5)
            dot(-27,0,17,BLUE)
            dot(-27,0,7,WHITE)
            box(34,-16,56,24,BLUE,6)
            line([(31,-15),(31,-29),(58,-29),(58,-16)],TAN,4)
        elif name == 'camera-aperture':
            for x,r in ((-31,8),(31,17)):
                dot(x,0,27,BLUE)
                for i in range(6):
                    q = i*pi/3
                    line([(x+25*cos(q),25*sin(q)),(x+r*cos(q+.7),r*sin(q+.7))],TEAL,3)
                dot(x,0,r,INK)
        elif name == 'animation-frames':
            for i,x in enumerate((-40,0,40)):
                box(x-18,-24,x+18,23,WHITE,3)
                dot(x-4+i*4,12-10*i,6,CORAL)
        elif name == 'gray-value-step':
            for i,c in enumerate(('#281f26','#59555a','#857e85','#aaa3ab','#d0cbd1','#eeebed')):
                box(-59+i*20,-19,-41+i*20,22,c,2)
        elif name in {'one-acre-field','exact-and-rounded'}:
            if name == 'one-acre-field':
                box(-61,-40,61,41,'#a9c39a',3)
                for x in range(-54,59,12):
                    line([(x,-36),(x,35)],GREEN,3)
                box(-42,-29,40,31,'#b4c79b',3)
                for y in (-18,-5,8,21):
                    line([(-38,y),(37,y)],TEAL,3)
            else:
                line([(-58,10),(58,10)],TEAL,4)
                for x in (-44,-14,16,46):
                    line([(x,3),(x,18)],TEAL,3)
                dot(7,10,5,CORAL)
                poly([(16,-11),(8,-23),(24,-23)],GOLD)
        elif name in {'adjacent-name-pair','same-vowel-mark','noun-and-modifier'}:
            if name=='same-vowel-mark':
                for y in (-24,0,24):
                    dot(-19,y,5,TEAL if y<0 else BLUE)
                    dot(0,y,7,GOLD)
                    box(12,y-6,24,y+6,VIOLET if y<0 else TAN,2)
                line([(0,-35),(0,36)],GOLD,3)
            else:
                box(-56,-23,-12,1,BLUE,4)
                box(13,-23,57,1,GOLD,4)
                line([(-34,1),(0,26),(34,1)],TEAL,4)
                dot(0,26,8,TAN)
        elif name == 'across-main-path':
            box(-16,-45,16,45,TAN,3)
            line([(-59,0),(59,0)],TEAL,7)
            poly([(62,0),(49,-8),(49,8)],TEAL)
        elif name in {'level-frame','tilted-frame'}:
            off = 13 if name=='tilted-frame' else 0
            poly([(-35,-23+off),(35,-23-off),(35,26-off),(-35,26+off)],BLUE)
            line([(-50,33),(50,33)],TAN,3)
        else:
            dot(-10,-5,23,INK)
            dot(-10,-5,12,WHITE)
            line([(-61,27),(60,27)],BLUE,7)
            line([(-61,35),(60,35)],TAN,6)
    elif name in {'amphitheater-rings','arched-aqueduct','arched-walkway','garden-arbor','adobe-brick-wall',
                  'building-atrium','anchored-harbor','antique-clock','atlas-book','ashtray-with-ash',
                  'museum-ammunition','museum-armor','museum-artillery','bishop-tall-hat','arabic-script',
                  'amber-inclusion','apollo-lyre-emblem','zodiac-wheel'}:
        if name == 'amphitheater-rings':
            for r,c in ((49,TAN),(39,BLUE),(28,TAN),(17,GOLD)):
                dot(0,3,r,c)
            line([(-11,27),(-12,47),(11,47),(11,26)],WHITE,5)
        elif name in {'arched-aqueduct','arched-walkway','garden-arbor','adobe-brick-wall','building-atrium'}:
            if name=='adobe-brick-wall':
                for i,y in enumerate((-26,-7,12)):
                    for x in range(-58+(i%2)*9,37,24):
                        box(x,y,x+22,y+17,'#ac8067',2)
                box(34,17,61,33,TAN,3)
            elif name=='building-atrium':
                box(-56,-27,55,42,BLUE,4)
                poly([(-55,-28),(0,-43),(54,-28),(31,-18),(-28,-18)],'#c8e2db')
                box(-14,-18,15,39,WHITE,3)
                for y in (-9,8,24):
                    line([(-55,y),(-16,y)],TEAL,4)
                    line([(16,y),(55,y)],TEAL,4)
            else:
                for x in (-51,-17,17,51):
                    line([(x,41),(x,-9)],TAN,8)
                for x in (-34,0,34):
                    line([(x-17,-9),(x-13,-20),(x,-29),(x+13,-20),(x+17,-9)],GREEN if name=='garden-arbor' else TAN,7)
                if name=='arched-aqueduct':
                    line([(-62,-33),(61,-33)],BLUE,7)
        elif name == 'anchored-harbor':
            box(-62,-9,62,44,BLUE,3)
            poly([(-52,-12),(24,-12),(10,6),(-36,6)],TEAL)
            line([(-11,7),(-11,35),(-28,24)],INK,4)
            line([(-11,35),(5,24)],INK,4)
        elif name == 'antique-clock':
            box(-29,-40,29,44,'#9a705d',7)
            dot(0,-19,16,WHITE)
            line([(0,-19),(0,-28)],TEAL,3)
            line([(0,-19),(8,-17)],TEAL,3)
            line([(0,1),(-9,25)],GOLD,4)
            dot(-9,25,8,GOLD)
        elif name == 'atlas-book':
            for x in (-32,32):
                box(x-29,-29,x+29,34,BLUE,4)
                poly([(x-18,-17),(x+7,-21),(x+20,-6),(x+9,13),(x-14,22),(x-18,4)],GREEN)
        elif name == 'ashtray-with-ash':
            poly([(-49,-10),(49,-10),(37,24),(-35,24)],'#b3c8c6')
            for x,y in ((-15,8),(-2,10),(13,13)):
                dot(x,y,4,'#7f8581')
            line([(-56,-1),(-8,-10)],TAN,7)
        elif name.startswith('museum-'):
            box(-61,-39,61,42,'#d9e4df',5)
            if name == 'museum-armor':
                box(-11,-31,11,-10,BLUE,7)
                poly([(-31,-6),(-14,-13),(14,-13),(31,-6),(24,28),(-24,28)],'#a4babc')
                line([(-18,6),(18,6)],TEAL,3)
            elif name == 'museum-artillery':
                line([(-45,8),(42,-13)],TEAL,12)
                dot(-16,22,15,TAN)
                dot(-16,22,4,INK)
            else:
                for x in (-32,0,32):
                    poly([(x-8,23),(x-8,-10),(x,-20),(x+8,-10),(x+8,23)],TAN)
        elif name == 'bishop-tall-hat':
            poly([(-23,27),(-25,-7),(-7,-31),(12,-38),(23,-12),(22,27)],WHITE)
            line([(-24,11),(22,11)],GOLD,6)
            line([(45,39),(45,-20),(55,-29),(62,-21)],TAN,5)
        elif name == 'arabic-script':
            for x,y in ((-19,-15),(25,11)):
                line([(x+29,y-6),(x+22,y+6),(x+8,y+6),(x+4,y-8),(x,y+7),(x-12,y+11),(x-24,y+2)],TEAL,5)
                dot(x+2,y-15,3,GOLD)
        elif name == 'amber-inclusion':
            poly([(-48,5),(-29,-32),(22,-36),(49,-8),(41,31),(4,43),(-40,28)],GOLD)
            dot(1,3,9,'#806e54')
            for x,y in ((-14,-5),(-11,12),(11,-9),(13,12)):
                line([(1,3),(x,y)],INK,3)
        elif name == 'apollo-lyre-emblem':
            dot(32,-24,13,GOLD)
            line([(-41,-22),(-32,20),(-8,32),(16,19),(25,-23)],TAN,7)
            line([(-41,-20),(25,-20)],TEAL,5)
            for x in (-20,-9,2,13):
                line([(x,-19),(x,23)],GOLD,3)
        else:
            dot(0,0,43,BLUE)
            dot(0,0,11,GOLD)
            for i in range(12):
                a=i*pi/6
                dot(32*cos(a),32*sin(a),5,WHITE if i%2 else TAN)
    elif name in {'acrobat-pose','growth-through-teen','low-voice-singer','hugging-bundle','aristotle-bust',
                  'ritual-handwashing','akita-profile','albatross-over-sea','ape-profile','working-donkey',
                  'aphids-on-stem','plant-cutting-pair'}:
        if name == 'acrobat-pose':
            dot(-3,20,10,TAN)
            line([(-3,10),(-5,-13),(-30,-37)],TEAL,8)
            line([(-5,-13),(22,-35)],TEAL,8)
            line([(-3,9),(-23,35),(-41,35)],TAN,6)
            line([(-3,9),(20,35),(42,35)],TAN,6)
        elif name == 'growth-through-teen':
            for i,x in enumerate((-40,0,40)):
                y = 0-i*10
                dot(x,y-12,8+i*2,TAN)
                box(x-10,y,x+10,31,(TEAL,BLUE,VIOLET)[i],5)
            line([(-10,40),(10,40)],CORAL,5)
        elif name in {'low-voice-singer','hugging-bundle','aristotle-bust'}:
            dot(-11,-22,16,TAN)
            box(-29,-4,21,36,TEAL if name!='aristotle-bust' else '#a7aaa0',6)
            if name == 'low-voice-singer':
                for x,y in ((19,9),(36,18),(52,25)):
                    dot(x,y,4,VIOLET)
                    line([(x+3,y),(x+3,y-13)],VIOLET,3)
            elif name == 'hugging-bundle':
                box(-12,-3,38,24,TAN,4)
                line([(-30,4),(-19,13),(-2,12)],BLUE,7)
                line([(27,5),(38,17),(22,20)],BLUE,7)
            else:
                poly([(-28,-17),(-17,-10),(-12,-14),(3,-15),(1,2),(-10,14),(-24,3)],'#969a95')
                for x,y in ((-27,-30),(-18,-37),(-7,-39),(1,-34)):
                    dot(x,y,5,'#939791')
                box(-34,31,30,44,TAN,3)
        elif name == 'ritual-handwashing':
            poly([(-47,15),(50,15),(33,38),(-30,38)],BLUE)
            line([(-47,0),(-15,6),(18,8)],TAN,12)
            box(30,-34,55,-10,TAN,4)
            line([(29,-26),(13,-20),(10,3)],BLUE,4)
        elif name in {'akita-profile','working-donkey','ape-profile'}:
            if name == 'ape-profile':
                dot(-9,-8,29,'#9c7d67')
                dot(14,5,20,TAN)
                dot(10,-13,4,INK)
                line([(12,14),(25,13)],INK,3)
            else:
                color = '#ad876a' if name=='akita-profile' else '#959d98'
                box(-48,-3,20,20,color,7)
                dot(28,-13,16,color)
                dot(36,-15,3,INK)
                for x in (21,33):
                    poly([(x-7,-23),(x-5,-44 if name=='working-donkey' else -36),(x+5,-24)],color)
                for x in (-31,-15,1,16):
                    line([(x,17),(x,37)],color,7)
                if name=='working-donkey':
                    box(-34,-22,-5,4,TAN,4)
                else:
                    line([(-45,1),(-59,-11),(-51,-26),(-34,-26),(-30,-17)],TAN,7)
        elif name == 'albatross-over-sea':
            line([(-61,27),(-24,30),(2,26),(28,31),(61,28)],BLUE,4)
            poly([(-59,-12),(-20,-26),(0,-16),(23,-24),(59,-8),(22,-13),(2,5),(-15,-10)],WHITE)
            dot(0,-7,6,TAN)
        elif name == 'aphids-on-stem':
            line([(-50,35),(4,4),(37,-33)],GREEN,7)
            for x,y in ((-25,10),(-7,26),(9,-9),(22,-3),(29,-23)):
                dot(x,y,7,'#a4bf73')
                line([(x-2,y-4),(x-7,y-10)],TEAL,3)
        else:
            for x,h in ((-31,48),(29,34)):
                box(x-18,18,x+18,40,TAN,4)
                line([(x,17),(x,17-h)],GREEN,6)
                poly([(x,9),(x-18,-3),(x-8,-8),(x,0),(x+17,-12),(x+15,2)],GREEN)
            line([(-3,6),(12,6)],CORAL,4)
    else:
        return False
    return True
