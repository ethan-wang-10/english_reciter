"""Draw household objects, food, and familiar school activities."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery


HOME_SCENES = {
    'bookshelf': ('几本不同颜色的书竖立在搁架上', '书架|书籍搁架|放书的架子'),
    'schoolbag': ('有拉链和前袋的书包，旁边露出一本书', '书包|学生书包|上学用的包'),
    'carpet': ('地面上铺着一张有边纹和穗子的地毯', '地毯|大地毯|铺地毯'),
    'pillow': ('床头上放着一个有褶边的枕头', '枕头|睡觉的枕头|床头枕'),
    'feather-pillow': ('一只柔软的枕头旁画出了一根羽毛', '羽毛枕头|羽绒枕|羽毛枕'),
    'quilt': ('床上盖着一张由许多格布料缝在一起的被子', '被子|棉被|缝制被子|绗缝被'),
    'sheet': ('薄床单的边沿从床垫两侧垂下来', '床单|床罩布|床垫上的床单'),
    'mat': ('门前放着一块可踩踏的垫子', '垫子|门垫|脚垫|防滑垫'),
    'cushion': ('长沙发上靠着一只柔软的方垫', '靠垫|软垫|沙发靠垫'),
    'rope': ('几股线拧成一根较粗的绳子并盘起来', '绳子|粗绳|麻绳|绳索|缆绳|绳'),
    'cord': ('一根细绳的两个端头从圈里伸出', '细绳|细线绳|细绳子'),
    'bundle': ('几根相同的枝条用绳子扎成一束', '一束，一群|捆；束|捆扎物|一束枝条'),
    'fur': ('一块厚毛皮露出了蓬松的绒毛和背面', '毛皮|动物毛皮|毛皮制品'),
    'fan': ('支架上的电扇有护网和成组转动的扇叶', '风扇|电风扇|电扇|台扇'),
    'oven': ('打开烤箱门，里面放着一盘正在烘烤的面团', '烤箱|烘箱|电烤箱'),
    'bake': ('一块面团经过烤箱之后变成烤熟的面包', '烘烤|烤制|烘焙|烤熟面包'),
    'kitchen': ('厨房里摆放着带水槽的台面和有炉头的灶台', '厨房|烹调的房间'),
    'pan': ('平底锅有一根长柄，锅面上方有一只煎蛋', '平底锅|煎锅|煎盘'),
    'pot': ('带两只短把的圆锅上盖着锅盖', '锅|炖锅|煮锅|锅具'),
    'fry': ('食物放进一锅热油里，周围冒出小气泡', '油炸|油炸食品的做法|在油里炸'),
    'chopsticks': ('两根细长的筷子夹起一小块食物', '筷子|一双筷子'),
    'beaker': ('一个带小嘴和刻线的平底烧杯', '烧杯|带刻度的烧杯'),
    'basin': ('圆口的浅水盆里盛着一些水', '水盆|洗脸盆|洗涤盆'),
    'bath': ('浴缸口上有水面和一团肥皂泡', '洗澡|沐浴|泡澡|在浴缸里洗澡'),
    'shower': ('莲蓬头喷下多股水流，下面有人正在淋浴', '淋浴|洗淋浴|淋浴装置|冲淋'),
    'jar': ('有一只旋拧盖子的玻璃罐', '罐子|玻璃罐|小罐|玻璃瓶罐'),
    'tin': ('一只圆形金属罐打开了罐盖，里面装着食物', '罐头|罐装食品|罐头食品'),
    'porcelain': ('白瓷茶杯与茶碟上有蓝色的装饰花纹', '瓷器|陶瓷器|瓷器制品'),
    'doorbell': ('门旁有按钮，旁边画出代表铃声的线条', '门铃|电铃门铃|门边的铃'),
    'lamppost': ('高高的灯柱在道路上投下一片灯光', '灯柱|路灯柱|街灯灯杆'),
    'letterbox': ('门边的邮箱里露出一封信', '邮箱|信箱（实物）|投信邮筒|邮箱信箱'),
    'postbox': ('有投信口的邮筒旁画着投入的信封', '邮筒|投信箱|邮政信筒'),
    'postcard': ('有风景的小卡片翻过来后可以看到邮票和地址栏', '明信片|寄明信片|风景明信片'),
    'postman': ('背着邮袋的人把信送入信箱', '邮递员|邮差|送信的人|投递员'),
    'school-principal': ('校长站在校舍前，身边放着学生事务文件', '校长|中学校长|学校负责人'),
    'kindergarten': ('小朋友在有积木和小滑梯的教室里活动', '幼儿园|学前班|幼儿学校'),
    'computer-room': ('几台电脑在一间供学生使用的教室里排开', '计算机房|电脑教室|机房教室|计算机教室|电脑机房'),
    'playground': ('有活动区和球场线的学校操场', '操场|运动场|学校操场|体育活动场'),
    'pe': ('学生在体育老师带领下做跑步练习', '体育课|体育教育课|体育教学课'),
    'park': ('公园小路经过草坪、树木和一张长椅', '公园|城市公园|游园'),
    'path': ('一条狭窄小路在草地之间向前伸展', '小路|小径|小道|步道|路径（道路）'),
    'queue': ('三个人依次站在有等待标记的直线边', '排队|排成一队|站成一排|排队等候|依次排队'),
    'camp': ('远离房屋的地面上搭着露营帐篷', '营地|露营地|露营|野营地'),
    'building': ('两幢不同高度的建筑物都有门和窗', '建筑物|建筑实体|楼房|楼宇|建筑楼房'),
    'concert': ('舞台上有几位演奏者，台下坐着听众', '音乐会|演奏会|现场音乐会|音乐演出'),
    'cartoon': ('连续的画格里，同一个卡通角色作出不同动作', '卡通片|动画的|动画片|卡通动画|动画作品'),
    'comic': ('打开的漫画书里有分格画面和话语框', '漫画书|漫画|连环画|图画故事书'),
    'collage': ('不同颜色和边缘形状的纸在一幅图里重新拼贴', '拼贴画|拼贴作品|拼贴艺术'),
    'drawing': ('纸上呈现刚画出的风景线条，旁边是一根铅笔', '图画|画出图形|画幅|绘画作品'),
    'disc': ('一张数字光盘有中心孔和彩色圆带', '数字光盘|数字影碟|光碟'),
    'sharpener': ('铅笔插入卷笔刀，旁边留着一小圈刨下的木屑', '卷笔刀|削笔刀|铅笔刀|转笔刀'),
    'erase': ('橡皮擦过纸面，被擦过的位置变空白', '擦除|擦掉|擦去|抹去字迹'),
    'wipe': ('用布擦拭表面，留下一条干净的位置', '擦拭|擦净|擦干净|用布擦|用海绵擦拭'),
    'mail-send': ('手边的信封沿箭头发往收信处', '发送|寄出|发送消息|将信寄走'),
    'bean': ('打开的豆荚里排着饱满的豆粒', '豆子|豆粒|豆类种子'),
    'soybean': ('带短绒毛的豆荚里有浅黄色的黄豆', '大豆|黄豆|生大豆'),
    'corn': ('剥开一端的玉米外皮，露出整齐的玉米粒', '玉米|玉米棒|玉米粒'),
    'bamboo': ('几根中空的竹竿都有明显的分节与竹叶', '竹子|竹|竹竿|竹类'),
    'dough': ('和好的面团放在有面粉的案板上', '面团|揉好的面团|生面团'),
    'flour': ('面粉袋旁边倒出一小堆细白粉末', '面粉|小麦面粉|白面粉'),
    'sugar': ('几块方糖叠放在一起，边上散落着糖粒', '糖|方糖|砂糖|白糖'),
    'cocoa': ('一匙深棕色的可可粉和一个剖开的可可果', '可可粉|可可粉末'),
    'milk': ('透明玻璃杯里装着白色牛奶', '牛奶|鲜奶|牛乳'),
    'juice': ('玻璃杯里有橙色果汁，旁边摆着切开的水果', '果汁|鲜果汁|水果汁'),
    'dumpling': ('几只带有捏合褶边的饺子摆在盘子里', '饺子|水饺|包好的饺子'),
    'hotdog': ('长条面包中夹着香肠，上面有一道调味酱', '热狗|热狗面包'),
    'sausage': ('几段香肠用结扣接在一起', '香肠|腊肠|一节香肠'),
    'pork': ('肉片旁有一个小猪图形标明来源', '猪肉|生猪肉|猪的肉'),
    'pudding': ('一份倒扣的圆形布丁上滴着糖浆', '布丁|甜布丁'),
    'icecream': ('蛋筒上有两团冰淇淋', '冰淇淋|冰激凌|甜筒冰淇淋'),
    'snack': ('餐间用的小份饼干和坚果摆在托盘里', '零食|零嘴|小吃零食|餐间小食'),
    'seasoning': ('向盘中的食物撒上一点调味料', '调味品|调味|调味料|给食物调味'),
    'sauce': ('小碟子里盛着用来蘸食物的酱汁', '酱汁|调味酱|酱料|蘸酱'),
    'syrup': ('浓稠的糖浆从小勺上流到下面的碗里', '糖浆|浓糖浆|糖水浆'),
    'spoonful': ('一把勺子里刚好盛着一勺的份量', '一勺的量|一勺|一匙|一汤匙的量'),
    'gum': ('掰开包装纸取出一块可以咀嚼的口香糖', '口香糖|嚼的口香糖'),
}


def home(kind):
    art = scenery('#eef0e5', '#dfe6d7', '#cbd8ca')

    def box(x,y,w,h,fill=WHITE,radius=7):
        art.rect((x,y,x+w,y+h),fill,INK,4,radius=radius)

    def disk(x,y,r,fill,edge=INK):
        art.ellipse((x-r,y-r,x+r,y+r),fill,edge,3)

    def line(coords, color=INK, width=5):
        art.line(coords,color,width)

    def ring(x,y,r,fill):
        disk(x,y,r,fill)
        disk(x,y,r*.62,'#eef0e5')

    def house(x,y,w=135):
        box(x-w/2,y,w,w*.65,TAN)
        art.polygon([(x-w*.59,y),(x,y-w*.46),(x+w*.59,y)],CORAL,INK,4)
        box(x-w*.12,y+w*.30,w*.24,w*.34,TEAL,3)

    def person(x,y,fill=TEAL,s=1):
        disk(x,y-23*s,13*s,TAN)
        art.rect((x-22*s,y,x+22*s,y+31*s),fill,INK,3,radius=7)

    def plate(x,y,rx=126,ry=66,fill=WHITE):
        art.ellipse((x-rx,y-ry,x+rx,y+ry),fill,INK,4)
        art.ellipse((x-rx*.74,y-ry*.69,x+rx*.74,y+ry*.69),None,TEAL,3)

    def card(x,y,w=111,h=84):
        box(x,y,w,h,WHITE)
        line([(x+12,y+20),(x+w-15,y+20)],TEAL,4)
        line([(x+12,y+43),(x+w-27,y+43)],TEAL,4)
        line([(x+12,y+64),(x+w-42,y+64)],TEAL,4)

    def arrow_between(x1,x2,y=176):
        arrow(art,(x1,y),(x2,y),TEAL,6)

    if kind in {'bookshelf','schoolbag','carpet','pillow','feather-pillow','quilt','sheet','mat','cushion','rope','cord','bundle','fur','fan'}:
        if kind=='bookshelf':
            box(88,77,302,213,'#ded0ab')
            for y in (123,224):
                line([(110,y+46),(368,y+46)],INK,6)
                for i,color in enumerate((CORAL,BLUE,TEAL,VIOLET,GOLD)):
                    box(123+i*48,y-i%2*8,33,41+i%2*9,color,4)
        elif kind=='schoolbag':
            box(134,97,204,184,BLUE,24)
            art.line(curve([(186,102),(186,46),(287,47),(287,103)]),INK,8)
            box(158,180,153,75,TEAL,12)
            line([(169,204),(299,204)],GOLD,5)
            box(291,126,76,48,TAN)
            line([(306,146),(353,146)],WHITE,4)
        elif kind in {'carpet','mat','fur'}:
            color = TAN if kind=='fur' else BLUE
            art.polygon([(112,106),(361,117),(411,264),(58,250)],color,INK,4)
            art.polygon([(132,120),(343,133),(385,243),(88,232)],None,TEAL,4)
            if kind=='fur':
                for i in range(24):
                    x,y=114+i%8*34,146+i//8*31
                    line([(x-9,y+9),(x,y-6),(x+9,y+3)],'#8e6658',3)
            elif kind=='carpet':
                for x in range(79,394,23):
                    line([(x,250),(x-4,269)],GOLD,5)
                art.polygon([(237,139),(285,183),(239,222),(189,181)],GOLD,INK,4)
            else:
                for y in (152,183,215):
                    line([(159,y),(323,y)],WHITE,3)
        elif kind=='cushion':
            box(93,145,294,110,TEAL,19)
            box(107,211,266,49,BLUE,13)
            art.polygon([(223,107),(334,130),(319,229),(209,206)],TAN,INK,4)
            disk(271,169,8,CORAL)
        elif kind in {'pillow','feather-pillow','quilt','sheet'}:
            if kind in {'pillow','feather-pillow'}:
                box(105,125,266,123,'#d2c6dd',29)
                art.rect((120,140,356,234),None,TEAL,3,radius=20)
                if kind=='feather-pillow':
                    art.ellipse((286,57,361,172),WHITE,INK,3)
                    line([(279,188),(351,79)],INK,5)
                    for x,y in ((303,157),(321,132),(340,106)):
                        line([(x,y),(x-11,y-26)],TEAL,3)
            else:
                box(76,122,326,142,TAN,12)
                box(94,130,94,62,WHITE,10)
                box(203,126,176,162,BLUE if kind=='quilt' else WHITE,8)
                if kind=='quilt':
                    for row in range(3):
                        for col in range(4):
                            box(209+42*col,130+49*row,38,44,
                                (CORAL,BLUE,GOLD,TEAL)[(row+col)%4],4)
        elif kind in {'rope','cord'}:
            path=curve([(81,212),(139,93),(300,106),(355,174),
                        (400,267),(145,285),(165,180),(177,121),(282,166),(319,221)])
            line(path,INK,21 if kind=='rope' else 9)
            line(path,TAN,15 if kind=='rope' else 5)
        elif kind=='bundle':
            for x,y in ((145,145),(162,181),(140,213),(168,245)):
                line([(x,y),(x+150,y-49)],TAN,15)
            line([(233,120),(262,226),(284,218),(254,113)],CORAL,9)
        else:
            disk(239,155,89,'#c9ddd5')
            for i in range(3):
                t=i*2*pi/3
                art.polygon([(239,155),(239+70*cos(t),155+70*sin(t)),
                             (239+62*cos(t+.64),155+62*sin(t+.64))],BLUE,INK,4)
            disk(239,155,15,GOLD)
            line([(239,243),(239,285)],INK,10)
            line([(179,286),(300,286)],TEAL,12)
    elif kind in {'oven','bake','kitchen','pan','pot','fry','chopsticks','beaker','basin','bath','shower','jar','tin','porcelain'}:
        if kind=='kitchen':
            box(69,147,345,118,TAN)
            box(67,128,350,25,TEAL)
            art.ellipse((99,123,222,156),BLUE,INK,3)
            line([(175,130),(175,100),(201,100),(201,116)],INK,6)
            for x in (285,348):
                disk(x,140,23,'#a7c2bf')
            line([(248,159),(248,260)],INK,4)
        elif kind in {'oven','bake'}:
            shift=0 if kind=='oven' else -75
            box(125+shift,90,230,185,BLUE,14)
            box(149+shift,135,183,112,INK)
            box(163+shift,204,157,23,TAN,5)
            for x in (177,239,303):
                disk(x+shift,109,9,GOLD)
            art.ellipse((194+shift,174,284+shift,211),GOLD,INK,3)
            if kind=='bake':
                arrow_between(288,330)
                art.ellipse((335,150,439,210),GOLD,INK,4)
                for x in (356,381,406):
                    line([(x,162),(x-5,180)],TAN,5)
        elif kind in {'pan','fry','pot'}:
            plate(217,191,120,67,'#7f9fa1')
            if kind=='pot':
                box(112,172,218,88,TEAL,18)
                art.ellipse((112,142,331,205),BLUE,INK,4)
                box(191,129,65,24,TAN)
                line([(89,184),(122,184)],INK,11)
                line([(327,183),(371,183)],INK,11)
            else:
                line([(324,190),(419,200)],INK,23)
                art.ellipse((169,167,272,218),WHITE if kind=='pan' else GOLD,INK,3)
                disk(215,192,17,GOLD)
                if kind=='fry':
                    for x,y in ((144,170),(168,219),(275,182),(286,203)):
                        disk(x,y,8,WHITE)
        elif kind=='chopsticks':
            line([(99,95),(323,206)],TAN,12)
            line([(108,160),(321,226)],TAN,12)
            box(306,199,68,53,CORAL,7)
        elif kind=='porcelain':
            plate(237,225,151,48)
            art.ellipse((282,115,378,202),None,BLUE,13)
            art.polygon([(130,123),(319,123),(295,224),(161,224)],WHITE,INK,4)
            art.ellipse((130,100,319,152),'#dde8e2',INK,4)
            for x in (174,225,276):
                line(curve([(x-14,194),(x-12,147),(x+13,208),(x+15,168)]),TEAL,7)
        elif kind in {'basin','bath','beaker','shower'}:
            if kind=='shower':
                line([(204,91),(258,91),(279,122)],INK,9)
                box(246,119,75,18,TEAL)
                for x in (251,273,297,318):
                    line([(x,151),(x-21,203)],BLUE,5)
                person(226,233,TEAL,1.26)
            elif kind=='beaker':
                art.polygon([(160,107),(314,107),(337,123),(310,140),
                             (309,268),(168,268)],'#d3e9df',INK,4)
                box(178,179,122,82,BLUE,5)
                for y in (142,165,189,213,240):
                    line([(276,y),(307,y)],TEAL,4)
            else:
                box(113,176,254,81,BLUE if kind=='bath' else TEAL,21)
                art.ellipse((106,138,374,216),'#a9d3d5',INK,4)
                if kind=='bath':
                    for x,y in ((143,159),(162,139),(197,145),(231,162)):
                        disk(x,y,15,WHITE)
                    line([(327,155),(327,113),(351,113),(351,133)],INK,7)
        else:
            box(166,128,147,133,'#c3dbd6' if kind=='jar' else '#94afb5',23)
            art.ellipse((166,111,313,149),TAN,INK,4)
            if kind=='tin':
                art.ellipse((238,78,371,117),BLUE,INK,4)
                disk(206,135,11,GOLD)
                disk(256,132,13,CORAL)
            else:
                box(160,100,158,30,TEAL)
    elif kind in {'doorbell','lamppost','letterbox','postbox','postcard','postman','mail-send','disc','sharpener','erase','wipe'}:
        if kind=='doorbell':
            box(123,81,151,207,TAN)
            box(284,144,72,52,TEAL)
            disk(319,170,13,GOLD)
            for y in (129,170,208):
                line([(369,y),(406,y)],CORAL,5)
        elif kind=='lamppost':
            line([(211,276),(211,101),(291,101)],INK,12)
            art.polygon([(271,118),(317,119),(390,251),(192,251)],'#f5e2a6')
            box(260,89,68,29,TEAL)
        elif kind in {'letterbox','postbox','postman','mail-send'}:
            if kind=='mail-send':
                motif(art,'mail',140,175,1.07)
                arrow_between(210,280)
                motif(art,'mail',344,175,.71)
            else:
                box(160,130,160,137,CORAL if kind=='postbox' else BLUE,15)
                line([(186,165),(294,165)],INK,9)
                motif(art,'mail',331 if kind=='postman' else 272,105,.66)
                if kind=='postman':
                    person(127,190,TEAL,1.17)
                elif kind=='letterbox':
                    line([(237,268),(237,297)],INK,10)
        elif kind=='postcard':
            box(66,109,156,131,WHITE)
            art.polygon([(80,202),(122,142),(148,183),(184,157),(210,202)],BLUE,INK,3)
            disk(172,140,14,GOLD)
            card(257,110,157,130)
            box(351,122,39,35,CORAL)
        elif kind=='disc':
            ring(239,174,108,BLUE)
            art.ellipse((149,85,330,269),None,VIOLET,6)
            for x,y in ((180,129),(297,247)):
                line([(x-20,y+25),(x+23,y-22)],WHITE,6)
        elif kind=='sharpener':
            box(249,149,111,85,TEAL,10)
            line([(106,102),(268,178)],GOLD,17)
            disk(269,178,11,INK)
            art.line(curve([(178,233),(114,164),(209,172),(231,258)]),TAN,10)
        else:
            box(84,102,315,165,'#d4dec9')
            for y in (150,178,206):
                line([(114,y),(250,y)],INK,5)
            box(239,137,108,80,TAN if kind=='wipe' else CORAL,15)
            arrow_between(305,393,224)
    elif kind in {'school-principal','kindergarten','computer-room','playground','pe','park','path','queue','camp','building',
                  'concert','cartoon','comic','collage','drawing'}:
        if kind in {'school-principal','kindergarten','computer-room','building','queue'}:
            if kind=='queue':
                for i,x in enumerate((120,229,338)):
                    person(x,169,TEAL if i else BLUE)
                arrow_between(98,385,240)
            elif kind=='school-principal':
                house(250,126,207)
                person(128,232,TEAL,.95)
                card(303,204,91,67)
            elif kind=='kindergarten':
                house(246,120,188)
                for x,y,fill in ((122,221,VIOLET),(227,238,TEAL),(344,214,BLUE)):
                    person(x,y,fill,.73)
                for x,y in ((151,252),(176,270),(274,254),(296,266)):
                    box(x-11,y-8,25,18,GOLD if x%2 else CORAL,4)
            elif kind=='computer-room':
                for x,y in ((122,118),(265,118),(122,210),(265,210)):
                    box(x,y,92,51,BLUE)
                    box(x+8,y+6,77,33,'#bce1db')
                    line([(x+47,y+54),(x+47,y+66)],INK,5)
            else:
                for x,y,w,h in ((101,126,111,150),(224,86,158,190)):
                    box(x,y,w,h,TAN,7)
                    for a in range(3):
                        for b in range(3):
                            box(x+13+a*(w-20)/3,y+14+b*39,20,22,BLUE,3)
        elif kind in {'park','path','camp','playground','pe'}:
            if kind in {'park','path','camp'}:
                box(79,105,318,166,'#accb9e',17)
                line(curve([(93,239),(181,219),(217,131),(386,205)]),TAN,23)
                if kind=='camp':
                    art.polygon([(154,205),(239,105),(319,206)],GOLD,INK,4)
                    art.polygon([(218,208),(239,151),(264,209)],TEAL,INK,3)
                elif kind=='park':
                    motif(art,'tree',158,133,.65)
                    motif(art,'tree',300,186,.58)
                    box(244,207,85,19,TAN)
                else:
                    arrow_between(269,361,235)
            else:
                box(76,102,328,155,'#a9c8ab',16)
                art.ellipse((185,131,293,232),None,WHITE,4)
                line([(239,110),(239,250)],WHITE,4)
                if kind=='pe':
                    for i,x in enumerate((125,240,353)):
                        person(x,150+i%2*40,BLUE,.76)
                else:
                    for x in (114,365):
                        line([(x,140),(x,222)],WHITE,6)
        elif kind in {'concert','cartoon','comic'}:
            if kind=='concert':
                box(74,93,332,104,TAN)
                for x in (135,243,346):
                    person(x,132,TEAL,.67)
                    disk(x,177,15,GOLD)
                    line([(x-7,178),(x+12,161)],INK,4)
                    disk(x,219,11,TAN)
                    box(x-22,224,42,36,BLUE)
            elif kind=='cartoon':
                for i,x in enumerate((69,195,321)):
                    box(x,93,92,165,'#c2dfd4')
                    person(x+45,152+14*i,CORAL,.88)
                    disk(x+68,207-i*19,17,GOLD)
            else:
                for x in (94,239):
                    box(x,91,145,189,WHITE)
                    for y in (107,177):
                        box(x+13,y,117,55,BLUE)
                        motif(art,'speech',x+55,y+28,.39)
        else:
            box(89,90,302,194,WHITE)
            if kind=='drawing':
                art.polygon([(111,224),(159,151),(195,183),(254,135),(344,224)],'#b6d5c5',INK,4)
                line([(323,117),(373,239)],GOLD,15)
            else:
                box(131,137,93,79,TEAL)
                art.polygon([(213,239),(264,125),(315,221)],GOLD,INK,4)
                disk(290,190,39,CORAL)
    elif kind in {'bean','soybean','corn','bamboo','dough','flour','sugar','cocoa','milk','juice','dumpling','hotdog','sausage',
                  'pork','pudding','icecream','snack','seasoning','sauce','syrup','spoonful','gum'}:
        if kind in {'bean','soybean','corn','bamboo'}:
            if kind in {'bean','soybean'}:
                path=curve([(84,190),(156,78),(327,89),(389,153),(346,253),(171,274),(84,190)])
                art.polygon(path,GREEN,INK,4)
                for x,y in ((132,190),(185,170),(239,157),(295,162),(345,179)):
                    disk(x,y,24,GOLD if kind=='soybean' else '#b8cc77')
            elif kind=='corn':
                box(177,87,124,190,GOLD,27)
                for row in range(7):
                    for col in range(3):
                        disk(199+38*col,111+24*row,10,'#e8b74e')
                art.polygon([(185,274),(131,166),(181,185),(235,281),
                             (286,183),(353,166),(301,277)],GREEN,INK,4)
            else:
                for x,top in ((162,80),(242,62),(317,114)):
                    line([(x,top),(x,287)],GREEN,23)
                    for y in range(top+33,284,49):
                        line([(x-11,y),(x+11,y)],INK,3)
                        art.polygon([(x,y),(x+55,y-5),(x+24,y-25)],TEAL,INK,3)
        elif kind in {'dough','flour','sugar','cocoa','snack','gum'}:
            plate(235,233,147,42,TAN)
            if kind=='dough':
                art.ellipse((144,139,342,241),GOLD,INK,4)
                line(curve([(178,189),(205,154),(252,165),(286,162)]),WHITE,7)
            elif kind in {'flour','cocoa'}:
                box(132,91,133,141,TAN)
                box(152,126,96,58,WHITE)
                art.ellipse((218,195,372,242),WHITE if kind=='flour' else '#875d49',INK,4)
                if kind=='cocoa':
                    art.ellipse((276,111,388,192),CORAL,INK,4)
                    art.ellipse((285,120,379,185),TAN,INK,3)
                    for x,y in ((303,150),(330,143),(357,156),(328,168)):
                        disk(x,y,9,'#956950')
            elif kind=='sugar':
                for x,y in ((143,177),(226,177),(309,177),(184,124),(270,127)):
                    box(x-20,y,62,57,WHITE,6)
            elif kind=='snack':
                for x,y in ((134,192),(194,217),(217,171),(280,212),(322,174),(348,218)):
                    disk(x,y,22,GOLD if x%2 else TAN)
            else:
                box(134,146,206,76,TEAL,10)
                for x in (169,242,315):
                    box(x-20,180,49,32,'#f1d5d3')
        elif kind in {'milk','juice','sauce','syrup','spoonful','seasoning'}:
            if kind in {'milk','juice'}:
                art.polygon([(144,106),(302,106),(287,268),(160,268)],'#c1e0d8',INK,4)
                art.polygon([(150,152),(296,152),(284,262),(162,262)],
                            WHITE if kind=='milk' else GOLD,INK,3)
                if kind=='juice':
                    disk(356,207,43,CORAL)
                    disk(356,207,32,GOLD)
            elif kind in {'sauce','syrup'}:
                plate(228,223,118,62)
                art.ellipse((153,190,301,247),CORAL if kind=='sauce' else GOLD,INK,3)
                if kind=='syrup':
                    line([(184,109),(240,138)],INK,15)
                    line(curve([(239,137),(222,153),(241,177),(236,216)]),GOLD,10)
            elif kind=='spoonful':
                line([(203,180),(391,215)],INK,16)
                art.ellipse((102,133,275,217),BLUE,INK,4)
                art.ellipse((136,149,244,193),GOLD,INK,3)
            else:
                plate(240,228,124,42)
                box(180,107,104,48,TAN)
                for x,y in ((203,177),(244,180),(269,197),(217,202)):
                    disk(x,y,6,GOLD)
        elif kind=='dumpling':
            plate(242,212,137,63)
            for x,y in ((142,192),(226,219),(309,179)):
                body=curve([(x-35,y+18),(x-36,y-40),(x+36,y-45),(x+36,y+18)])
                art.polygon(body,TAN,INK,4)
                for dx in (-14,1,15):
                    line([(x+dx,y-20),(x+dx+4,y-7)],WHITE,4)
        elif kind in {'hotdog','sausage','pork'}:
            plate(240,217,142,56)
            if kind=='hotdog':
                box(105,154,269,79,GOLD,25)
                box(118,170,245,35,CORAL,14)
                line([(136,182),(172,191),(215,180),(259,190),(299,180),(342,188)],WHITE,6)
            elif kind=='sausage':
                for x,y in ((110,149),(185,185),(273,147)):
                    box(x,y,110,48,CORAL,18)
                    line([(x+6,y+24),(x-7,y+24)],INK,4)
            else:
                art.ellipse((119,154,298,243),CORAL,INK,4)
                art.ellipse((162,174,250,218),TAN,INK,3)
                art.polygon([(326,120),(335,100),(345,121)],'#d9a2a2',INK,3)
                art.polygon([(346,120),(368,103),(370,125)],'#d9a2a2',INK,3)
                disk(346,136,27,'#d9a2a2')
                disk(355,142,11,'#edbbb0')
                disk(337,131,3,INK,None)
        elif kind=='pudding':
            art.polygon([(169,142),(306,142),(343,233),(128,233)],GOLD,INK,4)
            art.ellipse((167,126,306,158),'#ad7655',INK,3)
            line(curve([(179,151),(181,170),(204,153),(208,178)]),'#ad7655',7)
            line(curve([(263,150),(275,178),(286,163),(300,183)]),'#ad7655',7)
        else:
            art.polygon([(167,180),(317,180),(238,310)],TAN,INK,4)
            disk(235,157,65,CORAL)
            disk(238,100,45,'#cdb7d6')
    else:
        raise ValueError(kind)
    return art.frame()
