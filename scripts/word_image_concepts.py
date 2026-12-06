"""Small illustrated objects that can also be arranged as a visual sequence."""

from math import cos, pi, sin

from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE,
    arrow, curve, person, scenery, star,
)


def place_cues(parts):
    names = parts.split()
    slots = {
        1: ((0, 9, 1.0),),
        2: ((-34, 6, .67), (33, 19, .65)),
        3: ((-36, 8, .59), (35, 22, .57), (6, -31, .46)),
    }[len(names)]
    return tuple((name, *slot) for name, slot in zip(names, slots, strict=True))


def motif(art, name, x, y, scale):
    def point(px, py):
        return x + px * scale, y + py * scale

    def box(bounds):
        x1, y1 = point(*bounds[:2])
        x2, y2 = point(*bounds[2:])
        return x1, y1, x2, y2

    def ellipse(bounds, color, width=3):
        art.ellipse(box(bounds), color, INK, width)

    def rect(bounds, color, radius=5):
        art.rect(box(bounds), color, INK, 3, radius=radius)

    def line(points, color=INK, width=5):
        art.line([point(*p) for p in points], color, width)

    def poly(points, color):
        art.polygon([point(*p) for p in points], color, INK, 4)

    if name in {'seed', 'sprout', 'plant', 'flower', 'tree', 'stump', 'forest', 'leaf', 'wheat'}:
        def leaf(px, py, dx, dy, color=GREEN):
            poly(curve([(px, py), (px+dx*.1, py+dy*.9), (px+dx*.6, py+dy*1.2), (px+dx, py+dy),
                        (px+dx*.8, py+dy*.2), (px+dx*.25, py-dy*.2), (px, py)]), color)
        if name == 'seed':
            leaf(-32, 26, 65, -51, TAN)
            line([(-19, 21), (17, -12)], '#916f4e', 3)
        elif name in {'sprout', 'plant', 'flower', 'wheat'}:
            rect((-42, 47, 42, 60), TAN, 4)
            line([(0, 49), (0, -25)], TEAL, 6)
            if name == 'wheat':
                line([(0, -23), (0, -53)], TAN, 5)
                for direction in (-1, 1):
                    for dy in (-46, -27, -8):
                        leaf(0, dy, 23*direction, -19, GOLD)
            elif name == 'flower':
                for angle in (j * pi/3 for j in range(6)):
                    a, b = 18*cos(angle), -32+18*sin(angle)
                    ellipse((a-12, b-12, a+12, b+12), CORAL, 2)
                ellipse((-12, -44, 12, -20), GOLD, 2)
                leaf(0, 19, -34, -18)
                leaf(0, 28, 33, -21)
            else:
                leaf(0, -15, -31, -25)
                leaf(0, -14, 37, -32)
                if name == 'plant':
                    leaf(0, 24, -39, -20)
                    leaf(0, 25, 46, -27)
        elif name in {'tree', 'stump', 'forest'}:
            positions = [(0, 1.0)] if name != 'forest' else [(-44, .63), (45, .71), (0, 1)]
            for pos, m in positions:
                poly([(pos-9*m, 57), (pos-7*m, -1), (pos+8*m, -2), (pos+11*m, 57)], TAN)
                if name != 'stump':
                    poly([(pos, -68*m), (pos+48*m, 29*m), (pos-48*m, 29*m)], GREEN)
                else:
                    ellipse((pos-20, -9, pos+20, 7), '#d7b88a')
        else:
            leaf(-36, 47, 74, -96)
            line([(-26, 32), (24, -30)], TEAL, 5)
    elif name in {'drop', 'water', 'steam', 'cloud', 'rain', 'snow', 'hail', 'ice', 'flame', 'extinguished', 'smoke', 'wind',
                  'sun', 'storm', 'snow-storm', 'spark', 'splash', 'rust', 'metal'}:
        if name == 'drop':
            poly(curve([(0, -59), (-13, -25), (-44, 2), (-37, 27),
                        (-29, 62), (31, 61), (37, 27), (44, 4), (13, -25), (0, -59)]), BLUE)
            line([(-19, 19), (-16, 35)], WHITE, 4)
        elif name in {'water', 'steam', 'rust', 'metal'}:
            if name == 'water':
                ellipse((-62, 6, 61, 46), BLUE)
                for i in (-12, 3, 18):
                    line([(-38, 27+i*.5), (37, 27+i*.5)], '#d4ebe2', 3)
            elif name == 'steam':
                for px in (-32, 0, 32):
                    line(curve([(px, 51), (px+23, 21), (px-20, 1), (px, -40)]), BLUE, 7)
            else:
                rect((-58, -40, 58, 41), '#9eb4b9')
                line([(-45, -22), (44, -22)], WHITE, 4)
                if name == 'rust':
                    for px, py, r in [(-28, -12, 15), (24, 17, 19), (-7, 29, 10), (40, -24, 10)]:
                        ellipse((px-r, py-r, px+r, py+r), '#b17554', 2)
        elif name in {'cloud', 'rain', 'snow', 'hail', 'smoke', 'storm', 'snow-storm'}:
            color = WHITE if name not in {'smoke', 'storm', 'snow-storm'} else '#8d9ca4'
            for a, b, r in [(-37, -9, 21), (-11, -22, 28), (24, -14, 24), (42, -1, 20)]:
                ellipse((a-r, b-r, a+r, b+r), color, 3)
            rect((-51, -8, 53, 21), color, 10)
            if name in {'rain', 'hail', 'snow', 'snow-storm'}:
                drops = [(-36, 40), (3, 49), (39, 38)]
                if name == 'snow-storm':
                    drops += [(-52, 56), (27, 64), (56, 57)]
                for a, b in drops:
                    if name == 'rain':
                        line([(a+4, b-9), (a-4, b+10)], BLUE, 5)
                    elif name == 'hail':
                        ellipse((a-7, b-7, a+7, b+7), '#c2dbe1', 2)
                    else:
                        for theta in (0, pi/3, 2*pi/3):
                            dx, dy = 8*cos(theta), 8*sin(theta)
                            line([(a-dx, b-dy), (a+dx, b+dy)], BLUE, 3)
                if name == 'snow-storm':
                    for dx, dy in [(67, 15), (77, 36), (72, 58)]:
                        line([(dx-17, dy+6), (dx, dy)], '#88b4bd', 3)
            elif name == 'storm':
                poly([(4, 19), (-17, 43), (1, 41), (-4, 66), (29, 34), (12, 37), (21, 20)], GOLD)
        elif name == 'ice':
            poly([(-46, -25), (-21, -45), (46, -39), (29, -15), (29, 48), (-46, 43)], '#a8d6df')
            poly([(29, -15), (46, -39), (46, 25), (29, 48)], BLUE)
            line([(-46, -25), (29, -15)], INK, 3)
            line([(-39, -13), (-39, 33), (13, 35)], WHITE, 4)
        elif name == 'flame':
            poly(curve([(0, -63), (24, -31), (55, -16), (43, 21),
                        (34, 68), (-36, 66), (-42, 24), (-51, -5), (-18, -23), (0, -63)]), CORAL)
            poly(curve([(2, -13), (26, 10), (26, 32), (13, 45),
                        (-14, 57), (-27, 37), (-17, 17), (-12, 6), (-3, -4), (2, -13)]), GOLD)
        elif name == 'extinguished':
            rect((-22, -2, 22, 52), WHITE, 7)
            line([(0, 1), (0, -12)], INK, 4)
            line(curve([(0, -15), (-20, -29), (18, -39), (10, -60)]), '#899da1', 4)
        elif name == 'wind':
            for dy in (-28, -1, 26):
                line(curve([(-56, dy), (-5, dy-15), (33, dy+17), (55, dy-6)]), BLUE, 5)
        elif name == 'sun':
            for i in range(8):
                a = i * pi/4
                line([(45*cos(a), 45*sin(a)), (61*cos(a), 61*sin(a))], GOLD, 5)
            ellipse((-35, -35, 35, 35), GOLD)
        elif name == 'spark':
            star(art, x, y, 47*scale, GOLD)
        else:
            for i in range(7):
                a = (pi*i/6)
                r = 48
                line([(28*cos(a), -28*sin(a)), (r*cos(a), -r*sin(a))], BLUE, 6)
            ellipse((-55, 13, 54, 46), BLUE)
    elif name in {'coin', 'coins', 'jar', 'price', 'receipt', 'wallet', 'empty-wallet', 'calendar', 'clock', 'mail',
                  'document', 'chart', 'list', 'empty-list', 'folder', 'archive', 'tag', 'star'}:
        if name in {'coin', 'coins'}:
            positions = [(0, 0)] if name == 'coin' else [(-26, 24), (3, 17), (29, 8), (-15, -15), (14, -28)]
            for a, b in positions:
                ellipse((a-26, b-25, a+26, b+25), GOLD)
                ellipse((a-16, b-15, a+16, b+15), '#ffe6a0', 2)
        elif name == 'jar':
            rect((-44, -39, 44, 58), '#c7e3e0', 12)
            rect((-49, -56, 49, -35), TEAL, 5)
            for a, b in [(-18, 23), (12, 22), (4, 36)]:
                ellipse((a-13, b-13, a+13, b+13), GOLD, 2)
        elif name in {'price', 'tag'}:
            poly([(-49, -42), (26, -42), (56, -10), (56, 41), (-49, 41)], '#f6d68e')
            ellipse((29, -20, 43, -6), WHITE, 2)
            line([(36, -14), (59, -37), (70, -33)], TEAL, 4)
            if name == 'price':
                ellipse((-38, -24, 15, 29), GOLD, 2)
        elif name == 'wallet':
            rect((-57, -37, 56, 38), '#ae7d5b', 10)
            rect((2, -12, 62, 17), TAN, 7)
            ellipse((36, -5, 49, 8), GOLD, 2)
        elif name == 'empty-wallet':
            poly([(-56, -42), (0, -21), (56, -40), (56, 35), (0, 54), (-56, 34)], TAN)
            line([(0, -20), (0, 49)], '#815c46', 5)
            poly([(-49, -11), (-13, 2), (-13, 32), (-49, 21)], '#e7c1a0')
            poly([(12, 2), (49, -10), (49, 23), (12, 35)], '#e7c1a0')
        elif name == 'calendar':
            rect((-52, -49, 52, 57), WHITE, 11)
            rect((-51, -48, 51, -20), CORAL, 8)
            for dy in (-4, 15, 35):
                for dx in (-33, -11, 11, 33):
                    ellipse((dx-4, dy-4, dx+4, dy+4), TEAL, 1)
        elif name == 'clock':
            ellipse((-51, -51, 51, 51), WHITE)
            line([(0, -33), (0, 0), (25, 16)], TEAL, 7)
        elif name == 'mail':
            rect((-62, -37, 62, 40), WHITE, 7)
            poly([(-59, -34), (0, 15), (59, -34)], '#f6d68e')
        elif name in {'folder', 'archive'}:
            poly([(-60, -37), (-21, -37), (-9, -50), (51, -50), (55, 42), (-60, 42)], TAN)
            if name == 'archive':
                rect((-46, -22, 44, 12), WHITE)
                line([(-26, -5), (29, -5)], BLUE, 3)
        elif name == 'star':
            star(art, x, y, 50*scale)
        else:
            rect((-43, -57, 43, 58), WHITE, 7)
            if name in {'receipt', 'document', 'list'}:
                for dy, width in [(-31, 41), (-13, 52), (8, 36), (29, 40)]:
                    line([(-26, dy), (-26+width, dy)], TEAL, 3)
                    if name == 'list':
                        ellipse((-34, dy-2, -30, dy+2), CORAL, 1)
                if name == 'receipt':
                    rect((-30, 33, 30, 46), GOLD, 4)
            elif name == 'chart':
                for i, dy in enumerate((10, -26, -9)):
                    rect((-28+i*21, dy, -13+i*21, 37), [BLUE, GREEN, CORAL][i], 3)
    elif name in {'lock', 'unlock', 'shield', 'broken-shield', 'fence', 'gap', 'network', 'broken-link',
                  'gears', 'gear', 'tool', 'measure', 'hard', 'soft', 'fragment', 'whole', 'cream',
                  'thread', 'needle', 'target', 'miss', 'lens', 'battery', 'drained-battery',
                  'loose-particles', 'cluster'}:
        if name in {'lock', 'unlock'}:
            end = 15 if name == 'lock' else -27
            line(curve([(-28, 13), (-28, -65), (27, -67), (27, end)]), INK, 10)
            rect((-44, 4, 43, 58), GOLD, 9)
            ellipse((-7, 18, 7, 33), INK, 2)
            line([(0, 29), (0, 45)], INK, 4)
        elif name in {'shield', 'broken-shield'}:
            poly([(-52, -39), (0, -58), (53, -39), (47, 20), (0, 61), (-46, 20)], TEAL)
            if name == 'broken-shield':
                line([(-6, -27), (12, -3), (-6, 15), (13, 37)], GOLD, 7)
            else:
                line([(-24, -1), (-8, 16), (27, -21)], WHITE, 8)
        elif name in {'fence', 'gap'}:
            line([(-64, 0), (62, 0)], TAN, 11)
            for px in (-50, -25, 0, 25, 50):
                if px == 0 and name == 'gap':
                    continue
                poly([(px-7, 47), (px-7, -34), (px, -45), (px+7, -34), (px+7, 47)], TAN)
        elif name in {'network', 'broken-link'}:
            points = [(-45, -30), (49, -34), (-49, 37), (46, 42), (1, 0)]
            for i, p in enumerate(points[:-1]):
                if i == 3 and name == 'broken-link':
                    line([(1, 0), (14, 12)], TEAL, 6)
                    line([(33, 30), p], CORAL, 6)
                else:
                    line([p, points[-1]], TEAL, 6)
            for px, py in points:
                ellipse((px-11, py-11, px+11, py+11), BLUE, 2)
        elif name in {'gears', 'gear', 'tool', 'measure'}:
            if name == 'tool':
                line([(-47, 39), (30, -39)], INK, 15)
                line([(-47, 39), (30, -39)], BLUE, 9)
                poly([(15, -26), (20, -47), (36, -58), (33, -39), (48, -35), (56, -49), (55, -25)], BLUE)
            elif name == 'measure':
                rect((-65, -25, 65, 25), GOLD, 4)
                for i in range(9):
                    a = -52 + i*13
                    line([(a, -23), (a, -7 if i % 2 else 2)], INK, 3)
            else:
                positions = [(0, 0, 1)] if name == 'gear' else [(-30, 18, .67), (33, -23, .7)]
                for a, b, r in positions:
                    teeth = []
                    for i in range(48):
                        theta = i*pi/24
                        d = (50 if i % 6 in (1, 2, 3) else 41) * r
                        teeth.append((a+d*cos(theta), b+d*sin(theta)))
                    poly(teeth, BLUE)
                    ellipse((a-16*r, b-16*r, a+16*r, b+16*r), WHITE, 2)
        elif name in {'hard', 'soft', 'fragment', 'whole', 'cream'}:
            if name == 'fragment':
                poly([(-61, -30), (-12, -38), (-33, -3), (-9, 31), (-56, 41)], TAN)
                poly([(7, -36), (55, -25), (60, 36), (14, 35), (25, -1), (-3, -12)], TAN)
            elif name == 'soft':
                rect((-62, -32, 62, 43), '#e7af9d', 24)
                line([(-39, -4), (-35, 1)], WHITE, 4)
                line([(36, -4), (35, 1)], WHITE, 4)
            elif name == 'cream':
                ellipse((-60, 5, 60, 52), '#f3dbb8')
                poly(curve([(-29, 10), (-20, -23), (20, -10), (14, -43),
                            (31, -37), (35, -14), (36, 10)]), WHITE)
            else:
                rect((-60, -39, 60, 40), '#a3b8aa' if name == 'hard' else TAN)
        elif name in {'thread', 'needle'}:
            if name == 'thread':
                rect((-29, -44, 29, 46), CORAL, 7)
                rect((-39, -50, 39, -39), TAN)
                rect((-40, 38, 40, 50), TAN)
                for dy in (-28, -15, -2, 11, 24):
                    line([(-25, dy), (25, dy)], '#ecb4a5', 3)
            else:
                poly([(-59, 40), (40, -49), (54, -35)], '#bcd3d5')
                ellipse((35, -42, 45, -32), WHITE, 2)
        elif name in {'target', 'miss', 'lens'}:
            ellipse((-48, -51, 48, 45), '#a8cfce' if name == 'lens' else CORAL)
            if name == 'lens':
                line([(32, 32), (63, 65)], INK, 10)
                line([(-32, -18), (-21, -35)], WHITE, 6)
            else:
                ellipse((-31, -34, 31, 28), WHITE, 2)
                ellipse((-14, -17, 14, 11), CORAL, 2)
                line([(1 if name == 'target' else 44, -3 if name == 'target' else -42),
                      (65, -60)], TEAL, 7)
        elif name in {'loose-particles', 'cluster'}:
            coords = [(-43, -34), (45, -29), (-41, 32), (41, 38), (1, 0)]
            if name == 'cluster':
                coords = [(-13, -15), (12, -17), (-19, 11), (22, 11), (3, 18)]
            for px, py in coords:
                ellipse((px-11, py-11, px+11, py+11), BLUE, 2)
        else:
            rect((-55, -27, 48, 28), WHITE, 6)
            rect((48, -11, 59, 9), INK, 3)
            if name == 'battery':
                rect((-46, -19, 34, 20), GREEN, 3)
            else:
                rect((-47, -18, -33, 19), CORAL, 3)
    elif name in {'person', 'group', 'eye', 'blindfold', 'heart', 'speech', 'question', 'handshake',
                  'loud', 'silent', 'check', 'reject', 'parachute', 'mountain', 'crown', 'mask'}:
        if name in {'person', 'group'}:
            people = [(0, 0)] if name == 'person' else [(-40, 11), (40, 11), (0, -11)]
            radius = 22 if name == 'person' else 14
            for px, py in people:
                ellipse((px-radius, py-radius*2, px+radius, py), TAN, 3)
                rect((px-radius*1.3, py, px+radius*1.3, py+radius*1.8), BLUE, 10)
        elif name in {'eye', 'blindfold'}:
            poly(curve([(-62, 0), (-34, -47), (28, -47), (62, 0), (27, 41), (-28, 42), (-62, 0)]), WHITE)
            ellipse((-17, -19, 17, 17), TEAL)
            if name == 'blindfold':
                rect((-62, -14, 62, 15), INK, 5)
        elif name == 'heart':
            poly(curve([(0, -17), (-36, -63), (-66, -25), (-49, 5),
                        (-36, 27), (-9, 45), (0, 54), (12, 43), (39, 24), (50, 4),
                        (69, -29), (34, -62), (0, -17)]), CORAL)
        elif name in {'speech', 'question'}:
            ellipse((-58, -41, 59, 34), WHITE)
            poly([(-46, 21), (-52, 46), (-17, 28)], WHITE)
            if name == 'speech':
                for y1 in (-16, 2, 18):
                    line([(-29, y1), (31, y1)], TEAL, 4)
            else:
                line(curve([(-13, -18), (-12, -38), (23, -32), (16, -13),
                            (8, -5), (1, -9), (1, 3)]), TEAL, 6)
                ellipse((-4, 12, 6, 22), TEAL, 2)
        elif name == 'handshake':
            poly([(-66, -24), (-45, -35), (-23, -16), (-35, 20), (-66, 13)], BLUE)
            poly([(67, -22), (45, -33), (27, -16), (38, 21), (67, 12)], CORAL)
            poly([(-43, -23), (-25, -27), (3, -8), (25, -21), (43, -15), (40, 12),
                  (25, 30), (11, 34), (-11, 20), (-38, 15)], TAN)
            line([(-10, 8), (14, 26)], '#8d6b50', 3)
            line([(-2, 0), (21, 19)], '#8d6b50', 3)
        elif name in {'loud', 'silent'}:
            poly([(-46, -14), (-24, -14), (6, -42), (6, 42), (-24, 15), (-46, 15)], BLUE)
            if name == 'loud':
                for i in range(3):
                    r = 18+i*13
                    line([(9+r*cos(-.8+j*.1), r*sin(-.8+j*.1)) for j in range(17)], TEAL, 4)
            else:
                line([(21, -18), (56, 18)], CORAL, 6)
                line([(56, -18), (21, 18)], CORAL, 6)
        elif name in {'check', 'reject'}:
            ellipse((-45, -46, 45, 44), WHITE)
            if name == 'check':
                line([(-22, -2), (-6, 15), (24, -19)], TEAL, 8)
            else:
                line([(-22, -21), (23, 23)], CORAL, 8)
                line([(23, -21), (-22, 23)], CORAL, 8)
        elif name == 'parachute':
            poly(curve([(-60, -9), (-44, -77), (45, -78), (61, -9)]), CORAL)
            line([(-50, -8), (0, 42), (50, -8)], INK, 3)
            ellipse((-10, 38, 10, 58), GOLD)
        elif name == 'mountain':
            poly([(-65, 53), (-2, -58), (65, 53)], BLUE)
            poly([(-20, -26), (-2, -58), (18, -25), (0, -31)], WHITE)
        elif name == 'crown':
            poly([(-59, -43), (-36, -18), (-2, -53), (33, -18), (58, -43), (44, 39), (-45, 39)], GOLD)
            ellipse((-9, 12, 9, 28), CORAL, 2)
        else:
            poly([(-62, -35), (59, -35), (47, 17), (2, 40), (-44, 17)], VIOLET)
            ellipse((-40, -20, -12, 0), WHITE, 2)
            ellipse((12, -20, 40, 0), WHITE, 2)
    else:
        raise ValueError(f'Unknown illustration object: {name}')


def sequence(*objects):
    art = scenery('#ebf0e5', '#dfe7d5', '#ced9c8')
    if len(objects) == 1:
        motif(art, objects[0], 240, 184, 2)
    elif len(objects) == 2:
        for x, name in zip((126, 354), objects, strict=True):
            motif(art, name, x, 191, 1.38)
        arrow(art, (213, 192), (268, 192), TEAL, 7)
    elif len(objects) == 3:
        for x, name in zip((84, 240, 396), objects, strict=True):
            motif(art, name, x, 184, .91)
        arrow(art, (140, 184), (177, 184), TEAL, 5)
        arrow(art, (302, 184), (336, 184), TEAL, 5)
    else:
        raise ValueError('A sequence needs one to three illustrated objects')
    return art.frame()


def frequency(marked):
    art = scenery('#eaf0e7', '#dae5d7', '#c5d9cb')
    art.rect((64, 89, 416, 280), WHITE, INK, 4, radius=15)
    art.rect((67, 93, 413, 128), CORAL, INK, 3, radius=9)
    for x in (102, 378):
        art.line([(x, 76), (x, 105)], INK, 7)
    positions = {0: (), 1: (3,), 2: (1, 5), 3: (0, 2, 6),
                 4: (0, 2, 3, 6), 5: (0, 1, 2, 4, 6), 6: (0, 1, 2, 3, 5, 6), 7: tuple(range(7))}
    for i in range(7):
        x = 103 + i*46
        art.rect((x-15, 174, x+15, 213), '#dce6db', INK, 3, radius=5)
        if i in positions[marked]:
            art.line([(x-9, 194), (x-2, 201), (x+11, 183)], TEAL, 5)
    return art.frame()


def emphasis(kind):
    art = scenery('#f0ede2', '#dedecd', '#ced4bf')
    if kind == 'uniform':
        art.rect((71, 104, 408, 264), WHITE, INK, 4, radius=12)
        for x in (121, 200, 279, 358):
            art.ellipse((x-19,164,x+19,202), TEAL, INK, 3)
        for x in (129, 208, 287):
            art.line([(x+16,228),(x+50,228)],GOLD,4)
    elif kind in {'excellent', 'poor', 'average', 'maximum', 'minimum', 'extreme'}:
        art.rect((67, 90, 413, 270), WHITE, INK, 4, radius=18)
        if kind in {'excellent', 'poor', 'average'}:
            value = {'excellent': 5, 'poor': 1, 'average': 3}[kind]
            for i in range(5):
                star(art, 111+65*i, 177, 27, GOLD if i<value else '#d8e1d4')
        else:
            bars = (36, 58, 80, 103, 125)
            for i,h in enumerate(bars):
                x = 118+i*57
                selected = (i==0 and kind=='minimum') or (i==4 and kind!='minimum')
                art.rect((x-15, 238-h, x+15, 238), CORAL if selected else '#b1c7bd', INK, 3,radius=4)
            art.line([(93,239),(382,239)],INK,4)
            if kind == 'extreme':
                art.line([(350,94),(375,82)], CORAL, 5)
                art.line([(352,111),(386,109)], CORAL, 5)
    elif kind in {'complete', 'partial', 'little', 'abundant', 'enough', 'excess', 'shortage', 'main', 'extra'}:
        completely = {
            'complete': 12, 'partial': 6, 'little': 2, 'abundant': 11, 'enough': 8,
            'excess': 10, 'shortage': 4, 'main': 12, 'extra': 9,
        }[kind]
        art.rect((101, 93, 377, 281), WHITE, INK, 4, radius=13)
        for i in range(12):
            x,y=144+64*(i%4),138+46*(i//4)
            color=TEAL if i<completely else '#d3e0d4'
            if kind == 'main':
                color=GOLD if i==5 else '#b3c9bd'
            elif kind in {'excess','extra'} and 8<=i<completely:
                color=CORAL
            r=20 if kind=='main' and i==5 else 15
            art.ellipse((x-r,y-r,x+r,y+r),color,INK,3)
        if kind in {'enough','excess','shortage','extra'}:
            art.line([(118,208),(359,208)],INK,3)
    elif kind in {'sudden', 'gradual', 'fast', 'slow', 'regular', 'irregular', 'variable', 'trend-up', 'trend-down'}:
        art.rect((66, 68, 414, 289), WHITE, INK, 4, radius=13)
        for y in range(109,268,43):
            art.line([(94,y),(386,y)],'#d4e1d5',3)
        art.line([(96,91),(96,261),(391,261)],INK,4)
        heights = {
            'sudden': (243,240,239,117,117,113), 'gradual': (245,222,200,178,158,135),
            'fast': (248,239,216,160,118,99), 'slow': (241,230,222,214,205,197),
            'regular': (222,161,222,161,222,161), 'irregular': (236,111,218,182,239,131),
            'variable': (216,133,191,147,243,131), 'trend-up': (241,201,220,162,179,104),
            'trend-down': (106,152,131,199,177,243),
        }[kind]
        points=list(zip((109,160,211,262,313,364),heights,strict=True))
        art.line(points,CORAL if kind=='sudden' else TEAL,8)
        arrow(art,points[-2],points[-1],CORAL if kind=='sudden' else TEAL,7)
    elif kind in {'famous','important','obvious','similar','unusual','complex','simple','unique','typical','hidden'}:
        if kind == 'famous':
            motif(art,'person',239,191,1.55)
            for x,y in [(115,158),(181,85),(297,91),(358,157)]:
                art.line([(x,y),(x+(239-x)*.27,y+(190-y)*.27)],GOLD,6)
                star(art,x,y,18)
        elif kind in {'important','obvious','unique','unusual','similar','typical','hidden'}:
            for i,x in enumerate((139,240,341)):
                size=70 if i==1 and kind in {'important','obvious'} else 49
                if kind in {'unusual','unique'} and i==1:
                    art.polygon([(x,143),(x+36,181),(x,221),(x-36,181)],GOLD,INK,4)
                else:
                    color=TEAL if i==1 else '#abc9bf'
                    if kind=='hidden' and i==1:
                        color='#dee4d7'
                    art.ellipse((x-size/2,181-size/2,x+size/2,181+size/2),color,INK,4)
            if kind in {'important','obvious'}:
                arrow(art,(241,95),(241,135),CORAL,7)
            elif kind in {'similar','typical'}:
                art.line([(202,239),(279,239)],TEAL,4)
        else:
            motif(art,'network' if kind=='complex' else 'gear',240,187,2)
    else:
        raise ValueError(kind)
    return art.frame()


def skill_scene(kind):
    art = scenery('#f2ebdd', '#e8ddc7', '#d6c6aa')
    skin = '#d0a084'
    if kind == 'accident':
        art.line([(71,265),(414,265)],TAN,13)
        art.polygon([(196,154),(272,194),(228,256),(172,211)],WHITE,INK,4)
        art.line([(192,152),(269,195)],CORAL,5)
        art.ellipse((265,245,377,269),BLUE,INK,3)
        art.line(curve([(264,194),(308,207),(314,225),(319,246)]),BLUE,6)
        art.line([(103,128),(124,175),(169,177)],skin,21)
        star(art,184,133,20,GOLD)
    elif kind == 'lean':
        art.rect((303,79,364,300), TAN, INK, 4, radius=4)
        art.ellipse((253,111,294,152), skin, INK,3)
        art.line([(272,151),(242,219),(228,253),(211,277)],TEAL,23)
        art.line([(242,219),(252,269),(248,282)],TEAL,18)
        art.line([(267,163),(284,196),(300,194)],skin,12)
        art.line([(200,283),(263,283)],INK,5)
    elif kind in {'imitate','compete','cooperate','dispute','guide','discipline','admire','criticize','request'}:
        hot = kind in {'dispute','criticize','discipline'}
        person(art,135,115,1,TEAL,skin,'#42414b',heated=hot)
        person(art,350,112,-1,CORAL,'#be8c72','#42414b',heated=kind=='dispute')
        if kind=='imitate':
            for x in (116,365):
                star(art,x,76,22,GOLD)
            arrow(art,(190,101),(289,101),TEAL,6)
        elif kind=='compete':
            star(art,242,169,38,GOLD)
            arrow(art,(179,222),(215,186),BLUE,6)
            arrow(art,(306,220),(271,186),CORAL,6)
        elif kind=='cooperate':
            motif(art,'handshake',244,210,1.22)
        elif kind=='guide':
            arrow(art,(189,167),(290,148),TEAL,8)
            art.line([(189,209),(208,237),(289,237)],GOLD,7)
        elif kind in {'dispute','discipline','criticize'}:
            art.rect((193,58,293,127),WHITE,INK,3,radius=17)
            art.line([(219,76),(265,106)],CORAL,6)
            art.line([(265,76),(219,106)],CORAL,6)
            if kind=='dispute':
                arrow(art,(188,204),(224,191),CORAL,6)
                arrow(art,(296,204),(260,191),TEAL,6)
        elif kind=='admire':
            motif(art,'heart',242,112,.8)
        else:
            motif(art,'question',242,117,.87)
    elif kind == 'continue':
        for index, (dx, dy) in enumerate(((104,261), (198,221), (292,181), (386,141))):
            art.rect((dx-27,dy-28,dx+27,dy+28), WHITE, INK, 3, radius=7)
            if index < 3:
                art.line([(dx-13,dy),(dx-3,dy+10),(dx+15,dy-12)],TEAL,5)
                arrow(art,(dx+33,dy-4),(dx+61,dy-24),GOLD,5)
    elif kind in {'prepare','plan','choose','organize','combine','build','abandon','try','learn','solve','pretend',
                  'understand','depend','urge','ignore','notice','interrupt'}:
        mapping = {
            'prepare': ('list','tool'), 'plan': ('calendar','list'), 'choose': ('list','star'),
            'organize': ('fragment','list'), 'combine': ('fragment','whole'), 'build': ('tool','whole'),
            'abandon': ('document','reject'), 'try': ('question','tool'),
            'learn': ('document','lens'), 'solve': ('question','check'), 'pretend': ('mask','speech'),
            'understand': ('question','eye'), 'depend': ('person','shield'), 'urge': ('loud','target'),
            'ignore': ('document','blindfold'), 'notice': ('eye','spark'), 'interrupt': ('speech','silent'),
        }
        a,b=mapping[kind]
        motif(art,a,129,190,1.32)
        motif(art,b,349,190,1.32)
        arrow(art,(212,188),(266,188),CORAL if kind in {'abandon','ignore','interrupt'} else TEAL,7)
    else:
        raise ValueError(kind)
    return art.frame()


def mood(kind):
    art = scenery('#f1eddf', '#e7dbca', '#d8c8b6')
    colors = {
        'bored':'#c6b9cc','confident':'#e9bc75','disappointed':'#b7c8cf',
        'excited':'#edbd80','curious':'#dfbeac','worried':'#d5c2c9','nervous':'#d5bfbd',
        'calm':'#a7c8b3','tired':'#c5b7cf','relaxed':'#b6cdb7','shy':'#e5b2ad',
        'sad':'#b5cbd0','pleased':'#e9c087','optimistic':'#e9c087','pessimistic':'#b4c4ce',
    }
    art.ellipse((125,80,355,311),colors[kind],INK,4)
    if kind in {'bored','tired','relaxed','calm','shy'}:
        for x in (188,290):
            art.line(curve([(x-18,167),(x-8,185),(x+8,185),(x+18,167)]),INK,6)
    else:
        for x in (188,290):
            art.ellipse((x-8,158,x+8,181),INK)
            if kind in {'worried','nervous','disappointed','sad','pessimistic','shy'}:
                art.line([(x-14,146),(x+13,137 if x<240 else 153)],INK,4)
    if kind == 'excited':
        art.ellipse((213,208,268,254),'#894857',INK,4)
        art.line([(225,220),(257,220)],WHITE,4)
    elif kind in {'confident','curious','pleased','optimistic','relaxed','calm','shy'}:
        art.line(curve([(201,219),(220,252),(259,252),(278,219)]),INK,6)
    elif kind in {'worried','nervous','disappointed','sad','pessimistic'}:
        art.line(curve([(204,251),(224,213),(263,213),(277,251)]),INK,6)
    else:
        art.line([(209,228),(273,228)],INK,6)
    if kind == 'excited':
        star(art,378,113,28,GOLD)
        star(art,90,147,20)
    elif kind in {'confident','pleased'}:
        motif(art,'check',377,113,.68)
        if kind == 'confident':
            star(art,87,145,20,GOLD)
    elif kind=='curious':
        motif(art,'question',379,95,.63)
    elif kind == 'shy':
        art.ellipse((164,192,196,208), '#d47e80')
        art.ellipse((285,192,317,208), '#d47e80')
    elif kind == 'nervous':
        motif(art,'drop',338,129,.38)
    elif kind == 'worried':
        for x,y in [(377,149),(396,180),(378,222)]:
            art.line([(x,y),(x+19,y-7)],CORAL,4)
    elif kind in {'relaxed','calm'}:
        for y in (148,192,233):
            art.line(curve([(365,y),(382,y+8),(393,y-7),(410,y)]),TEAL,4)
    elif kind in {'tired','bored'}:
        motif(art,'drained-battery' if kind=='tired' else 'clock',378,101,.62)
    elif kind in {'sad','disappointed','pessimistic'}:
        motif(art,'rain' if kind=='pessimistic' else 'drop',377,123,.54)
    elif kind=='optimistic':
        motif(art,'sun',378,106,.52)
    return art.frame()
