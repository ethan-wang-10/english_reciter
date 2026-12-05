"""Visual vocabulary for counts, measurements, and everyday quantities."""

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, INK, TAN, TEAL, WHITE, arrow, scenery


MEASURE_SCENES = {
    'bottle': ('一瓶水，瓶盖底下可见蓝色的水', '一瓶|一瓶水|一整瓶'),
    'bundle': ('用绳子扎成一束的几根木棍', '一捆|一束|一扎|一捆的量'),
    'pair': ('两件相配的物品组成一双', '一双|一对|成对的|成双的|一副|一对的'),
    'width': ('横向箭头量出桌面的宽度', '宽度|横向长度|横宽'),
    'height': ('竖直箭头从地面量到物体顶部', '高度|海拔高度|身高|竖直高度'),
    'depth': ('箭头从水面向下指到水底', '深度|水深|深浅'),
    'capacity': ('水注入容器后达到标出的容量上限', '容量|容积|可容纳的量'),
    'weight': ('箱子放在秤上，秤的表盘上有读数指针', '重量|称重|称重量|称…的重量'),
    'temperature': ('温度升高后，温度计的红色液柱变长', '温度|气温|体温|测温'),
    'score': ('试卷右上方圈出了答题所获的分数', '考试分数|试卷得分|成绩分数'),
    'numerator': ('分隔线上方的三个点被标亮', '分数的分子|分子（分数上方）'),
    'denominator': ('分隔线下方的四个点被标亮', '分母|分数的分母'),
    'double': ('一组圆点复制为两组，总量增加到两倍', '双倍的|两倍的|两倍|加倍|变为两倍|双份'),
    'almost': ('完成的进度离终点仅剩很短的一段', '几乎|差一点|将近|接近完成|快要完成'),
    'barely': ('完成的进度刚刚超过标记的最低要求', '勉强地|才刚刚够|勉强达到|几乎不'),
    'package': ('一包封好的饼干', '一包|一整包|一袋|一包东西'),
    'racing': ('两个不同站点之间标出行进的距离', '路程|行进距离|行驶路程|里程，英里数'),
}


DIGITS = {
    '0': 'abcedf', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc',
    '5': 'afgcd', '6': 'afgecd', '7': 'abc', '8': 'abcdefg', '9': 'abfgcd',
}
SEGMENTS = dict(zip('abcdefg', [
    ((0, 0), (15, 0)), ((15, 0), (15, 17)), ((15, 17), (15, 34)),
    ((0, 34), (15, 34)), ((0, 17), (0, 34)), ((0, 0), (0, 17)), ((0, 17), (15, 17)),
], strict=True))


def number_label(art, number, x, y, scale=1, color=INK):
    for i, character in enumerate(str(number)):
        for segment in DIGITS[character]:
            art.line([(x+(i*25+px)*scale, y+py*scale) for px,py in SEGMENTS[segment]], color, 4*scale)


def large_count(number):
    art = scenery('#eef0e3', '#e1e4d2', '#ced7bd')
    art.rect((62,55,418,305),WHITE,INK,4,radius=15)
    label_width = len(str(number))*25 - 10
    scale = min(1.8, 310/label_width)
    number_label(art, number, 240-label_width*scale/2, 86, scale)
    if number <= 100:
        for i in range(number):
            row,column=divmod(i,10)
            x,y=145+column*21,163+row*13
            art.ellipse((x-4,y-4,x+4,y+4),GOLD,INK,1)
    else:
        for i, digit in enumerate(str(number)):
            x=240+(i-(len(str(number))-1)/2)*24
            art.rect((x-9,192,x+9,257), '#d9e3d3' if digit=='0' else GOLD,INK,2,radius=3)
    return art.frame()


def measure(kind):
    art = scenery('#edece0', '#e0e1cf', '#ced6bc')

    def disk(x, y, radius, color):
        art.ellipse((x-radius,y-radius,x+radius,y+radius),color,INK,3)

    def card(x, y, width, height, color=WHITE):
        art.rect((x,y,x+width,y+height),color,INK,4,radius=8)

    def dimension(start, end):
        arrow(art,start,end,CORAL,7)
        arrow(art,end,start,CORAL,7)

    if kind in {'bottle', 'package', 'pair', 'bundle'}:
        if kind=='bottle':
            glass=[(201,103),(277,103),(277,124),(302,154),(302,272),
                   (287,288),(191,288),(176,272),(176,154),(201,124)]
            art.polygon(glass,'#c7e3df',INK,4)
            art.polygon([(181,198),(296,198),(296,268),(283,281),(196,281),(182,270)],BLUE)
            card(194,76,90,26,TEAL)
            art.line([(200,162),(200,232)],WHITE,6)
        elif kind=='package':
            art.polygon([(135,89),(345,89),(328,131),(344,269),(137,269),(152,131)],TAN,INK,5)
            art.line([(145,119),(333,119)],TEAL,5)
            art.line([(143,249),(337,249)],TEAL,5)
            for x,y in ((214,171),(267,200),(202,218)):
                disk(x,y,19,GOLD)
                for dx,dy in ((-5,-3),(4,5),(4,-7)):
                    disk(x+dx,y+dy,2,INK)
        elif kind=='bundle':
            for x,y in ((151,138),(145,163),(171,185),(149,215),(173,240)):
                art.line([(x,y),(x+156,y-28)],INK,18)
                art.line([(x,y),(x+156,y-28)],TAN,12)
            art.line([(214,120),(232,242),(255,238),(240,119)],CORAL,9)
        else:
            for x in (173,307):
                art.polygon([(x-56,205),(x-38,195),(x-34,151),(x+22,151),
                             (x+31,188),(x+63,209),(x+62,243),(x-55,243)],BLUE,INK,4)
                art.line([(x-53,226),(x+61,226)],WHITE,6)
                for y in (169,185):
                    art.line([(x-27,y),(x+24,y)],WHITE,4)
    elif kind in {'width', 'height', 'depth', 'capacity', 'racing'}:
        card(53,76,373,211)
        if kind in {'height','width'}:
            art.polygon([(127,121),(310,121),(353,203),(166,203)],TAN,INK,4)
            if kind=='height':
                art.line([(163,203),(163,255)],INK,8)
                art.line([(353,203),(353,255)],INK,8)
                dimension((101,124),(101,253))
            else:
                dimension((127,102),(310,102))
        elif kind in {'depth','capacity'}:
            art.polygon([(139,116),(165,256),(313,256),(339,116)],'#c8ddd8',INK,4)
            art.polygon([(149,168),(329,168),(309,251),(170,251)],BLUE,INK,3)
            if kind=='depth':
                dimension((236,177),(236,243))
            else:
                art.line([(159,133),(319,133)],CORAL,5)
                for y in range(151,234,16):
                    art.line([(305,y),(323,y)],INK,3)
        else:
            motif(art,'mountain',121,160,.7)
            motif(art,'tree',351,157,.7)
            dimension((108,238),(369,238))
    elif kind in {'weight','temperature','score'}:
        if kind=='weight':
            card(142,118,195,99,TAN)
            art.line([(143,169),(337,169)],INK,3)
            art.line([(241,118),(241,168)],GOLD,20)
            card(114,215,250,60,TEAL)
            disk(238,247,22,WHITE)
            art.line([(239,247),(246,233)],CORAL,4)
        elif kind=='temperature':
            for x, y in ((158,163),(313,99)):
                card(x-17,81,34,154)
                disk(x,239,29,WHITE)
                disk(x,239,14,CORAL)
                art.line([(x,239),(x,y)],CORAL,8)
            arrow(art,(204,168),(264,168),TEAL,6)
        else:
            card(111,57,258,236)
            for y in (166,205,244):
                art.line([(137,y),(254,y)],TEAL,5)
                art.line([(284,y),(296,y+8),(320,y-10)],CORAL,5)
            art.ellipse((247,74,344,143),None,CORAL,4)
            number_label(art,95,269,90,1.2,CORAL)
    elif kind in {'numerator','denominator','double','almost','barely'}:
        card(62,78,356,209)
        if kind in {'numerator','denominator'}:
            art.line([(124,180),(355,180)],INK,6)
            for y, count, role in ((136,3,'numerator'),(224,4,'denominator')):
                for i in range(count):
                    disk(240+(i-(count-1)/2)*41,y,13,CORAL if role==kind else '#d9e3d3')
        elif kind=='double':
            for x in (106,140):
                disk(x,175,13,GOLD)
            arrow(art,(170,175),(242,175),TEAL,6)
            for y in (148,203):
                for x in (286,326):
                    disk(x,y,13,GOLD)
        else:
            card(98,155,284,56,'#d8e4d5')
            art.rect((102,159,354 if kind=='almost' else 187,207),BLUE,None,radius=6)
            x = 373 if kind=='almost' else 177
            art.line([(x,134),(x,229)],CORAL,6)
    else:
        raise ValueError(kind)
    return art.frame()
