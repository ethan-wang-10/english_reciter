from math import cos, pi, sin

from PIL import Image, ImageDraw


W, H, SCALE = 480, 384, 3
INK = '#243948'
PAPER = '#f8f4e8'
SKY = '#dfefef'
TEAL = '#427d7b'
CORAL = '#c96b56'
GOLD = '#f3bf59'


class Art:
    def __init__(self, background):
        self.img = Image.new('RGB', (W * SCALE, H * SCALE), background)
        self.draw = ImageDraw.Draw(self.img)

    @staticmethod
    def box(bounds):
        return tuple(round(n * SCALE) for n in bounds)

    def ellipse(self, bounds, fill, outline=None, width=2):
        self.draw.ellipse(self.box(bounds), fill=fill, outline=outline, width=width * SCALE)

    def rect(self, bounds, fill, outline=None, width=2, radius=0):
        self.draw.rounded_rectangle(self.box(bounds), radius=radius * SCALE, fill=fill,
                                    outline=outline, width=width * SCALE)

    def line(self, points, fill, width):
        self.draw.line([self.box(p) for p in points], fill=fill, width=round(width * SCALE), joint='curve')
        r = width / 2
        for x, y in (points[0], points[-1]):
            self.ellipse((x - r, y - r, x + r, y + r), fill)

    def polygon(self, points, fill, outline=None, width=2):
        self.draw.polygon([self.box(p) for p in points], fill=fill)
        if outline:
            self.line([*points, points[0]], outline, width)

    def frame(self):
        return self.img.resize((W, H), Image.Resampling.LANCZOS)


def curve(points):
    coords = []
    for index in range(0, len(points) - 1, 3):
        a, b, c, d = points[index:index + 4]
        for step in range(15):
            t = step / 14
            u = 1 - t
            coords.append(tuple(u**3 * a[i] + 3 * u**2 * t * b[i] + 3 * u * t**2 * c[i] + t**3 * d[i]
                                for i in range(2)))
    return coords


def person(art, x, y, facing, shirt, skin, hair, heated=False):
    def P(dx, dy):
        return (x + dx * facing, y + dy)

    def shape(local, color, border=None, width=2):
        art.polygon([P(dx, dy) for dx, dy in local], color, border, width)

    def oval(cx, cy, rx, ry, color, border=None):
        art.ellipse((x + cx * facing - rx, y + cy - ry, x + cx * facing + rx, y + cy + ry), color, border)

    def line(local, color=INK, width=2):
        art.line([P(dx, dy) for dx, dy in local], color, width)

    # Jacket, neck and portrait in profile, facing the other person or the board.
    body = curve([(-60, 198), (-60, 111), (-55, 104), (-37, 95), (-20, 87), (8, 87), (31, 102),
                  (47, 119), (50, 161), (50, 198)])
    shape(body, shirt, INK, 3)
    shape([(-12, 61), (12, 60), (12, 86), (22, 95), (2, 113), (-22, 100), (-17, 84)], skin, INK)
    line([(-31, 105), (-15, 126), (7, 124)], '#ffffff', 2)
    shape(curve([(-35, 28), (-37, -2), (-20, -14), (6, -10),
                 (27, -9), (34, 6), (35, 20),
                 (34, 25), (35, 31), (42, 36),
                 (48, 41), (46, 44), (37, 46),
                 (35, 67), (20, 75), (2, 74),
                 (-19, 73), (-35, 55), (-35, 28)]), skin, INK, 3)
    shape(curve([(-32, 53), (-48, 43), (-47, 7), (-32, -5), (-17, -22), (20, -19), (32, -5),
                 (39, 0), (40, 9), (34, 13), (22, 19), (3, 15), (-6, 8),
                 (-11, 26), (-31, 21), (-32, 53)]), hair, INK, 2)
    oval(-21, 41, 8, 10, skin, INK)
    line([(-23, 42), (-19, 39), (-17, 43)], '#a26050', 1.7)
    oval(24, 30, 3.1, 4.0, INK)
    if heated:
        line([(13, 18), (29, 23)], INK, 3.6)
        shape(curve([(19, 53), (25, 47), (35, 49), (36, 52),
                     (34, 63), (22, 60), (19, 53)]), '#743d41', INK)
    else:
        line([(15, 22), (29, 20)], INK, 2.4)
        line(curve([(23, 53), (28, 56), (34, 56), (36, 50)]), INK, 2)
    oval(27, 43, 6, 2.5, '#d18b71')
    line([(-22, 145), (-17, 171)], INK, 2)


def pointing_arm(art, points, skin, sleeve):
    art.line(points[:3], INK, 30)
    art.line(points[:3], sleeve, 24)
    art.line(points[2:], INK, 16)
    art.line(points[2:], skin, 11)


def disagreement():
    art = Art('#faead7')
    art.rect((0, 302, 480, 384), '#ecd0b0')
    art.line([(0, 301), (479, 301)], '#dec1a1', 2)
    art.ellipse((10, 333, 471, 365), '#e0bb9d')
    person(art, 94, 101, 1, TEAL, '#e4a482', '#3c3941', heated=True)
    person(art, 385, 94, -1, CORAL, '#ad6c54', '#353437', heated=True)

    # Shared drawing on the table gives both gestures a visible object.
    art.polygon([(62, 276), (414, 276), (462, 328), (29, 328)], '#d69c6e', INK, 3)
    art.polygon([(29, 328), (462, 328), (458, 344), (34, 344)], '#b87c57', INK, 3)
    art.polygon([(166, 286), (298, 283), (325, 315), (151, 318)], '#fffcf0', INK)
    art.polygon([(213, 304), (229, 289), (246, 303)], '#f7ce74', TEAL, 2)
    art.line([(181, 310), (286, 308)], '#9ab2a7', 2)
    pointing_arm(art, [(104, 213), (132, 252), (199, 260), (229, 281), (239, 288)], '#e4a482', TEAL)
    pointing_arm(art, [(386, 204), (354, 237), (288, 250), (272, 274), (260, 285)], '#ad6c54', CORAL)

    # Opposing speech bubbles with simple wave marks instead of text.
    art.ellipse((137, 35, 236, 93), '#fff9ed', INK, 2)
    art.polygon([(156, 81), (144, 108), (177, 89)], '#fff9ed')
    art.line([(156, 82), (144, 108), (177, 90)], INK, 2)
    art.line([(156, 65), (172, 57), (179, 68), (193, 57), (206, 63)], TEAL, 3)
    art.ellipse((253, 26, 351, 83), '#fff9ed', INK, 2)
    art.polygon([(312, 77), (335, 96), (329, 73)], '#fff9ed')
    art.line([(312, 78), (335, 96), (329, 73)], INK, 2)
    art.line([(272, 54), (288, 47), (297, 58), (310, 48), (328, 53)], CORAL, 3)
    art.line([(239, 108), (249, 120), (242, 124), (257, 136)], '#e39a54', 4)
    return art.frame()


def evidence():
    art = Art('#e2eeeb')
    art.rect((0, 313, 480, 384), '#cdded9')
    art.ellipse((25, 335, 450, 368), '#bfd4ce')
    art.line([(257, 244), (227, 345)], '#6e8179', 11)
    art.line([(373, 244), (403, 345)], '#6e8179', 11)
    art.rect((187, 45, 443, 265), '#98b9b1', radius=7)
    art.rect((181, 34, 438, 256), '#fffbef', INK, 3, radius=7)

    def leaf(x, y, s, fill):
        art.polygon(curve([(x, y), (x - s, y - s * 0.8), (x - s / 2, y - s), (x + s, y - s),
                           (x + s, y - s * 0.1), (x + s / 4, y + s * 0.45), (x, y)]), fill, INK, 2)
        art.line([(x - 8, y + 10), (x + s * 0.55, y - s * 0.55)], TEAL, 2)

    # One proposal above two pieces of supporting evidence.
    art.rect((258, 51, 370, 127), '#e1edc8', radius=5)
    leaf(302, 106, 29, '#8db56a')
    art.line([(316, 153), (316, 136)], TEAL, 2)
    art.line([(310, 141), (316, 135), (322, 141)], TEAL, 2)
    art.line([(252, 158), (252, 153), (374, 153), (374, 158)], TEAL, 2)
    for x in (203, 325):
        art.rect((x, 163, x + 96, 235), '#eef1e3', radius=5)
    art.line([(220, 219), (285, 219)], '#637e7a', 2)
    art.rect((229, 185, 246, 218), CORAL, radius=2)
    art.rect((257, 198, 274, 218), TEAL, radius=2)
    art.line([(346, 193), (364, 185), (379, 200), (403, 185)], CORAL, 3)
    art.line([(347, 213), (364, 210), (381, 215), (403, 207)], TEAL, 3)

    person(art, 98, 144, 1, '#587e9b', '#bf7e5d', '#363643')
    pointing_arm(art, [(113, 262), (156, 264), (194, 232), (213, 205), (223, 192)], '#bf7e5d', '#587e9b')
    return art.frame()


def umbrella():
    art = Art(SKY)
    art.rect((0, 300, W, H), '#c4dede')
    art.ellipse((73, 315, 413, 360), '#abcacb')
    for x, y in [(23, 34), (65, 98), (101, 34), (150, 53), (208, 24), (290, 37), (343, 54), (415, 42),
                 (454, 90), (24, 191), (63, 229), (107, 236), (147, 280), (321, 246), (371, 277),
                 (422, 224), (452, 245), (439, 154)]:
        art.line([(x + 5, y), (x - 4, y + 20)], '#93b9c0', 2.5)
    art.line([(240, 102), (240, 286)], INK, 9)
    art.line(curve([(240, 276), (240, 306), (237, 320), (215, 320),
                    (200, 320), (193, 308), (193, 297)]), INK, 12)
    canopy = curve([(74, 207), (92, 124), (149, 74), (241, 72), (327, 74), (384, 123), (408, 207),
                    (376, 185), (336, 183), (309, 209), (275, 184), (203, 184), (172, 209),
                    (145, 182), (103, 184), (74, 207)])
    art.polygon(canopy, GOLD, INK, 3)
    panel = curve([(172, 209), (177, 129), (200, 87), (241, 72), (280, 87), (304, 128), (309, 209),
                   (275, 184), (203, 184), (172, 209)])
    art.polygon(panel, '#f9d27a', INK, 2)
    art.line([(241, 65), (241, 72)], INK, 6)
    art.line(curve([(110, 150), (125, 122), (145, 108), (177, 97)]), '#ffe4a2', 4)
    art.line([(110, 332), (161, 331)], '#d1e6e5', 3)
    art.line([(300, 340), (347, 339)], '#d1e6e5', 3)
    return art.frame()


GREEN = '#79a56c'
BLUE = '#669eb8'
VIOLET = '#9675ac'
TAN = '#d3a177'
PALE = '#e8dcc5'
WHITE = '#fffbee'


def scenery(background=PAPER, ground='#e8dcc5', shadow='#d9c7a9'):
    art = Art(background)
    art.rect((0, 310, W, H), ground)
    art.ellipse((83, 302, 397, 349), shadow)
    return art


def petal(art, x, y, dx, dy, color=GREEN):
    contour = curve([(x, y), (x + dx * .05, y + dy * .8), (x + dx * .75, y + dy * 1.2), (x + dx, y + dy),
                     (x + dx * .9, y + dy * .35), (x + dx * .4, y - dy * .14), (x, y)])
    art.polygon(contour, color, INK, 3)


def arrow(art, start, end, color=CORAL, width=8):
    x, y = end
    dx, dy = x - start[0], y - start[1]
    length = max(1, (dx ** 2 + dy ** 2) ** .5)
    ux, uy = dx / length, dy / length
    art.line([start, end], color, width)
    art.line([(x - 21 * ux + 13 * uy, y - 21 * uy - 13 * ux), end,
              (x - 21 * ux - 13 * uy, y - 21 * uy + 13 * ux)], color, width)


def fruit(kind):
    art = scenery('#f9f1df')
    if kind == 'apple':
        outline = curve([(242, 119), (191, 89), (133, 115), (135, 185), (132, 245), (176, 311), (223, 303),
                         (240, 297), (250, 299), (273, 304), (323, 313), (351, 236), (344, 182),
                         (342, 122), (293, 98), (242, 119)])
        art.polygon(outline, '#dd6d57', INK, 4)
        art.line([(242, 119), (242, 93), (253, 70)], '#745440', 9)
        petal(art, 248, 104, 68, -45)
        art.line(curve([(161, 173), (164, 151), (176, 139), (194, 138)]), '#f6a08a', 8)
    elif kind == 'banana':
        contour = curve([(113, 117), (129, 204), (213, 271), (307, 216), (325, 204), (335, 173), (337, 149),
                         (348, 146), (363, 161), (363, 176), (353, 268), (257, 318), (174, 291),
                         (105, 268), (80, 184), (91, 122), (96, 113), (105, 114), (113, 117)])
        art.polygon(contour, GOLD, INK, 4)
        art.line(curve([(101, 125), (103, 226), (199, 300), (291, 254)]), '#d59b34', 4)
        art.line([(92, 122), (88, 103), (108, 97), (112, 117)], '#7b6b47', 7)
    elif kind in {'orange', 'lemon'}:
        if kind == 'orange':
            art.ellipse((132, 105, 344, 312), '#eb9d48', INK, 4)
            petal(art, 231, 114, 57, -34)
        else:
            art.polygon(curve([(111, 214), (126, 196), (125, 156), (171, 128),
                               (227, 91), (298, 108), (337, 151), (355, 161), (369, 170), (362, 183),
                               (342, 199), (339, 242), (300, 267), (250, 304), (177, 294), (139, 244),
                               (125, 229), (115, 236), (111, 214)]), '#f3cb56', INK, 4)
        for x, y in [(181, 168), (169, 189), (198, 145), (185, 211), (209, 183), (201, 225), (278, 252), (293, 222)]:
            art.ellipse((x, y, x + 5, y + 5), '#ffe3a1')
    elif kind == 'pear':
        outline = curve([(235, 96), (208, 94), (201, 143), (182, 166), (103, 261), (161, 317), (238, 314),
                         (323, 323), (364, 266), (302, 187), (278, 156), (281, 99), (235, 96)])
        art.polygon(outline, '#aaca71', INK, 4)
        art.line([(235, 95), (242, 71), (256, 60)], '#6e5944', 8)
        petal(art, 243, 85, 57, -30)
    elif kind == 'grapes':
        for x, y in [(188, 143), (245, 131), (298, 156), (210, 193), (269, 207), (237, 247), (221, 290)]:
            art.ellipse((x - 37, y - 38, x + 37, y + 38), VIOLET, INK, 4)
            art.ellipse((x - 18, y - 23, x - 5, y - 10), '#c8a7d3')
        art.line([(245, 113), (260, 82), (297, 78)], TEAL, 8)
        petal(art, 246, 107, -70, -42)
    elif kind == 'strawberry':
        art.polygon(curve([(239, 133), (181, 96), (117, 116), (142, 191), (164, 250), (205, 310), (240, 314),
                           (285, 307), (327, 224), (337, 176), (355, 119), (287, 102), (239, 133)]),
                    '#da655f', INK, 4)
        for x, y in [(177, 166), (216, 168), (272, 157), (305, 173), (190, 205), (242, 203),
                     (284, 207), (214, 239), (260, 245), (237, 274)]:
            art.ellipse((x - 3, y - 6, x + 4, y + 6), '#ffdb91')
        art.polygon([(241, 142), (166, 125), (196, 110), (179, 85), (228, 102), (241, 77), (258, 105),
                     (305, 87), (282, 114), (316, 128), (257, 143)], GREEN, INK, 3)
    elif kind == 'watermelon':
        outer = curve([(102, 147), (126, 343), (357, 343), (379, 147)])
        art.polygon(outer, '#719e65', INK, 4)
        inner = curve([(122, 156), (143, 309), (342, 309), (360, 156)])
        art.polygon(inner, '#e77772', WHITE, 7)
        for x, y in [(170, 181), (204, 216), (245, 183), (283, 221), (312, 182), (244, 248)]:
            art.ellipse((x - 4, y - 8, x + 4, y + 8), INK)
    elif kind == 'pineapple':
        for dx, dy in [(-99, -76), (-58, -106), (-18, -120), (29, -123), (75, -103), (96, -62)]:
            petal(art, 241, 158, dx, dy)
        art.ellipse((153, 130, 326, 316), '#e8b04d', INK, 4)
        for x, y in [(208, 159), (268, 159), (179, 205), (239, 203), (298, 205), (208, 247), (270, 248), (239, 283)]:
            art.polygon([(x - 21, y), (x, y - 17), (x + 21, y), (x, y + 17)], '#f1c465', '#ae7940', 2)
    elif kind == 'cherry':
        art.line(curve([(180, 231), (195, 165), (235, 155), (250, 87),
                        (266, 145), (281, 187), (290, 225)]), TEAL, 6)
        petal(art, 251, 92, 90, -23)
        for x, y in [(173, 249), (290, 249)]:
            art.ellipse((x - 59, y - 56, x + 59, y + 56), '#bd4e58', INK, 4)
            art.ellipse((x - 35, y - 30, x - 19, y - 14), '#ec8c8d')
    else:
        raise ValueError(kind)
    return art.frame()


def food(kind):
    art = scenery('#fcf0df')
    if kind == 'bread':
        art.polygon(curve([(109, 270), (86, 218), (107, 144), (155, 119),
                           (213, 86), (324, 105), (361, 158), (395, 196), (388, 269), (353, 289),
                           (283, 326), (161, 324), (109, 270)]), '#d89560', INK, 4)
        for x, y in [(161, 164), (221, 150), (284, 150)]:
            art.line(curve([(x, y + 33), (x + 7, y + 14), (x + 18, y + 5), (x + 35, y)]), '#f6ca8a', 10)
    elif kind == 'cake':
        art.rect((111, 172, 366, 307), '#eaa697', INK, 4, radius=18)
        art.rect((115, 232, 362, 249), '#f9dfb8')
        art.polygon(curve([(111, 180), (116, 149), (171, 145), (238, 145),
                           (305, 143), (359, 152), (366, 180), (349, 225), (333, 189), (313, 193),
                           (294, 193), (299, 215), (275, 209), (251, 194), (249, 195), (228, 212),
                           (203, 224), (196, 187), (176, 200), (145, 227), (124, 209), (111, 180)]),
                    WHITE, INK, 3)
        art.rect((230, 92, 248, 155), BLUE, INK, 3, radius=3)
        art.polygon(curve([(238, 54), (263, 78), (246, 91), (239, 88), (216, 86), (229, 65), (238, 54)]),
                    GOLD, CORAL, 3)
    elif kind == 'mushroom':
        art.polygon([(220, 168), (204, 309), (275, 312), (261, 169)], '#f5e1bd', INK, 4)
        cap = curve([(104, 201), (118, 94), (190, 62), (241, 66),
                     (302, 66), (360, 119), (376, 203), (340, 233), (158, 233), (104, 201)])
        art.polygon(cap, CORAL, INK, 4)
        for x, y, r in [(166, 166, 13), (217, 116, 15), (267, 147, 11), (320, 173, 16), (233, 184, 10)]:
            art.ellipse((x - r, y - r, x + r, y + r), WHITE)
    elif kind == 'pumpkin':
        for x, width, color in [(179, 154, '#d98a42'), (299, 154, '#d98a42'), (213, 182, '#eca34b'), (265, 157, '#f4af51'), (239, 109, '#f5ba59')]:
            art.ellipse((x - width / 2, 127, x + width / 2, 311), color, INK, 3)
        art.line([(240, 131), (242, 103), (259, 80)], TEAL, 15)
        art.line(curve([(257, 105), (284, 68), (326, 84), (316, 100)]), GREEN, 4)
    elif kind == 'egg':
        art.polygon(curve([(239, 78), (203, 78), (150, 165), (151, 232),
                           (151, 289), (194, 316), (238, 314), (291, 314), (329, 284), (328, 232),
                           (327, 165), (276, 77), (239, 78)]), '#fffbee', INK, 4)
        art.line(curve([(185, 203), (194, 170), (205, 150), (215, 141)]), '#ecdcbe', 8)
    elif kind == 'carrot':
        art.polygon(curve([(147, 170), (149, 115), (191, 104), (229, 127),
                           (284, 171), (351, 250), (369, 300), (320, 302), (223, 244), (147, 170)]),
                    '#ec9850', INK, 4)
        for x, y in [(206, 196), (248, 224), (282, 247)]:
            art.line([(x, y), (x + 17, y - 17)], '#bc6b43', 4)
        for dx, dy in [(-88, -27), (-61, -71), (-13, -90)]:
            petal(art, 156, 146, dx, dy)
    elif kind == 'cheese':
        art.polygon([(115, 195), (253, 94), (366, 197), (363, 291), (115, 307)], GOLD, INK, 4)
        art.polygon([(115, 195), (253, 94), (366, 197)], '#f9d978', INK, 4)
        for x, y, r in [(224, 175, 14), (275, 158, 12), (162, 235, 17), (220, 269, 14), (309, 229, 20), (332, 271, 11)]:
            art.ellipse((x - r, y - r * .65, x + r, y + r * .65), '#cd9a46', INK, 2)
    else:
        raise ValueError(kind)
    return art.frame()


def desk_item(kind):
    art = scenery('#e2efed', '#d1e0d9', '#b9d1ca')
    if kind in {'book', 'dictionary'}:
        art.polygon([(90, 128), (215, 105), (242, 122), (272, 103), (389, 124), (389, 277),
                     (250, 308), (90, 277)], BLUE, INK, 4)
        art.polygon([(107, 116), (216, 103), (241, 124), (264, 104), (374, 114), (374, 263),
                     (266, 276), (241, 295), (216, 276), (107, 264)], WHITE, INK, 4)
        art.line([(241, 125), (241, 293)], INK, 4)
        for y in (150, 171, 193, 215, 237):
            art.line([(127, y), (220, y + 10)], '#9cb7b2', 3)
            art.line([(260, y + 10), (353, y)], '#9cb7b2', 3)
        if kind == 'dictionary':
            for y, color in [(139, CORAL), (168, BLUE), (197, GOLD), (226, TEAL)]:
                art.rect((369, y, 395, y + 14), color, INK, 2, radius=2)
    elif kind in {'clock', 'watch'}:
        if kind == 'watch':
            art.rect((197, 45, 283, 337), TEAL, INK, 4, radius=21)
        r = 91 if kind == 'watch' else 116
        art.ellipse((240 - r, 192 - r, 240 + r, 192 + r), GOLD, INK, 4)
        art.ellipse((252 - r, 204 - r, 228 + r, 180 + r), WHITE, INK, 3)
        for i in range(12):
            theta = i * pi / 6
            art.line([(240 + (r - 32) * cos(theta), 192 + (r - 32) * sin(theta)),
                      (240 + (r - 21) * cos(theta), 192 + (r - 21) * sin(theta))], INK, 3)
        art.line([(192, 166), (240, 192), (267, 133)], TEAL, 7)
        art.ellipse((234, 186, 246, 198), INK)
    elif kind == 'backpack':
        art.line(curve([(192, 128), (164, 76), (280, 62), (281, 127)]), INK, 16)
        art.rect((133, 110, 344, 310), BLUE, INK, 4, radius=50)
        art.rect((157, 202, 322, 289), '#99c4cb', INK, 3, radius=18)
        art.line([(174, 223), (305, 223)], INK, 3)
        art.rect((190, 140, 287, 158), GOLD, INK, 2, radius=7)
        art.line([(309, 223), (309, 242)], '#52757d', 5)
    elif kind == 'envelope':
        art.rect((106, 116, 372, 291), WHITE, INK, 4, radius=8)
        art.line([(110, 286), (226, 176), (367, 286)], '#9ca793', 4)
        art.polygon([(108, 116), (237, 222), (369, 116)], '#f4deaa', INK, 4)
        art.ellipse((223, 204, 250, 231), CORAL, INK, 3)
    elif kind == 'scissors':
        art.polygon([(172, 222), (331, 84), (311, 157), (205, 250)], '#aac4c9', INK, 4)
        art.polygon([(247, 213), (161, 81), (157, 143), (221, 255)], '#c3d7d5', INK, 4)
        art.ellipse((139, 216, 216, 308), CORAL, INK, 4)
        art.ellipse((163, 243, 193, 283), '#e2efed', INK, 3)
        art.ellipse((227, 216, 304, 308), CORAL, INK, 4)
        art.ellipse((251, 243, 281, 283), '#e2efed', INK, 3)
        art.ellipse((205, 193, 230, 218), TEAL, INK, 3)
    elif kind == 'key':
        art.polygon([(190, 207), (346, 207), (346, 251), (322, 251), (322, 271), (297, 271),
                     (297, 251), (274, 251), (274, 267), (252, 267), (252, 246), (190, 246)], GOLD, INK, 4)
        art.ellipse((94, 160, 220, 284), '#eeb951', INK, 4)
        art.ellipse((122, 192, 172, 241), '#e2efed', INK, 3)
        art.line([(204, 221), (336, 221)], '#ffdf86', 3)
    elif kind == 'ladder':
        for y in (113, 160, 207, 254, 301):
            x = (310 - y) * .21
            art.line([(152 + x, y), (273 + x, y)], INK, 15)
            art.line([(152 + x, y), (273 + x, y)], TAN, 10)
        for x in (103, 226):
            art.line([(x + 95, 63), (x + 47, 326)], INK, 20)
            art.line([(x + 95, 63), (x + 47, 326)], TAN, 13)
    elif kind == 'pencil':
        art.polygon([(108, 262), (300, 74), (342, 116), (151, 304)], GOLD, INK, 4)
        art.polygon([(108, 262), (151, 304), (81, 329)], '#e7b982', INK, 4)
        art.polygon([(82, 329), (93, 300), (109, 317)], INK)
        art.polygon([(300, 74), (326, 49), (368, 91), (342, 116)], CORAL, INK, 4)
        art.line([(125, 279), (321, 94)], '#ffe7a4', 3)
    elif kind == 'hourglass':
        art.rect((153, 75, 325, 100), TAN, INK, 4, radius=8)
        art.rect((153, 284, 325, 310), TAN, INK, 4, radius=8)
        outline = curve([(170, 96), (169, 140), (197, 164), (232, 185),
                         (239, 190), (235, 198), (228, 202), (194, 226), (167, 248), (170, 285)])
        art.polygon([*outline, *((478 - x, y) for x, y in reversed(outline))], '#bddbdc', INK, 4)
        art.polygon([(178, 132), (302, 132), (241, 184)], GOLD, INK, 2)
        art.polygon([(183, 279), (241, 236), (296, 279)], GOLD, INK, 2)
        art.line([(239, 190), (239, 245)], '#c88a35', 3)
    elif kind == 'compass':
        art.ellipse((117, 68, 366, 317), TAN, INK, 4)
        art.ellipse((132, 83, 350, 302), WHITE, INK, 4)
        for i in range(8):
            angle = i * pi / 4
            art.line([(240 + 79 * cos(angle), 192 + 79 * sin(angle)),
                      (240 + 97 * cos(angle), 192 + 97 * sin(angle))], '#849e94', 4)
        art.polygon([(292, 116), (265, 208), (216, 176)], CORAL, INK, 3)
        art.polygon([(265, 208), (183, 263), (216, 176)], BLUE, INK, 3)
        art.ellipse((233, 185, 248, 200), GOLD, INK, 2)
    elif kind == 'candle':
        art.rect((200, 150, 281, 308), WHITE, INK, 4, radius=12)
        art.ellipse((200, 145, 281, 177), '#f3d79b', INK, 3)
        art.line([(240, 154), (241, 128)], INK, 5)
        art.polygon(curve([(239, 57), (249, 77), (277, 91), (264, 115),
                           (249, 145), (221, 125), (221, 109), (219, 93), (238, 76), (239, 57)]),
                    GOLD, CORAL, 3)
        art.line([(218, 169), (218, 212)], '#e8c481', 7)
    elif kind == 'lantern':
        art.line([(241, 46), (241, 109)], INK, 5)
        art.ellipse((141, 104, 341, 263), CORAL, INK, 4)
        art.ellipse((191, 105, 291, 262), '#e58562', INK, 3)
        for y in (106, 257):
            art.rect((203, y - 7, 279, y + 7), GOLD, INK, 3, radius=4)
        art.line([(240, 268), (240, 300)], '#bb5850', 5)
        for dx in (-10, 0, 10):
            art.line([(240, 297), (240 + dx, 324)], '#bb5850', 4)
    elif kind == 'guitar':
        art.polygon([(247, 200), (353, 67), (377, 86), (271, 220)], '#ac7758', INK, 4)
        art.polygon(curve([(245, 174), (221, 146), (161, 154), (170, 200), (174, 221), (170, 233), (139, 236),
                           (93, 241), (101, 299), (139, 318), (183, 342), (248, 305), (250, 268),
                           (248, 231), (279, 217), (245, 174)]), GOLD, INK, 4)
        art.ellipse((204, 209, 248, 254), '#815e46', INK, 3)
        art.line([(145, 266), (167, 292)], '#815e46', 12)
        for d in range(-5, 6, 5):
            art.line([(156 + d, 279 + d), (365 + d, 78 + d)], INK, 1)
    else:
        raise ValueError(kind)
    return art.frame()


def cloud(art, x, y, scale=1, color=WHITE):
    for a, b, r in [(0, 10, 22), (27, -2, 34), (65, 5, 28), (89, 18, 20)]:
        art.ellipse((x + (a - r) * scale, y + (b - r) * scale,
                     x + (a + r) * scale, y + (b + r) * scale), color)
    art.rect((x - 8 * scale, y + 13 * scale, x + 96 * scale, y + 38 * scale), color)


def star(art, x, y, radius, color=GOLD):
    angles = [-pi / 2 + i * pi / 5 for i in range(10)]
    points = [(x + (radius if i % 2 == 0 else radius * .45) * cos(a),
               y + (radius if i % 2 == 0 else radius * .45) * sin(a)) for i, a in enumerate(angles)]
    art.polygon(points, color, INK, 3)


def landscape(kind):
    art = Art(SKY)
    if kind in {'mountain', 'hill', 'river', 'waterfall', 'volcano', 'bridge', 'riverbank'}:
        cloud(art, 71, 63, .72)
        cloud(art, 341, 59, .62)
        if kind == 'volcano':
            art = Art('#f5e6dc')
            cloud(art, 179, 61, 1.15, '#c5bdba')
            art.polygon([(31, 324), (177, 129), (239, 111), (285, 130), (451, 324)],
                        '#87766b', INK, 4)
            art.polygon([(183, 131), (222, 120), (260, 121), (284, 137), (264, 156),
                         (245, 146), (260, 201), (250, 245), (220, 198), (219, 155)],
                        CORAL, INK, 3)
            art.line([(237, 146), (226, 175), (242, 201)], GOLD, 6)
        elif kind in {'mountain', 'hill'}:
            if kind == 'mountain':
                art.polygon([(7, 320), (139, 147), (250, 61), (344, 178), (475, 320)],
                            '#829eab', INK, 4)
                art.polygon([(163, 131), (250, 61), (306, 133), (273, 124), (260, 150),
                             (238, 124), (208, 146), (197, 131)], WHITE, INK, 3)
            else:
                art.polygon(curve([(12, 320), (125, 105), (310, 95), (470, 320)]), GREEN, INK, 4)
            art.polygon(curve([(0, 299), (150, 285), (240, 308), (480, 283)]) + [(480, 384), (0, 384)],
                        '#9eb589')
        elif kind == 'waterfall':
            art.polygon([(0, 147), (157, 118), (311, 118), (480, 152), (480, 384), (0, 384)], '#94a17f')
            art.polygon([(33, 147), (133, 143), (143, 205), (197, 205), (198, 269), (337, 258),
                         (364, 132), (442, 145), (439, 303), (45, 327)], '#a78972', INK, 3)
            art.polygon([(170, 121), (315, 121), (302, 165), (290, 209), (286, 250), (324, 289),
                         (310, 317), (154, 317), (146, 289), (174, 242), (175, 177)], '#8ec6d4', INK, 4)
            for x in (194, 227, 264):
                art.line([(x, 147), (x - 10, 255)], WHITE, 6)
            for x in (148, 183, 221, 262, 304):
                art.ellipse((x, 280, x + 38, 300), WHITE)
        else:
            art.polygon(curve([(0, 169), (133, 121), (329, 116), (480, 155)]) + [(480, 384), (0, 384)],
                        '#aabd8a')
            path = curve([(265, 141), (131, 202), (352, 213), (326, 272), (313, 304), (229, 335), (109, 384)])
            opposite = [(x + 25 + (y - 141) * .56, y) for x, y in path]
            art.polygon([*path, *reversed(opposite)], BLUE, TEAL, 3)
            if kind == 'bridge':
                arch = curve([(83, 254), (183, 153), (298, 159), (392, 253)])
                art.polygon([*arch, *((x, y + 34) for x, y in reversed(arch))], TAN, INK, 4)
                for x, y in [(105, 237), (153, 204), (205, 185), (260, 185), (316, 205), (370, 237)]:
                    art.line([(x, y - 24), (x, y + 24)], INK, 5)
                art.line([(x, y - 22) for x, y in arch], INK, 6)
            elif kind == 'riverbank':
                x, y = min(path, key=lambda point: abs(point[1] - 258))
                arrow(art, (x - 100, y - 28), (x, y), CORAL, 7)
    elif kind == 'island':
        art = Art(BLUE)
        for x, y in [(38, 256), (98, 323), (262, 72), (400, 268), (336, 327), (55, 112)]:
            art.line([(x, y), (x + 39, y + 2)], '#9ac4ce', 4)
        art.ellipse((91, 198, 396, 325), '#f0d596', INK, 4)
        art.ellipse((136, 206, 349, 287), GREEN)
        art.line(curve([(245, 256), (271, 198), (268, 155), (255, 119)]), '#80634e', 13)
        for dx, dy in [(-92, 5), (-65, -32), (-20, -45), (66, -30), (89, 4)]:
            petal(art, 255, 120, dx, dy, TEAL)
    elif kind == 'desert':
        art = Art('#f7e8c6')
        art.ellipse((331, 46, 407, 122), GOLD, CORAL, 3)
        art.polygon(curve([(0, 221), (169, 112), (310, 158), (480, 219)]) + [(480, 384), (0, 384)],
                    '#e6ae63')
        art.polygon(curve([(0, 283), (143, 315), (307, 186), (480, 246)]) + [(480, 384), (0, 384)],
                    '#f0cb84')
        art.line(curve([(45, 315), (114, 324), (163, 296), (233, 295)]), '#c99456', 4)
    elif kind == 'cactus':
        art = scenery('#f3e8d3')
        art.polygon([(165, 246), (315, 246), (290, 326), (190, 326)], CORAL, INK, 4)
        art.rect((155, 237, 325, 261), '#e78a6c', INK, 3, radius=8)
        art.line([(238, 232), (238, 100)], INK, 60)
        art.line([(238, 232), (238, 100)], TEAL, 52)
        art.line([(232, 183), (174, 183), (174, 133)], INK, 43)
        art.line([(232, 183), (174, 183), (174, 133)], GREEN, 36)
        art.line([(245, 158), (294, 158), (294, 112)], INK, 41)
        art.line([(245, 158), (294, 158), (294, 112)], GREEN, 34)
        for x, y in [(222, 119), (249, 152), (224, 205), (167, 155), (303, 134)]:
            art.line([(x, y), (x + 8, y - 3)], WHITE, 3)
    elif kind == 'rainbow':
        for radius, color in zip((164, 148, 132, 116, 100, 84),
                                 (CORAL, '#e79f52', GOLD, GREEN, BLUE, VIOLET), strict=True):
            arc = [(240 + radius * cos(pi + i * pi / 90), 271 + radius * sin(pi + i * pi / 90))
                   for i in range(91)]
            art.line(arc, color, 17)
        cloud(art, 26, 281, 1.1)
        cloud(art, 339, 279, 1.05)
    elif kind in {'cloud', 'fog', 'thunder', 'sunrise', 'sunset', 'sun', 'moon', 'planet', 'eclipse'}:
        if kind in {'fog', 'sunrise', 'sunset'}:
            art = Art('#f2dec4' if kind == 'sunset' else '#e5eae0')
            if kind in {'sunrise', 'sunset'}:
                art.ellipse((186, 155, 294, 263), GOLD if kind == 'sunrise' else CORAL, INK, 3)
            art.polygon([(0, 266), (97, 191), (163, 241), (233, 244), (330, 228), (414, 178),
                         (480, 223), (480, 384), (0, 384)], '#7e9b87', INK, 3)
            if kind == 'fog':
                for x, y in [(41, 185), (125, 216), (33, 265), (105, 296)]:
                    art.line([(x, y), (425, y - 4)], '#f6f2de', 18)
            else:
                arrow(art, (245, 101 if kind == 'sunset' else 141),
                      (245, 141 if kind == 'sunset' else 101), CORAL if kind == 'sunset' else TEAL, 5)
        elif kind == 'thunder':
            art = Art('#d0e1e7')
            cloud(art, 145, 140, 2.2, '#849da7')
            art.polygon([(242, 186), (215, 245), (249, 243), (228, 312), (299, 224),
                         (264, 225), (281, 188)], GOLD, INK, 3)
            art.line([(117, 224), (104, 242), (114, 257)], '#6d8595', 5)
            art.line([(344, 226), (357, 244), (347, 260)], '#6d8595', 5)
        elif kind == 'cloud':
            cloud(art, 135, 173, 2.3)
            cloud(art, 78, 267, .8, '#c4dddd')
            cloud(art, 344, 84, .65, '#c4dddd')
        elif kind == 'sun':
            for i in range(12):
                a = i * pi / 6
                art.line([(240 + 105 * cos(a), 192 + 105 * sin(a)),
                          (240 + 133 * cos(a), 192 + 133 * sin(a))], '#e7ac4e', 9)
            art.ellipse((152, 104, 328, 280), GOLD, INK, 4)
        else:
            art = Art('#223f55')
            for x, y in [(51, 76), (405, 101), (107, 276), (372, 279), (328, 52), (69, 185)]:
                star(art, x, y, 8, '#f4e0b4')
            if kind == 'planet':
                art.ellipse((146, 96, 333, 283), '#77a9bb', INK, 4)
                art.ellipse((100, 153, 380, 228), None, GOLD, 4)
                art.ellipse((158, 113, 321, 190), '#77a9bb')
                petal(art, 219, 185, 58, -33, GREEN)
            elif kind == 'eclipse':
                art.ellipse((141, 93, 340, 292), '#e49653', GOLD, 6)
                art.ellipse((151, 103, 330, 282), '#152833', WHITE, 2)
            else:
                art.ellipse((143, 95, 337, 289), GOLD)
                art.ellipse((201, 79, 357, 237), '#223f55')
    else:
        raise ValueError(kind)
    return art.frame()


def vehicle(kind):
    art = scenery('#e4eeec', '#cbdcd9', '#b6cbc8')
    def wheel(x, y, radius):
        art.ellipse((x - radius, y - radius, x + radius, y + radius), INK)
        art.ellipse((x - radius * .68, y - radius * .68, x + radius * .68, y + radius * .68),
                    '#c1d2d1', BLUE, 3)

    if kind == 'bicycle':
        wheel(122, 255, 62)
        wheel(358, 255, 62)
        art.line([(122, 255), (181, 160), (238, 259), (122, 255)], TEAL, 10)
        art.line([(181, 160), (321, 161), (238, 259)], TEAL, 10)
        art.line([(358, 255), (318, 147), (320, 118), (345, 118)], INK, 9)
        art.line([(153, 150), (198, 151)], INK, 12)
        art.ellipse((224, 245, 253, 274), GOLD, INK, 3)
    elif kind in {'car', 'bus', 'truck', 'ambulance'}:
        if kind == 'car':
            art.polygon([(62, 245), (71, 206), (143, 184), (175, 132), (284, 132), (332, 186),
                         (402, 200), (418, 260), (64, 260)], CORAL, INK, 4)
            art.polygon([(161, 182), (183, 144), (278, 144), (313, 182)], '#d3e9e8', INK, 3)
            art.line([(232, 145), (233, 182)], INK, 3)
        else:
            art.rect((57, 122, 414, 264), GOLD if kind == 'bus' else WHITE if kind == 'ambulance' else TEAL,
                     INK, 4, radius=22)
            if kind == 'bus':
                for x in (82, 149, 216, 283, 350):
                    art.rect((x, 143, x + 49, 198), '#cfe5df', INK, 3, radius=6)
            else:
                art.rect((341, 144, 393, 201), '#cfe5df', INK, 3, radius=5)
                art.line([(325, 136), (325, 254)], INK, 3)
                if kind == 'ambulance':
                    art.line([(179, 158), (179, 219)], CORAL, 15)
                    art.line([(149, 188), (210, 188)], CORAL, 15)
                    art.rect((219, 98, 269, 122), CORAL, INK, 3, radius=6)
        wheel(130, 263, 36)
        wheel(344, 263, 36)
    elif kind == 'boat':
        art = Art(SKY)
        art.rect((0, 265, 480, 384), BLUE)
        art.polygon([(86, 263), (394, 263), (345, 318), (134, 318)], CORAL, INK, 4)
        art.line([(234, 60), (234, 269)], INK, 7)
        art.polygon([(223, 80), (223, 250), (101, 250)], WHITE, INK, 4)
        art.polygon([(247, 118), (247, 250), (334, 250)], GOLD, INK, 4)
    elif kind == 'airplane':
        art = Art(SKY)
        cloud(art, 63, 281, .95)
        cloud(art, 340, 92, .8)
        art.polygon([(61, 200), (192, 185), (158, 81), (196, 85), (276, 176), (404, 165), (425, 181),
                     (409, 202), (279, 219), (195, 308), (160, 313), (204, 229), (83, 243), (57, 214)],
                    WHITE, INK, 4)
        for x in (272, 304, 336, 368):
            art.ellipse((x, 187, x + 13, 198), BLUE)
    elif kind == 'rocket':
        art = Art('#29465b')
        for x, y in [(91, 74), (355, 117), (397, 244), (108, 247)]:
            star(art, x, y, 10)
        art.polygon([(219, 240), (184, 238), (160, 288), (219, 266)], CORAL, INK, 3)
        art.polygon([(262, 240), (297, 238), (320, 288), (262, 265)], CORAL, INK, 3)
        art.polygon(curve([(204, 266), (190, 177), (195, 112), (240, 56),
                           (285, 112), (290, 177), (276, 266)]), WHITE, INK, 4)
        art.polygon([(214, 269), (266, 269), (240, 338)], GOLD, CORAL, 4)
        art.ellipse((220, 126, 260, 169), BLUE, INK, 4)
    else:
        raise ValueError(kind)
    return art.frame()


def building(kind):
    art = scenery(SKY, '#d8e3ca', '#c0d2af')
    if kind in {'bank', 'museum', 'library'}:
        art.rect((99, 157, 381, 295), '#ecd9b6', INK, 4, radius=3)
        art.polygon([(66, 161), (240, 72), (415, 161)], '#f7e8ca', INK, 4)
        for x in (120, 187, 260, 329):
            art.rect((x, 163, x + 29, 282), WHITE, INK, 3, radius=3)
        for x, y, w in [(105, 280, 270), (91, 294, 300), (77, 307, 328)]:
            art.rect((x, y, x + w, y + 14), TAN, INK, 3, radius=2)
        if kind == 'bank':
            art.ellipse((221, 109, 259, 146), GOLD, INK, 3)
            art.ellipse((229, 116, 251, 139), None, '#bc8540', 2)
        elif kind == 'library':
            art.polygon([(211, 113), (237, 121), (266, 113), (266, 138), (237, 148), (211, 139)],
                        BLUE, INK, 3)
            art.line([(237, 122), (237, 147)], INK, 3)
        else:
            art.ellipse((222, 111, 257, 144), '#a9bdb6', INK, 3)
            art.line([(228, 135), (249, 121)], WHITE, 5)
    elif kind in {'house', 'hospital', 'school'}:
        if kind == 'house':
            art.rect((118, 167, 362, 315), '#f2d3a4', INK, 4, radius=2)
            art.polygon([(81, 188), (241, 77), (400, 188)], CORAL, INK, 4)
            art.rect((258, 224, 319, 315), '#9e763f', INK, 4, radius=6)
            art.ellipse((271, 265, 280, 274), GOLD)
            art.rect((155, 220, 217, 271), BLUE, INK, 4, radius=2)
            art.line([(186, 224), (186, 266)], WHITE, 4)
        else:
            art.rect((93, 137, 386, 311), '#e9d8b7', INK, 4, radius=7)
            for x in (116, 159, 283, 326):
                for y in (170, 225):
                    art.rect((x, y, x + 33, y + 30), '#a3c7ce', INK, 3, radius=4)
            art.rect((209, 228, 271, 311), BLUE, INK, 3, radius=4)
            if kind == 'hospital':
                art.ellipse((200, 87, 280, 165), WHITE, INK, 4)
                art.line([(240, 105), (240, 147)], CORAL, 11)
                art.line([(219, 126), (261, 126)], CORAL, 11)
            else:
                art.polygon([(186, 144), (240, 87), (294, 144)], CORAL, INK, 4)
                art.ellipse((230, 118, 249, 138), GOLD, INK, 2)
    else:
        raise ValueError(kind)
    return art.frame()


def animal(kind):
    art = scenery(SKY, '#d5e1c6', '#b9cfae')
    if kind in {'bee', 'butterfly'}:
        if kind == 'butterfly':
            for a, color in [(1, GOLD), (-1, CORAL)]:
                outline = curve([(240, 186), (240 + a * 43, 86), (240 + a * 158, 45), (240 + a * 141, 132),
                                 (240 + a * 137, 174), (240 + a * 124, 187), (240 + a * 57, 197),
                                 (240 + a * 144, 207), (240 + a * 146, 290), (240 + a * 80, 276),
                                 (240 + a * 39, 274), (240 + a * 14, 238), (240, 186)])
                art.polygon(outline, color, INK, 4)
                for x, y, r in [(240 + a * 93, 132, 21), (240 + a * 73, 232, 17)]:
                    art.ellipse((x - r, y - r, x + r, y + r), '#fff1ba', INK, 3)
            art.line([(240, 143), (240, 244)], INK, 17)
            art.line([(240, 145), (220, 111), (202, 104)], INK, 5)
            art.line([(240, 145), (260, 111), (280, 104)], INK, 5)
        else:
            art.ellipse((167, 74, 246, 189), '#d3e9ef', INK, 3)
            art.ellipse((239, 76, 321, 191), '#d3e9ef', INK, 3)
            art.ellipse((121, 144, 343, 265), GOLD, INK, 4)
            for x in (172, 221):
                art.line(curve([(x, 153), (x + 24, 179), (x + 25, 227), (x, 255)]), INK, 14)
            art.ellipse((276, 163, 352, 239), GOLD, INK, 4)
            art.ellipse((325, 186, 336, 198), INK)
            art.line([(322, 164), (337, 140), (350, 141)], INK, 4)
            art.polygon([(125, 188), (100, 205), (125, 224)], INK)
    elif kind in {'turtle', 'sea-turtle'}:
        if kind == 'sea-turtle':
            art = Art('#cce7e7')
        for x, y in [(168, 245), (282, 250), (152, 162), (275, 160)]:
            art.ellipse((x - 28, y - 29, x + 30, y + 25), GREEN, INK, 4)
        art.ellipse((98, 119, 327, 274), '#607f63', INK, 4)
        art.polygon([(157, 165), (216, 138), (274, 165), (290, 211), (221, 246), (151, 212)], GREEN, INK, 3)
        art.line([(216, 139), (220, 246)], TEAL, 4)
        art.line([(154, 165), (290, 211)], TEAL, 4)
        art.line([(273, 166), (152, 212)], TEAL, 4)
        art.ellipse((303, 171, 388, 229), GREEN, INK, 4)
        art.ellipse((361, 189, 369, 198), INK)
        art.line([(367, 209), (377, 207)], INK, 2)
    elif kind in {'fish', 'goldfish'}:
        art = Art('#c9e5e6')
        art.polygon([(165, 183), (74, 126), (80, 254), (167, 207)], GOLD, INK, 4)
        art.ellipse((141, 133, 372, 252), '#de8b60' if kind == 'goldfish' else BLUE, INK, 4)
        art.polygon([(237, 220), (217, 265), (276, 230)], GOLD, INK, 3)
        art.ellipse((319, 165, 337, 184), WHITE, INK, 3)
        art.ellipse((330, 171, 337, 179), INK)
        art.line(curve([(312, 179), (300, 197), (302, 211), (311, 225)]), INK, 3)
        for x, y, r in [(388, 151, 10), (413, 126, 15), (384, 112, 8)]:
            art.ellipse((x - r, y - r, x + r, y + r), None, WHITE, 3)
    elif kind in {'cat', 'rabbit', 'bear', 'dog'}:
        body_color = '#b88c74' if kind in {'dog', 'bear'} else '#e1c6a7'
        if kind == 'rabbit':
            for x in (174, 246):
                art.ellipse((x, 52, x + 59, 208), body_color, INK, 4)
                art.ellipse((x + 14, 71, x + 44, 176), '#dda7a1')
        elif kind == 'cat':
            art.polygon([(132, 182), (145, 85), (212, 155), (276, 155), (335, 91), (351, 191)],
                        body_color, INK, 4)
        else:
            for x in (124, 303):
                art.ellipse((x, 107, x + 62, 206), '#966d5d', INK, 4)
        art.ellipse((139, 153, 344, 316), body_color, INK, 4)
        for x in (193, 289):
            art.ellipse((x - 6, 212, x + 7, 228), INK)
        art.ellipse((211, 236, 270, 282), '#f8e6ca')
        art.polygon([(226, 240), (255, 240), (241, 258)], CORAL if kind in {'cat', 'rabbit'} else INK, INK, 2)
        art.line([(241, 257), (241, 265), (233, 274)], INK, 3)
        art.line([(241, 265), (252, 272)], INK, 3)
        if kind in {'cat', 'rabbit'}:
            for start, end in [((207, 259), (151, 241)), ((207, 269), (154, 279)),
                               ((273, 258), (330, 240)), ((273, 269), (326, 279))]:
                art.line([start, end], INK, 3)
    else:
        raise ValueError(kind)
    return art.frame()


def symbols(kind):
    art = scenery('#eef0e0', '#dce0c8', '#ced3ba')
    if kind in {'circle', 'triangle', 'square', 'rectangle', 'oval', 'diamond', 'hexagon'}:
        if kind in {'circle', 'oval'}:
            rx = 104 if kind == 'circle' else 129
            ry = 104 if kind == 'circle' else 79
            art.ellipse((240 - rx, 197 - ry, 240 + rx, 197 + ry), GOLD, INK, 5)
        elif kind in {'square', 'rectangle'}:
            rx = 92 if kind == 'square' else 131
            art.polygon([(240 - rx, 103), (240 + rx, 103), (240 + rx, 287), (240 - rx, 287)], BLUE, INK, 5)
        elif kind == 'triangle':
            art.polygon([(102, 287), (240, 89), (378, 287)], CORAL, INK, 5)
        elif kind == 'diamond':
            art.polygon([(240, 70), (367, 198), (240, 326), (114, 198)], BLUE, INK, 5)
        else:
            art.polygon([(240 + 114 * cos(i * pi / 3), 195 + 114 * sin(i * pi / 3)) for i in range(6)], GREEN, INK, 5)
    elif kind == 'star':
        art = Art('#28475c')
        star(art, 240, 193, 120)
        star(art, 97, 97, 12, '#f5da98')
        star(art, 376, 97, 16, '#f5da98')
        star(art, 390, 276, 13, '#f5da98')
    elif kind in {'up', 'down', 'left', 'right'}:
        dx, dy = {'up': (0, -1), 'down': (0, 1), 'left': (-1, 0), 'right': (1, 0)}[kind]
        art.ellipse((119, 71, 361, 313), WHITE, INK, 4)
        arrow(art, (240 - dx * 58, 192 - dy * 58), (240 + dx * 58, 192 + dy * 58), TEAL, 16)
    elif kind in {'increase', 'decrease', 'oscillate', 'stable', 'peak'}:
        art.rect((74, 54, 407, 303), WHITE, INK, 4, radius=12)
        for y in (103, 153, 203, 253):
            art.line([(102, y), (377, y)], '#d4dfd1', 3)
        art.line([(101, 83), (101, 274), (383, 274)], INK, 4)
        levels = {'increase': [258, 226, 237, 164, 131, 91],
                  'decrease': [91, 128, 119, 195, 223, 256],
                  'oscillate': [245, 138, 223, 133, 215, 127],
                  'stable': [175, 171, 177, 173, 174, 172],
                  'peak': [255, 204, 167, 99, 163, 209]}[kind]
        path = list(zip(range(112, 380, 49), levels, strict=True))
        art.line(path, TEAL if kind == 'increase' else CORAL, 9)
        if kind == 'peak':
            art.ellipse((path[3][0] - 11, levels[3] - 11, path[3][0] + 11, levels[3] + 11), GOLD, INK, 3)
        else:
            arrow(art, path[-2], path[-1], TEAL if kind == 'increase' else CORAL, 7)
    elif kind in {'equal', 'unbalanced'}:
        art.polygon([(240, 190), (201, 299), (280, 299)], BLUE, INK, 4)
        ly, ry = (183, 183) if kind == 'equal' else (205, 159)
        art.line([(99, ly), (381, ry)], INK, 10)
        for x, y in [(135, ly), (344, ry)]:
            art.rect((x - 33, y - 62, x + 33, y - 5), GOLD, INK, 4, radius=5)
        if kind == 'unbalanced':
            art.rect((103, ly - 112, 167, ly - 63), CORAL, INK, 4, radius=5)
    elif kind in {'big', 'small', 'wide', 'narrow', 'short', 'long', 'thick', 'thin'}:
        art.rect((81, 76, 399, 307), WHITE, INK, 4, radius=16)
        art.line([(240, 104), (240, 279)], '#b9cbc0', 3)
        a, b = (TEAL, '#ced6c1') if kind in {'big', 'wide', 'long', 'thick'} else ('#ced6c1', CORAL)
        if kind in {'big', 'small'}:
            art.ellipse((96, 124, 230, 260), a, INK, 4)
            art.ellipse((292, 161, 374, 242), b, INK, 4)
        elif kind in {'long', 'short'}:
            art.rect((118, 107, 207, 277), a, INK, 4, radius=6)
            art.rect((279, 185, 368, 277), b, INK, 4, radius=6)
        elif kind in {'wide', 'narrow'}:
            art.rect((98, 145, 226, 249), a, INK, 4, radius=6)
            art.rect((307, 145, 350, 249), b, INK, 4, radius=6)
        else:
            art.rect((104, 150, 226, 243), a, INK, 4, radius=6)
            art.rect((269, 188, 384, 209), b, INK, 4, radius=5)
    elif kind in {'inside', 'outside', 'above', 'below', 'center', 'between', 'separate', 'connect'}:
        art.rect((142, 92, 338, 298), '#e1ead5', INK, 4, radius=12)
        if kind in {'inside', 'outside', 'above', 'below', 'center'}:
            x, y = {'inside': (185, 236), 'outside': (382, 210), 'above': (241, 50), 'below': (241, 339),
                    'center': (240, 195)}[kind]
            art.ellipse((x - 23, y - 23, x + 23, y + 23), CORAL, INK, 3)
            if kind == 'center':
                art.line([(162, y), (208, y)], TEAL, 4)
                art.line([(273, y), (319, y)], TEAL, 4)
        else:
            art.rect((106, 158, 187, 236), BLUE, INK, 4, radius=8)
            art.rect((292, 158, 373, 236), GOLD, INK, 4, radius=8)
            if kind == 'connect':
                art.line([(189, 196), (291, 196)], TEAL, 9)
            elif kind == 'between':
                art.ellipse((220, 176, 261, 218), CORAL, INK, 3)
            else:
                arrow(art, (218, 195), (187, 195), CORAL, 5)
                arrow(art, (264, 195), (294, 195), CORAL, 5)
    elif kind in {'open', 'closed'}:
        art.rect((145, 63, 335, 310), '#a38462', INK, 5, radius=5)
        art.rect((162, 79, 319, 309), '#284450', INK, 4, radius=3)
        if kind == 'open':
            art.polygon([(319, 80), (379, 47), (379, 333), (319, 309)], TAN, INK, 5)
            art.ellipse((365, 178, 373, 193), GOLD)
        else:
            art.rect((163, 80, 318, 308), TAN, INK, 4, radius=3)
            art.ellipse((288, 182, 301, 195), GOLD, INK, 2)
    elif kind in {'full', 'empty', 'half', 'hot', 'cold', 'melt', 'freeze', 'spill'}:
        if kind in {'melt', 'freeze'}:
            art.ellipse((264, 231, 386, 270), BLUE, INK, 3)
            art.polygon([(90, 176), (112, 152), (205, 157), (188, 182), (188, 270),
                         (90, 265)], '#aedce4', INK, 4)
            art.polygon([(188, 182), (205, 157), (205, 242), (188, 270)], '#7db7c9', INK, 3)
            art.line([(90, 176), (188, 182)], INK, 3)
            art.line([(106, 193), (106, 247), (163, 250)], WHITE, 4)
            for theta in (0, pi / 3, 2 * pi / 3):
                art.line([(137 - 11 * cos(theta), 217 - 11 * sin(theta)),
                          (137 + 11 * cos(theta), 217 + 11 * sin(theta))], WHITE, 3)
            arrow(art, (207, 215), (252, 215), CORAL, 7) if kind == 'melt' else arrow(art, (252, 215), (207, 215), TEAL, 7)
        elif kind == 'spill':
            art.polygon([(158, 131), (227, 164), (216, 233), (149, 203)], WHITE, INK, 4)
            art.ellipse((223, 188, 249, 218), BLUE)
            art.ellipse((257, 224, 343, 257), BLUE, TEAL, 3)
            art.ellipse((342, 251, 396, 272), BLUE, TEAL, 3)
        elif kind in {'hot', 'cold'}:
            art.rect((196, 73, 249, 251), WHITE, INK, 4, radius=20)
            color = CORAL if kind == 'hot' else BLUE
            art.ellipse((182, 220, 263, 302), color, INK, 4)
            art.line([(222, 256), (222, 111 if kind == 'hot' else 204)], color, 15)
            for y in (114, 144, 174, 204):
                art.line([(248, y), (269, y)], INK, 3)
            if kind == 'hot':
                for x in (108, 144, 321, 361):
                    art.line(curve([(x, 206), (x - 18, 187), (x + 20, 169), (x, 146)]), CORAL, 5)
            else:
                for y in (133, 202):
                    for i in range(3):
                        a = i * pi / 3
                        art.line([(336 - 22 * cos(a), y - 22 * sin(a)), (336 + 22 * cos(a), y + 22 * sin(a))], BLUE, 4)
        else:
            art.polygon([(141, 97), (340, 97), (308, 305), (172, 305)], WHITE, INK, 4)
            if kind != 'empty':
                y = 119 if kind == 'full' else 209
                art.polygon([(149 + (y - 97) * .14, y), (332 - (y - 97) * .14, y),
                             (301, 298), (179, 298)], BLUE, TEAL, 2)
    else:
        raise ValueError(kind)
    return art.frame()


def swatch(color):
    art = scenery('#f3eee0', '#e5e0d5', '#d4cec0')
    art.polygon([(129, 98), (350, 76), (372, 275), (149, 301)], WHITE, INK, 4)
    art.polygon([(147, 115), (334, 97), (350, 257), (164, 278)], color, INK, 3)
    return art.frame()


def count_objects(number):
    art = scenery('#eceee0', '#dedfc9', '#cdd1ba')
    art.rect((56, 59, 425, 315), WHITE, INK, 4, radius=21)
    if number:
        columns = 1 if number == 1 else 2 if number <= 4 else 4 if number <= 12 else 5
        rows = (number + columns - 1) // columns
        radius = 44 if number <= 4 else 27 if number <= 12 else 19
        for index in range(number):
            row, column = divmod(index, columns)
            width = min(columns, number - row * columns)
            x = 240 + (column - (width - 1) / 2) * (radius * 2 + 19)
            y = 188 + (row - (rows - 1) / 2) * (radius * 2 + 12)
            art.ellipse((x - radius, y - radius, x + radius, y + radius), GOLD, INK, 3)
    return art.frame()


def relationship(kind):
    art = scenery('#eaf1e4', '#dce5cd', '#c9d5ba')

    def dot(x, y, radius=18, color=CORAL):
        art.ellipse((x - radius, y - radius, x + radius, y + radius), color, INK, 3)

    def bar(x, y, w, h, color=BLUE):
        art.rect((x, y, x + w, y + h), color, INK, 3, radius=4)

    if kind in {'parallel', 'perpendicular', 'intersect', 'overlap', 'symmetry', 'bend', 'slant'}:
        art.rect((69, 62, 412, 307), WHITE, INK, 4, radius=14)
        if kind == 'parallel':
            art.line([(126, 191), (342, 113)], TEAL, 9)
            art.line([(137, 253), (353, 175)], BLUE, 9)
        elif kind == 'perpendicular':
            art.line([(109, 224), (363, 224)], TEAL, 9)
            art.line([(235, 90), (235, 272)], BLUE, 9)
            art.line([(236, 190), (269, 190), (269, 223)], CORAL, 4)
        elif kind == 'intersect':
            art.line([(127, 249), (345, 126)], TEAL, 9)
            art.line([(121, 116), (349, 239)], BLUE, 9)
            dot(237, 180, 13)
        elif kind == 'overlap':
            art.ellipse((120, 105, 277, 262), BLUE, INK, 4)
            art.ellipse((201, 105, 358, 262), '#96bb83', INK, 4)
            art.polygon(curve([(241, 115), (275, 138), (296, 208), (241, 250),
                               (193, 210), (184, 152), (241, 115)]), TEAL, INK, 3)
        elif kind == 'symmetry':
            for y in range(86, 282, 25):
                art.line([(240, y), (240, y + 12)], '#a4b9a7', 3)
            for sign in (-1, 1):
                art.polygon([(240 + sign * x, y) for x, y in [(9, 148), (57, 113), (94, 169),
                             (95, 209), (48, 248), (9, 215)]], GOLD, INK, 4)
        elif kind == 'bend':
            art.line(curve([(110, 120), (228, 120), (244, 163), (248, 218),
                            (250, 260), (309, 263), (361, 263)]), TEAL, 15)
        else:
            art.line([(131, 242), (338, 242)], '#a9baae', 3)
            art.line([(137, 240), (338, 114)], TEAL, 13)
    elif kind in {'near', 'far', 'follow', 'distance', 'apart', 'together', 'collide'}:
        art.line([(68, 256), (412, 256)], '#abb8ab', 3)
        if kind in {'near', 'far', 'distance', 'apart'}:
            left, right = (199, 275) if kind == 'near' else (116, 366)
            dot(left, 214, 31, BLUE)
            dot(right, 214, 31)
            if kind in {'distance', 'apart'}:
                arrow(art, (221, 156), (145, 156), TEAL, 5)
                arrow(art, (255, 156), (336, 156), TEAL, 5)
        elif kind == 'collide':
            dot(214, 210, 27, BLUE)
            dot(267, 210, 27)
            arrow(art, (108, 210), (174, 210), TEAL, 6)
            arrow(art, (371, 210), (306, 210), TEAL, 6)
            star(art, 241, 142, 23)
        else:
            for i in range(3):
                dot(176 + 66 * i, 206, 26, [BLUE, GOLD, CORAL][i])
            if kind == 'follow':
                arrow(art, (167, 126), (330, 126), TEAL, 7)
    elif kind in {'expand', 'shrink', 'scatter', 'collect', 'rotate', 'repeat', 'flip', 'reverse'}:
        if kind in {'expand', 'shrink'}:
            radii = (30, 68) if kind == 'expand' else (68, 30)
            dot(138, 194, radii[0], GOLD)
            arrow(art, (213, 194), (264, 194), TEAL, 7)
            dot(339, 194, radii[1], GOLD)
        elif kind in {'scatter', 'collect'}:
            tight = [(137, 180), (157, 198), (175, 167), (173, 219)]
            loose = [(285, 142), (362, 149), (321, 212), (389, 248)]
            for x, y in tight + loose:
                dot(x, y, 9, GOLD)
            arrow(art, (205, 192), (260, 192), TEAL, 6) if kind == 'scatter' else arrow(art, (257, 192), (206, 192), TEAL, 6)
        elif kind in {'rotate', 'repeat'}:
            arc = [(240 + 95 * cos(.5 + i * pi * 1.65 / 60), 194 + 95 * sin(.5 + i * pi * 1.65 / 60))
                   for i in range(61)]
            art.line(arc, TEAL, 8)
            arrow(art, arc[-6], arc[-1], TEAL, 7)
            if kind == 'rotate':
                art.polygon([(234, 141), (290, 192), (243, 242), (191, 194)], GOLD, INK, 4)
            else:
                for x in (216, 241, 265):
                    dot(x, 192, 9, GOLD)
        else:
            arrow(art, (112, 208), (206, 208), BLUE, 9)
            arrow(art, (362, 208), (269, 208), CORAL, 9)
    elif kind in {'choice', 'allow', 'ban', 'equal-sign', 'different', 'some', 'none', 'more', 'less'}:
        art.rect((67, 64, 413, 301), WHITE, INK, 4, radius=14)
        if kind == 'choice':
            for x, c in [(126, '#c8cfbd'), (240, GOLD), (353, '#c8cfbd')]:
                bar(x - 34, 163, 68, 68, c)
            art.line([(221, 132), (235, 145), (261, 115)], TEAL, 7)
        elif kind in {'allow', 'ban'}:
            art.ellipse((160, 103, 320, 263), '#dae5d1', INK, 4)
            if kind == 'allow':
                art.line([(197, 179), (229, 214), (281, 142)], TEAL, 12)
            else:
                art.ellipse((169, 113, 311, 253), None, CORAL, 11)
                art.line([(185, 232), (292, 133)], CORAL, 10)
        elif kind == 'equal-sign':
            for x in (123, 330):
                dot(x, 184, 41, BLUE)
            art.line([(210, 170), (269, 170)], TEAL, 7)
            art.line([(210, 197), (269, 197)], TEAL, 7)
        elif kind == 'different':
            dot(151, 185, 51, BLUE)
            bar(277, 133, 101, 102, CORAL)
            art.line([(240, 110), (240, 261)], '#afbfb0', 4)
        elif kind in {'more', 'less'}:
            for x, y in [(132, 150), (175, 150), (132, 203), (175, 203), (153, 247)]:
                dot(x, y, 14, TEAL if kind == 'more' else '#cad3bf')
            for x in (304, 348):
                dot(x, 180, 14, CORAL if kind == 'less' else '#cad3bf')
            art.line([(242, 111), (242, 257)], '#afbfb0', 4)
        else:
            for i in range(5):
                x = 116 + 61 * i
                dot(x, 183, 15, TEAL if kind == 'some' and i < 2 else '#dfe4d1')
            if kind == 'none':
                art.line([(108, 230), (367, 137)], CORAL, 6)
    elif kind in {'start', 'stop', 'pause', 'continue', 'finish', 'success', 'urgent', 'goal'}:
        if kind in {'start', 'pause', 'stop', 'continue'}:
            art.ellipse((135, 78, 345, 288), '#d1deca', INK, 4)
            if kind in {'start', 'continue'}:
                art.polygon([(209, 123), (300, 183), (209, 245)], TEAL, INK, 4)
            elif kind == 'pause':
                bar(190, 126, 31, 116, GOLD)
                bar(259, 126, 31, 116, GOLD)
            else:
                bar(189, 131, 103, 103, CORAL)
        elif kind in {'finish', 'goal', 'success'}:
            art.line([(164, 283), (164, 78)], INK, 8)
            art.polygon([(165, 89), (331, 100), (293, 157), (166, 148)], GOLD, INK, 4)
            if kind == 'finish':
                for x in (175, 209, 243, 277):
                    art.rect((x, 99, x + 16, 118), INK)
                    art.rect((x + 16, 120, x + 32, 140), INK)
            elif kind == 'goal':
                star(art, 244, 124, 19, WHITE)
                arrow(art, (256, 267), (173, 206), TEAL, 7)
            else:
                art.line([(209, 118), (233, 137), (274, 103)], TEAL, 7)
        else:
            art.ellipse((151, 88, 330, 267), CORAL, INK, 4)
            art.line([(240, 130), (240, 194)], WHITE, 12)
            dot(240, 223, 7, WHITE)
            for x in (101, 377):
                art.line([(x, 143), (x + (12 if x < 150 else -12), 169)], CORAL, 6)
    elif kind in {'crack', 'break', 'repair', 'join', 'cut', 'tie', 'untie', 'wrap', 'sharp', 'dull'}:
        if kind in {'crack', 'break', 'repair'}:
            bar(113, 127, 254, 126, '#eac49b')
            art.line([(248, 126), (223, 163), (257, 183), (226, 218), (248, 250)], CORAL, 7)
            if kind == 'repair':
                art.rect((191, 149, 286, 226), TEAL, INK, 3, radius=9)
                art.line([(206, 184), (274, 184)], '#b8dacc', 3)
            if kind == 'break':
                arrow(art, (231, 296), (167, 296), CORAL, 5)
                arrow(art, (250, 296), (316, 296), CORAL, 5)
        elif kind in {'join', 'tie', 'untie', 'cut'}:
            if kind == 'join':
                art.rect((106, 152, 249, 239), BLUE, INK, 3, radius=4)
                art.rect((238, 152, 374, 239), GOLD, INK, 3, radius=4)
                dot(240, 195, 20, TEAL)
            elif kind == 'cut':
                art.line([(94, 192), (196, 192)], CORAL, 12)
                art.line([(287, 192), (390, 192)], CORAL, 12)
                for x, y in [(219, 141), (263, 141)]:
                    art.ellipse((x - 15, y - 14, x + 15, y + 14), None, TEAL, 6)
                art.line([(219, 153), (260, 226)], INK, 6)
                art.line([(263, 153), (222, 226)], INK, 6)
            else:
                left = curve([(109, 254), (155, 247), (202, 239), (247, 194),
                              (303, 137), (293, 103), (259, 116), (224, 133), (225, 183), (284, 217)])
                right = [(480 - x, y - 9) for x, y in left]
                if kind == 'untie':
                    left = [(x - 23, y) for x, y in left]
                    right = [(x + 23, y) for x, y in right]
                art.line(left, TEAL, 8)
                art.line(right, CORAL, 8)
        elif kind == 'wrap':
            art.rect((137, 117, 343, 270), GOLD, INK, 4, radius=6)
            bar(224, 117, 31, 154, CORAL)
            bar(137, 175, 206, 26, CORAL)
            art.ellipse((189, 87, 242, 123), None, CORAL, 7)
            art.ellipse((242, 87, 295, 123), None, CORAL, 7)
        else:
            tip = (355, 183) if kind == 'sharp' else (330, 183)
            art.polygon([(115, 135), (262, 155), tip, (261, 211), (115, 230)], GOLD, INK, 4)
            dot(*tip, 10)
    else:
        raise ValueError(kind)
    return art.frame()


def people_action(kind):
    art = scenery('#f2e9d7')
    warm = '#e4a482'
    tan = '#b87f62'
    if kind in {'whisper', 'agree', 'share', 'give', 'cooperate', 'help'}:
        person(art, 163 if kind == 'whisper' else 113, 115, 1, TEAL, warm, '#41404a')
        person(art, 308 if kind == 'whisper' else 364, 114, -1, CORAL, tan, '#353b43')
        if kind == 'whisper':
            art.line([(213, 168), (247, 161)], '#9ca583', 3)
            art.line([(215, 177), (238, 176)], '#b9b494', 2)
            pointing_arm(art, [(182, 241), (222, 223), (207, 190), (209, 181)], warm, TEAL)
        elif kind == 'agree':
            art.ellipse((206, 85, 274, 153), '#c9dfb3', INK, 3)
            art.line([(221, 117), (235, 131), (259, 102)], TEAL, 7)
        else:
            pointing_arm(art, [(125, 250), (161, 277), (196, 260), (218, 254)], warm, TEAL)
            pointing_arm(art, [(352, 250), (318, 272), (280, 259), (258, 254)], tan, CORAL)
            if kind == 'give':
                arrow(art, (207, 192), (280, 192), TEAL, 7)
            if kind == 'cooperate':
                art.rect((202, 227, 243, 276), BLUE, INK, 3, radius=4)
                art.rect((243, 227, 274, 276), GOLD, INK, 3, radius=4)
                art.ellipse((235, 241, 252, 261), BLUE, INK, 2)
            elif kind == 'help':
                art.rect((202, 237, 272, 282), TAN, INK, 3, radius=3)
                arrow(art, (239, 213), (239, 176), TEAL, 5)
            else:
                art.rect((210, 232, 269, 279), GOLD, INK, 3, radius=5)
                if kind == 'share':
                    art.line([(240, 232), (240, 279)], INK, 3)
    elif kind in {'yawn', 'laugh', 'sad', 'angry', 'scared', 'happy', 'surprised', 'think', 'listen'}:
        if kind == 'angry':
            person(art, 214, 114, 1, CORAL, warm, '#41404a', heated=True)
            art.line([(299, 117), (315, 123), (307, 134), (329, 135)], CORAL, 5)
        else:
            person(art, 209, 114, 1, BLUE, warm, '#41404a')
        if kind in {'yawn', 'surprised', 'laugh'}:
            art.ellipse((225, 158, 252, 181 if kind == 'yawn' else 174), '#823f43', INK, 3)
            if kind == 'yawn':
                pointing_arm(art, [(201, 247), (253, 243), (256, 201), (249, 179)], warm, BLUE)
            else:
                for y in (154, 171, 188):
                    art.line([(276, y), (316, y + (y - 170) * .6)], GOLD, 4)
        elif kind in {'sad', 'scared'}:
            art.line(curve([(229, 172), (234, 162), (241, 164), (247, 168)]), INK, 4)
            if kind == 'sad':
                art.polygon(curve([(236, 150), (216, 171), (222, 182), (232, 181),
                                   (243, 180), (241, 162), (236, 150)]), '#79b9c9', INK, 2)
            else:
                art.line([(303, 127), (291, 139), (305, 154), (291, 166)], CORAL, 4)
        elif kind == 'think':
            art.ellipse((283, 54, 362, 126), WHITE, INK, 3)
            art.ellipse((268, 114, 283, 128), WHITE, INK, 2)
            art.ellipse((254, 126, 265, 136), WHITE, INK, 2)
            art.ellipse((304, 66, 338, 99), GOLD, INK, 3)
            art.rect((314, 99, 328, 111), TAN, INK, 2, radius=3)
        elif kind == 'listen':
            for radius in (15, 26, 38):
                art.line([(314 + radius * cos(.8 * pi + i * pi * .4 / 20),
                           152 + radius * sin(.8 * pi + i * pi * .4 / 20)) for i in range(21)], TEAL, 3)
        elif kind == 'happy':
            for x, y in ((292, 103), (332, 139), (311, 192)):
                star(art, x, y, 12)
    else:
        raise ValueError(kind)
    return art.frame()
