"""Draw relationship diagrams and common calendar scenes."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_measures import number_label
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery, star


PEOPLE_TIME_SCENES = {
    'father': ('家庭图用醒目的圆圈标出孩子的父亲', '父亲|爸爸|爸|爹|父亲的'),
    'grandma': ('家庭图最上面一代的女性长辈被标出来', '奶奶|外婆|奶奶，外婆|外祖母|姥姥'),
    'brother': ('同一对父母下面的两个孩子中，男孩被圈出', '兄弟|哥哥|弟弟|兄弟们|兄|弟'),
    'sister': ('同一对父母下面的两个孩子中，女孩被圈出', '姐妹|姐姐|妹妹|姊妹|姐|妹'),
    'siblings': ('家谱把同一对父母的几个孩子连到同一层', '兄弟姐妹|同胞兄弟姐妹|亲兄弟姐妹|兄妹'),
    'aunt': ('家庭图标出父母一代的女性亲属', '姑母，姨母|阿姨|姨母|姨妈|姑姑|姑妈|婶母'),
    'uncle': ('家庭图标出父母一代的男性亲属', '叔叔|舅舅|伯父|叔父|姑父|姨父|舅父'),
    'cousin': ('同一对祖辈的两个孩子分成两个家庭，两边各有同一辈的孩子', '堂表亲|表亲|堂亲|堂兄弟姐妹|表兄弟姐妹'),
    'nephew': ('家谱圈出兄弟姐妹的儿子', '侄子|外甥|侄儿|外甥儿'),
    'niece': ('家谱圈出兄弟姐妹的女儿', '侄女|外甥女'),
    'grandchild': ('家庭图把三代人连起来，标出最下面一代', '孙辈|孙辈们|孙辈孩子|孙子孙女'),
    'granddaughter': ('家庭图里最年轻一代的女孩被圈出', '孙女|外孙女'),
    'grandson': ('家庭图里最年轻一代的男孩被圈出', '孙子|外孙'),
    'twins': ('两名外观相同的孩子并肩站着，下面标有同一出生日期', '双胞胎之一|双胞胎|孪生儿|孪生的'),
    'parents': ('孩子的上方同时标出父亲和母亲', '父母|双亲|家长|父母双方'),
    'child': ('年长一辈旁边有个小个子的孩子', '孩子|孩子们|儿童|小孩|少年儿童'),
    'baby': ('被毯子包着的小婴儿旁边放着奶瓶', '婴儿|宝宝|新生婴儿|小宝宝|婴儿的'),
    'childhood': ('时间线上从婴儿到背书包的孩子之间被标出', '童年时期|童年|儿童时期|幼年|童年的'),
    'infancy': ('时间线刚开始的一段有一个被包在毯子里的婴儿', '婴儿期；初期|婴儿期|婴幼儿期|初生时期'),
    'teen': ('时间线上从十三岁到十九岁的青少年阶段被圈出', '青少年|青少年的|少年|十几岁的|十几岁的人'),
    'adult': ('时间线上成年的阶段站着一位成年的人物', '成年人|成年的|成年期|成年|成人|成人的'),
    'age': ('同一个人在婴儿、儿童和成年时留有三幅不同的肖像', '年龄|年龄大小|年岁|岁数|年纪'),
    'elderly': ('人物的头发已经花白，站在时间线靠后的位置', '年老的|年长的|老年人|上了年纪的|年迈的|年老的人'),
    'orphan': ('家谱下方只有一个孩子，两处父母位置画成空框', '孤儿|失去父母的孩子|没有父母的儿童|使成为孤儿'),
    'orphanage': ('住宅上方有照料标记，门口站着几位受照料的孩子', '孤儿院|照顾孤儿的机构|孤儿之家'),
    'engagement': ('两人站在一起，彼此之间有一枚打开盒子的戒指', '订婚|已经订婚|订下婚约|婚约'),
    'marriage': ('两人牵手，两侧都有代表婚姻的戒指', '婚姻|婚姻的|结婚|已经成婚|已婚|夫妇'),
    'unmarried': ('一人站在画面中，边上是被斜线划过的婚戒', '未婚的|未婚|没有结婚的'),
    'family-reunion': ('几代人围在同一张餐桌旁团聚', '家庭团聚|家人团聚|家庭聚会|家庭团圆|家人重聚'),
    'domestic': ('屋内的几位家人一起做家务', '家庭的|家用的|家庭内的|家务的'),
    'housewife': ('在家料理家务的人站在扫帚和洗衣物件旁', '家庭主妇|全职料理家务者'),
    'hospital-stay': ('人物躺在带有医疗标志的病床上休养', '住院|使住院|住院治疗|入院治疗'),
    'priest': ('教堂讲坛旁的牧师拿着书，讲坛上有十字架', '牧师|牧师，神父|神父|教区牧师|教牧人员'),
    'cathedral': ('高大的石造教堂有双塔、彩色圆窗和拱形门', '大教堂|主教座堂|大型教堂'),
    'chapel': ('小教堂只有一座钟塔和一扇拱形门', '小教堂|礼拜堂|小礼拜堂'),
    'auditorium': ('礼堂里的成排座位朝向前方的讲台', '礼堂|会堂|学校礼堂|大会堂'),
    'carol': ('圣诞树旁的一组歌唱者在演唱', '颂歌（尤指圣诞颂歌）|圣诞颂歌|圣诞歌曲'),
    'festival': ('节日里挂起了彩旗，周围有灯笼和庆祝的人', '节日|节庆|节日庆典|节庆日|节庆活动'),
    'holiday': ('日历上划出不用上课或上班的一段假日', '假日|假期|放假时间|休假日|假期时间'),
    'on-vacation': ('手提箱旁是有太阳和遮阳伞的度假地点', '在度假|去度假|休假旅行|在休假'),
    'anniversary': ('原来的日历日期隔年再次被标出来，并配有庆祝的星形', '周年纪念日|周年|周年纪念|纪念周年|纪念日'),
    'centenary': ('纪念日历上标着庆祝第一百年的数字', '一百周年|百年纪念|百周年纪念'),
    'daily': ('一行七个日期都画上相同的勾，表示每天都做', '每日的|每日地|每天|天天|每天的|逐日|一天一次'),
    'day': ('从早晨到晚上的过程组成一天', '一天|一整天|整日|一日'),
    'daylight': ('太阳升到地平线以上，房屋周围都有日光', '日光|白天|在白天|日间|大白天'),
    'night': ('日历标出的当天夜间，窗外出现月亮和星星', '今晚|今夜|今天晚上|在今晚'),
    'season': ('同一棵树在春、夏、秋、冬草木变化的画面里出现', '季节|季节性的|四季|不同季节|随季节变化'),
    'millennium': ('日历的格子组成整整一千年的时间', '一千年|千年|一千年的时期'),
    'century': ('日历上连续的一百年被划为一组', '世纪|一百年|整个世纪'),
    'decade': ('一排十个年份以括号连在一起', '十年|十年时期|十年的时间'),
    'era': ('较长的一段历史时间用两端的事件与其他时间隔开', '时代|时代时期|年代|历史时期|历史时代'),
    'past-medieval': ('石头城堡矗立在中世纪的历史时间段上', '中世纪的|中世纪|中古时期的'),
    'noon': ('太阳升到正上方，钟表的两根指针都指向十二点', '在中午|正午时|到中午时|中午时刻'),
    'clock-hour': ('指针分别指向整点的一块钟面，长针正指十二点', '…点钟|整点|几点钟'),
}


def people_time(kind):
    art = scenery('#edf0e5', '#dde5d6', '#cbd8c9')

    def panel(x,y,w,h,fill=WHITE):
        art.rect((x,y,x+w,y+h),fill,INK,4,radius=9)

    def line(points,fill=INK,width=5):
        art.line(points,fill,width)

    def disk(x,y,r,fill,edge=INK):
        art.ellipse((x-r,y-r,x+r,y+r),fill,edge,3)

    def figure(x,y,shirt,scale=1,highlight=False,hair=None):
        hx,hy=x,y-21*scale
        if highlight:
            art.ellipse((x-38*scale,y-60*scale,x+38*scale,y+46*scale),None,CORAL,4)
        if hair:
            art.ellipse((hx-22*scale,hy-22*scale,hx+22*scale,hy+30*scale),hair,INK,2)
        disk(hx,hy,16*scale,TAN)
        art.rect((x-22*scale,y,x+22*scale,y+29*scale),shirt,INK,3,radius=9)

    def cradle(x,y,scale):
        art.polygon([(x-33*scale,y+11*scale),(x-27*scale,y-27*scale),(x+28*scale,y-28*scale),
                     (x+32*scale,y+12*scale),(x,y+51*scale)],BLUE,INK,4)
        disk(x,y-21*scale,19*scale,TAN)
        line([(x-22*scale,y+8*scale),(x+22*scale,y+28*scale)],WHITE,4)

    def connect(a,b,c):
        line([(a[0],a[1]),(a[0],b),(c[0],b),(c[0],c[1])],TEAL,4)

    def calendar(x,y,w,h,marked=()):
        panel(x,y,w,h,'#edf1df')
        art.rect((x+5,y+5,x+w-5,y+h*.25),CORAL,INK,3,radius=5)
        for i in range(7):
            a=x+15+(w-30)*(i/6)
            cy=y+.59*h
            disk(a,cy,5 if w<200 else 8,GOLD if i in marked else '#a7c4bc',None)
            if i in marked and w>170:
                line([(a-9,cy+14),(a-2,cy+24),(a+12,cy+12)],TEAL,5)

    if kind in {'father','grandma','brother','sister','siblings','aunt','uncle','cousin','nephew',
                'niece','grandchild','granddaughter','grandson','twins','parents','orphan'}:
        panel(47,45,386,267)
        if kind in {'twins','orphan'}:
            if kind=='twins':
                for x in (156,324):
                    figure(x,146,BLUE,1,True,hair='#74625b')
                calendar(145,219,190,66,(3,))
            else:
                for x in (166,314):
                    art.ellipse((x-19,69,x+19,108),None,'#a0b4b3',4)
                connect((166,112),150,(240,177))
                connect((314,112),150,(240,177))
                figure(240,236,BLUE,1,True)
        elif kind in {'grandma','grandchild','granddaughter','grandson','aunt','uncle','cousin','nephew','niece'}:
            connect((239,103),120,(142,140))
            connect((239,103),120,(333,140))
            connect((142,187),210,(142,231))
            connect((333,187),210,(333,231))
            figure(239,83,TEAL,.76,kind=='grandma','#b1b2b3')
            figure(142,167,BLUE,.72)
            figure(333,167,VIOLET if kind=='aunt' else TEAL,.72,kind in {'aunt','uncle'},
                   '#706060' if kind=='aunt' else None)
            figure(142,262,BLUE,.65,kind in {'grandchild','granddaughter','grandson','cousin'},
                   '#706060' if kind=='granddaughter' else None)
            figure(333,262,TEAL,.65,kind in {'grandchild','nephew','niece','cousin'},
                   '#706060' if kind=='niece' else None)
        else:
            for x,y in ((162,103),(310,103)):
                connect((x,137),162,(240,172))
            figure(162,107,BLUE,.85,kind in {'father','parents'})
            figure(310,107,VIOLET,.85,kind=='parents','#706060')
            for x in (133,327):
                connect((240,168),188,(x,213))
            figure(133,255,BLUE,.84,kind in {'brother','siblings'})
            figure(327,255,TEAL,.79,kind in {'sister','siblings'},'#706060')
    elif kind in {'child','baby','childhood','infancy','teen','adult','age','elderly'}:
        panel(53,68,374,227)
        if kind=='baby':
            cradle(217,173,1.45)
            panel(314,160,50,92,'#9cc9c8')
            art.ellipse((322,140,354,168),GOLD,INK,3)
        elif kind=='child':
            figure(144,179,BLUE,1.23)
            figure(314,213,TEAL,.84,True)
        else:
            arrow(art,(88,243),(396,243),TEAL,6)
            cradle(122,169,.62)
            figure(201,185,BLUE,.67,kind=='childhood')
            figure(276,172,VIOLET,.83,kind=='teen', '#74625b')
            figure(352,157,BLUE,1.02,kind in {'adult','elderly'},'#b5babb' if kind=='elderly' else None)
            if kind=='infancy':
                art.ellipse((85,121,159,216),None,CORAL,4)
            if kind=='teen':
                number_label(art,13,233,262,.43)
                line([(273,270),(289,270)],INK,3)
                number_label(art,19,305,262,.43)
    elif kind in {'engagement','marriage','unmarried','family-reunion','domestic','housewife','orphanage','hospital-stay'}:
        if kind in {'engagement','marriage','unmarried'}:
            figure(118 if kind!='unmarried' else 163,166,BLUE,1.3)
            if kind!='unmarried':
                figure(366,165,VIOLET,1.3,hair='#74625b')
            if kind=='engagement':
                panel(194,132,90,41,BLUE)
                panel(181,173,115,54,VIOLET)
            for x in ((225,263) if kind=='marriage' else (239 if kind!='unmarried' else 315,)):
                disk(x,173,27,GOLD)
                disk(x,173,16,'#edf0e5')
                art.polygon([(x-13,147),(x,130),(x+12,147),(x,155)],BLUE,INK,3)
            if kind=='unmarried':
                line([(287,205),(344,124)],CORAL,7)
        elif kind in {'family-reunion','domestic'}:
            if kind=='domestic':
                art.polygon([(67,156),(238,73),(412,157),(412,286),(68,286)],WHITE,INK,4)
            art.ellipse((87,164,395,252),TAN,INK,4)
            for x,y,scale in ((118,152,.65),(245,124,.79),(364,151,.68),(171,259,.56),(309,259,.61)):
                figure(x,y,BLUE if x<250 else TEAL,scale)
            for x in (186,241,297):
                disk(x,196,15,GOLD)
        else:
            if kind=='hospital-stay':
                panel(92,139,296,115,BLUE)
                panel(107,112,98,53,WHITE)
                disk(152,164,30,TAN)
                panel(192,163,176,68,TEAL)
                line([(322,99),(379,99)],CORAL,10)
                line([(350,72),(350,125)],CORAL,10)
            else:
                art.polygon([(83,125),(244,67),(401,125),(401,290),(83,290)],TAN,INK,4)
                if kind=='housewife':
                    figure(170,191,TEAL,1.09,hair='#74625b')
                    line([(329,126),(300,226)],INK,9)
                    art.polygon([(278,211),(317,220),(333,256),(258,254)],GOLD,INK,4)
                else:
                    motif(art,'heart',241,130,.57)
                    for x in (134,240,344):
                        figure(x,228,BLUE,.75)
    elif kind in {'priest','cathedral','chapel','auditorium','carol','festival','on-vacation'}:
        panel(57,63,366,229)
        if kind in {'priest','cathedral','chapel'}:
            art.polygon([(130,134),(238,81),(354,134),(354,269),(130,269)],TAN,INK,4)
            line([(238,68),(238,103)],INK,6)
            line([(222,82),(254,82)],INK,6)
            panel(209,204,59,64,TEAL)
            disk(240,161,24,VIOLET)
            if kind=='cathedral':
                for x in (98,337):
                    panel(x,97,48,169,BLUE)
                    art.polygon([(x-5,99),(x+24,59),(x+54,99)],CORAL,INK,4)
            elif kind=='priest':
                figure(314,220,INK,.87)
                motif(art,'document',341,238,.42)
        elif kind=='auditorium':
            panel(117,103,245,45,TAN)
            panel(207,113,61,49,BLUE)
            for x in (122,183,244,305):
                for y in (193,234):
                    panel(x,y,46,24,CORAL)
        elif kind=='on-vacation':
            motif(art,'sun',330,109,.59)
            art.polygon([(217,167),(285,104),(362,168)],CORAL,INK,4)
            line([(286,166),(287,243)],INK,5)
            panel(111,156,87,101,TAN)
            panel(134,136,43,23,BLUE)
        else:
            if kind=='carol':
                art.polygon([(89,218),(149,103),(216,218)],GREEN,INK,4)
                star(art,150,104,20,GOLD)
                for x in (277,349):
                    figure(x,205,TEAL,.77)
                motif(art,'loud',317,136,.58)
            else:
                line([(77,105),(401,105)],INK,4)
                for i,x in enumerate((105,167,231,295,359)):
                    art.polygon([(x,106),(x+36,106),(x+17,143)],CORAL if i%2 else GOLD,INK,3)
                for x in (124,244,360):
                    figure(x,223,TEAL,.71)
                    star(art,x,147,13,GOLD)
    elif kind in {'holiday','anniversary','centenary','daily','day','daylight','night','season','millennium',
                  'century','decade','era','past-medieval','noon','clock-hour'}:
        if kind in {'holiday','anniversary','centenary','daily'}:
            if kind=='daily':
                calendar(57,87,367,193,tuple(range(7)))
            elif kind=='centenary':
                calendar(77,83,325,207,(3,))
                number_label(art,100,187,232,1.25)
                star(art,368,91,22)
            elif kind=='holiday':
                calendar(65,85,349,195,(2,3,4))
                art.rect((165,184,320,223),None,CORAL,4,radius=9)
            else:
                calendar(118,89,245,145,(3,))
                star(art,241,239,26)
                line([(166,246),(312,246)],TEAL,4)
        elif kind in {'day','daylight','night','season'}:
            positions=(124,240,355) if kind=='day' else (123,215,307,399) if kind=='season' else (241,)
            if kind=='season':
                for i,x in enumerate(positions):
                    panel(x-41,112,82,126,('#f3ddbe','#c7dfb5','#f1cfa5','#d6e7e8')[i])
                    if i==3:
                        line([(x,207),(x,148)],TAN,7)
                        for direction in (-1,1):
                            line([(x,185),(x+direction*21,156),(x+direction*22,145)],TAN,4)
                    else:
                        motif(art,'tree',x,180,.58)
                    if i==0:
                        star(art,x-11,157,10,CORAL)
                    elif i==2:
                        disk(x+18,200,7,CORAL,None)
                    elif i==3:
                        for a,b in ((x-12,148),(x+19,166),(x+14,204)):
                            disk(a,b,4,WHITE,None)
            else:
                for i,x in enumerate(positions):
                    width=94 if kind=='day' else 284
                    nighttime = kind=='night' or kind=='day' and i==2
                    panel(x-width/2,109,width,140,'#a6bbc4' if nighttime else '#d7e4ce')
                    line([(x-width/2+7,199),(x+width/2-7,199)],TEAL,5)
                    if nighttime:
                        radius=29 if kind=='night' else 18
                        disk(x,151,radius,GOLD)
                        art.ellipse((x-7,151-radius-6,x+radius+8,164),'#a6bbc4')
                        offset=61 if kind=='night' else 25
                        for a,b in ((x-offset,158),(x+offset,178)):
                            star(art,a,b,11,WHITE)
                    else:
                        motif(art,'sun',x,156 if i==1 or kind=='daylight' else 181,
                              .44 if kind=='day' else .83)
        elif kind in {'millennium','century','decade','era','past-medieval'}:
            panel(53,74,374,209)
            n={'millennium':1000,'century':100,'decade':10}.get(kind)
            if n:
                number_label(art,n,240-(len(str(n))*45-17)/2,105,1.8)
            for i in range(10):
                a=86+33*i
                panel(a,183,23,36,GOLD if kind not in {'era','past-medieval'} or i in (3,4,5,6) else '#d1dfd3')
            line([(85,235),(85,247),(408,247),(408,235)],TEAL,5)
            if kind=='past-medieval':
                art.polygon([(168,165),(168,103),(185,103),(185,119),(202,119),
                             (202,103),(221,103),(221,125),(260,125),(260,103),
                             (279,103),(279,119),(295,119),(295,103),(312,103),(312,165)],TAN,INK,4)
                art.rect((226,141,252,165),TEAL,INK,3,radius=3)
        else:
            panel(69,91,346,177)
            disk(186,181,67,WHITE)
            for i in range(12):
                angle=i*pi/6
                line([(186+51*cos(angle),181+51*sin(angle)),(186+60*cos(angle),181+60*sin(angle))],INK,3)
            line([(186,182),(186,125)],CORAL,7)
            if kind=='clock-hour':
                line([(186,181),(231,182)],TEAL,8)
            else:
                line([(186,181),(186,149)],TEAL,9)
                motif(art,'sun',332,179,.85)
    else:
        raise ValueError(kind)
    return art.frame()
