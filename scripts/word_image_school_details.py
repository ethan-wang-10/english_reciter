"""Individual drawings for the remaining common school words."""

from math import cos, pi, sin

from PIL import ImageFont

from word_image_concepts import motif
from word_image_measures import number_label
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery, star,
)


DETAILS = {
    'actor': ('舞台灯光下的男演员身旁放着戏剧面具', '男演员|男性演员'),
    'actress': ('舞台灯光下的女演员身旁放着戏剧面具', '女演员|女性演员'),
    'apartment': ('一幢楼内分成多套公寓，其中一套的门窗被标亮', '公寓|公寓套房|公寓住房'),
    'elephant-calf': ('小象跟在体形更大的成年象旁', '小象|幼象|象幼崽'),
    'beautiful': ('湖边晚霞下的花和远山形成美丽的景色', '美丽的|美丽|漂亮的|美貌'),
    'beaver': ('一只海狸有突出的门牙和扁平宽尾，旁边是树枝堆', '海狸'),
    'blackberry': ('黑莓由一簇深紫色的小果粒聚合而成', '黑莓|黑莓果'),
    'bubble': ('大大小小的透明气泡边缘泛着彩色反光', '气泡|冒泡|泡泡|起泡'),
    'california': ('西海岸的加利福尼亚州轮廓在地图上以黄色标出', '加利福尼亚'),
    'captain': ('穿制服的船长站在船舵和船形旁', '船长|船舰的船长'),
    'team-captain': ('队员穿着一样的球衣，队长戴有醒目的袖标', '队长|球队队长'),
    'carp': ('鲤鱼有重叠的鱼鳞和嘴边的一对短须', '鲤鱼'),
    'cent': ('一枚小硬币标有一分的货币符号', '美分|一美分|一分钱'),
    'clown': ('小丑有红圆鼻子、彩色圆领和画着笑容的脸', '小丑|马戏团小丑'),
    'cub': ('小狮子站在体形较大的母狮旁', '幼兽|幼崽|兽类幼崽'),
    'dandelion': ('几粒带小伞状绒毛的种子从蒲公英上飞离', '蒲公英'),
    'celsius': ('温度计液柱旁的单位为摄氏度', '摄氏度|摄氏温度'),
    'eightieth': ('八十个圆点里，最后一个用红色标出', '第八十的|第八十'),
    'thirtieth': ('三十个圆点里，最后一个用红色标出', '第三十的|第三十'),
    'fisherman': ('渔夫坐在小船上，用钓竿从水中钓鱼', '渔夫|渔民|捕鱼者'),
    'gram': ('秤上放着写有克数的小砝码', '克|一克|克重'),
    'grasshopper': ('蚱蜢的长后腿折成明显的角度', '蚱蜢|蚂蚱|蝗虫'),
    'ha': ('张口笑的人脸旁有两道短声波', '哈（感叹）|笑声感叹'),
    'handkerchief': ('一块折起一角、带缝边的小方手帕', '手帕|手绢'),
    'hole': ('箭头指向两层布之间缺掉的一块，能看见它后面的颜色', '洞|孔洞|破洞'),
    'hummingbird': ('蜂鸟悬停在花边，细长的喙伸向花朵', '蜂鸟'),
    'hunter': ('一个人在林地中循着动物的足迹观察前方', '猎人|打猎的人'),
    'king': ('国王坐在王座上，头戴王冠，手持权杖', '国王|君王|君主国王'),
    'queen': ('女王戴着王冠，披着礼服并拿着权杖', '女王|女性君主'),
    'prince': ('年轻的王子戴小王冠，身穿礼服', '王子|亲王'),
    'princess': ('年轻女性戴小王冠，身穿有宽裙摆的礼服', '公主，王妃|公主|王妃'),
    'lady': ('一位女士身穿带领的红衣站在画面中央', '女士|成年女士'),
    'ladybird': ('瓢虫的圆背是红色的，两侧有黑色斑点', '瓢虫|七星瓢虫'),
    'mermaid': ('人物的上身接着弯曲的鱼尾和尾鳍', '美人鱼|人鱼'),
    'meter': ('一根米尺上标出一米的整段长度', '米|米；仪表|一米'),
    'electric-meter': ('盒形电表显示数字，下方引出两根电线', '电表|电力仪表'),
    'model-student': ('学生完成练习，还在同班同学身旁示范做题', '模范学生|优秀学生模范'),
    'moo': ('牛的嘴边画出两道声音波纹', '牛叫|哞哞叫'),
    'mosquito': ('蚊子有一对狭长翅膀、细腿和向前伸出的口器', '蚊子|蚊虫'),
    'of': ('树的一片叶子由连线指回整棵树，表示所属关系', '（表示所属关系）…的'),
    'olympics': ('运动场上的火炬旁有领奖台和三枚奖牌', '奥运会|奥林匹克运动会'),
    'ox': ('有一对弯角的耕牛旁画着木犁', '耕牛|阉牛|役牛'),
    'poo': ('草地上有一小堆需要清理的宠物粪便', '粪便|排泄物|动物粪便'),
    'rex': ('霸王龙有很大的头、短小的前肢和强壮的后腿', '霸王龙|雷克斯暴龙'),
    'seashell': ('海滩上有一个带放射纹的扇形贝壳', '海贝壳|海贝|贝壳|贝壳外壳'),
    'shark': ('鲨鱼身体呈流线形，背部有高高的三角背鳍', '鲨鱼'),
    'smoke': ('点燃的香烟旁有烟气，图中用斜杠提示勿吸烟', '吸烟|抽烟'),
    'sparrow': ('一只圆身、短喙和褐色翅膀的麻雀站在细枝上', '麻雀'),
    'spiderweb': ('多根线从中心伸出，又被一圈圈的线连接', '蜘蛛网|蛛网|蛛丝结的网'),
    'squirrel': ('松鼠坐在枝头，身后有一条蓬松的大尾巴', '松鼠'),
    'superman': ('蓝色紧身衣和红披风的漫画英雄向上飞起', '超人（漫画角色）|超人'),
    'tadpole': ('水里的蝌蚪只有圆圆的身体和长尾巴', '蝌蚪'),
    'water-tank': ('一个有盖的大水箱装着水，旁边接有水管', '水箱|蓄水箱'),
    'tricycle': ('三轮车的一个前轮和两个后轮都画出来', '三轮车|三轮脚踏车'),
    'truly': ('人物说出来的内容经过核对，和看到的事物相符', '真正地|真实地|确确实实地'),
    'twenty-one': ('数字二十一下方有二十一个圆点', '二十一|二十一个'),
    'worm': ('一条没有足的软体蠕虫在泥地表面移动', '蠕虫|蠕形虫'),
    'zoo': ('动物园入口两侧可见划开的动物活动区', '动物园|野生动物园'),
}


def school_detail(kind):
    art = scenery('#e6eeea', '#d7e4d7', '#c3d6cb')

    def rect(x,y,w,h,color=WHITE,r=6):
        art.rect((x,y,x+w,y+h),color,INK,4,radius=r)

    def oval(x,y,rx,ry,color,edge=INK):
        art.ellipse((x-rx,y-ry,x+rx,y+ry),color,edge,3)

    def text(label,x,y,size,color=INK):
        font = ImageFont.load_default(size * SCALE)
        art.draw.text(art.box((x,y)),label,font=font,fill=color,anchor='mm')

    def person(x,y,scale,body,hairstyle=None):
        if hairstyle:
            oval(x,y-34*scale,34*scale,49*scale,hairstyle)
        oval(x,y-40*scale,28*scale,30*scale,TAN)
        rect(x-35*scale,y-6*scale,70*scale,72*scale,body,12)
        for a in (-8,8):
            oval(x+a*scale,y-44*scale,3*scale,3*scale,INK,None)
        art.line([(x-6*scale,y-25*scale),(x+6*scale,y-25*scale)],CORAL,3)

    def crown(x,y,s):
        points=[(-33,2),(-35,-27),(-16,-10),(0,-33),(17,-10),(34,-26),(31,2)]
        art.polygon([(x+a*s,y+b*s) for a,b in points],GOLD,INK,4)
        oval(x,y-10*s,5*s,5*s,CORAL)

    def fish(x,y,s,fill=BLUE):
        art.polygon([(x-39*s,y),(x-79*s,y-28*s),(x-79*s,y+27*s)],GOLD,INK,4)
        oval(x,y,58*s,31*s,fill)
        oval(x+35*s,y-7*s,5*s,5*s,INK,None)
        art.line([(x+20*s,y-15*s),(x+19*s,y+17*s)],TEAL,3)

    def elephant(x,y,s,color):
        oval(x,y,63*s,43*s,color)
        for a in (-34,25):
            art.line([(x+a*s,y+16*s),(x+a*s,y+57*s)],color,13*s)
        oval(x+50*s,y-22*s,32*s,32*s,color)
        oval(x+44*s,y-22*s,21*s,26*s,'#9eb8bf')
        trunk=curve([(x+72*s,y-15*s),(x+91*s,y+18*s),(x+60*s,y+45*s),(x+85*s,y+57*s)])
        art.line(trunk,color,15*s)
        oval(x+69*s,y-29*s,4*s,4*s,INK,None)

    if kind in {'actor','actress','clown','captain','team-captain','king','queen','prince','princess','lady',
                'model-student','superman','hunter','fisherman'}:
        if kind in {'actor','actress','clown'}:
            art.polygon([(55,69),(200,68),(158,161),(81,212),(55,212)],CORAL,INK,4)
            art.polygon([(425,69),(284,68),(326,161),(398,212),(425,212)],CORAL,INK,4)
            person(222,190,1.1,VIOLET if kind=='actress' else TEAL,'#564650' if kind=='actress' else None)
            if kind=='clown':
                oval(222,156,11,10,CORAL)
                for a in (-28,0,28):
                    oval(222+a,127,12,10,GOLD)
                art.line([(204,204),(222,190),(241,205),(222,218),(204,204)],GOLD,9)
            else:
                motif(art,'mask',316,213,.72)
        elif kind in {'king','queen','prince','princess','lady'}:
            if kind in {'king','queen'}:
                rect(146,94,186,182,'#bd8a85',20)
            adult=kind in {'king','queen','lady'}
            s=1.2 if adult else .98
            person(235,185,s,CORAL if kind=='lady' else VIOLET if kind in {'queen','princess'} else BLUE,
                   '#634e51' if kind in {'queen','princess','lady'} else None)
            if kind!='lady':
                crown(235,125 if adult else 135,s)
            if kind in {'king','queen'}:
                art.line([(327,165),(327,278)],GOLD,10)
                oval(327,159,13,13,CORAL)
            if kind in {'queen','princess','lady'}:
                art.polygon([(208,220),(264,220),(297,281),(176,281)],
                            CORAL if kind=='lady' else VIOLET,INK,4)
        elif kind=='captain':
            person(178,178,1.1,BLUE)
            rect(144,109,70,18,WHITE)
            art.line([(141,126),(218,126)],INK,7)
            oval(327,181,53,53,TAN)
            oval(327,181,36,36,'#e6eeea')
            for k in range(6):
                angle=k*pi/3
                art.line([(327,181),(327+48*cos(angle),181+48*sin(angle))],INK,6)
            oval(327,181,9,9,GOLD)
        elif kind=='team-captain':
            for x in (120,240,360):
                person(x,174,.96,BLUE)
            rect(263,184,16,25,GOLD)
            oval(240,267,27,27,WHITE)
            art.polygon([(221,267),(233,248),(253,250),(264,271),(245,284),(224,277)],TEAL,INK,3)
        elif kind=='model-student':
            person(117,189,.83,BLUE)
            person(353,189,.82,TEAL)
            rect(121,220,230,56,TAN)
            motif(art,'document',219,242,.77)
            star(art,123,102,22,GOLD)
        elif kind=='superman':
            art.polygon([(267,147),(366,199),(350,255),(265,209)],CORAL,INK,4)
            person(236,168,1.17,BLUE)
            art.line([(225,177),(196,137),(218,91)],BLUE,22)
            art.polygon([(216,180),(257,180),(266,194),(238,219),(208,194)],GOLD,CORAL,5)
            for y in (187,228,264):
                art.line([(125,y),(173,y-31)],TEAL,5)
        else:
            if kind=='hunter':
                motif(art,'forest',283,161,1.35)
                person(122,199,1.0,TEAL)
                for i in range(4):
                    x,y=197+i*33,279-i*16
                    for dx in (-6,6):
                        oval(x+dx,y,5,9,TAN)
            else:
                rect(58,201,364,72,'#9fcbd3')
                art.polygon([(85,197),(290,197),(252,240),(115,240)],TAN,INK,4)
                person(173,185,.75,TEAL)
                art.line([(190,200),(307,117),(348,122),(348,225)],INK,5)
                fish(347,240,.46)
    elif kind in {'elephant-calf','beaver','cub','carp','shark','seashell','sparrow','hummingbird','squirrel',
                  'ladybird','grasshopper','mosquito','moo','ox','mermaid','rex','worm','tadpole','spiderweb'}:
        if kind=='elephant-calf':
            elephant(145,173,1.17,BLUE)
            elephant(332,223,.73,'#829cab')
        elif kind in {'carp','shark','tadpole'}:
            rect(47,74,385,222,'#c2e0df')
            if kind=='carp':
                fish(235,180,1.45,'#d3a879')
                for y in (162,181,201):
                    for x in (196,214,231,249):
                        art.line(curve([(x,y-7),(x+12,y-2),(x+12,y+2),(x,y+7)]),TEAL,3)
                art.line([(293,194),(327,205),(339,204)],INK,4)
                art.line([(291,201),(313,219),(327,220)],INK,4)
            elif kind=='shark':
                fish(246,190,1.54,'#819fb1')
                art.polygon([(204,152),(235,87),(265,153)],BLUE,INK,4)
                art.polygon([(199,196),(233,255),(264,218)],BLUE,INK,4)
                for x in (258,267,276):
                    art.line([(x,178),(x-4,203)],INK,3)
            else:
                for x,y in ((159,135),(286,191),(205,237)):
                    oval(x,y,16,13,TEAL)
                    art.line(curve([(x-12,y),(x-31,y-34),(x-47,y+28),(x-60,y+5)]),TEAL,7)
                    oval(x+6,y-4,2,2,WHITE,None)
        elif kind in {'beaver','squirrel','cub','moo','ox'}:
            if kind=='cub':
                for x,y,s in ((160,167,1.23),(325,212,.77)):
                    for a in (-25,25):
                        oval(x+a*s,y-29*s,12*s,12*s,GOLD)
                    oval(x,y,37*s,33*s,TAN)
                    for a in (-14,14):
                        oval(x+a*s,y-8*s,4*s,4*s,INK,None)
                    oval(x,y+13*s,11*s,8*s,'#ead3a4')
            elif kind in {'moo','ox'}:
                oval(213,179,94,58,TAN)
                oval(310,144,38,30,'#966958')
                for a in (-23,23):
                    art.line([(310+a,132),(310+a*1.6,111),(310+a*1.8,94)],GOLD,8)
                oval(326,163,24,16,'#e5c3a4')
                oval(326,139,4,4,INK,None)
                for x in (163,187,245,269):
                    art.line([(x,202),(x,259)],TAN,14)
                if kind=='moo':
                    motif(art,'loud',386,139,.53)
                else:
                    art.line([(159,191),(70,193),(51,243),(126,243)],INK,6)
                    art.polygon([(51,243),(94,216),(128,243)],BLUE,INK,4)
            else:
                oval(202,197,76,53,'#a47864')
                oval(275,164,43,39,TAN)
                oval(254,135,13,14,'#976d5b')
                oval(291,156,5,5,INK)
                oval(313,178,10,8,INK)
                if kind=='beaver':
                    oval(118,235,49,19,'#876351')
                    for a in range(90,155,11):
                        art.line([(a,227),(a+9,242)],TAN,3)
                    rect(302,181,17,17,WHITE,2)
                    art.line([(309,182),(309,196)],INK,2)
                    art.line([(336,229),(378,246),(405,232)],TAN,11)
                else:
                    oval(135,140,48,91,'#a47864')
                    art.line(curve([(118,197),(92,177),(122,119),(156,109)]),TAN,7)
                    art.line([(91,251),(395,250)],TAN,10)
                    oval(319,213,15,15,GOLD)
        elif kind in {'sparrow','hummingbird'}:
            body='#aa8264' if kind=='sparrow' else TEAL
            oval(218,178,66,39,body)
            oval(271,151,28,26,body)
            art.polygon([(293,147),(319 if kind=='sparrow' else 380,155),(293,163)],GOLD,INK,3)
            oval(279,145,4,4,INK)
            oval(206,179,37,17,'#cfb192' if kind=='sparrow' else BLUE)
            art.polygon([(166,172),(114,192),(161,205)],body,INK,4)
            if kind=='sparrow':
                for x in (207,242):
                    art.line([(x,211),(x-4,234),(x+14,235)],INK,4)
                art.line([(108,238),(385,239)],TAN,9)
            else:
                art.line([(208,158),(174,83),(134,132),(200,167)],INK,4)
                motif(art,'flower',391,201,.54)
        elif kind in {'ladybird','grasshopper','mosquito'}:
            if kind=='ladybird':
                oval(239,190,65,79,CORAL)
                oval(240,112,28,22,INK)
                art.line([(240,127),(240,267)],INK,4)
                for a,b in ((211,151),(204,186),(216,222),(270,151),(277,186),(265,222),(240,239)):
                    oval(a,b,9,10,INK)
            else:
                oval(240,177,86 if kind=='grasshopper' else 52,25,GREEN if kind=='grasshopper' else TAN)
                oval(300,163,23,21,GREEN if kind=='grasshopper' else TAN)
                if kind=='grasshopper':
                    art.line([(250,181),(190,137),(168,234),(133,247)],TEAL,13)
                    art.line([(300,155),(317,117),(343,104)],INK,4)
                else:
                    for a in (205,262):
                        oval(a,131,36,18,'#b8d9da')
                    art.line([(313,166),(364,193)],INK,4)
                for a in (210,240,272):
                    for b in (-1,1):
                        art.line([(a,181),(a+(a-238)*.42,201+b*26),(a+15,236+b*23)],INK,4)
        elif kind=='seashell':
            points=curve([(240,248),(137,220),(96,101),(154,123),(196,79),(283,79),(328,123),
                          (381,104),(344,232),(240,248)])
            art.polygon(points,'#e7b9aa',INK,4)
            for a,b in ((145,150),(174,116),(217,105),(264,105),(307,116),(338,151)):
                art.line([(240,236),(a,b)],CORAL,5)
        elif kind=='spiderweb':
            for a in range(8):
                theta=a*pi/4
                art.line([(240,178),(240+127*cos(theta),178+127*sin(theta))],INK,4)
            for r in (32,59,86,110):
                shape=[(240+r*cos(a*pi/4),178+r*sin(a*pi/4)) for a in range(9)]
                art.line(shape,TEAL,4)
        elif kind=='worm':
            route=curve([(94,237),(147,139),(206,267),(267,184),(314,111),(357,226),(396,149)])
            art.line(route,INK,38)
            art.line(route,'#d99c95',31)
            for i in range(2,len(route)-2,4):
                x,y=route[i]
                art.ellipse((x-4,y-10,x+4,y+10), '#b87976')
        elif kind=='rex':
            art.polygon([(83,235),(187,183),(214,141),(274,125),(302,85),(386,109),(389,148),
                         (335,155),(305,177),(266,194),(245,241),(257,272),(215,273),(207,246),
                         (214,215),(177,219)],GREEN,INK,4)
            art.line([(285,177),(299,202),(318,201)],TEAL,9)
            oval(367,118,6,6,INK)
            for x in (345,360,373):
                art.polygon([(x,145),(x+7,145),(x+3,155)],WHITE,INK,2)
        else:
            person(235,147,1,VIOLET,'#7b585d')
            tail=curve([(220,195),(358,170),(363,257),(253,270)])
            art.line(tail,TEAL,39)
            art.polygon([(260,270),(221,230),(208,274),(224,308)],BLUE,INK,4)
    elif kind in {'beautiful','blackberry','dandelion','bubble','handkerchief','hole','zoo','apartment','water-tank','smoke','poo'}:
        if kind=='beautiful':
            rect(48,66,384,220,'#ead1b6',11)
            oval(285,151,42,42,CORAL)
            art.polygon([(51,217),(170,118),(236,206),(294,177),(428,220)],VIOLET,INK,4)
            rect(55,219,370,62,'#76a7ba')
            for x in (103,164):
                motif(art,'flower',x,235,.54)
        elif kind=='blackberry':
            for y,total in ((115,3),(145,4),(180,5),(217,4),(249,2)):
                for i in range(total):
                    x=240+(i-(total-1)/2)*32
                    oval(x,y,18,18,'#63517b')
                    oval(x-5,y-5,4,3,'#9d83ad',None)
            motif(art,'leaf',309,97,.66)
        elif kind=='dandelion':
            art.line([(189,257),(183,155)],TEAL,7)
            for a in range(17):
                theta=a*pi*2/17
                x,y=185+53*cos(theta),145+53*sin(theta)
                art.line([(185,145),(x,y)],TEAL,3)
                oval(x,y,6,6,WHITE)
            for x,y in ((279,121),(326,96),(360,125)):
                art.line([(x,y),(x-11,y+34)],TEAL,3)
                art.line([(x-9,y+2),(x,y),(x+12,y+6)],TEAL,3)
                oval(x,y,5,5,WHITE)
        elif kind=='bubble':
            for x,y,r in ((164,215,47),(261,155,56),(344,106,24),(353,225,30)):
                oval(x,y,r,r,'#c6dedb','#7baac0')
                art.ellipse((x-r*.67,y-r*.7,x-r*.13,y-r*.35),WHITE)
                art.line(curve([(x-r*.77,y+4),(x-r*.51,y+r*.55),(x+r*.39,y+r*.62),(x+r*.69,y+17)]),VIOLET,4)
        elif kind in {'handkerchief','hole'}:
            rect(119,88,242,188,'#a6c7c3',8)
            art.rect((138,106,342,259),None,TEAL,4,radius=5)
            if kind=='hole':
                art.polygon([(186,165),(232,140),(273,147),(299,178),(263,211),(225,223),(193,200)],
                            '#e6eeea',INK,4)
                arrow(art,(361,119),(283,155),CORAL,6)
            else:
                art.polygon([(277,89),(359,166),(278,167)],WHITE,INK,4)
        elif kind=='apartment':
            rect(104,74,271,213,TAN,7)
            for row in range(3):
                for col in range(3):
                    x,y=126+80*col,95+61*row
                    rect(x,y,57,43,GOLD if (row,col)==(1,1) else BLUE)
                    art.line([(x+29,y+3),(x+29,y+39)],INK,3)
        elif kind=='zoo':
            rect(65,106,348,166,'#b8d2b5')
            elephant(147,197,.61,BLUE)
            oval(329,201,38,33,TAN)
            for a in (-22,22):
                oval(329+a,177,12,13,GOLD)
            for x in range(78,407,39):
                art.line([(x,222),(x,278)],TEAL,5)
            art.line([(77,241),(403,241)],TEAL,6)
            art.line([(239,117),(239,234)],TEAL,6)
        elif kind=='water-tank':
            rect(103,90,231,179,'#bddcda',15)
            rect(114,161,209,97,BLUE,8)
            rect(121,65,195,29,TEAL,7)
            art.line([(335,218),(380,218),(380,247)],INK,11)
        elif kind=='poo':
            art.polygon(curve([(138,251),(128,218),(148,206),(179,204),(181,176),(217,171),(225,166),
                               (219,138),(267,122),(286,157),(331,165),(324,201),(331,205),
                               (368,208),(361,240),(338,251)]),'#9c7457',INK,4)
        else:
            rect(129,169,166,23,WHITE,6)
            rect(251,169,50,23,TAN,5)
            art.line(curve([(127,165),(101,133),(151,115),(115,78)]),'#819698',5)
            oval(233,177,108,108,None,CORAL)
            art.line([(161,252),(305,99)],CORAL,10)
    elif kind in {'cent','celsius','gram','meter','electric-meter','eightieth','thirtieth','twenty-one',
                  'ha','of','olympics','tricycle','truly','california'}:
        rect(54,72,372,222)
        if kind=='cent':
            oval(240,181,95,95,'#cfaa77')
            oval(240,181,80,80,'#e5c58d')
            number_label(art,1,200,151,1.6)
            art.line(curve([(277,168),(248,147),(227,197),(271,197)]),INK,7)
            art.line([(267,151),(250,208)],INK,5)
        elif kind in {'celsius','gram','meter','electric-meter'}:
            if kind=='celsius':
                rect(120,109,30,113,WHITE)
                oval(135,226,22,22,WHITE)
                oval(135,225,12,12,CORAL)
                art.line([(135,218),(135,150)],CORAL,8)
                text('25 °C',281,176,61)
            elif kind=='gram':
                rect(142,225,195,43,BLUE)
                rect(192,132,100,95,TAN)
                oval(243,131,22,12,GOLD)
                text('1 g',243,178,40)
            elif kind=='meter':
                rect(84,123,312,59,TAN)
                for i in range(21):
                    x=97+i*14
                    art.line([(x,125),(x,151 if i%5==0 else 138)],INK,3)
                art.line([(97,194),(97,216),(377,216),(377,194)],CORAL,5)
                text('1 m',238,247,37)
            else:
                rect(138,101,204,147,BLUE)
                rect(165,134,151,61,'#d4ebe0')
                text('1286',239,163,43)
                for x in (202,274):
                    art.line([(x,247),(x,273)],INK,8)
        elif kind in {'eightieth','thirtieth','twenty-one'}:
            count={'eightieth':80,'thirtieth':30,'twenty-one':21}[kind]
            number_label(art,count,208,95,1.55)
            columns=10 if count!=21 else 7
            for i in range(count):
                row,col=divmod(i,columns)
                x,y=240+(col-(columns-1)/2)*26,162+row*(15 if count==80 else 28)
                oval(x,y,5,5,CORAL if count!=21 and i==count-1 else BLUE)
        elif kind=='olympics':
            motif(art,'flame',237,111,.61)
            art.line([(237,137),(237,194)],INK,12)
            for x,h,fill in ((110,53,BLUE),(201,84,GOLD),(292,39,TAN)):
                rect(x,262-h,77,h,fill,3)
                oval(x+37,248-h,14,14,fill)
        elif kind=='tricycle':
            for x,y,r in ((154,211,39),(305,208,43),(265,237,35)):
                oval(x,y,r,r,'#9cbfc0')
                oval(x,y,r-11,r-11,WHITE)
                oval(x,y,5,5,INK)
            art.line([(153,211),(229,155),(304,210),(154,211)],CORAL,11)
            art.line([(155,208),(146,125),(169,125)],INK,8)
            rect(204,139,51,14,TEAL,4)
        elif kind=='california':
            x1,y1,x2,y2=68,87,411,277
            rect(x1,y1,x2-x1,y2-y1,'#badade')
            art.polygon([(126,90),(404,90),(404,272),(362,262),(291,247),
                         (237,213),(203,186),(156,140)],'#a5baa5',TEAL,3)
            points=[(126,104),(307,104),(307,141),(372,235),(362,257),
                    (283,248),(238,211),(207,190),(167,149)]
            art.polygon(points,GOLD,INK,4)
            oval(350,248,7,7,CORAL)
        elif kind=='of':
            motif(art,'tree',162,178,1.17)
            motif(art,'leaf',333,174,.82)
            arrow(art,(287,181),(221,170),TEAL,6)
        elif kind=='ha':
            person(182,189,1.32,TEAL)
            oval(182,160,16,11,CORAL)
            motif(art,'loud',333,166,.95)
        else:
            motif(art,'speech',148,173,1.01)
            motif(art,'eye',329,158,.69)
            motif(art,'check',329,222,.47)
            arrow(art,(210,182),(272,182),TEAL,6)
    else:
        raise ValueError(kind)
    return art.frame()
