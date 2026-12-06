"""Illustrated examples of elements, molecular structures, and life science."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_measures import number_label
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery


# The shell values are electron counts in neutral ground-state atoms.
ELEMENTS = {
    'helium': ((2,), '氦', '氦|氦元素', 'balloon'),
    'lithium': ((2,1), '锂', '锂|金属锂', 'battery'),
    'beryllium': ((2,2), '铍', '铍|金属铍', 'metal'),
    'boron': ((2,3), '硼', '硼|硼元素', 'glass'),
    'carbon': ((2,4), '碳', '碳|碳元素', 'diamond'),
    'fluorine': ((2,7), '氟', '氟|氟元素', 'gas'),
    'neon': ((2,8), '氖', '氖|氖元素', 'neon'),
    'sodium': ((2,8,1), '钠', '钠|金属钠', 'salt'),
    'magnesium': ((2,8,2), '镁', '镁|金属镁', 'metal'),
    'aluminum': ((2,8,3), '铝', '铝|金属铝', 'metal'),
    'silicon': ((2,8,4), '硅', '硅|硅元素', 'chip'),
    'phosphorus': ((2,8,5), '磷', '磷|磷元素', 'red-grains'),
    'sulfur': ((2,8,6), '硫', '硫磺|硫|硫元素', 'yellow-grains'),
    'chlorine': ((2,8,7), '氯', '氯气|氯|氯元素', 'chlorine'),
    'argon': ((2,8,8), '氩', '氩|氩元素', 'gas'),
    'potassium': ((2,8,8,1), '钾', '钾|金属钾', 'banana'),
    'calcium': ((2,8,8,2), '钙', '钙|钙元素', 'milk'),
    'nickel': ((2,8,16,2), '镍', '镍|金属镍', 'metal'),
    'zinc': ((2,8,18,2), '锌', '锌|金属锌', 'metal'),
    'arsenic': ((2,8,18,5), '砷', '砷|砷元素', 'metal'),
    'gold': ((2,8,18,32,18,1), '金', '金元素符号|金元素', 'gold'),
    'mercury': ((2,8,18,32,18,2), '汞', '水银|汞|金属汞', 'mercury'),
    'lead': ((2,8,18,32,18,4), '铅', '铅|金属铅', 'metal'),
    'radium': ((2,8,18,32,18,8,2), '镭', '镭|镭元素', 'radiation'),
    'uranium': ((2,8,18,32,21,9,2), '铀', '铀|铀元素', 'radiation'),
}

ELEMENT_SCENES = {
    kind: (f'原子序数 {sum(shells)} 和逐层的电子数表示{symbol}元素', aliases)
    for kind,(shells,symbol,aliases,_) in ELEMENTS.items()
}

SCIENCE_EXAMPLES = {
    'neon-light': ('夜间路旁有一块由弯管发出彩色光的霓虹灯招牌', '霓虹灯|霓虹灯招牌|霓虹灯管'),
    'isotope': ('两种碳原子核各有六个质子，所含中子分别是六个和八个', '同位素|同一种元素的同位素'),
    'polymer': ('少量短小的重复单元被连成长长的一整条分子链', '聚合物|高分子聚合物'),
    'silica': ('放大砂粒，看到二氧化硅晶体里硅和氧组成相连的四面体', '二氧化硅|硅石'),
    'soda': ('碳酸钠晶体旁有碳酸根和钠离子的结构示意', '碳酸钠|纯碱'),
    'phosphate': ('一个中心原子连着四个氧原子，旁边的袋子代表磷酸盐肥料', '磷酸盐'),
    'ethanol': ('乙醇的模型上有两个相连的碳，末端接上氧和氢组成的羟基', '乙醇|乙基酒精'),
    'hydrocarbon': ('碳形成一条短链，外围相连的其他小球都表示氢原子', '碳氢化合物|烃类'),
    'electrolyte': ('电解质溶液里的正负离子分开排列，接通的检测表显示可以导电', '电解质|导电电解质'),
    'photosynthesis': ('根系吸水，阳光照在绿叶上，叶片利用来自空气的原料合成糖', '光合作用|植物光合'),
    'enzyme': ('底物和酶的凹口相合，反应后形成小片，酶的形状仍相同', '酶|催化反应的酶'),
    'pepsin': ('胃的示意图旁画出胃蛋白酶把一条蛋白质链分成短链', '胃蛋白酶'),
    'embryo': ('子宫内的示意图标出发育早期的胚胎，身体小小地弯曲着', '胚胎|早期发育的胚胎'),
    'gland': ('颈部的气管两侧标出形似蝴蝶的甲状腺，作为腺体的例子', '腺体|分泌腺体'),
    'ovum': ('一颗大的圆形卵细胞有外膜，里面标出细胞核', '卵细胞|卵子'),
    'cholesterol': ('胆固醇的结构由三个六元环、一个五元环和侧链组成', '胆固醇'),
    'macrophage': ('不规则的细胞伸出突起，逐渐包住邻近的一个颗粒', '巨噬细胞'),
    'optics': ('几束平行的光经过凸透镜后弯折，在另一侧汇合', '光学|光学研究'),
    'infrared': ('红色在可见光色带的一端，右侧不可见的部分被标为红外线', '红外线的|红外线|红外辐射'),
    'radioactivity': ('原子核向四周发出射线，旁边的仪表可用来检测辐射', '放射性|原子核放射性'),
    'turbulence': ('平整的空气流线遇到不稳定气流，产生方向不同的涡旋', '湍流|乱流|不稳定气流'),
    'electromagnetic-brake': ('线圈产生磁场，旁边的金属圆盘在制动作用下减速', '电磁制动|磁场制动'),
    'zoology': ('研究人员对照骨骼、鸟和鱼的图，在观察纸上记录动物的特征', '动物学|动物学的|动物学研究'),
    'cape': ('尖窄的一小片陆地向海中伸出，末端有一座灯塔', '海角|伸入海中的岬角'),
    'regional': ('同一张地图上有三块地域，每处的温度与天气不同', '地区的|区域性的|地区性'),
    'north': ('地图的北侧区域被标亮，箭头向上标出北方', '北方的|北部的|北侧方向的'),
    'northeast': ('地图北侧偏右的一片区域被着色，两支箭头分别指向北和东', '东北部的|东北方向的'),
    'southeast': ('地图南侧偏右的一片区域被着色，两支箭头分别指向南和东', '东南的|东南方向的'),
    'quadrant': ('两条坐标轴把平面分成四块，其中的右上部第一象限被着色', '象限|四个象限中的一个'),
    'mantle': ('地球切面露出薄地壳和地核，二者之间宽厚的一层是地幔', '地幔|地球的地幔层'),
    'ore': ('一块粗糙的矿石里夹有颜色不同的矿物颗粒', '矿石|含矿物的石块'),
    'bauxite': ('粗糙的红褐色铝土矿旁放着一片由其提炼得到的铝', '铝土矿|铝矾土'),
    'refinery': ('炼油厂有一组高塔和储罐，把原料加工成不同产品', '精炼厂|炼油厂|炼制工厂'),
}


def element(kind):
    shells, _, _, sample = ELEMENTS[kind]
    art = scenery('#e7efed', '#d4e2de', '#c0d3ce')
    art.rect((40,63,438,299),WHITE,INK,4,radius=12)
    center = (158,180)
    for layer,count in enumerate(shells,1):
        radius=19+layer*11
        art.ellipse((center[0]-radius,center[1]-radius,center[0]+radius,center[1]+radius),
                    None,'#9ebbb8',2)
        for index in range(count):
            angle=2*pi*index/count + layer*.43
            x=center[0]+radius*cos(angle)
            y=center[1]+radius*sin(angle)
            art.ellipse((x-3.4,y-3.4,x+3.4,y+3.4),BLUE,INK,1)
    art.ellipse((133,155,183,205),'#e5bb9b',INK,3)
    _center_number(art, sum(shells), 158, 180, .77)
    art.line([(274,93),(274,266)],'#9ebbb8',3)

    def box(x,y,w,h,color,r=8):
        art.rect((x,y,x+w,y+h),color,INK,3,radius=r)

    if sample == 'balloon':
        art.ellipse((310,91,404,224),CORAL,INK,4)
        art.line(curve([(357,222),(379,238),(331,249),(355,267)]),TEAL,5)
        art.line([(325,147),(332,132)],WHITE,5)
    elif sample in {'battery','chip','banana','milk','salt'}:
        if sample=='battery':
            motif(art,'battery',357,173,.85)
        elif sample=='chip':
            box(316,124,85,101,TEAL,8)
            for x in (328,349,371,392):
                for y in (113,229):
                    box(x-4,y,8,15,GOLD,2)
            box(337,153,44,45,BLUE,3)
        elif sample=='banana':
            art.polygon(curve([(308,151),(329,198),(386,219),(409,150),
                               (418,220),(366,246),(321,219),(303,203),(299,172),(308,151)]),
                        GOLD,INK,4)
        else:
            box(320,133,75,99,'#cbe0de')
            box(329,110,58,28,TEAL,4)
            art.polygon([(323,171),(391,171),(389,228),(324,228)],WHITE,INK,3)
            if sample=='salt':
                for x,y in ((332,189),(350,213),(374,189),(367,220)):
                    art.rect((x-4,y-4,x+4,y+4),BLUE,INK,2)
    elif sample in {'gas','chlorine','glass','neon'}:
        if sample=='neon':
            art.rect((301,118,416,229),INK,INK,3,radius=8)
            art.line(curve([(317,206),(318,108),(366,116),(367,174),
                            (368,200),(386,214),(405,145)]),CORAL,8)
        else:
            box(315,109,89,137,'#b9d2ab' if sample=='chlorine' else '#cde3e5',18)
            for i,(x,y) in enumerate(((337,143),(380,158),(353,173),(337,207),(378,217))):
                if sample=='glass':
                    art.line([(x-7,y+8),(x+7,y-8)],WHITE,4)
                else:
                    art.ellipse((x-5,y-5,x+5,y+5),GOLD if i%2 else TEAL,INK,2)
    elif sample in {'red-grains','yellow-grains','diamond','gold','metal'}:
        shade={'red-grains':CORAL,'yellow-grains':GOLD,'diamond':'#cbe6e9','gold':GOLD,'metal':'#a1b7bc'}[sample]
        if sample=='diamond':
            art.polygon([(299,151),(327,120),(388,120),(415,153),(356,230)],shade,INK,4)
            art.line([(299,151),(415,153)],TEAL,4)
            art.line([(331,153),(356,230),(382,153)],TEAL,3)
        else:
            for x,y in ((328,129),(358,165),(333,209)):
                art.polygon([(x-25,y-9),(x+28,y-24),(x+54,y-3),(x+49,y+25),(x-17,y+30)],
                            shade,INK,3)
                art.line([(x-9,y),(x+37,y-8)],WHITE,3)
    elif sample=='mercury':
        for x,y,r in ((338,201,22),(383,214,15),(382,158,24)):
            art.ellipse((x-r,y-r*.62,x+r,y+r*.62),'#a2b6bf',INK,3)
            art.line([(x-r*.64,y-2),(x+r*.28,y-6)],WHITE,3)
    else:
        art.polygon([(357,98),(420,227),(295,227)],GOLD,INK,4)
        art.ellipse((349,176,365,192),INK)
        for angle in (-pi/2,pi/6,5*pi/6):
            sector=[(357+r*cos(angle+offset),184+r*sin(angle+offset))
                    for r,offset in ((14,-.46),(33,-.46),(33,.46),(14,.46))]
            art.polygon(sector,INK)
    return art.frame()


def _center_number(art, value, x, y, scale):
    width = (25 * len(str(value)) - 10) * scale
    number_label(art, value, x - width / 2, y - 17 * scale, scale)


def science_example(kind):
    art = scenery('#edf1e8','#dce7da','#c7d8cc')
    art.rect((46,59,432,300),WHITE,INK,4,radius=12)

    def disk(x,y,r,fill):
        art.ellipse((x-r,y-r,x+r,y+r),fill,INK,3)

    def line(points, fill=INK, width=4):
        art.line(points,fill,width)

    def box(x,y,w,h,color=WHITE,r=7):
        art.rect((x,y,x+w,y+h),color,INK,3,radius=r)

    def molecules(points, links):
        for first,second in links:
            line([points[first][:2],points[second][:2]],TEAL,7)
        for x,y,r,color in points:
            disk(x,y,r,color)

    if kind in {'isotope','polymer','silica','soda','phosphate','ethanol','hydrocarbon','cholesterol'}:
        if kind=='isotope':
            for center,total in ((144,12),(337,14)):
                disk(center,177,79,'#e4eee3')
                for j in range(total):
                    radius = 27 if j%2 else 51
                    angle = 2*pi*j/total
                    disk(center+radius*cos(angle),177+radius*sin(angle),10,CORAL if j<6 else BLUE)
                _center_number(art,total,center,277,.74)
            disk(241,107,8,CORAL)
            _center_number(art,6,241,135,.65)
        elif kind=='polymer':
            corners=[(x,169+(j%2)*39) for j,x in enumerate(range(81,410,34))]
            molecules([(*point,13,GOLD if j%2 else BLUE) for j,point in enumerate(corners)],
                      [(j,j+1) for j in range(len(corners)-1)])
            for x in (99,166,234,303,371):
                line([(x-19,246),(x-19,263),(x+19,263),(x+19,246)],TEAL,3)
        elif kind in {'hydrocarbon','ethanol'}:
            positions = [(171,183,19,TEAL),(253,183,19,TEAL),(91,183,11,WHITE),(171,112,11,WHITE),
                         (171,252,11,WHITE),(253,111,11,WHITE),(253,252,11,WHITE),
                         (330,183,15,CORAL if kind=='ethanol' else WHITE)]
            links = [(0,1),(0,2),(0,3),(0,4),(1,5),(1,6),(1,7)]
            if kind=='ethanol':
                positions.append((383,141,11,WHITE))
                links.append((7,8))
            molecules(positions,links)
        elif kind in {'soda','phosphate','silica'}:
            if kind=='soda':
                molecules([(236,186,18,TEAL),(171,139,15,CORAL),(297,137,15,CORAL),
                           (240,245,15,CORAL),(105,190,16,BLUE),(371,191,16,BLUE)],
                          [(0,1),(0,2),(0,3)])
                for x in (105,371):
                    line([(x-6,190),(x+6,190)],WHITE,3)
                    line([(x,185),(x,195)],WHITE,3)
            elif kind=='phosphate':
                molecules([(216,173,20,GOLD),(159,113,14,CORAL),(271,113,14,CORAL),
                           (156,227,14,CORAL),(273,234,14,CORAL)],[(0,1),(0,2),(0,3),(0,4)])
                box(319,151,65,86,TAN)
                motif(art,'leaf',351,194,.48)
            else:
                points=[(161,180,19,TEAL),(262,181,19,TEAL),(113,133,13,CORAL),
                        (118,228,13,CORAL),(210,161,13,CORAL),(161,101,13,CORAL),
                        (313,126,13,CORAL),(313,228,13,CORAL),(262,254,13,CORAL)]
                molecules(points,[(0,2),(0,3),(0,4),(0,5),(1,4),(1,6),(1,7),(1,8)])
                for x,y,r in ((367,188,9),(389,198,8),(362,212,7),(386,222,10)):
                    art.polygon([(x-r,y),(x-4,y-r),(x+r,y-3),(x+4,y+r)],TAN,INK,2)
        else:
            for center,r,sides in (((130,188),39,6),((196,188),39,6),((263,188),39,6),((326,181),35,5)):
                vertices=[(center[0]+r*cos(pi/6+j*2*pi/sides),center[1]+r*sin(pi/6+j*2*pi/sides))
                          for j in range(sides)]
                art.polygon(vertices,'#e3eada',TEAL,5)
            line([(347,159),(364,129),(383,158),(399,131)],TEAL,5)
    elif kind in {'electrolyte','radioactivity','electromagnetic-brake','infrared','optics','neon-light','turbulence'}:
        if kind=='electrolyte':
            box(149,151,176,109,'#b9dadd',9)
            line([(183,211),(183,116),(293,116),(293,211)],TEAL,6)
            disk(238,111,26,GOLD)
            line([(225,120),(239,109),(251,105)],INK,4)
            for j,(x,y) in enumerate(((205,170),(250,184),(215,227),(272,231))):
                disk(x,y,11,BLUE if j%2 else CORAL)
                line([(x-5,y),(x+5,y)],WHITE,2)
                if j%2:
                    line([(x,y-5),(x,y+5)],WHITE,2)
        elif kind=='radioactivity':
            for x,y,color in ((151,166,CORAL),(181,168,BLUE),(162,196,GOLD),(192,196,CORAL)):
                disk(x,y,19,color)
            for a,b in (((212,162),(288,137)),((211,194),(303,194)),((199,215),(274,246))):
                arrow(art,a,b,CORAL,6)
            box(304,156,77,89,TEAL)
            disk(342,188,20,WHITE)
            line([(342,188),(354,178)],CORAL,4)
        elif kind=='electromagnetic-brake':
            disk(294,176,69,'#adbec5')
            disk(294,176,22,WHITE)
            box(141,142,71,79,BLUE)
            for x in (153,168,183,197):
                line([(x,149),(x,211)],GOLD,4)
            for y in (145,170,194):
                line(curve([(213,y),(240,y-19),(246,y+17),(266,y)]),TEAL,4)
            arrow(art,(365,232),(331,258),CORAL,5)
        elif kind=='infrared':
            for i,color in enumerate(('#825dae', '#6187c7', '#67a26c', '#f3ca54', '#ec9355', CORAL)):
                box(94+i*40,144,39,71,color,1)
            box(335,144,64,71,'#eadad7',3)
            for p in (347,359,370,383):
                line([(p,197),(p+6,162)],CORAL,3)
            arrow(art,(365,259),(365,221),TEAL,5)
        elif kind=='optics':
            art.ellipse((213,93,266,252),'#c6e2e4',INK,4)
            for y in (123,171,224):
                line([(78,y),(240,y),(370,175)],GOLD,5)
            disk(370,175,8,CORAL)
        elif kind=='neon-light':
            box(75,85,329,180,'#2a3d53')
            line(curve([(108,217),(111,94),(183,104),(197,177),
                        (209,245),(268,220),(272,146),(276,112),(348,98),(366,209)]),'#d37a99',12)
            line(curve([(108,217),(111,94),(183,104),(197,177),
                        (209,245),(268,220),(272,146),(276,112),(348,98),(366,209)]),'#f3bbbb',4)
        else:
            for y in (111,151,194,235):
                line(curve([(78,y),(140,y),(160,y),(200,y),
                            (254,y),(270,y+51 if y<=151 else y-60),(351,y)]),BLUE,5)
            line(curve([(229,125),(280,96),(332,142),(296,163),
                        (278,174),(263,160),(306,134)]),TEAL,6)
    elif kind in {'photosynthesis','enzyme','pepsin','embryo','gland','ovum','macrophage','zoology'}:
        if kind=='photosynthesis':
            motif(art,'plant',240,181,1.42)
            motif(art,'sun',113,108,.62)
            motif(art,'drop',126,220,.58)
            motif(art,'cloud',345,113,.65)
            arrow(art,(143,126),(205,149),GOLD,5)
            arrow(art,(148,224),(208,237),BLUE,5)
            arrow(art,(309,136),(270,160),TEAL,5)
            for x in (310,335,359):
                disk(x,213,8,GOLD)
            arrow(art,(268,194),(297,212),TEAL,5)
        elif kind in {'enzyme','pepsin'}:
            for x,complete in ((158,False),(324,True)):
                art.polygon([(x-49,120),(x-14,120),(x-9,149),(x+14,149),
                             (x+20,120),(x+49,120),(x+49,212),(x-49,212)],TEAL,INK,4)
                if complete:
                    disk(x-25,103,13,GOLD)
                    disk(x+30,103,13,CORAL)
                else:
                    box(x-16,100,34,42,GOLD,4)
            arrow(art,(219,174),(253,174),TEAL,6)
            if kind=='pepsin':
                art.polygon(curve([(217,228),(209,270),(258,291),(271,260),
                                   (281,234),(233,241),(231,225)]),CORAL,INK,3)
        elif kind=='ovum':
            disk(235,176,93,'#d8c4e3')
            disk(235,176,82,'#e9c1b0')
            disk(255,164,31,VIOLET)
            for x,y in ((185,155),(215,211),(280,209),(201,119)):
                disk(x,y,7,GOLD)
            arrow(art,(388,122),(309,149),TEAL,6)
        elif kind=='embryo':
            art.ellipse((144,91,338,267),'#ecdcd8',INK,4)
            disk(230,153,30,'#e0ad95')
            art.polygon(curve([(227,176),(212,160),(189,218),(234,230),
                               (263,249),(281,214),(273,205),(259,188),(247,201),(248,208)]),
                        '#e0ad95',INK,4)
        elif kind=='gland':
            art.polygon([(168,104),(208,95),(273,95),(309,104),(279,252),(207,252)],'#e7bd9d',INK,4)
            box(218,109,47,121,'#dbd7c8',7)
            for y in (128,148,167,186,205):
                line([(223,y),(258,y)],'#a6aeaa',3)
            art.ellipse((187,143,232,208),CORAL,INK,4)
            art.ellipse((251,143,295,208),CORAL,INK,4)
            box(224,176,33,18,CORAL,6)
            arrow(art,(365,166),(308,172),TEAL,5)
        elif kind=='macrophage':
            disk(136,170,47,'#aacdba')
            disk(143,170,18,VIOLET)
            disk(197,155,11,GOLD)
            arrow(art,(219,169),(257,169),TEAL,6)
            art.polygon(curve([(290,169),(285,122),(339,105),(376,133),
                               (402,140),(396,152),(376,152),(353,152),(356,182),(382,181),
                               (407,180),(398,209),(367,217),(319,236),(282,214),(290,169)]),
                        '#aacdba',INK,4)
            disk(323,184,17,VIOLET)
            disk(378,168,10,GOLD)
        else:
            art.polygon([(75,192),(96,180),(107,154),(120,159),(137,131),(151,146),(138,172),
                         (151,177),(133,185),(118,207),(96,210)],GOLD,INK,3)
            disk(144,150,3,INK)
            art.polygon([(149,145),(163,151),(150,156)],CORAL,INK,2)
            art.polygon([(180,147),(215,120),(250,147),(213,176),(180,147),(164,166),(164,128)],BLUE,INK,3)
            disk(234,144,3,INK)
            motif(art,'lens',258,188,.75)
            motif(art,'document',352,183,.92)
    elif kind in {'cape','regional','north','northeast','southeast','quadrant','mantle','ore','bauxite','refinery'}:
        if kind=='cape':
            art.rect((72,85,409,270),'#bedbdf',INK,3,radius=8)
            art.polygon([(76,89),(171,89),(189,130),(241,152),(266,193),(233,213),
                         (187,189),(161,176),(76,192)],GREEN,TEAL,4)
            art.polygon([(237,186),(244,137),(256,137),(259,186)],WHITE,INK,3)
            art.polygon([(240,139),(249,123),(261,139)],CORAL,INK,3)
            line([(271,152),(308,162)],GOLD,4)
        elif kind in {'regional','north','northeast','southeast','quadrant'}:
            box(104,82,272,194,'#e0ebdf',6)
            if kind=='north':
                art.rect((106,85,374,175),GOLD,INK,2)
            elif kind in {'northeast','quadrant','southeast'}:
                top=179 if kind=='southeast' else 85
                art.rect((241,top,374,top+91),GOLD,INK,2)
            else:
                for x,y,icon in ((150,137,'sun'),(240,195,'cloud'),(329,153,'rain')):
                    motif(art,icon,x,y,.55)
            if kind in {'quadrant','northeast','southeast'}:
                arrow(art,(123,180),(361,180),TEAL,4)
                arrow(art,(241,261),(241,98),TEAL,4)
            elif kind=='north':
                arrow(art,(243,245),(243,108),TEAL,6)
        elif kind=='mantle':
            disk(223,176,96,TEAL)
            disk(223,176,84,TAN)
            disk(223,176,36,CORAL)
            disk(223,176,18,GOLD)
            arrow(art,(371,120),(285,147),TEAL,6)
        elif kind in {'ore','bauxite'}:
            rock=[(86,214),(104,136),(174,108),(242,137),(259,202),(224,247),(131,253)]
            art.polygon(rock,'#ad6d50' if kind=='bauxite' else '#8da39e',INK,4)
            for x,y,r in ((126,183,12),(172,148,10),(210,179,16),(148,224,14),(213,216,9)):
                disk(x,y,r,TAN if kind=='bauxite' else GOLD)
            if kind=='bauxite':
                arrow(art,(273,181),(315,181),TEAL,5)
                art.polygon([(314,163),(372,139),(397,163),(388,219),(321,225)],
                            '#a0b8bb',INK,4)
            else:
                motif(art,'lens',310,190,.91)
        else:
            for x,w,h in ((104,55,91),(178,52,146),(254,42,119)):
                box(x,251-h,w,h,BLUE,10)
                line([(x+7,235-h),(x+w-7,235-h)],WHITE,4)
                line([(x+w/2,252-h),(x+w/2,235-h)],TEAL,5)
            for y in (174,210,242):
                box(329,y,62,26,TAN)
                line([(278,y+4),(321,y+4)],TEAL,4)
    else:
        raise ValueError(kind)
    return art.frame()
