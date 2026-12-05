"""Illustrations of the body, weather, and common natural phenomena."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, cloud, curve, scenery, star


OBSERVATION_SCENES = {
    'body': ('全身像从头、躯干到手脚都画在同一轮廓内', '身体|身体的|躯体|身躯|整个人体'),
    'organ': ('人体轮廓里面标出了不同的内脏器官', '器官|人体器官|体内器官'),
    'blood': ('一滴血旁画出放大后的红细胞', '血液|血|血的|流动的血液'),
    'vessel': ('一根血管内有成排运动的红细胞', '血管|血管的|体内血管'),
    'capillary': ('较粗的血管末端逐渐分成很细密的小血管', '毛细血管|微细血管|末梢毛细管'),
    'pulse': ('心形下方的折线表示脉搏跳动', '脉搏|脉跳|脉搏跳动|跳动的脉搏'),
    'joint': ('两段骨头在一个可以改变角度的位置相接', '关节|骨关节|骨骼关节'),
    'cartilage': ('关节的两块骨头之间有一层较软的组织', '软骨|关节软骨|软骨组织'),
    'fracture': ('骨头中间有一道明显的断裂，两部分错开', '骨折；破裂|骨折|骨折的|折断的骨头'),
    'bony': ('一组骨头的形状和突起用浅色突出', '多骨的|骨多的|骨骼突出的'),
    'rib': ('胸部两边的一组弯骨形成肋骨架', '肋骨|肋条|胸部的肋骨'),
    'shin': ('膝盖到脚踝间小腿前面的长骨用颜色标出', '胫骨|腿部胫骨|小腿前面的骨头'),
    'spinal': ('一节一节的骨头沿着背部中线排列', '脊柱的|脊柱|脊椎|脊柱骨'),
    'book-spine': ('箭头指向一排书侧面厚实的装订处', '书脊|书背|书的装订脊'),
    'fingertip': ('箭头指向伸出手指的最前端', '指尖|手指尖|指头前端'),
    'skin': ('放大的皮肤剖面里有表层和毛发', '皮肤的|皮肤层|表皮|皮下的'),
    'scalp': ('头部有头发的区域旁画着箭头，指向发根所在的皮肤', '头皮|头部皮肤|长头发的皮肤'),
    'facial': ('脸部轮廓内标有眼睛、鼻子与嘴的位置', '面部的|脸部的|脸上的'),
    'pigtail': ('头发被编成三股相互交错的辫子', '辫子|发辫|梳成辫子|编好的辫子'),
    'cornea': ('箭头指向眼球前面透明的拱形薄层', '角膜|眼角膜|角膜的'),
    'muscular': ('举起的手臂上，屈肘时明显鼓起肌肉', '肌肉发达的|肌肉的|有发达肌肉的|肌肉结实的'),
    'cramp': ('腿部肌肉附近出现突发疼痛的折线标记', '抽筋|肌肉痉挛|痉挛|肌肉抽筋'),
    'brain': ('大脑轮廓由多道弯曲的褶皱构成', '大脑的|大脑|脑的|脑部|脑组织'),
    'cerebellum': ('脑部示意图后方较小的部分用箭头标出来', '小脑|小脑的|小脑组织'),
    'neuron': ('神经元有许多分枝，从中央伸出一根较长的神经纤维', '神经元|神经细胞|单个神经细胞'),
    'neural': ('沿人体轮廓画出从脊柱通向手脚的神经网络', '神经的|神经系统的|神经组织的|神经系统'),
    'kidney': ('腰两边各有一个豆形肾脏，中间有细管连接', '肾脏|肾|肾脏的'),
    'liver': ('右上腹位置的深红色器官分成明显的两叶', '肝脏|肝|肝脏的'),
    'spleen': ('一枚扁长的脾脏旁用箭头标出其位置', '脾脏|脾|脾脏的'),
    'bowel': ('腹部示意图里，大肠绕在盘曲的小肠外面', '肠|肠道|肠的|肠管|肠脏'),
    'swallow': ('箭头跟着小口食物，从嘴进入咽部再向下移动', '吞咽|咽下|吞下|吞食|在咽喉吞下'),
    'air': ('气流穿过空处，吹起薄片和纸带', '空气|空气中的气体|新鲜空气'),
    'airborne': ('许多小颗粒随气流在空中飘移', '空气传播的|通过空气传播的|随空气传播的|在空中传播的'),
    'sky': ('地面和远山上方展开一片有云的天空', '天空|天幕|天际|天空的'),
    'weather': ('几种不同的天气现象并排出现，包括晴天、雨天和有云的天空', '天气|天气状况|气象状况|一种天气'),
    'climate': ('连续数年的降雨量和温度变化画成趋势图', '气候|气候的|长时期的天气状况|与气候有关的'),
    'barometer': ('气压计有圆形表盘和指向刻度的指针', '气压计|气压表|大气压力计'),
    'cool': ('浅蓝色的气流与略低的温度计液柱表示天气凉爽', '凉爽的|凉快的|微凉的|使变凉爽|清凉的'),
    'warm': ('温暖的日照旁有指向中间刻度的温度计', '温暖的|温暖|暖和的|温暖感|暖意'),
    'heat': ('靠近热源的位置，温度计里的红液柱升高', '热|热量|热的作用|受热|热度'),
    'very-hot': ('日晒下的温度很高，温度计的液柱达到了顶端', '酷热的|非常热的|酷热|炎热得难受|热得受不了'),
    'dew': ('叶片和草尖上沾着清晨凝成的小水珠', '露水|露珠|晨露|清晨的露'),
    'raindrop': ('一颗雨滴从较高的云朵下落', '雨滴|雨水滴|一滴雨'),
    'heavy-rain': ('乌云下面密集的雨线一齐落下', '倾盆大雨|暴雨|大雨|大雨倾盆|暴雨天'),
    'shower': ('短时间的一阵雨从一小片云下落下', '阵雨|短时间的阵雨|一阵雨'),
    'hurricane': ('从上方看，云带围绕风暴中心快速旋转', '飓风|强飓风|台风|热带气旋'),
    'whirlwind': ('近地面的旋风把落叶卷到空中', '旋风|风涡|打旋的风|小旋风'),
    'tide': ('同一海岸上有高、低两处不同的潮水标记', '潮汐|潮水涨落|潮汐的|潮水运动'),
    'ebb': ('海水退下后，先前被遮住的岸边露了出来', '退潮|潮退|潮水退去|潮落'),
    'mud': ('有水的泥地留下两枚深浅不同的脚印', '泥|泥浆|泥泞的|泥泞|沾着泥巴的'),
    'furnace': ('炉膛内的火焰烧到发亮，从炉口可以看见', '熔炉|炉膛|高温熔炉|冶炼炉'),
    'constellation': ('夜空中的星点用线连成一组固定形状', '星座|一组星座|星座图形'),
    'galaxy': ('星星密集的旋臂围着中央较亮的一团星光', '星系|银河系|螺旋星系|银河'),
    'cosmos': ('广阔的深色天幕里有许多星体、星系和星光', '宇宙的|宇宙|宇宙空间|宇宙范围'),
    'meteorite': ('一块带灼痕的石头已经掉到地面的小凹坑里', '陨石|落地的陨石|从天上掉下来的石头'),
    'meteor': ('一粒发亮的天体划过夜空，身后有短暂的亮线', '流星|划过夜空的流星|流星体'),
    'star': ('一颗像太阳一样自行发光的恒星被高光标出', '发光的恒星|一颗恒星'),
    'tail': ('箭头指向动物身体后面向外伸出的尾巴', '尾巴|动物尾巴|尾部的尾巴'),
    'antler': ('左右两枝鹿角都有长出的分叉', '鹿角|分叉的鹿角'),
    'horn': ('动物头顶有两只坚硬的弯角', '动物的角|牛角|兽角|头上的角'),
    'antenna': ('昆虫头部有一对向外张开的触角', '触角|触须|昆虫触角'),
    'exoskeleton': ('箭头指向昆虫身体外面由几节组成的硬壳', '外骨骼|硬质外骨骼'),
    'invertebrate': ('两只没有脊柱的动物作为示例，包括水母和蜗牛', '无脊椎动物|无脊椎的动物'),
    'vertebrate': ('动物背部用连接点标出内部的脊柱', '脊椎动物|有脊椎的动物'),
    'hoof': ('箭头指向腿最下面一块坚硬的蹄', '蹄|蹄子|马蹄|动物的蹄子'),
}


def observation(kind):
    art=scenery('#e7efed','#d7e6dc','#c3d9ce')

    def panel(x,y,w,h,color=WHITE):
        art.rect((x,y,x+w,y+h),color,INK,4,radius=10)

    def disk(x,y,r,color,edge=INK):
        art.ellipse((x-r,y-r,x+r,y+r),color,edge,3)

    def line(coords,color=INK,width=5):
        art.line(coords,color,width)

    def drop(x,y,size=1,color=BLUE):
        points=curve([(x,y-32*size),(x-18*size,y-9*size),(x-36*size,y+22*size),(x,y+28*size),
                      (x+32*size,y+21*size),(x+18*size,y-9*size),(x,y-32*size)])
        art.polygon(points,color,INK,3)

    def torso(x,y,scale=1):
        s=scale
        disk(x,y-79*s,31*s,TAN)
        panel(x-47*s,y-41*s,94*s,118*s,'#b6d4cf')
        for d in (-1,1):
            line([(x+d*43*s,y-24*s),(x+d*86*s,y+45*s)],TAN,13)
            line([(x+d*25*s,y+74*s),(x+d*32*s,y+132*s)],TAN,18)

    def thermo(x,y,temp):
        panel(x-14,y-72,28,133,WHITE)
        disk(x,y+56,24,WHITE)
        disk(x,y+55,13,CORAL)
        line([(x,y+54),(x,y-temp)],CORAL,7)
        for b in (-48,-24,0,24):
            line([(x+8,y+b),(x+15,y+b)],INK,3)

    def bone(x,y,length):
        for a in (x,x+length):
            disk(a,y,19,TAN)
        line([(x,y),(x+length,y)],TAN,25)
        line([(x+10,y+9),(x+length-7,y+9)],'#b0917d',4)

    if kind in {'body','organ','neural','spinal','cramp','shin'}:
        panel(64,54,351,248)
        torso(239,161,.84)
        if kind in {'organ','neural','spinal'}:
            if kind=='organ':
                motif(art,'heart',238,149,.39)
                art.ellipse((203,163,234,193),CORAL,INK,3)
                art.ellipse((238,176,274,205),GOLD,INK,3)
            else:
                for y in (127,146,165,184,203):
                    disk(239,y,7,CORAL)
                if kind=='neural':
                    for side in (-1,1):
                        line([(239,155),(239+side*42,158),(239+side*68,196)],GOLD,5)
                        line([(239,193),(239+side*23,214),(239+side*31,266)],GOLD,5)
                else:
                    arrow(art,(354,165),(249,168),TEAL,7)
        else:
            if kind in {'cramp','shin'}:
                line([(260,224),(266,264)],CORAL,8)
                if kind=='cramp':
                    line([(288,216),(277,231),(294,241),(281,253)],GOLD,6)
                arrow(art,(371,245),(277,244),TEAL,6)
    elif kind in {'blood','vessel','capillary','pulse','joint','cartilage','fracture','bony','rib'}:
        panel(59,78,365,212)
        if kind in {'blood','vessel','capillary','pulse'}:
            if kind=='blood':
                drop(149,179,1.55,CORAL)
                for x,y in ((273,132),(336,171),(290,221)):
                    art.ellipse((x-22,y-12,x+22,y+12),CORAL,INK,3)
                    art.ellipse((x-10,y-5,x+10,y+5),'#e5a28e')
            elif kind=='pulse':
                line([(91,204),(133,204),(172,179),(195,220),
                      (226,141),(250,229),(275,184),(296,204),(390,204)],CORAL,6)
                motif(art,'heart',238,124,.54)
            elif kind=='capillary':
                line([(94,167),(159,170),(201,193)],CORAL,12)
                for y in (120,152,191,225,253):
                    line([(199,192),(263,y),(349,y)],CORAL,4)
            else:
                panel(93,133,292,107,'#edb0a4')
                for x,y in ((126,156),(179,185),(231,159),(276,199),(341,169)):
                    art.ellipse((x-13,y-8,x+13,y+8),CORAL,INK,2)
                arrow(art,(120,222),(354,222),TEAL,6)
        elif kind=='rib':
            line([(240,106),(240,249)],INK,7)
            for d in (-1,1):
                for y,w in ((121,62),(145,79),(172,86),(199,74),(229,55)):
                    line(curve([(240,y),(240+d*w,y-49),(240+d*w,y+25),(240,y+10)]),TAN,10)
        elif kind=='bony':
            bone(125,132,179)
            bone(171,211,173)
        elif kind=='fracture':
            bone(101,181,118)
            bone(266,213,107)
            line([(235,153),(222,175),(248,194),(230,217)],CORAL,6)
        else:
            bone(104,178,115)
            bone(262,185,115)
            disk(241,183,19,BLUE)
            if kind=='cartilage':
                line([(228,146),(234,214)],CORAL,7)
                arrow(art,(270,119),(234,145),TEAL,6)
            else:
                arrow(art,(246,118),(241,158),TEAL,6)
    elif kind in {'book-spine','fingertip','skin','scalp','facial','pigtail','cornea','muscular'}:
        panel(57,74,366,220)
        if kind=='book-spine':
            for x,color,height in ((116,TEAL,115),(169,BLUE,122),(225,CORAL,101),(281,GOLD,111)):
                panel(x,239-height,48,height,color)
                line([(x+9,199),(x+39,199)],WHITE,3)
            arrow(art,(358,117),(288,141),CORAL,6)
        elif kind=='fingertip':
            line([(125,219),(175,182),(285,168),(344,168)],TAN,24)
            line([(178,184),(227,219),(279,223)],TAN,17)
            disk(343,169,15,CORAL)
            arrow(art,(371,118),(348,153),TEAL,6)
        elif kind in {'skin','scalp'}:
            panel(109,148,263,97,'#d69e84')
            art.rect((111,150,369,174),'#efc4a4',INK,3,radius=8)
            for x,y in ((165,104),(236,132),(302,110)):
                line(curve([(x-12,y),(x+14,135),(x-14,188),(x+12,221)]),INK,6)
            if kind=='scalp':
                arrow(art,(397,105),(314,151),TEAL,7)
        elif kind=='cornea':
            art.ellipse((137,117,337,255),'#cfdfdc',INK,4)
            disk(192,186,30,BLUE)
            disk(172,186,16,INK)
            line(curve([(159,125),(112,148),(109,226),(158,246)]),CORAL,7)
            arrow(art,(92,113),(130,151),TEAL,6)
        elif kind=='muscular':
            line([(126,214),(207,189),(241,143),(302,126)],TAN,50)
            art.ellipse((148,165,253,222),TAN,INK,4)
            line(curve([(158,213),(182,177),(219,177),(242,208)]),CORAL,7)
        elif kind=='pigtail':
            for i in range(6):
                a=218+(i%2)*47
                art.ellipse((a-16,94+i*24,a+37,142+i*24),'#8d6d5b',INK,4)
            line([(228,237),(273,237)],GOLD,7)
        else:
            art.ellipse((150,93,329,267),TAN,INK,4)
            for x in (197,283):
                disk(x,154,7,INK)
            line([(244,165),(232,190),(246,193)],INK,4)
            line(curve([(199,215),(220,250),(260,250),(281,215)]),CORAL,5)
    elif kind in {'brain','cerebellum','neuron','kidney','liver','spleen','bowel','swallow'}:
        panel(59,75,364,217)
        if kind in {'brain','cerebellum'}:
            for x,y,r in ((170,163,43),(214,140,47),(262,143,49),(305,166,38),(240,197,44)):
                disk(x,y,r,'#d6aab4')
            for x,y in ((173,147),(211,181),(242,133),(281,179)):
                line(curve([(x-15,y),(x-5,y-30),(x+6,y+32),(x+21,y+4)]),'#9f718c',5)
            if kind=='cerebellum':
                disk(298,206,28,VIOLET)
                arrow(art,(386,241),(318,218),TEAL,7)
        elif kind=='neuron':
            disk(159,181,36,VIOLET)
            for a,b in ((83,113),(128,94),(168,105),(85,233),(155,256)):
                line([(159,181),(a,b)],TEAL,6)
                line([(a,b),(a-15,b-18)],TEAL,4)
            line(curve([(193,177),(213,196),(275,187),(326,156)]),BLUE,8)
            for y in (131,156,183):
                line([(325,156),(375,y)],TEAL,5)
        elif kind=='kidney':
            for x in (164,313):
                art.ellipse((x-41,122,x+40,242),CORAL,INK,4)
                disk(x+(29 if x<240 else -29),179,16,'#b9d6c9')
                line([(x+(29 if x<240 else -29),184),(239,226),(239,252)],GOLD,6)
        elif kind in {'liver','spleen'}:
            if kind=='liver':
                art.polygon(curve([(110,176),(114,112),(260,111),(365,159),
                                   (369,231),(242,256),(159,224),(123,211),(120,188),(110,176)]),
                            '#a76662',INK,4)
                line([(243,126),(217,186),(226,236)],'#743f48',7)
            else:
                art.polygon(curve([(159,143),(188,85),(311,122),(315,157),
                                   (323,214),(240,261),(191,245),(154,220),(148,179),(159,143)]),
                            VIOLET,INK,4)
        elif kind=='bowel':
            line([(148,237),(137,164),(154,125),(320,125),(337,173),(324,235),(246,246)],TAN,22)
            line(curve([(185,156),(328,134),(176,229),(294,220)]),CORAL,15)
        else:
            disk(159,145,41,TAN)
            line([(185,159),(222,163),(240,191),(241,252)],TEAL,14)
            arrow(art,(250,152),(260,222),CORAL,7)
            disk(241,205,10,GOLD)
    elif kind in {'air','airborne','sky','weather','climate','barometer','cool','warm','heat','very-hot'}:
        if kind in {'air','airborne'}:
            for x,y in ((103,140),(164,210),(216,120),(294,221),(360,144)):
                arrow(art,(x-24,y),(x+31,y-9),TEAL,5)
                if kind=='airborne':
                    disk(x+8,y-23,5,CORAL,None)
                else:
                    art.polygon([(x+18,y+27),(x+41,y+17),(x+48,y+43)],GOLD,INK,2)
        elif kind=='barometer':
            disk(239,178,108,WHITE)
            for i in range(13):
                a=(i+2)*pi/12
                line([(239+79*cos(a),178-79*sin(a)),(239+91*cos(a),178-91*sin(a))],INK,3)
            line([(239,178),(291,116)],CORAL,7)
            disk(239,178,9,INK)
        elif kind in {'cool','warm','heat','very-hot'}:
            panel(75,79,329,210)
            thermo(239,186,{'cool':-11,'warm':24,'heat':44,'very-hot':64}[kind])
            motif(art,'wind' if kind=='cool' else 'sun',129,166,.73)
        elif kind=='weather':
            for x,name in ((110,'sun'),(240,'cloud'),(369,'rain')):
                panel(x-48,124,96,111,'#bfdad7')
                motif(art,name,x,175,.63)
        elif kind=='climate':
            panel(65,82,351,209)
            for i in range(8):
                x=109+i*38
                h=(42,61,80,53,110,92,120,99)[i]
                panel(x,245-h,20,h,BLUE)
            line([(106,177),(156,161),(216,168),(265,142),(315,157),(377,131)],CORAL,6)
        else:
            cloud(art,132,129,.85)
            cloud(art,318,104,.95)
            art.polygon([(63,277),(145,208),(226,263),(311,206),(427,278)],GREEN,INK,4)
    elif kind in {'dew','raindrop','heavy-rain','shower','hurricane','whirlwind','tide','ebb','mud','furnace'}:
        if kind in {'dew','raindrop','heavy-rain','shower'}:
            if kind=='dew':
                line(curve([(80,261),(151,231),(201,161),(260,111)]),TEAL,10)
                for x,y in ((174,188),(243,164),(298,206)):
                    art.polygon([(x-61,y+13),(x,y-15),(x+64,y+8),(x+11,y+27)],GREEN,INK,3)
                    drop(x,y-9,.54)
            else:
                cloud(art,231,115,1.32)
                if kind=='raindrop':
                    drop(240,216,1.22)
                else:
                    for x in range(104,375,27 if kind=='heavy-rain' else 67):
                        line([(x,171),(x-20,229)],BLUE,5)
                    if kind=='heavy-rain':
                        line([(308,122),(275,159),(308,155),(289,193)],GOLD,6)
        elif kind in {'hurricane','whirlwind'}:
            for offset in (0,pi,pi/2):
                turns=[]
                for i in range(90):
                    a=offset+i*.064
                    r=12+i*1.12
                    turns.append((240+r*cos(a),182+.75*r*sin(a)))
                line(turns, BLUE if kind=='hurricane' else TAN,9)
            if kind=='whirlwind':
                for x,y in ((129,175),(346,116),(364,242)):
                    art.polygon([(x,y),(x+29,y-21),(x+21,y+14)],GREEN,INK,3)
        elif kind in {'tide','ebb'}:
            panel(55,83,370,190)
            art.polygon([(68,252),(68,208),(187,202),(280,150),(411,105),(411,263)],TAN,INK,4)
            art.polygon([(68,222),(224,222),(278,241),(278,260),(67,260)],BLUE,INK,3)
            line([(75,174),(262,174)],TEAL,5)
            line([(75,215),(234,215)],BLUE,5)
            if kind=='ebb':
                arrow(art,(289,170),(218,215),CORAL,6)
            else:
                arrow(art,(299,218),(299,170),CORAL,6)
        elif kind=='mud':
            art.ellipse((74,132,408,269),'#ae8b6c',INK,4)
            for x,y in ((174,170),(288,214)):
                art.ellipse((x-38,y-17,x+39,y+14),'#846856',INK,3)
                for d in (-21,-8,6,19):
                    line([(x+d,y-9),(x+d,y+8)],TAN,3)
        else:
            panel(115,91,249,184,'#9faead')
            panel(150,135,180,117,INK)
            motif(art,'flame',239,193,1.02)
    elif kind in {'constellation','galaxy','cosmos','meteorite','meteor','star'}:
        panel(56,70,367,222,'#293b56')
        if kind=='constellation':
            coords=[(112,223),(156,175),(214,202),(259,155),(318,126),(363,155)]
            line(coords,'#a9c5cb',4)
            for x,y in coords:
                star(art,x,y,13,GOLD)
        elif kind in {'galaxy','cosmos'}:
            for offset in (0,pi):
                points=[]
                for i in range(139):
                    a=i*.063+offset
                    r=11+i*.72
                    points.append((238+r*cos(a),178+.63*r*sin(a)))
                line(points,'#9fbbcd',6)
            disk(239,178,14,GOLD)
            if kind=='cosmos':
                for x,y,size in ((117,129,15),(367,212,17),(345,99,8),(129,243,7)):
                    star(art,x,y,size,GOLD)
                disk(320,151,15,BLUE)
        elif kind=='star':
            star(art,240,181,68,GOLD)
            for x,y in ((129,116),(352,127),(344,249),(137,244)):
                star(art,x,y,9,WHITE)
        elif kind=='meteor':
            arrow(art,(118,103),(343,229),GOLD,12)
            line([(133,108),(309,216)],CORAL,6)
            disk(345,231,15,GOLD)
        else:
            art.ellipse((105,209,374,268),TAN,INK,4)
            art.polygon([(176,227),(204,155),(262,146),(312,200),(282,237)],'#89989e',INK,4)
            line([(201,161),(223,213),(263,151)],'#5e7178',6)
    elif kind in {'tail','antler','horn','antenna','exoskeleton','invertebrate','vertebrate','hoof'}:
        panel(57,77,365,215)
        if kind in {'tail','vertebrate','hoof'}:
            art.ellipse((122,135,318,224),TAN,INK,4)
            disk(332,141,36,TAN)
            for x in (158,189,269,300):
                line([(x,188),(x,255)],TAN,11)
            line(curve([(133,170),(93,176),(80,120),(101,115)]),CORAL if kind=='tail' else TAN,7)
            if kind=='tail':
                arrow(art,(70,103),(99,138),TEAL,5)
            elif kind=='hoof':
                panel(283,243,34,17,BLUE)
                arrow(art,(384,221),(317,245),CORAL,6)
            else:
                for x in range(139,308,19):
                    disk(x,158,6,CORAL)
        elif kind in {'antler','horn'}:
            disk(240,205,47,TAN)
            for d in (-1,1):
                line([(240+22*d,179),(240+62*d,133),(240+86*d,112)],TAN,11)
                if kind=='antler':
                    for a,b in ((46,123),(62,94),(89,89)):
                        line([(240+a*d,b+35),(240+(a-15)*d,b)],TAN,7)
        elif kind in {'antenna','exoskeleton'}:
            art.ellipse((154,128,325,243),GREEN,INK,4)
            disk(240,118,23,TAN)
            for d in (-1,1):
                line([(240+d*9,111),(240+d*31,88),(240+d*52,87)],TEAL,5)
                for y in (151,180,211):
                    line([(240+d*66,y),(240+d*101,y+11)],INK,5)
            if kind=='exoskeleton':
                for y in (147,172,197,218):
                    line([(162,y),(318,y)],CORAL,4)
        else:
            art.ellipse((83,120,229,195),VIOLET,INK,4)
            for x in (105,138,171,205):
                line(curve([(x,181),(x-13,207),(x+12,222),(x,260)]),BLUE,5)
            art.ellipse((245,217,399,255),GREEN,INK,4)
            for x in (266,283):
                line([(x,225),(x-12,194)],TEAL,5)
                disk(x-12,193,5,TAN)
            disk(328,197,51,TAN)
            line(curve([(332,199),(355,149),(268,161),(311,225)]),CORAL,6)
    else:
        raise ValueError(kind)
    return art.frame()
