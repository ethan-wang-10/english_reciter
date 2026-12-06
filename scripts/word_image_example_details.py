"""Draw small scene details used in picture comparisons."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE


def draw_example_detail(name, box, dot, line, poly):
    if name in {'unsteady-boat', 'ballast-boat'}:
        steady = name == 'ballast-boat'
        hull = [(-58,8),(61,8),(45,40),(-43,40)] if steady else [(-60,-2),(57,23),(36,51),(-48,32)]
        line([(-71,35),(71,35)],BLUE,4)
        poly(hull,TAN)
        if steady:
            for x in (-24,0,24):
                box(x-10,17,x+10,34,TEAL,3)
        else:
            line([(-50,-21),(-23,-15)],CORAL,4)
            line([(21,-11),(47,-4)],CORAL,4)
        line([(0,7),(0,-49)],width=4)
        poly([(3,-47),(38,-9),(3,-9)],WHITE)
    elif name in {'calm','young-hair','hairless-head','blond-portrait','cheeks-blush','bushy-eyebrows',
                  'veiled-person'}:
        if name == 'veiled-person':
            poly([(-31,-42),(30,-42),(52,46),(-53,46)],'#d4e4e5')
        box(-39,18,39,52,VIOLET if name == 'veiled-person' else BLUE,11)
        dot(0,-9,35,'#e5ae82')
        if name not in {'hairless-head','calm','cheeks-blush'}:
            fill = GOLD if name=='blond-portrait' else INK
            poly([(-37,-9),(-39,-41),(-23,-55),(10,-55),(36,-42),(37,-7),
                  (22,-16),(21,-33),(-4,-20),(-26,-13)],fill)
        if name == 'bushy-eyebrows':
            line([(-25,-25),(-12,-27),(-5,-23)],INK,8)
            line([(5,-23),(16,-27),(27,-25)],INK,8)
        elif name == 'veiled-person':
            line([(-26,-45),(26,-45)],WHITE,5)
        for x in (-13,13):
            if name=='calm':
                line([(x-4,-10),(x+4,-10)],TEAL,3)
            else:
                dot(x,-10,2.4,INK)
        line([(-8,5),(0,9),(8,5)],TEAL,3)
        if name == 'cheeks-blush':
            for x in (-22,22):
                dot(x,3,8,CORAL)
    elif name in {'microbe-array','microbe-single','molecule-cue','cell-outline'}:
        if name == 'molecule-cue':
            for x,y in ((-25,-27),(28,-22),(21,31),(-29,23)):
                line([(0,0),(x,y)],TEAL,5)
                dot(x,y,8,GOLD)
            dot(0,0,12,BLUE)
        elif name == 'cell-outline':
            dot(0,0,52,'#cee2cd')
            dot(12,-8,20,'#c5b0d6')
            for x,y in ((-27,-21),(-22,21),(12,31)):
                dot(x,y,6,BLUE)
        else:
            positions = ((0,0,24),) if name == 'microbe-single' else ((-39,-32,12),(14,-38,9),
                                                                    (-12,8,15),(45,16,12),(-32,39,8))
            for x,y,r in positions:
                box(x-r*1.4,y-r*.6,x+r*1.4,y+r*.6,GREEN,5)
                line([(x+r*1.4,y),(x+r*1.7,y+r*.5),(x+r*2,y+r*.5)],TEAL,2)
                if r>=12:
                    dot(x-r*.48,y,2,TEAL)
                    dot(x+r*.45,y,2,TEAL)
    elif name in {'bee-cue','butterfly-cue'}:
        if name=='bee-cue':
            dot(-19,-23,18,'#d8e9e4')
            dot(15,-22,16,'#d8e9e4')
            poly([(-39,12),(-20,-3),(15,-3),(37,12),(15,30),(-18,30)],GOLD)
            for x in (-17,1,18):
                line([(x,0),(x,27)],INK,5)
            dot(-37,13,9,INK)
            line([(-39,6),(-51,-6)],INK,3)
        else:
            for s,color in ((-1,CORAL),(1,GOLD)):
                dot(s*27,-22,24,color)
                dot(s*22,21,17,color)
                dot(s*28,-24,7,WHITE)
            line([(0,-35),(0,32)],INK,6)
            for s in (-1,1):
                line([(0,-30),(s*11,-50)],INK,3)
    elif name in {'wild-bear','long-ear-dog','donkey-head','deer-head','goat-head','cat-window'}:
        if name == 'cat-window':
            box(-62,-57,62,50,'#d9e6e3',5)
            line([(0,-53),(0,45)],BLUE,4)
            line([(-58,48),(58,48)],TAN,8)
            box(-31,20,38,43,'#ad8069',11)
            dot(-25,13,16,TAN)
            poly([(-38,0),(-36,-15),(-26,-2)],TAN)
            poly([(-24,-2),(-13,-12),(-11,3)],TAN)
            line([(29,30),(50,24),(46,6)],TEAL,5)
        else:
            fill = {'wild-bear':'#9c735b','long-ear-dog':'#d9aa77','donkey-head':'#9faeb6',
                    'deer-head':'#b97e5d','goat-head':'#d8d3c0'}[name]
            if name == 'wild-bear':
                for x in (-28,28):
                    dot(x,-31,16,fill)
            elif name in {'long-ear-dog','donkey-head'}:
                for x in (-21,20):
                    box(x-10,-62 if name=='donkey-head' else -29,x+9,-12 if name=='donkey-head' else 28,
                        fill,7)
            else:
                for s in (-1,1):
                    line([(s*17,-23),(s*25,-43),(s*29,-57)],TAN,6)
                    if name=='deer-head':
                        line([(s*24,-41),(s*44,-49)],TAN,5)
                    poly([(s*23,-17),(s*50,-39),(s*43,-7)],fill)
            dot(0,-3,30,fill)
            box(-19,13,19,38,'#e2c39d',8)
            for x in (-12,12):
                dot(x,-8,2.7,INK)
            dot(0,21,4,INK)
    elif name in {'bookshelf-cue','box-open','train-bunk','curtain-panel'}:
        if name == 'box-open':
            poly([(-57,5),(-31,-23),(45,-23),(59,6),(48,42),(-45,42)],TAN)
            poly([(-58,3),(-32,-23),(46,-23),(59,5)],'#a28770')
            line([(-54,6),(54,6)],width=4)
        elif name == 'curtain-panel':
            poly([(-48,-55),(44,-55),(26,3),(44,53),(-48,53)],CORAL)
            for x in (-34,-18,-2,14):
                line([(x,-46),(x-7,8),(x,42)],'#d9977f',4)
        elif name == 'train-bunk':
            box(-69,-54,70,56,'#c2dcd8',9)
            for y in (-20,27):
                box(-52,y,42,y+14,BLUE,4)
                box(-49,y-11,-22,y+3,WHITE,4)
            line([(48,-36),(48,45)],width=4)
            for y in (-21,0,21,39):
                line([(43,y),(55,y)],width=3)
        else:
            box(-60,-56,59,50,TAN,5)
            for y in (-46,3):
                for x,color in ((-49,TEAL),(-29,GOLD),(-6,VIOLET),(16,CORAL),(37,BLUE)):
                    box(x,y,x+14,y+36,color,2)
                line([(-54,y+39),(52,y+39)],width=4)
    elif name in {'loose-beads','strung-beads','scattered-petals','honey-cell','grape-cluster'}:
        if name == 'honey-cell':
            for x,y in ((-25,-29),(23,-29),(-48,10),(0,10),(48,10),(-25,48),(23,48)):
                poly([(x+22*cos(pi*(j+.5)/3),y+22*sin(pi*(j+.5)/3)) for j in range(6)],GOLD)
        elif name == 'grape-cluster':
            for x,y in ((-21,-21),(0,-23),(21,-18),(-12,1),(12,4),(0,28)):
                dot(x,y,12,VIOLET)
            line([(0,-28),(1,-50),(26,-50)],TEAL,4)
        elif name == 'scattered-petals':
            for x,y in ((-47,-12),(-33,23),(6,-23),(29,27),(48,4)):
                poly([(x-12,y),(x+3,y-7),(x+12,y-1),(x+1,y+8)],'#e494a6')
        else:
            if name == 'strung-beads':
                line([(-68,2),(-40,18),(-12,28),(17,25),(46,12),(67,-4)],TEAL,4)
            points = ((-41,18),(-14,28),(14,26),(40,16)) if name=='strung-beads' else ((-39,-18),(-12,26),(10,-9),(44,15))
            for (x,y),color in zip(points,(BLUE,CORAL,GOLD,GREEN),strict=True):
                dot(x,y,11,color)
                dot(x,y,3,WHITE)
    elif name in {'inside-brackets','one-blank-line','one-language-card','two-language-cards','every-other-year',
                  'folded-brochure','parts-of-total'}:
        if name=='inside-brackets':
            line([(-32,-42),(-49,-42),(-49,41),(-32,41)],TEAL,5)
            line([(32,-42),(49,-42),(49,41),(32,41)],TEAL,5)
            box(-15,-14,15,15,GOLD,3)
        elif name=='one-blank-line':
            box(-51,-54,52,53,WHITE,5)
            for y in (-8,11,31):
                line([(-39,y),(39,y)],BLUE,3)
            line([(-38,-33),(-10,-33)],CORAL,5)
        elif name in {'one-language-card','two-language-cards'}:
            positions = ((0,False),) if name=='one-language-card' else ((-37,False),(37,True))
            for x,vertical in positions:
                box(x-28,-35,x+28,37,WHITE,4)
                dot(x,-14,7,GOLD)
                for j in range(3):
                    if vertical:
                        line([(x-14+j*13,-1),(x-14+j*13,26)],CORAL,3)
                    else:
                        line([(x-16,2+j*11),(x+16,2+j*11)],TEAL,3)
        elif name=='every-other-year':
            line([(-57,11),(57,11)],TEAL,4)
            for index,x in enumerate((-57,-27,0,27,57)):
                box(x-10,-35,x+10,-13,WHITE,2)
                dot(x,11,7,GOLD if index%2==0 else '#d4e1dd')
        elif name=='folded-brochure':
            poly([(-64,-28),(-27,-48),(19,-27),(62,-47),(63,38),(20,55),(-25,36),(-63,53)],WHITE)
            line([(-27,-47),(-25,36)],TEAL,4)
            line([(19,-27),(20,55)],TEAL,4)
            poly([(-56,19),(-46,-11),(-33,8),(-34,22)],GREEN)
            dot(41,-14,10,GOLD)
            for y in (-6,13,34):
                line([(-16,y),(10,y+9)],BLUE,3)
        else:
            box(-60,-24,61,-6,BLUE,2)
            x = -60
            for w,color in ((35,GOLD),(45,CORAL),(31,GREEN)):
                box(x,19,x+w,37,color,2)
                x += w+5
    elif name in {'lungs-outline','branching-airways','inflamed-airway'}:
        if name == 'inflamed-airway':
            box(-64,-42,64,43,'#d99e91',14)
            box(-62,-10,62,12,WHITE,5)
            for x in (-40,-15,11,34):
                dot(x,-15,5,CORAL)
                dot(x+7,16,4,CORAL)
        else:
            for s in (-1,1):
                poly([(s*7,-18),(s*26,-42),(s*46,-36),(s*58,-6),(s*57,34),
                      (s*34,48),(s*11,36)],'#e6b4a6')
            if name == 'branching-airways':
                line([(0,-53),(0,-13)],TEAL,8)
                for s in (-1,1):
                    line([(0,-13),(s*29,9),(s*41,28)],TEAL,6)
                    line([(s*29,9),(s*42,-7)],TEAL,4)
                    line([(s*35,19),(s*17,29)],TEAL,4)
    elif name in {'radio-screen','radio-blip','glowing-water'}:
        box(-62,-49,63,49,'#34565f',9)
        if name == 'glowing-water':
            for x,y,r in ((-45,18,5),(-34,3,4),(-16,30,5),(-11,-4,6),(11,8,4),(22,27,5),(39,3,3),(48,27,4)):
                dot(x,y,r,'#a7e4e8')
            line([(-57,-12),(-29,-8),(7,-12),(31,-10),(59,-16)],BLUE,3)
        else:
            for r in (37,26,14):
                dot(0,0,r,'#a7c9c2')
            line([(-43,0),(43,0)],TEAL,3)
            line([(0,-43),(0,43)],TEAL,3)
            if name=='radio-blip':
                dot(26,-17,7,GOLD)
    elif name in {'balanced-evidence','tipped-judgement'}:
        angled = name == 'tipped-judgement'
        line([(-14,43),(14,43)],TEAL,8)
        line([(0,39),(0,-19)],TEAL,6)
        line([(-52,-12 if angled else -25),(53,-38 if angled else -25)],TAN,5)
        for x,y in ((-44,18 if angled else 5),(45,-11 if angled else 5)):
            line([(x,y-29),(x,y)],INK,3)
            poly([(x-19,y),(x+19,y),(x+12,y+12),(x-10,y+12)],GOLD)
            box(x-7,y-17,x+7,y-1,BLUE,2)
    elif name in {'raw-brick','gold-bar','metal-joined','stone-bust','statue-on-base','boulder-cue','lone-table-rock'}:
        if name in {'raw-brick','gold-bar'}:
            fill = GOLD if name=='gold-bar' else CORAL
            poly([(-55,1),(-30,-27),(56,-27),(66,1),(40,26),(-56,26)],fill)
            line([(-55,1),(66,1)],WHITE,3)
            if name=='raw-brick':
                for x in (-13,12,37):
                    dot(x,-14,4,'#8d5b4b')
        elif name == 'metal-joined':
            box(-64,-27,-6,26,'#a0b6bc',5)
            box(7,-27,65,26,'#a0b6bc',5)
            box(-6,-25,7,24,GOLD,2)
            line([(-43,-13),(-15,-13)],WHITE,3)
            line([(18,-13),(46,-13)],WHITE,3)
        elif name in {'stone-bust','statue-on-base'}:
            dot(0,-20,23,'#b7c7c4')
            poly([(-35,23),(-23,10),(-9,3),(10,3),(26,12),(35,23)],'#a2b8b6')
            box(-27,26,27,40,TAN,3)
            if name=='statue-on-base':
                box(-46,39,47,56,TEAL,4)
        else:
            poly([(-63,37),(-39,-10),(-26,-40),(25,-41),(38,-11),(62,39)],TAN)
            line([(-39,-10),(-2,-8),(45,4)],'#966a54',4)
            line([(-52,18),(-18,19),(47,28)],'#966a54',4)
    elif name in {'rod-cue','scoop-cue','snifter','soap-cue','ordinary-hat','bowler-hat','ornament-cue',
                  'award-medal','brand-mark','candle-cue','charcoal-brazier','discarded-filter'}:
        if name in {'rod-cue','scoop-cue'}:
            line([(-43,33),(45,-37)],TAN,7)
            if name=='scoop-cue':
                dot(42,-31,15,BLUE)
        elif name == 'snifter':
            poly([(-34,-37),(34,-37),(37,-5),(29,19),(-29,19),(-37,-5)],WHITE)
            poly([(-36,-7),(36,-7),(29,16),(-29,16)],'#d38a62')
            line([(0,20),(0,44)],INK,4)
            line([(-24,44),(24,44)],INK,4)
        elif name == 'soap-cue':
            box(-54,-21,52,31,'#dcabbd',13)
            for x,y,r in ((-40,-36,10),(5,-41,12),(37,-32,7)):
                dot(x,y,r,'#bedee4')
        elif name in {'ordinary-hat','bowler-hat'}:
            if name == 'bowler-hat':
                dot(0,-12,41,'#57677c')
            else:
                box(-29,-42,29,14,TAN,6)
            box(-61,13,61,28,INK,6)
            line([(-34,5),(34,5)],GOLD,4)
        elif name == 'ornament-cue':
            line([(0,-51),(0,-24)],TEAL,4)
            dot(0,10,31,CORAL)
            line([(-17,6),(-10,-9)],WHITE,4)
        elif name == 'award-medal':
            poly([(-32,-46),(-8,-46),(1,-12),(-18,-5)],BLUE)
            poly([(10,-46),(35,-46),(17,-7),(1,-12)],CORAL)
            dot(0,18,25,GOLD)
            dot(0,18,14,'#fae099')
        elif name == 'brand-mark':
            poly([(-18,0),(0,-21),(19,0),(0,21)],GREEN)
        elif name == 'candle-cue':
            box(-20,-8,19,50,GOLD,8)
            line([(0,-8),(0,-19)],width=4)
            poly([(0,-54),(12,-32),(8,-21),(-9,-21),(-12,-33)],CORAL)
        elif name == 'charcoal-brazier':
            poly([(-59,-5),(59,-5),(38,37),(-34,37)],'#788f99')
            for x in (-31,1,33):
                dot(x,-10,13,CORAL)
                line([(x-6,-27),(x+3,-41),(x-3,-54)],GOLD,4)
            for x in (-25,27):
                line([(x,37),(x,52)],width=4)
        else:
            box(-36,-12,27,11,TAN,5)
            box(20,-12,41,11,'#81979c',4)
            for x,y in ((45,16),(52,24),(33,25)):
                dot(x,y,3,INK)
    elif name in {'red-drop','purple-bruise','salt-grains','cookie-tray','pale-shirt','visible-strokes',
                  'bouquet-wrap'}:
        if name=='red-drop':
            poly([(0,-40),(-22,-4),(-20,14),(-6,27),(12,22),(22,8),(20,-3)],CORAL)
        elif name == 'purple-bruise':
            box(-57,-26,59,23,'#e6b189',20)
            dot(-7,1,16,VIOLET)
            dot(9,-4,8,'#aa7fa5')
        elif name == 'salt-grains':
            for x,y in ((-27,9),(-5,-18),(4,14),(23,-7),(27,21)):
                poly([(x-7,y-6),(x+7,y-8),(x+8,y+7),(x-7,y+7)],WHITE)
        elif name == 'cookie-tray':
            box(-62,-24,62,26,'#91a8ab',6)
            for x in (-41,-13,14,43):
                dot(x,1,10,GOLD)
                dot(x+1,-1,2,TAN)
        elif name == 'pale-shirt':
            poly([(-35,-31),(-18,-37),(0,-24),(18,-37),(34,-31),(53,-10),(37,7),(27,2),
                  (27,39),(-26,39),(-26,2),(-37,7),(-52,-10)],WHITE)
        elif name=='visible-strokes':
            for x,y,color in ((-36,21,CORAL),(-5,4,BLUE),(25,-13,GOLD)):
                line([(x-23,y+21),(x-5,y+6),(x+16,y-7),(x+26,y-20)],color,12)
                line([(x-20,y+9),(x+15,y-16)],color,3)
        else:
            poly([(-46,-23),(44,-21),(6,52),(-4,51)],'#e9cda9')
            line([(-18,30),(25,30)],CORAL,6)
    elif name == 'bare-foot':
        poly([(-22,-41),(6,-44),(7,-7),(24,11),(49,15),(54,26),(46,35),(-32,35),(-31,8)],'#e0ad82')
        for x,y in ((27,8),(37,8),(46,12),(52,16)):
            dot(x,y,7,'#e0ad82')
    elif name == 'lyre-cue':
        poly([(-51,-35),(-31,-39),(-26,-7),(-15,21),(15,21),(26,-7),(31,-39),(51,-35),
              (44,-1),(33,24),(17,44),(-17,44),(-33,25),(-44,0)],TAN)
        line([(-42,-33),(45,-33)],INK,5)
        for x in (-16,-5,6,17):
            line([(x,-31),(x,30)],TEAL,3)
    elif name == 'late-morning-clock':
        dot(0,0,44,WHITE)
        for x,y in ((0,-35),(35,0),(0,35),(-35,0)):
            dot(x,y,2.5,TEAL)
        line([(0,0),(-14,-23)],INK,5)
        line([(0,0),(0,33)],CORAL,4)
    elif name in {'river-current','isolated-backwater'}:
        box(-68,-58,67,57,'#d7e4ce',5)
        if name == 'river-current':
            poly([(-67,-31),(-20,-49),(25,-23),(68,-22),(68,29),(29,18),(-17,-6),(-68,21)],BLUE)
            line([(-54,-1),(-21,-24),(24,-7),(49,3)],WHITE,4)
            line([(43,-8),(52,3),(37,8)],WHITE,3)
        else:
            poly([(-45,-1),(-32,-32),(-3,-37),(36,-20),(45,3),(30,25),
                  (-9,32),(-44,20)],BLUE)
            for x,y in ((-54,-35),(55,21),(-17,44)):
                line([(x,y),(x+3,y-12)],GREEN,4)
    elif name == 'cargo-barge':
        line([(-67,43),(69,43)],BLUE,4)
        poly([(-64,16),(65,16),(48,40),(-52,40)],TEAL)
        for x,y in ((-49,-11),(-21,-11),(8,-11),(37,-10),(-21,-35),(8,-35)):
            box(x,y,x+24,y+23,TAN,2)
            line([(x+4,y+5),(x+19,y+17)],'#9d6d56',2)
    elif name in {'water-in-streets','single-storey-home'}:
        positions = ((-60,0),(11,0)) if name=='water-in-streets' else ((-64,55),)
        for x,span in positions:
            width=50+span
            poly([(x,-15),(x+width*.5,-42),(x+width,-15),(x+width,30),(x,30)],TAN)
            box(x+width*.42,-6,x+width*.6,30,TEAL,1)
            box(x+7,-5,x+17,7,WHITE,1)
        if name=='water-in-streets':
            poly([(-70,16),(-49,11),(-26,18),(-2,11),(23,16),(41,11),(68,17),(68,55),(-70,55)],BLUE)
            line([(-62,35),(-29,33),(-5,38),(27,33),(55,37)],WHITE,3)
    elif name in {'back-flip','lit-from-behind','street-block','caged-bird','buddhist-temple','wheel-brake',
                  'bulbous-outline','hook-with-worm','reed-bank','hive-box'}:
        if name == 'back-flip':
            for x,y,r in ((-47,11,10),(10,-33,10),(51,14,10)):
                dot(x,y,r,TAN)
            line([(-47,24),(-49,44),(-60,55)],TEAL,6)
            line([(11,-21),(24,-3),(35,-15)],TEAL,6)
            line([(51,25),(47,44),(56,50)],TEAL,6)
            line([(-41,-12),(-26,-44),(-3,-54),(25,-51),(48,-24)],CORAL,4)
            line([(37,-27),(48,-24),(47,-35)],CORAL,4)
        elif name == 'lit-from-behind':
            dot(-11,-1,44,GOLD)
            dot(15,-16,27,INK)
            box(-18,11,51,53,INK,15)
            for x,y in ((-56,-33),(-59,14),(-39,42),(-35,-44)):
                line([(x,y),(x-13,y-3)],CORAL,3)
        elif name == 'street-block':
            box(-66,-59,65,57,'#b9cecc',8)
            box(-53,-46,52,43,TAN,5)
            for x in (-39,-10,18):
                for y in (-33,4):
                    box(x,y,x+22,y+24,TEAL,3)
        elif name == 'caged-bird':
            box(-59,-52,59,54,'#d7e6e2',20)
            for x in (-42,-23,0,23,42):
                line([(x,-44),(x,47)],'#819a97',3)
            line([(-37,21),(38,21)],TEAL,4)
            dot(-1,3,15,GOLD)
            dot(11,-11,10,GOLD)
            poly([(17,-12),(32,-5),(18,0)],CORAL)
        elif name == 'buddhist-temple':
            for y,w in ((-45,42),(-18,56)):
                poly([(-w,y+18),(0,y-10),(w,y+18)],TEAL)
            box(-38,1,38,51,TAN,2)
            dot(0,14,9,GOLD)
            poly([(-17,39),(-9,24),(11,24),(17,39)],GOLD)
        elif name == 'wheel-brake':
            dot(0,0,51,INK)
            dot(0,0,36,BLUE)
            dot(0,0,12,WHITE)
            for s in (-1,1):
                box(s*24-7,-28,s*24+7,2,CORAL,4)
                line([(s*50,-19),(s*35,-19)],GOLD,4)
        elif name == 'bulbous-outline':
            box(-11,-44,12,5,TEAL,5)
            dot(0,16,31,TEAL)
        elif name == 'hook-with-worm':
            line([(13,-60),(13,28),(4,41),(-11,40),(-23,28),(-23,13),(-15,19)],INK,5)
            line([(-48,-23),(-31,-20),(-27,1),(-3,6),(19,11),(28,32),(46,34)],CORAL,10)
        elif name == 'reed-bank':
            line([(-65,41),(60,41)],BLUE,4)
            for x,y in ((-40,-21),(-14,-44),(14,-28),(37,-48)):
                line([(x,41),(x,y)],GREEN,5)
                box(x-6,y-11,x+6,y+13,TAN,6)
                line([(x,22),(x-14,6)],TEAL,4)
        else:
            box(-60,-24,60,42,TAN,6)
            for y in (-17,4,25):
                line([(-53,y),(53,y)],TEAL,3)
            box(-22,23,22,36,INK,4)
    else:
        return False
    return True
