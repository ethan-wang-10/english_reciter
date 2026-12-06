"""Draw recognizable home, workshop, and office equipment."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_measures import number_label
from word_image_primary import draw_primary_cue
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery,
)


EQUIPMENT = {
    'air-conditioner': ('墙上的空调出风口下有几根冷气线', '空调机|空调|冷气机'),
    'air-system': ('中央空调的主机通过风管连接到不同房间', '空调系统|中央空调|空气调节系统'),
    'appliance': ('风扇、烤箱和热水壶是几种家用电器', '器具，电器|家用电器|电器设备'),
    'armchair': ('扶手椅两侧有可以放手臂的软扶手', '扶手椅|单人扶手椅'),
    'band': ('一根宽带子的一端穿入带扣', '带子|长带子|一根宽带'),
    'elastic': ('松紧带被向两边拉长，释放后缩成较小一圈', '松紧带|橡皮筋|弹性绷带'),
    'bandage': ('一卷浅色绷带松开一端并包在手臂上', '绷带|医用绷带|用绷带包扎|包扎伤处'),
    'bathrobe': ('有腰带和翻领的浴袍挂在浴室的挂钩上', '浴袍|浴衣|洗澡后穿的长袍'),
    'bedding': ('床垫上放着一只枕头、一条床单和一床被子', '床上用品|床上用的被褥|成套寝具'),
    'bedside': ('床旁放了一台灯，箭头指向床边的位置', '床边|床旁边|靠床的位置'),
    'mattress': ('床垫画成厚厚的有软边的一块，边上有几条绗缝线', '床垫|寝具床垫'),
    'board': ('几块较薄的木板叠在一起，能在端部看到纹理', '木板|木料板|板材|厚木板'),
    'display-board': ('竖起的展示板上固定了几份图纸', '展示板|展板|展览说明板'),
    'boiler': ('锅炉内燃烧产生热量，顶部的管道送出蒸汽', '锅炉|蒸汽锅炉'),
    'booth': ('四周有挡板、可以单独坐进去的小隔间', '小隔间|小隔室|独立隔间'),
    'automatic-door': ('感应器检测到人走来，门扇沿箭头自动滑开', '自动的|自动地|自动门|自动装置'),
    'copier': ('上方放进原稿，复印机下方出现一张印好的副本', '复印机|复印设备|影印机'),
    'dryer': ('烘干机滚筒旁有表示热风的波浪线', '烘干机|干衣机|衣物烘干机'),
    'corner': ('两个墙面相接，箭头指向屋里的角落', '角落|墙角|屋角'),
    'crate': ('板条箱的外侧用几根窄木条加固', '板条箱|装货木箱|木条箱'),
    'doorway': ('房门打开后露出可供人通过的门口', '门口|门户|门道|门洞'),
    'door-guard': ('一位门卫站在有门牌的入口处', '门卫|看门人|大门的守卫'),
    'headlight': ('汽车前端的两盏灯把光投向道路', '前灯|头灯|汽车前灯|车头灯'),
    'jersey': ('球员穿的运动衫正面印着比赛号码', '运动衫|球衣|队服上衣'),
    'leash': ('犬只身上的项圈由牵引绳连到牵绳的人', '牵引绳|犬绳|狗绳|皮带；约束'),
    'mill': ('谷粒进入两块圆磨石之间，旁边落下一堆细粉', '磨坊|磨粉厂|碾磨谷物的磨坊'),
    'needlework': ('针带着线穿过绷紧的布面，已经绣出一小朵花', '针线活，刺绣|刺绣|针线活|做针线活'),
    'opener': ('开瓶器的弯口扣住瓶盖边缘', '开瓶器|瓶盖开启器'),
    'packet': ('一个有封口边的小包装放在另一件物品旁', '小包|小包装|一小袋'),
    'paperback': ('薄软的纸质封面稍稍弯曲，能看见里面翻开的书页', '平装书|平装本|软皮书'),
    'textbook': ('翻开的课本里配有示例图与练习题位置', '教科书|课本|教材'),
    'pedal': ('箭头指向自行车曲柄上的脚踏位置', '踏板|脚踏板|脚蹬'),
    'potion': ('窄颈玻璃瓶里装着染成淡紫的药水', '药水|药液|瓶装药液'),
    'printing': ('滚筒把两行图案压到经过下面的纸上', '印刷，印刷术|印刷|印刷术|印刷工艺'),
    'punch': ('冲孔机压下之后，纸的边缘出现两处圆孔', '冲孔机|打孔器'),
    'staple': ('金属订书钉贯穿两张纸，末端向里弯起', '订书钉|装订钉'),
    'tape': ('透明胶带的一端从圆卷上拉出来', '胶带|用胶带粘贴|透明胶带|粘胶带'),
    'thermos': ('保温瓶的剖面能看见两层瓶壁和密封瓶塞', '保温瓶|暖水瓶|保温水瓶'),
    'railing': ('几根竖杆共同支撑长长的一道栏杆', '栏杆|扶栏|护栏'),
    'purchase-box': ('包裹被木条和两条扎带固定好', '包装盒|装货用的箱子'),
    'plumber': ('水管工拿着扳手检查带阀门的弯管', '水管工|管道工|修理水管的人'),
    'secretary': ('工作人员在文件、日程与电话旁处理办公事务', '秘书|文秘'),
    'plumbing': ('洗手台下的弯管接到墙里的水路', '水管装置|给排水系统|管道设备'),
    'thermostat': ('恒温器面板上标出温度，旁边有可调节的旋钮', '恒温器|温度调节器|温控器'),
    'wallpaper': ('带重复花纹的壁纸卷在墙面上铺开', '壁纸|墙纸|墙面壁纸'),
    'draft-sheet': ('一份没写完的稿子上还有划掉的内容和修改线', '草稿|起草|文稿草案|草案'),
    'writing': ('一根笔尖接触纸上，留下写出的墨水线', '书写|笔迹|写下的文字'),
}


def equipment(kind):
    art=scenery('#e8efe8','#dce6d9','#c7d9cb')

    def rect(x,y,w,h,fill=WHITE,r=6):
        art.rect((x,y,x+w,y+h),fill,INK,3,radius=r)

    def dot(x,y,r,fill=GOLD,edge=INK):
        art.ellipse((x-r,y-r,x+r,y+r),fill,edge,3)

    def line(points,fill=INK,width=5):
        art.line(points,fill,width)

    def sign(x,y,up=False):
        for i in range(3):
            a=x+22*i
            coords=[(a,y),(a-10,y+11),(a+11,y+21),(a,y+34)]
            if up:
                coords.reverse()
            art.line(curve(coords),BLUE if not up else CORAL,4)

    def room(x,y,w,h):
        rect(x,y,w,h,'#d7e3d3')
        art.polygon([(x,y+h),(x+w,y+h),(x+w+24,y+h+38),(x-24,y+h+38)],TAN,INK,3)

    def pages(x,y,w,h):
        rect(x,y,w,h)
        for i in range(3):
            a=y+17+i*(h-28)/3
            line([(x+9,a),(x+w-11-i*4,a)],TEAL,4)

    def figure(x,y):
        dot(x,y-33,19,TAN)
        rect(x-27,y-9,55,58,BLUE,7)

    rect(53,68,374,226)
    if kind in {'air-conditioner','air-system','appliance','automatic-door','boiler','dryer','thermos','thermostat'}:
        if kind=='air-conditioner':
            rect(101,111,278,82,BLUE,12)
            rect(122,166,234,15,'#bdd9d5',5)
            dot(349,132,6,GOLD)
            for x in (137,218,297):
                sign(x,197)
        elif kind=='air-system':
            rect(176,97,130,72,BLUE)
            line([(241,169),(241,206),(113,206),(113,249)],TEAL,8)
            line([(241,206),(365,206),(365,249)],TEAL,8)
            for x in (84,337):
                rect(x,245,56,27,TAN)
        elif kind=='appliance':
            dot(129,156,37,'#c3d8cf')
            for i in range(3):
                an=i*2*pi/3
                line([(129,156),(129+27*cos(an),156+27*sin(an))],TEAL,8)
            line([(129,195),(129,241)],INK,7)
            rect(197,146,99,92,BLUE)
            rect(212,174,68,45,INK)
            rect(329,159,60,58,TAN,10)
            rect(345,135,25,26,TEAL)
        elif kind=='automatic-door':
            rect(105,100,269,155,TAN)
            rect(129,113,64,140,BLUE)
            rect(287,113,65,140,BLUE)
            dot(239,112,11,GOLD)
            arrow(art,(224,184),(164,184),TEAL,6)
            arrow(art,(257,184),(314,184),TEAL,6)
            figure(239,208)
        elif kind=='boiler':
            rect(121,117,184,130,BLUE,28)
            rect(157,178,113,59,INK,7)
            motif(art,'flame',214,210,.51)
            line([(229,116),(229,96),(350,96),(350,128)],INK,11)
            sign(329,129,True)
        elif kind=='dryer':
            rect(138,97,200,168,BLUE,11)
            dot(238,182,61,'#b8d8d5')
            art.line(curve([(208,165),(252,141),(262,172),(226,188),(202,201),(250,223),(276,190)]),TEAL,7)
            dot(299,114,9,GOLD)
            sign(205,145,True)
        elif kind=='thermostat':
            rect(112,126,253,98,BLUE,11)
            rect(131,145,121,51,'#c8e0dc')
            number_label(art,22,162,153,.95,INK)
            dot(304,176,28,GOLD)
            line([(304,176),(314,157)],INK,6)
        else:
            rect(171,112,138,154,BLUE,16)
            rect(158,91,163,38,TEAL,9)
            rect(188,143,106,110,'#cbdfd8',9)
            rect(203,164,77,77,WHITE,8)
            line([(207,170),(272,170)],CORAL,6)
    elif kind in {'armchair','bedding','bedside','mattress','booth','corner','doorway','door-guard','railing','wallpaper'}:
        if kind=='armchair':
            rect(138,96,202,131,BLUE,24)
            rect(152,178,179,65,TEAL,12)
            for x in (113,310):
                rect(x,155,53,100,BLUE,12)
                line([(x+15,258),(x+15,276)],INK,6)
        elif kind in {'bedding','bedside','mattress'}:
            rect(94,163,287,71,TAN,5)
            rect(101,133,273,74,'#c0d9d2',13)
            if kind=='mattress':
                for y in (158,181):
                    for x in (132,185,239,293,346):
                        dot(x,y,5,BLUE)
            elif kind=='bedding':
                rect(113,123,85,57,WHITE,11)
                rect(207,133,154,63,TEAL,7)
                for x in (228,272,316):
                    line([(x,138),(x,188)],WHITE,5)
            else:
                rect(333,174,59,68,TAN)
                line([(362,174),(362,125)],INK,5)
                art.polygon([(338,132),(345,103),(377,103),(387,132)],GOLD,INK,4)
                arrow(art,(403,113),(384,165),CORAL,6)
        elif kind in {'doorway','door-guard','booth','corner'}:
            room(100,107,279,136)
            if kind=='corner':
                line([(239,112),(239,242)],TEAL,5)
                arrow(art,(342,144),(248,233),CORAL,7)
            elif kind=='booth':
                rect(162,149,156,91,BLUE,6)
                rect(178,164,53,74,'#d8e6dd')
                dot(294,199,5,GOLD)
            else:
                rect(166,122,157,120,TEAL)
                art.polygon([(164,123),(224,143),(224,238),(164,250)],TAN,INK,4)
                if kind=='door-guard':
                    figure(344,199)
        elif kind=='wallpaper':
            rect(91,103,210,154,'#d4bdd2')
            for y in (128,172,221):
                for x in (127,182,239,280):
                    dot(x,y,8,CORAL)
            art.ellipse((285,101,381,258),'#dfc5d2',INK,4)
            art.ellipse((316,106,382,251),'#987b9b',INK,4)
        else:
            for x in (92,153,211,268,326,385):
                line([(x,127),(x,246)],TEAL,8)
            line([(77,129),(403,129)],INK,10)
            line([(78,229),(403,229)],TEAL,7)
    elif kind in {'band','elastic','bandage','bathrobe','jersey','leash','needlework','headlight','pedal'}:
        if kind in {'band','elastic'}:
            art.ellipse((98,121,382,238),None,CORAL,16)
            if kind=='band':
                rect(205,137,71,45,TAN,5)
                rect(219,148,43,23,WHITE,4)
            else:
                arrow(art,(201,182),(120,182),TEAL,7)
                arrow(art,(276,182),(351,182),TEAL,7)
        elif kind=='bandage':
            line([(113,226),(329,180)],TAN,32)
            for x,y in ((186,212),(207,205),(227,201),(249,195)):
                line([(x-8,y-16),(x+8,y+18)],WHITE,11)
            dot(309,127,30,WHITE)
            dot(309,127,13,TAN)
            line([(277,127),(230,133),(226,166)],WHITE,12)
        elif kind in {'bathrobe','jersey'}:
            art.polygon([(169,116),(211,96),(266,96),(317,119),(360,166),(316,193),
                         (295,160),(304,258),(174,258),(188,157),(161,191),(119,164)],
                        VIOLET if kind=='bathrobe' else BLUE,INK,4)
            if kind=='bathrobe':
                line([(210,98),(244,144),(271,98)],WHITE,6)
                line([(241,145),(238,253)],WHITE,5)
                line([(174,206),(300,206),(239,215),(222,249)],GOLD,9)
            else:
                line([(213,151),(258,151),(237,169),(258,190),(213,190)],WHITE,7)
        elif kind=='leash':
            figure(126,192)
            dot(334,196,31,TAN)
            art.ellipse((307,166,329,209),'#a87865',INK,3)
            art.ellipse((339,190,374,219),TAN,INK,3)
            dot(365,194,7,INK)
            dot(346,183,4,INK)
            art.line(curve([(153,202),(204,161),(262,253),(325,226)]),CORAL,7)
            line([(314,223),(353,227)],TEAL,6)
        elif kind=='needlework':
            dot(235,185,83,TAN)
            dot(235,185,68,'#e8dad5')
            motif(art,'flower',233,196,.63)
            line([(292,139),(352,95)],TEAL,5)
            art.line(curve([(347,100),(394,126),(339,186),(301,151)]),CORAL,4)
        elif kind=='headlight':
            rect(108,134,231,99,BLUE,16)
            rect(146,114,113,50,'#bdd9d6')
            for x in (156,287):
                dot(x,239,18,INK)
            for y in (164,205):
                dot(332,y,12,GOLD)
                art.polygon([(339,y-6),(395,y-18),(395,y+18),(339,y+6)],GOLD)
        else:
            dot(144,213,52,'#c3d8d3')
            dot(340,213,52,'#c3d8d3')
            line([(144,212),(215,130),(342,213),(228,212),(215,130)],TEAL,6)
            line([(229,212),(252,235),(277,235)],INK,9)
            arrow(art,(381,249),(285,235),CORAL,6)
    elif kind in {'board','display-board','crate','packet','purchase-box','paperback','textbook','draft-sheet','writing',
                  'mill','opener','potion','plumber','secretary','plumbing'}:
        if kind in {'board','crate','purchase-box','display-board','packet'}:
            if kind=='board':
                for x,y in ((119,121),(149,164),(180,209)):
                    rect(x,y,210,34,TAN)
                    line([(x+19,y+12),(x+181,y+17)],'#a77d5e',3)
            elif kind in {'crate','purchase-box'}:
                rect(120,111,239,147,TAN)
                for x in range(136,352,34):
                    line([(x,114),(x,254)],TEAL,5)
                line([(122,114),(357,254)],GOLD,12)
            elif kind=='packet':
                rect(165,98,151,165,TAN,8)
                for y in (116,242):
                    line([(176,y),(303,y)],TEAL,4)
                rect(194,145,91,64,BLUE)
            else:
                rect(101,103,277,128,TEAL)
                pages(137,124,74,80)
                pages(263,121,76,78)
                for x in (137,342):
                    line([(x,232),(x,267)],INK,6)
        elif kind in {'paperback','textbook','draft-sheet','writing'}:
            draw_primary_cue(art,'book-outline',231,177,1.44)
            if kind=='paperback':
                art.line(curve([(287,153),(300,131),(335,126),(359,139)]),CORAL,6)
            elif kind=='textbook':
                rect(234,162,60,44,'#c4dbca')
                dot(257,187,9,GOLD)
            elif kind=='draft-sheet':
                for a,b in ((141,168),(249,191)):
                    line([(a,b),(a+42,b-6)],CORAL,5)
            else:
                draw_primary_cue(art,'pen-mark',339,172,.75)
        elif kind=='mill':
            for y in (133,181):
                art.ellipse((135,y,330,y+64),TAN,INK,4)
            for a,b in ((157,231),(273,247),(337,222),(364,250)):
                dot(a,b,7,GOLD)
            arrow(art,(121,105),(137,137),TEAL,5)
        elif kind in {'opener','potion'}:
            rect(166,158,127,101,'#bdd8d5',14)
            rect(199,114,59,50,TEAL,6)
            rect(197,105,66,17,TAN,5)
            if kind=='potion':
                rect(172,205,115,47,VIOLET,7)
            else:
                line([(255,116),(332,86),(386,110)],BLUE,12)
        elif kind=='plumbing':
            rect(105,108,269,52,BLUE)
            art.ellipse((143,99,337,147),'#bcdad6',INK,4)
            line([(231,148),(231,200),(265,235),(295,235),(311,210),(366,210)],TEAL,14)
            rect(365,178,24,68,TAN,4)
        else:
            figure(139,188)
            if kind=='secretary':
                pages(226,125,108,119)
                draw_primary_cue(art,'phone-outline',367,218,.58)
            else:
                line([(210,118),(210,199),(247,239),(354,239),(354,177)],TEAL,15)
                motif(art,'tool',313,138,.66)
    elif kind in {'copier','printing','punch','staple','tape'}:
        if kind in {'copier','printing'}:
            rect(132,121,214,120,BLUE,12)
            pages(175,89,122,54)
            pages(179,192,123,65)
            line([(146,157),(331,157)],INK,8)
            if kind=='printing':
                dot(238,163,20,GOLD)
        elif kind=='punch':
            pages(117,158,169,100)
            rect(226,119,102,63,BLUE)
            for x in (211,264):
                dot(x,213,9,'#d8e2dc')
        elif kind=='staple':
            pages(138,147,201,95)
            line([(174,190),(174,169),(229,169),(229,191)],CORAL,9)
            arrow(art,(279,124),(234,160),TEAL,5)
        else:
            dot(217,177,70,'#c6d7d0')
            dot(217,177,43,WHITE)
            art.polygon([(246,116),(359,146),(347,178),(267,152)],'#bdd8d4',INK,4)
    else:
        raise ValueError(kind)
    return art.frame()
