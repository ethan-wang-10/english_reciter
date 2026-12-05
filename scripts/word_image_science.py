"""Diagrams of everyday science for the vocabulary cards."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, WHITE, arrow, curve, scenery


SCIENTIFIC_SCENES = {
    'reflection': ('一束光到达镜面后向上反射', '反射|反光|反射的|反光的|镜面反射'),
    'refraction': ('一束光穿过水面时改变了方向', '折射|使折射|发生折射|折射的|光的折射'),
    'ray': ('几束光线从亮处向外射出', '光线|光束|一束光|一缕阳光'),
    'dispersion': ('白光经过棱镜后分成不同颜色的光', '光的色散|色散|光谱'),
    'wave': ('曲线交替经过波峰与波谷', '波形|波状的|波浪形的|波纹状的'),
    'amplitude': ('箭头标出从波形中线到波峰的距离', '振幅|波幅'),
    'wavelength': ('红线标出两个相邻波峰之间的距离', '波长|光波长'),
    'soundwave': ('一串连续的波峰和波谷表示声波', '声波|音波'),
    'seismograph': ('仪器下方的记录纸上出现了地面振动的轨迹', '地震仪|地震记录仪'),
    'vibrate': ('手机的两边画出了振动的波纹', '振动|震动|振颤|颤振|使振动|颤动|快速振动'),
    'gravity': ('球受重力影响向下落', '重力|地心引力|重力的|重力作用'),
    'buoyancy': ('水面上的船受到向上的浮力', '浮力|有浮力的|浮力作用|向上的浮力'),
    'density': ('同样大小的两块物体，一块浮在水面，另一块下沉', '物质密度|材料密度|单位体积的质量'),
    'acceleration': ('相同的时间里，球移动的间隔越来越大', '加速度|加速运动'),
    'friction': ('球在粗糙面上向右移动，摩擦力指向左侧', '摩擦|摩擦力|摩擦作用'),
    'lever': ('支点下有一个三角垫块，木杆一端被按下，另一端托起石头', '杠杆|杠杆作用|撬杆'),
    'pulley': ('绳子绕过滑轮，上拉箱子', '滑轮|定滑轮|滑轮装置'),
    'spring': ('一段有弹性的弹簧下方悬挂着砝码', '弹簧|螺旋弹簧'),
    'balance': ('天平两边的托盘处在同一高度', '天平|盘秤|等臂天平'),
    'pendulum': ('重球用细线固定在上方，沿弧线摆动', '钟摆|摆锤|摆锤装置|单摆'),
    'atom': ('原子结构示意图把电子画在原子核周围', '原子|原子的|原子结构'),
    'electron': ('箭头指向原子示意图外围的一颗电子', '电子（粒子）|电子粒子'),
    'nucleus': ('箭头指向原子中央的原子核', '原子核|核心；原子核'),
    'molecule': ('一个氧原子连接两个氢原子，组成水分子', '分子的|分子结构|水分子'),
    'cell': ('细胞横截面里画出了细胞核和周围的结构', '细胞|人体细胞|动物细胞'),
    'bacteria': ('显微镜视野中是一组带尾状结构的细菌', '细菌|菌体|杆菌|细菌的|细菌性的'),
    'virus': ('放大的病毒颗粒周围有小突起', '病毒|病毒颗粒|病毒体'),
    'cell-organelle': ('箭头指向细胞内部的一个细胞器', '细胞器'),
    'magnet': ('马蹄形磁铁附近有被吸引的铁屑', '磁铁|磁石|马蹄形磁铁|磁性物体'),
    'magnetic': ('磁铁周围画出磁场线和铁屑', '磁性|有磁性的|磁性的|磁性；魅力'),
    'electromagnet': ('金属芯周围绕着通电线圈', '电磁铁'),
    'circuit': ('电线把电池和灯泡连成闭合回路', '电路|闭合回路|电路回路'),
    'capacitor': ('闭合电路中间画着电容器的两片电极', '电容器|电容元件'),
    'electricity': ('接通电池后，电路里的灯泡发光', '电|电力|用电|电的'),
    'electronics': ('电路板中央有一片带金色引脚的芯片', '电子学|电子元件|电子技术|电子设备'),
    'cable': ('粗电缆末端露出三根不同颜色的线芯', '电缆|电线|金属线|线缆|供电线'),
    'plug': ('电线的末端是带金属脚的电源插头', '电源插头|插头'),
    'generator': ('转动手柄带动发电机的转子', '发电机|手摇发电机'),
    'power-grid': ('电力线把几座输电塔串在一起', '电网|输电网|供电网络'),
    'resistor': ('电路的一处接着一个有色环的电阻', '电阻|电阻器|电阻元件'),
    'solid': ('固体内的粒子排列在一起并保持形状', '固态|固态的|固体'),
    'liquid': ('液体粒子聚集在容器底部，随容器形状排列', '液态|液态的|液体'),
    'gas': ('气体粒子分布在整个容器中', '气态的|气态|气体|气体的'),
    'compound': ('两种颜色的粒子组成化合物的分子', '化合物|化学化合物'),
    'dissolve': ('放入烧杯的颗粒散开，溶解到水里', '溶解|溶于|溶解于|可溶于水'),
    'crystallize': ('烧杯底部出现几颗几何形的晶体', '结晶|使结晶|结晶形成|晶体析出'),
    'evaporate': ('水分从液面进入上方空气', '蒸发掉|挥发|挥发掉'),
    'condense': ('水蒸气冷却后变成小水滴', '凝结成水|凝结为液体'),
    'freeze': ('冷却的水里有几块冰晶', '使结冰|冷冻|冰冻|凝固成冰'),
    'melt': ('加热时，水里的冰块开始融化', '融化的|熔融|液化，使熔化'),
    'boil': ('水沸腾后有气泡从水里升起', '沸腾|煮沸|煮开|水开|烧开|烧开水'),
    'acid': ('酸性液体将试纸的一端变成红色', '酸性的|酸性|呈酸性'),
    'electrolysis': ('两根电极通电后，周围出现气泡', '电解|电解法'),
    'lab': ('实验室工作台上摆放着三个玻璃烧瓶', '实验室|化学实验室'),
    'experiment': ('实验用的烧瓶上标出了观察位置', '做实验|进行实验|试验性的|实验性的|科学实验'),
    'thermometer': ('温度计中有红色液柱和刻度线', '温度计|体温计|测温计'),
}


def science(kind):
    art = scenery('#e5eff0', '#d5e5e7', '#c5dbdd')

    def disk(x, y, radius, fill, outline=INK):
        art.ellipse((x-radius, y-radius, x+radius, y+radius), fill, outline, 3)

    def panel(x1, y1, x2, y2, fill=WHITE):
        art.rect((x1, y1, x2, y2), fill, INK, 4, radius=10)

    if kind == 'earth-axis':
        disk(239, 179, 90, BLUE)
        art.polygon([(194,131),(219,105),(249,112),(257,135),(236,156),(218,177),
                     (202,172),(214,148)],GREEN,INK,3)
        art.polygon([(263,173),(291,165),(305,177),(293,200),(274,206),(268,223),
                     (249,237),(246,206)],GREEN,INK,3)
        art.line([(180,310),(299,51)],CORAL,6)
        art.line(curve([(125,160),(64,229),(339,272),(358,205)]),TEAL,5)
        arrow(art,(350,221),(358,205),TEAL,5)
    elif kind in {'reflection', 'refraction', 'ray', 'dispersion', 'spectrum'}:
        panel(45, 68, 435, 293)
        if kind == 'reflection':
            art.rect((101, 232, 381, 251), BLUE, INK, 3, radius=4)
            arrow(art, (103, 121), (235, 228), CORAL, 6)
            arrow(art, (244, 225), (377, 117), CORAL, 6)
            for y in range(113, 221, 21):
                art.line([(240,y), (240,y+10)], '#9cb6bc', 3)
        elif kind in {'dispersion', 'spectrum'}:
            art.polygon([(237, 110), (174, 230), (304, 230)], '#b8dada', INK, 4)
            arrow(art, (76, 175), (204, 175), TEAL, 6)
            for i, color in enumerate((CORAL, '#ec9c45', GOLD, GREEN, BLUE, '#807bb4')):
                art.line([(261, 161+i*4), (404, 156+i*17)], color, 5)
        elif kind == 'refraction':
            art.rect((73, 183, 407, 267), '#bedcde', INK, 3)
            arrow(art, (120, 103), (237, 180), CORAL, 6)
            arrow(art, (241, 187), (283, 254), CORAL, 6)
            for y in range(106, 254, 20):
                art.line([(239,y), (239,y+9)], '#9cb6bc', 3)
        else:
            disk(127, 175, 40, GOLD)
            for y in (133, 173, 213):
                arrow(art, (188, 173), (375, y), CORAL, 6)
    elif kind in {'wave', 'amplitude', 'wavelength', 'frequency', 'seismograph', 'soundwave', 'vibrate'}:
        panel(56, 83, 424, 277)
        if kind == 'vibrate':
            art.rect((188, 108, 294, 248), INK, INK, 4, radius=12)
            art.rect((201, 124, 281, 228), '#b8d9db', INK, 3, radius=6)
            for x, direction in ((157,-1), (324,1)):
                for i in range(2):
                    dx = i*18*direction
                    art.line(curve([(x+dx,128),(x+18*direction+dx,151),
                                    (x+18*direction+dx,203),(x+dx,230)]), CORAL, 5)
        else:
            art.line([(82, 179), (398, 179)], '#a9c1c3', 3)
            points = []
            for i in range(315):
                if kind == 'seismograph':
                    magnitude = 10 + 57*max(0, 1-abs(i-170)/105)
                    phase = i*.33
                else:
                    magnitude = 52
                    phase = i*(.08 if kind in {'frequency','soundwave'} else .047)
                points.append((83+i, 179-sin(phase)*magnitude))
            art.line(points, TEAL, 4)
            if kind == 'amplitude':
                arrow(art, (116, 178), (116, 128), CORAL, 5)
            elif kind == 'wavelength':
                art.line([(116,123),(251,123)], CORAL, 5)
                for x in (116,251):
                    art.line([(x,114),(x,132)], CORAL, 4)
            elif kind == 'seismograph':
                art.rect((75,92,405,125),'#a4bdc4',INK,3,radius=5)
                art.line([(253,126),(253,149)],INK,5)
                art.polygon([(245,145),(260,145),(253,160)],CORAL,INK,2)
    elif kind in {'gravity', 'buoyancy', 'density', 'inertia', 'acceleration', 'friction', 'momentum', 'force',
                  'lever', 'pulley', 'spring', 'balance', 'pressure', 'pendulum'}:
        panel(47, 70, 431, 296)
        if kind in {'gravity', 'buoyancy', 'density'}:
            if kind == 'gravity':
                disk(201, 120, 28, GOLD)
                for x in (181,221):
                    art.line([(x,82),(x,98)], '#9cb6bc', 4)
                arrow(art, (201,161),(201,232), CORAL, 7)
                art.ellipse((168,251,232,266), '#afcccb')
            else:
                art.rect((81,175,397,268), '#b7dadf', INK, 3, radius=4)
                if kind == 'buoyancy':
                    art.polygon([(155,173),(316,173),(286,209),(182,209)], GOLD, INK, 4)
                    arrow(art, (238,251),(238,214), TEAL, 7)
                else:
                    art.rect((143,151,195,202), TAN, INK, 3, radius=5)
                    art.rect((282,212,334,263), '#788fa2', INK, 3, radius=5)
                    for x,y,fill in ((169,177,TAN),(308,238,BLUE)):
                        for i in range(2 if fill==TAN else 5):
                            disk(x-14+8*i,y+3*(i%2),3,INK,None)
        elif kind == 'lever':
            art.polygon([(207,249),(245,182),(282,249)], BLUE, INK, 4)
            art.line([(107,228),(371,151)], INK, 10)
            art.polygon([(111,208),(118,173),(146,155),(182,170),(192,190)], TAN, INK, 4)
            arrow(art, (356,94), (356,148), CORAL, 7)
        elif kind == 'pulley':
            art.line([(173,93),(301,93)], INK, 6)
            art.line([(237,93),(237,132)], INK, 5)
            disk(237,155,31,BLUE)
            disk(237,155,8,WHITE)
            art.line(curve([(203,231),(203,167),(193,121),(237,121),
                            (279,121),(271,183),(271,235)]), CORAL, 6)
            art.rect((177,223,230,268),TAN,INK,4,radius=4)
            arrow(art,(291,194),(291,251),TEAL,6)
        elif kind in {'spring','pendulum'}:
            art.line([(132,103),(348,103)],INK,7)
            if kind=='spring':
                art.line([(240,104), *[(240+23*(-1)**i,122+i*10) for i in range(10)],(240,232)],TEAL,6)
                art.rect((204,231,276,263),TAN,INK,4,radius=5)
            else:
                art.line([(240,104),(309,210)],INK,5)
                disk(309,211,19,GOLD)
                art.line(curve([(158,207),(179,262),(299,263),(325,213)]),'#9db9b9',4)
        elif kind in {'balance','pressure'}:
            art.line([(239,122),(239,242)],INK,7)
            art.line([(193,245),(286,245)],INK,7)
            art.line([(126,145),(353,145)],TEAL,7)
            for x in (139,340):
                art.line([(x-35,218),(x,145),(x+35,218)],INK,3)
                art.ellipse((x-45,209,x+45,227),BLUE,INK,3)
                art.rect((x-14,180,x+14,210),GOLD,INK,3,radius=4)
            if kind=='pressure':
                arrow(art,(139,92),(139,170),CORAL,7)
        else:
            art.line([(77,237),(403,237)],'#9cb6bc',5)
            for x in (121,188,294):
                radius=23 if kind=='acceleration' else 27
                disk(x,207,radius,GOLD if x==294 else '#e2eadf')
            arrow(art,(270,146),(381,146),CORAL,6)
            if kind=='friction':
                arrow(art,(308,259),(208,259),TEAL,6)
                for x in range(86,399,13):
                    art.line([(x,237),(x+9,247)],'#859c9e',3)
            elif kind=='inertia':
                art.rect((323,215,341,238),BLUE,INK,2)
    elif kind in {'atom','electron','nucleus','molecule','cell','bacteria','virus','ovum','cell-organelle'}:
        if kind in {'atom','electron','nucleus'}:
            for phase in (0,pi/3,2*pi/3):
                points=[]
                for i in range(121):
                    angle=i*2*pi/120
                    a,b=116*cos(angle),45*sin(angle)
                    points.append((240+a*cos(phase)-b*sin(phase),185+a*sin(phase)+b*cos(phase)))
                art.line(points,'#96bfc2',4)
            for x,y,fill in ((218,172,CORAL),(246,168,BLUE),(249,192,CORAL),(225,194,BLUE),(235,184,GOLD)):
                disk(x,y,14,fill)
            for x,y in ((356,185),(178,81),(174,282)):
                disk(x,y,11,GOLD)
            if kind=='electron':
                arrow(art,(405,138),(368,175),CORAL,6)
            elif kind=='nucleus':
                arrow(art,(372,76),(255,157),CORAL,6)
        elif kind=='molecule':
            for endpoint in ((137,214),(343,214)):
                art.line([(240,151),endpoint],INK,22)
            disk(240,151,54,CORAL)
            disk(137,214,31,WHITE)
            disk(343,214,31,WHITE)
            art.ellipse((215,121,244,133),'#efb3a2')
        elif kind in {'cell','ovum','cell-organelle'}:
            art.ellipse((96,73,383,284),'#a7d0ad',INK,5)
            art.ellipse((109,85,370,271),'#c5dec3',TEAL,3)
            disk(233,173,47,BLUE)
            disk(244,165,17,TEAL)
            for x,y in ((156,134),(156,218),(314,126),(318,218)):
                art.ellipse((x-19,y-8,x+19,y+8),GOLD,INK,3)
            if kind=='ovum':
                arrow(art,(440,105),(374,135),CORAL,6)
            elif kind=='cell-organelle':
                arrow(art,(405,267),(332,224),CORAL,6)
        elif kind=='virus':
            disk(239,177,83,BLUE)
            for i in range(14):
                angle=2*pi*i/14
                a=(239+80*cos(angle),177+80*sin(angle))
                b=(239+108*cos(angle),177+108*sin(angle))
                art.line([a,b],TEAL,5)
                disk(*b,10,CORAL)
        else:
            for x,y in ((125,117),(232,172),(332,116),(343,243),(125,239)):
                art.rect((x-35,y-13,x+35,y+13),GREEN,INK,3,radius=13)
                art.line(curve([(x+34,y),(x+71,y-14),(x+68,y+29),(x+81,y+30)]),TEAL,3)
                disk(x-14,y,4,TEAL,None)
                disk(x+13,y-3,3,TEAL,None)
    elif kind in {'magnet','magnetic','electromagnet','circuit','capacitor','electricity','electronics','cable',
                  'plug','generator','electrode','voltage','resistor','conductor','insulator','power-grid'}:
        if kind in {'magnet','magnetic','electromagnet'}:
            if kind=='electromagnet':
                art.rect((144,153,335,210),'#97a9b0',INK,4,radius=8)
                for x in range(171,318,19):
                    art.ellipse((x-8,137,x+13,227),None,CORAL,5)
                art.line([(169,217),(144,271),(320,271),(317,222)],INK,4)
            else:
                path=curve([(158,120),(158,326),(322,326),(322,120)])
                art.line(path,INK,59)
                art.line(path,CORAL,50)
                art.line([(158,119),(158,171)],BLUE,51)
                art.line([(322,119),(322,171)],GOLD,51)
                for y in (95,130,162):
                    art.line(curve([(187,y+8),(208,y-12),(269,y-12),(293,y+8)]),'#829fa2',4)
            for x,y in ((97,113),(126,89),(353,97),(385,118)):
                art.line([(x-7,y+8),(x+7,y-8)],INK,3)
        elif kind in {'cable','plug','electrode'}:
            art.line(curve([(92,230),(143,70),(177,291),(281,179)]),INK,17)
            art.rect((267,131,355,211),BLUE,INK,4,radius=10)
            for y,color in ((149,CORAL),(173,GOLD),(192,TEAL)):
                art.line([(353,y),(398,y-5)],color if kind!='plug' else '#92a8b0',8)
        elif kind in {'electronics','generator','power-grid'}:
            panel(70,93,410,270,'#c6ddd5')
            if kind=='electronics':
                art.rect((178,130,302,234),INK,INK,3,radius=7)
                for x in range(196,298,24):
                    art.line([(x,133),(x,104)],GOLD,6)
                    art.line([(x,234),(x,260)],GOLD,6)
                for x in (135,337):
                    disk(x,181,13,BLUE)
            elif kind=='generator':
                disk(234,180,58,BLUE)
                disk(234,180,27,WHITE)
                arrow(art,(214,177),(251,177),TEAL,5)
                art.line([(293,181),(367,181)],INK,8)
                art.line([(367,180),(366,126)],INK,8)
            else:
                for x in (139,241,342):
                    art.line([(x-33,245),(x,117),(x+33,245)],INK,4)
                    art.line([(x-41,156),(x+41,156)],TEAL,5)
                art.line(curve([(98,156),(191,192),(283,192),(382,156)]),CORAL,4)
        else:
            panel(65,86,415,278)
            art.line([(125,126),(355,126),(355,233),(125,233),(125,126)],TEAL,6)
            art.rect((150,212,201,252),BLUE,INK,3,radius=4)
            if kind=='capacitor':
                art.rect((221,108,257,143),WHITE)
                for x in (227,252):
                    art.line([(x,102),(x,150)],INK,6)
            elif kind in {'resistor','conductor','insulator'}:
                art.rect((205,104,275,148),TAN if kind!='insulator' else WHITE,INK,3,radius=5)
                if kind=='resistor':
                    for x in (225,241,258):
                        art.line([(x,107),(x,145)],CORAL,4)
            else:
                disk(241,126,28,GOLD if kind in {'circuit','electricity'} else '#c4d8e0')
                if kind=='voltage':
                    arrow(art,(231,137),(253,112),CORAL,5)
                else:
                    for x,y in ((198,105),(284,103),(240,85)):
                        art.line([(x,y),(x+(x-240)*.26,y-13)],CORAL,4)
    elif kind in {'solid','liquid','gas','dissolve','crystallize','evaporate','condense','freeze','melt','boil','acid',
                  'compound','electrolysis','lab','experiment','thermometer'}:
        if kind=='thermometer':
            art.rect((213,54,265,243),WHITE,INK,4,radius=22)
            disk(239,248,35,WHITE)
            art.line([(239,240),(239,119)],CORAL,9)
            disk(239,248,19,CORAL,None)
            for y in range(80,195,20):
                art.line([(247,y),(260,y)],INK,2)
        elif kind in {'solid','liquid','gas','compound'}:
            panel(116,75,366,279)
            for i in range(20):
                if kind=='solid':
                    x,y=184+(i%5)*27,151+(i//5)*27
                elif kind=='liquid':
                    x,y=148+(i%7)*30+(i//7%2)*12,193+(i//7)*26
                else:
                    x,y=147+(i%6)*37+(i//6%2)*7,104+(i//6)*46+(i%2)*13
                disk(x,y,8,BLUE)
                if kind=='compound':
                    disk(x+10,y-4,6,CORAL)
        elif kind in {'lab','experiment'}:
            art.rect((62,248,416,269),TAN,INK,4,radius=5)
            for x,y in ((134,181),(239,131),(344,184)):
                art.polygon([(x-17,y),(x+17,y),(x+18,y+26),(x+37,241),
                             (x-37,241),(x-17,y+26)],'#b9d9d8',INK,4)
                art.polygon([(x-25,220),(x+25,220),(x+33,237),(x-33,237)],TEAL)
                disk(x-5,y-19,6,CORAL)
            if kind=='experiment':
                arrow(art,(293,77),(249,119),CORAL,6)
        else:
            art.polygon([(156,108),(326,108),(305,261),(177,261)],'#d6e9e7',INK,4)
            art.polygon([(165,175),(316,175),(301,256),(180,256)],'#8dbfc8',INK,3)
            if kind in {'evaporate','condense','boil'}:
                for i in range(3):
                    x=195+44*i
                    if kind=='condense':
                        art.polygon([(x,121),(x-8,136),(x,146),(x+8,136)],BLUE,INK,2)
                    else:
                        art.line(curve([(x,111),(x-24,86),(x+25,72),(x,49)]),TEAL,4)
                    if kind=='boil':
                        disk(x,207-i*10,9,WHITE)
            elif kind in {'crystallize','freeze','melt'}:
                for x,y in ((198,233),(235,221),(268,233)):
                    art.polygon([(x,y-17),(x+13,y-5),(x+7,y+12),(x-10,y+12),(x-15,y-5)],WHITE,INK,3)
                if kind=='melt':
                    arrow(art,(381,131),(311,196),CORAL,7)
                elif kind=='freeze':
                    for i in range(6):
                        angle=i*pi/3
                        art.line([(239,67),(239+27*cos(angle),67+27*sin(angle))],BLUE,4)
            elif kind=='electrolysis':
                for x in (208,275):
                    art.line([(x,70),(x,220)],CORAL if x==208 else INK,6)
                    for y in (159,183,205):
                        disk(x+13,y,4,WHITE)
            elif kind=='acid':
                art.rect((118,128,215,151),WHITE,INK,3,radius=4)
                art.rect((169,130,211,149),CORAL)
            else:
                for i in range(16):
                    disk(183+i%6*22,221-i//6*17+(i%2)*9,3,WHITE)
                arrow(art,(267,68),(240,144),CORAL,6)
    else:
        raise ValueError(kind)
    return art.frame()
