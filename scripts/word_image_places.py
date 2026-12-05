"""Illustrated settings for buildings, workplaces, and rooms."""

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, WHITE, arrow, curve, scenery


PLACES = {
    'classroom': ('黑板前摆着两排课桌', '教室|课室|上课的房间'),
    'school-college': ('教学楼前有摊开的课本，建筑入口上方有校徽', '学院|大学学院|高等院校|理工学院'),
    'dorm': ('几张床摆在同一间宿舍里', '宿舍|学生宿舍|宿舍楼|集体宿舍'),
    'bedroom': ('卧室内摆着一张床、床头柜和小灯', '卧室|寝室|睡觉的房间'),
    'bathroom': ('有浴缸、洗手台和毛巾的房间', '浴室|盥洗室'),
    'living-room': ('客厅里摆着长沙发、茶几和落地灯', '客厅|起居室|会客室|会客厅'),
    'attic': ('尖斜的屋顶下面是放着箱子的阁楼', '阁楼|顶楼储藏室|阁楼间'),
    'basement': ('地面之下有一个房间，台阶由地面通到里面', '地下室|地下楼层|地下房间'),
    'roof': ('箭头指向房屋最上面铺着瓦片的屋顶', '屋顶|房顶|楼顶|屋顶上'),
    'porch': ('房门外有一小片有柱子和顶棚的平台', '门廊|前廊|门口的台阶'),
    'farm': ('谷仓旁边是成行种植的作物', '农场|小农场|农庄|农场的|种植和养殖场'),
    'courtyard': ('房屋环绕的露天庭院里种着树', '庭院|院落|院子|内院'),
    'backyard': ('房屋后方有被围栏围起的草坪', '后院|后花园|后庭院'),
    'warehouse': ('一排货架上堆着有封条的货箱', '仓库|货仓|贮藏库|库房|储藏仓库|存储，仓库|仓库，宝库'),
    'factory': ('厂房的窗外立着烟囱，屋内有传送带', '工厂|制造厂|加工厂|厂房'),
    'company': ('办公楼内有桌椅，窗边有一份业务文件', '公司|商业公司|企业|公司的|企业的'),
    'bakery': ('商店窗内摆着刚出炉的面包', '面包店|面包房|面包铺|烘焙店'),
    'barber': ('理发店的橱窗里有剪刀图案', '理发店|理发铺|理发沙龙'),
    'bookshop': ('商店橱窗内摆着封面朝外的书', '书店|书铺|图书门市'),
    'laundry': ('洗衣店里摆着两台滚筒洗衣机', '洗衣店|洗衣房|自助洗衣店'),
    'cafeteria': ('桌上排着几盘食物，箭头指向用来选餐的托盘', '自助餐厅|食堂|自助食堂'),
    'restaurant': ('餐馆的桌上摆好餐盘、刀叉和水杯', '餐馆|餐厅|小餐馆|饭店（餐馆）|饭馆'),
    'bar': ('酒吧长柜台旁排着高脚凳，后方柜子里摆着酒瓶', '酒吧|小酒馆|酒馆|酒吧间'),
    'cinema': ('电影院的大屏幕前有成排座位', '电影院|影院|放电影的地方'),
    'theatre': ('剧院的红色幕布拉开，露出舞台', '剧院|戏院|戏剧院'),
    'hotel': ('旅馆前台备有房门钥匙，后方有住宿的房间', '旅馆|小旅馆|宾馆|旅店|客栈|酒店（住宿）'),
    'motel': ('汽车停在一排房间外，每间房都有独立入口', '汽车旅馆|汽车酒店'),
    'mall': ('购物中心的楼层之间有扶梯，两侧是商店', '购物中心|购物商场|商业购物中心|大型商场|购物广场'),
    'market': ('篷布下开着两处摊位，货品摆在桌上', '市场|集市|露天市场|市集'),
    'shopping': ('购物袋里装了刚买的物品', '购物|买东西|逛街购物'),
    'plaza': ('一片开阔的铺砖广场中间有喷泉', '广场|公共广场|市镇广场'),
    'gym': ('体育馆里画着场地线，两侧有球架', '体育馆|室内体育场|室内运动馆'),
    'airport': ('飞机停在航站楼和跑道旁', '机场|小型机场|飞行场|航空站'),
    'station': ('车站站台前停了一列车，旁边画着候车棚', '车站|停靠站|铁路车站|车站地点'),
    'port': ('船停靠在码头边，岸上的吊机正在卸货', '港口|海港|港湾|商港'),
    'street': ('人行道和建筑在街道两侧排开', '街道|街|街路'),
    'village': ('农田和树林中散布着几户人家', '村庄|村落|乡村村庄|小村庄'),
    'inn-hall': ('室内中部挑高，几扇门通向周围房间', '大厅|大堂|门厅|前厅'),
    'monastery': ('修道院墙上有一排拱窗，院落里有一座礼拜堂', '修道院|隐修院'),
    'embassy': ('一座有两面旗帜的建筑里放着旅行证件', '大使馆|领事馆|使领馆'),
}


def place(kind):
    art = scenery('#e8f0e8', '#dbe4d5', '#c7d8c9')

    def box(x, y, w, h, color=WHITE, radius=4):
        art.rect((x,y,x+w,y+h),color,INK,3,radius=radius)

    def dot(x,y,r,color):
        art.ellipse((x-r,y-r,x+r,y+r),color,INK,3)

    def line(points,color=INK,width=4):
        art.line(points,color,width)

    def floor():
        art.polygon([(76,244),(402,244),(462,318),(17,318)],'#e1d6ba',INK,3)
        box(76,68,326,176,'#edeee1',3)

    def bed(x,y,w=142):
        box(x,y,w,72,BLUE)
        box(x+7,y+6,w*.3,24,WHITE)
        box(x+w*.42,y+7,w*.54,56,TEAL)
        for q in (x+6,x+w-6):
            line([(q,y+72),(q,y+80)],INK,5)

    def chair(x,y):
        box(x,y,36,55,TAN,5)
        line([(x+4,y+55),(x+4,y+69)],INK,4)
        line([(x+32,y+55),(x+32,y+69)],INK,4)

    def storefront(awning):
        box(79,101,322,184,TAN)
        box(99,159,190,95,'#c0dddc')
        box(313,172,65,111,'#92b7b1')
        dot(365,228,4,GOLD)
        art.polygon([(83,113),(398,113),(427,153),(53,153)],awning,INK,4)
        for x in (112,183,255,327):
            line([(x,116),(x-9,151)],'#f2dfaf',11)

    def stemmed_glass(x,y):
        art.polygon([(x-10,y),(x+10,y),(x+6,y+18),(x-6,y+18)],CORAL,INK,2)
        line([(x,y+18),(x,y+30)],INK,2)
        line([(x-9,y+30),(x+9,y+30)],INK,2)

    def plate(x,y):
        art.ellipse((x-25,y-12,x+25,y+12),WHITE,INK,3)
        art.ellipse((x-15,y-7,x+15,y+7),GOLD,INK,2)

    def cottage(x,y,scale):
        w,h=121*scale,88*scale
        box(x-w/2,y,w,h,TAN)
        art.polygon([(x-w*.58,y),(x,y-59*scale),(x+w*.58,y)],CORAL,INK,3)
        box(x-14*scale,y+h*.52,29*scale,h*.48,TEAL,2)
        box(x+w*.2,y+h*.22,17*scale,19*scale,BLUE,2)

    if kind in {'bedroom','bathroom','living-room','dorm','classroom','inn-hall'}:
        floor()
        if kind=='bedroom':
            bed(107,166,191)
            box(299,151,54,55,TAN)
            line([(325,151),(325,107)],INK,5)
            art.polygon([(303,111),(313,86),(337,86),(348,111)],GOLD,INK,3)
        elif kind=='dorm':
            bed(91,174,137)
            bed(255,174,131)
            box(92,101,295,40,'#b8d4c6')
            for x in (164,238,312):
                line([(x,103),(x,139)],INK,3)
        elif kind=='bathroom':
            box(97,168,178,70,WHITE,15)
            art.ellipse((105,160,264,205),'#a9d2d7',INK,4)
            line([(222,176),(222,146),(246,146),(246,159)],INK,5)
            box(293,169,82,24,BLUE,8)
            box(326,193,22,52,WHITE,3)
            box(315,118,38,38,CORAL,4)
        elif kind=='living-room':
            box(106,146,199,76,TEAL,17)
            box(114,187,179,35,BLUE,10)
            box(164,236,191,21,TAN,6)
            for x in (181,338):
                line([(x,255),(x,277)],INK,4)
            line([(347,155),(347,224)],INK,5)
            art.polygon([(327,157),(339,130),(356,130),(368,157)],GOLD,INK,3)
        elif kind=='classroom':
            box(143,93,199,59,TEAL)
            for x in (117,207,297):
                for y in (188,252):
                    box(x,y,64,24,TAN)
                    line([(x+7,y+23),(x+7,y+35)],INK,4)
                    line([(x+57,y+23),(x+57,y+35)],INK,4)
        else:
            for x in (102,197,292):
                box(x,126,68,118,TAN,10)
                box(x+9,138,50,106,'#bfd7ce')
            dot(236,95,17,GOLD)
            for x in (125,353):
                line([(x,265),(x,292)],TEAL,5)
            art.ellipse((160,257,312,302),BLUE,INK,3)
    elif kind in {'attic','basement','roof','porch','courtyard','backyard','farm','village'}:
        if kind in {'attic','basement','roof','porch','courtyard','backyard'}:
            cottage(238,130,1.6)
        if kind=='attic':
            art.polygon([(139,130),(238,37),(340,130)],'#f2e2b9',INK,4)
            box(214,91,50,34,TAN)
            arrow(art,(392,89),(270,109),CORAL,6)
        elif kind=='basement':
            art.polygon([(65,255),(411,255),(403,329),(72,329)],'#c5ae88',INK,4)
            box(167,259,148,67,'#eddfc5')
            for index in range(4):
                x,y=209+15*index,271+12*index
                line([(x,y),(x+15,y),(x+15,y+12)],INK,3)
        elif kind=='roof':
            arrow(art,(407,76),(314,99),TEAL,7)
            for y,x1,x2 in ((102,168,308),(117,147,330)):
                line([(x1,y),(x2,y)],'#9f5349',4)
        elif kind=='porch':
            art.polygon([(170,176),(238,148),(306,176),(306,190),(170,190)],GOLD,INK,4)
            for x in (175,299):
                line([(x,190),(x,276)],TEAL,8)
            box(161,273,154,21,TAN)
        elif kind in {'courtyard','backyard'}:
            art.ellipse((66,222,419,320),'#b9cf9d',INK,3)
            motif(art,'tree',238,260,.67)
            if kind=='backyard':
                for x in range(89,410,48):
                    line([(x,262),(x,318)],TEAL,5)
                line([(72,288),(418,288)],TEAL,5)
            else:
                for x in (108,371):
                    cottage(x,221,.66)
        elif kind=='farm':
            cottage(121,151,.92)
            box(98,203,44,30,WHITE)
            for y in (170,204,244,283):
                line([(195,y),(425,y+25)],TAN,10)
                for x in range(214,406,48):
                    motif(art,'sprout',x,y+(x-197)/9,.21)
        else:
            for x,y,s in ((125,158,.86),(236,118,.94),(356,155,.84),(219,216,.82)):
                cottage(x,y,s)
            motif(art,'tree',398,261,.57)
            motif(art,'tree',68,269,.45)
    elif kind in {'bakery','barber','bookshop','laundry','hotel','motel','company','school-college','monastery','embassy'}:
        if kind in {'bakery','barber','bookshop','laundry'}:
            storefront({'bakery':GOLD,'barber':TEAL,'bookshop':CORAL,'laundry':BLUE}[kind])
            for x in (149,236):
                if kind=='bakery':
                    art.ellipse((x-36,188,x+36,225),GOLD,INK,3)
                    for j in (-14,5,22):
                        line([(x+j-6,196),(x+j,207)],TAN,5)
                elif kind=='barber':
                    dot(x,219,8,WHITE)
                    dot(x+18,219,8,WHITE)
                    line([(x,211),(x+33,181)],INK,5)
                    line([(x+18,213),(x-12,181)],INK,5)
                elif kind=='bookshop':
                    box(x-22,178,45,65,TEAL if x==149 else GOLD)
                    line([(x-14,209),(x+14,209)],WHITE,3)
                else:
                    box(x-36,173,71,65,WHITE)
                    dot(x,209,22,BLUE)
        elif kind=='motel':
            for x in (123,240,357):
                cottage(x,128,.82)
            box(184,249,115,43,CORAL,11)
            box(199,229,77,23,BLUE)
            for x in (207,276):
                dot(x,291,14,INK)
        else:
            box(81,75,318,210,'#d8dbbf',10)
            for x in (113,219,325):
                box(x,104,46,55,BLUE,5)
                if kind=='monastery':
                    art.ellipse((x,91,x+46,141),BLUE,INK,4)
            box(103,187,274,73,WHITE,6)
            if kind=='embassy':
                for x, color in ((148,TEAL),(339,CORAL)):
                    line([(x,182),(x,233)],INK,4)
                    art.polygon([(x,183),(x+28,187),(x,201)],color,INK,2)
                box(214,200,48,46,BLUE)
                dot(238,222,10,GOLD)
            elif kind=='hotel':
                motif(art,'person',160,223,.52)
                dot(263,214,12,GOLD)
                line([(271,219),(308,246),(316,231)],INK,6)
            elif kind=='company':
                motif(art,'document',170,220,.5)
                motif(art,'chart',313,221,.52)
            elif kind=='school-college':
                for x in (165,281):
                    box(x,203,49,39,TEAL,3)
                    line([(x+5,216),(x+44,216)],WHITE,4)
                dot(239,223,17,GOLD)
            else:
                art.polygon([(196,260),(196,220),(239,192),(282,220),(282,260)],TAN,INK,3)
                line([(239,184),(239,213)],INK,4)
                line([(229,194),(249,194)],INK,4)
    elif kind in {'restaurant','bar','cafeteria','market','shopping','mall'}:
        if kind=='restaurant':
            art.ellipse((89,111,390,241),TAN,INK,4)
            for x in (171,301):
                plate(x,171)
                stemmed_glass(x+39,146)
                for shift in (-41,38):
                    line([(x+shift,160),(x+shift,195)],INK,3)
            line([(135,220),(135,287)],INK,5)
            line([(346,220),(346,287)],INK,5)
        elif kind=='bar':
            box(90,77,301,79,'#d4c4a6')
            for i,x in enumerate(range(117,379,35)):
                box(x,116,14,34,TEAL if i%2 else CORAL)
                box(x+4,106,6,15,INK,1)
            box(75,173,330,64,TAN)
            for x in (123,240,357):
                dot(x,251,21,GOLD)
                line([(x,271),(x,296)],INK,5)
        elif kind=='cafeteria':
            box(73,129,333,98,TAN)
            for x in (133,240,348):
                plate(x,156)
            box(174,235,129,30,BLUE)
            plate(236,244)
            arrow(art,(240,176),(240,223),TEAL,6)
        elif kind in {'market','mall'}:
            if kind=='mall':
                box(61,59,357,234,'#dddcc5')
            for x in (68,252):
                box(x,135,160,110,TAN)
                if kind=='market':
                    art.polygon([(x,113),(x+160,113),(x+178,150),(x-15,150)],CORAL,INK,4)
                    for i in range(3):
                        dot(x+38+i*43,192,15,GREEN if i==1 else GOLD)
                else:
                    box(x+24,144,114,49,BLUE)
                    line([(x+30,211),(x+131,211)],TEAL,7)
            if kind=='mall':
                line([(159,259),(324,222)],TEAL,14)
                for i in range(7):
                    x=175+20*i
                    line([(x,251-i*5),(x-1,263-i*5)],WHITE,3)
        else:
            box(112,145,169,140,TAN,8)
            art.line(curve([(160,151),(160,78),(232,78),(232,151)]),INK,7)
            box(273,163,80,106,BLUE,9)
            art.line(curve([(290,168),(289,111),(334,111),(335,169)]),INK,6)
    elif kind in {'cinema','theatre','gym','plaza','street'}:
        if kind in {'cinema','theatre'}:
            box(71,65,339,143,WHITE)
            if kind=='theatre':
                art.polygon([(75,71),(188,71),(155,161),(111,202),(76,199)],CORAL,INK,3)
                art.polygon([(405,71),(292,71),(325,161),(369,202),(404,199)],CORAL,INK,3)
                motif(art,'mask',242,135,.76)
            else:
                art.polygon([(216,99),(216,173),(279,135)],BLUE,INK,3)
            for x in (108,182,257,332):
                chair(x,220)
        elif kind=='gym':
            box(55,88,371,195,TAN,11)
            box(88,107,303,150,'#e9ceaa')
            line([(241,111),(241,253)],WHITE,4)
            art.ellipse((211,155,270,212),None,WHITE,4)
            for x in (119,362):
                line([(x,133),(x,223)],WHITE,5)
                dot(x,176,9,CORAL)
        elif kind=='plaza':
            art.polygon([(114,128),(367,128),(439,297),(41,297)],TAN,INK,4)
            for y in (153,190,233,271):
                line([(111-(y-153)*.42,y),(370+(y-153)*.42,y)],'#b5a68b',3)
            art.ellipse((150,171,330,244),BLUE,INK,4)
            for d in (-1,1):
                art.line(curve([(241,217),(238,150),(241+d*52,145),(241+d*61,206)]),WHITE,5)
        else:
            art.polygon([(218,96),(263,96),(396,310),(84,310)],'#a0b4b3',INK,4)
            for y in (131,180,240):
                line([(240,y),(240,y+14)],WHITE,6)
            for x in (105,367):
                for i in range(2):
                    box(x-28-i*27,91+i*40,55,111,TAN)
                    box(x-12-i*27,107+i*40,20,28,BLUE)
    elif kind in {'airport','station','port','warehouse','factory'}:
        if kind=='airport':
            box(85,96,305,67,BLUE)
            for x in range(114,384,48):
                box(x,109,23,29,WHITE)
            art.polygon([(95,193),(393,193),(427,269),(53,269)],'#96a8a8',INK,4)
            art.polygon([(113,226),(193,215),(222,205),(212,175),(234,174),(276,209),
                         (336,210),(360,226),(332,238),(275,238),(217,259),(199,256),(210,237)],WHITE,INK,4)
        elif kind=='station':
            box(78,142,316,74,BLUE,8)
            for x in (113,175,237,299):
                box(x,156,41,27,WHITE)
            for x in (116,227,354):
                dot(x,218,16,INK)
            line([(76,245),(410,245)],INK,6)
            art.polygon([(65,111),(144,79),(335,79),(420,111)],TAN,INK,4)
        elif kind=='port':
            box(62,210,358,66,BLUE)
            art.polygon([(104,203),(282,203),(255,249),(135,249)],CORAL,INK,4)
            box(149,177,59,26,WHITE)
            line([(322,218),(322,96),(395,96)],INK,9)
            line([(389,100),(389,177)],INK,4)
            box(367,177,41,36,TAN)
        elif kind=='warehouse':
            box(72,68,336,225,'#e7dec4')
            for y in (122,219):
                line([(89,y+54),(392,y+54)],TEAL,7)
                for x in (107,188,270,346):
                    box(x,y,47,48,TAN)
                    line([(x+24,y),(x+24,y+17)],GOLD,6)
        else:
            art.polygon([(73,267),(73,153),(142,111),(142,153),(212,111),
                         (212,153),(287,112),(287,267)],TAN,INK,4)
            box(308,96,43,171,BLUE)
            box(357,71,39,196,TEAL)
            for x in (105,172,239):
                box(x,184,33,28,WHITE)
    else:
        raise ValueError(kind)
    return art.frame()
