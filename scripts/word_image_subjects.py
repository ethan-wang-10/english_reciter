"""Visual examples of school subjects, computer terms, and classroom tools."""

from PIL import ImageFont

from word_image_concepts import motif
from word_image_measures import number_label
from word_image_primary import draw_primary_cue
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery, star,
)


SUBJECTS = {
    'adjective': ('两只狗的大小不同，用尺寸箭头突出描写事物的特征', '形容词'),
    'adverb': ('两个小人在做同一跑步动作，较快的一位身后有速度线', '副词'),
    'verb': ('跳起来的人和朝上箭头一起表现一个动作', '动词'),
    'preposition': ('圆球相对于方盒分别处在上方、内部和旁边', '介词'),
    'antonym': ('红、蓝两根温度计表现“热”和“冷”这一对反义词', '反义词|反义单词'),
    'synonym': ('两个不同的词语气泡用等号连起来并指向同一件东西', '同义词|近义词|同义语'),
    'syllable': ('一个双音节示例被分成两部分，各有一个节拍标记', '音节|音节缩写'),
    'punctuation': ('句号、逗号、问号和感叹号依次排开', '标点符号|标点'),
    'phrase': ('各自排好的词块用一条括号连在一起', '短语|词组|固定短语'),
    'literature': ('打开的书旁有羽毛笔和两部不同类型的文学作品', '文学|文学的|文学作品'),
    'algebra': ('未知数与两个数字构成一个代数等式', '代数|代数的'),
    'equation': ('两边以等号相连，未知数用一处空框突出', '方程式|方程|代数方程'),
    'constant': ('同一个数值在多个相邻位置都保持不变', '常数|常量|恒定不变的数值'),
    'formula': ('用同一幅长方形和面积关系说明公式的写法', '公式|数学公式|一般公式'),
    'function': ('用箭头把两个不同的输入分别连到相应的输出', '函数|函数关系|函数映射'),
    'geometry': ('一起展示几何学中的点线、三角形和圆形', '几何学|几何的|几何上|几何图形的'),
    'congruent': ('形状和大小全都相同的两个三角形由等号连起来', '全等的|全等|全等三角形'),
    'theorem': ('直角三角形的三条边旁画出相应的正方形', '定理|数学定理'),
    'quantity': ('数过方框中的五件物品后，用数字五记录数量', '数量|多少量|数目|多少个'),
    'quality': ('检查两件产品，带缺口的那件被标为质量不合格', '品质|产品质量|做工质量'),
    'mass': ('箱子放在秤上，用以千克为单位的读数表示它的质量', '物体的质量|物体质量'),
    'algorithm': ('从起始点沿箭头逐步执行，经过一次判断后得到结果', '算法|计算步骤|程序运算步骤'),
    'unit': ('刻度尺上用括线标出重复使用的一格长度单位', '单位|度量单位|计量单位'),
    'chapter': ('几张学习卡按编号组成教材中的多个单元', '单元|学习单元|教学单元'),
    'geometry-proof': ('两组条件经确认后，箭头连到一项几何结论', '证明过程|数学证明|论证证明'),
    'intersection': ('两个圆相互重叠，交集的部分着色', '交集|两个集合的交集'),
    'atmosphere': ('云朵上方的一层浅蓝色薄环包围着地球', '大气层|大气的|包围地球的大气'),
    'asteroid': ('一块形状不规则的小天体沿着轨道绕太阳运动', '小行星|小行星体'),
    'ecosystem': ('池塘的鱼、水草和日光用箭头连在一起', '生态系统|生态环境系统'),
    'biology': ('显微镜旁放着叶片和带细胞结构的观察图', '生物学|生物的|生物学的'),
    'organism': ('同一画面有一株植物和两种活着的不同生物', '生物，有机体|有机体|活着的生物'),
    'algae': ('水面上浮着一些成片的绿藻丝', '藻类|水藻|藻|绿藻'),
    'physics': ('摆球和受力箭头表现物理学研究的运动和力', '物理学|物理的|物理现象的|力学|动力学'),
    'inertia': ('小车撞到挡块停下，车上的球仍然沿原方向前进', '惯性|惯性作用'),
    'momentum': ('相同速度下，大球的动量用较长的箭头表示', '动量|运动的动量'),
    'energy': ('电池接亮一盏灯，箭头标出能量的传递', '能量|能量传递|能源的能量'),
    'chemical': ('两种反应物组成一种带不同连接方式的新物质', '化学反应|化学变化|化学的|化学'),
    'element': ('同种颜色的原子放在一起，构成单一的化学元素', '元素|化学元素'),
    'oxygen': ('示意图中的两颗红色氧原子组成一个氧气分子', '氧气|氧'),
    'hydrogen': ('示意图中的两颗白色氢原子组成一个氢气分子', '氢气|氢'),
    'nitrogen': ('示意图中的两颗蓝色氮原子组成一个氮气分子', '氮气|氮'),
    'calorie': ('食物旁以热量单位标出提供的能量大小', '卡路里|热量单位卡路里'),
    'voltage': ('两支表笔接在电池两极，电压表显示读数', '电压|电势差|跨接两点的电压'),
    'pressure': ('相同的力分别压在宽面和窄面上，窄面的压痕更深', '压强|单位面积受到的压力'),
    'maglev': ('磁悬浮列车的车厢和轨道之间画出空隙', '磁悬浮列车|磁悬浮火车'),
    'xray': ('深色的检查片上能看见几根手骨', 'X光|用X光检查|X射线|X光片'),
    'bit': ('一个存储格里只有零和一这两个可选的状态', '比特（计算机）|比特|二进制位'),
    'byte': ('一组八个分别能表示零或一的小格组成一个字节', '字节|八个比特'),
    'processor': ('电路板中央方形芯片的两侧有金属引脚', '处理器|中央处理器|微处理器|处理器芯片'),
    'pc': ('个人电脑的屏幕、主机和键盘并排放在桌面上', '个人电脑|微型计算机|个人计算机'),
    'laptop': ('便携电脑折开的上半部分是屏幕，下半部分是键盘', '笔记本电脑|便携电脑|手提电脑'),
    'tablet': ('手指正在触碰有宽屏的平板电脑', '平板电脑|平板机'),
    'hardware': ('机箱边摆着一块电路板、芯片和存储盘', '电脑硬件|计算机硬件|硬件配件'),
    'software': ('电脑屏幕上运行着几个不同的程序窗口', '软件|电脑软件|软件应用'),
    'programming': ('敲入指令以后，屏幕上的程序照着步骤运行', '编程|编写程序|计算机编程'),
    'website': ('浏览器窗口上方有地址栏，下面显示页面区域', '网站|网页网站|网站页面'),
    'browser': ('地址栏和两个标签页标出浏览器的界面结构', '浏览器|网页浏览器|网络浏览器'),
    'code': ('一组输入位置用星号遮住，旁边显示带锁的标记', '登录密码|访问密码|暗号（口令）'),
    'input': ('键盘上的按键经箭头连到屏幕内新出现的内容', '输入|录入|输入到电脑'),
    'output': ('从电脑的屏幕指向打印出来的纸张', '输出|计算机输出|输出结果'),
    'audio': ('几组有节奏的波形旁画着耳机', '音频|音频的|声音音频'),
    'vcd': ('彩色圆盘的旁边有一个表示视频播放的三角符号', '视频光盘|数字视频光盘'),
    'typewriter': ('打字机用成排按键把文字打在滚筒上的纸里', '打字机|机械式打字机'),
    'typing': ('手指正在按键盘，屏幕上有新录入的符号', '打字|用键盘打字'),
    'recorder': ('便携录音机用麦克风和红圆点来表示正在录音', '录音机|录音设备'),
    'electronic': ('电路板上的小型部件通过线路相连', '电子的|电气的|电子元器件的'),
    'platform': ('多个不同的人可以经连线使用同一个网络平台', '数字平台|在线平台|网络平台'),
    'timetable': ('课表的行和列分别安排时间和不同的课程', '时间表|课程表|时刻表|日程表'),
    'stationery': ('铅笔、尺子和笔记本都是学习用的文具', '文具|学习文具|办公文具'),
    'scissors': ('一把有两个手孔和两片刀刃的剪刀', '一把剪刀|剪刀工具'),
    'campus': ('校园俯视图里，几栋教学楼之间连着操场和小路', '校园|学校校园|校园场地'),
    'university': ('大学教学楼前有毕业帽和书本', '大学|综合性大学|高校'),
    'reading-room': ('有许多书的阅览室内排着方便阅读的长桌', '阅览室|阅读室|图书阅览室'),
    'office': ('桌子上放着工作电脑，旁边是有文件的办公柜', '办公室|办公场所|办公的房间'),
    'clinic': ('诊所里有一张检查床和带十字标记的医疗箱', '诊所|门诊诊所|医疗诊所'),
}


def subject(kind):
    art = scenery('#e5eeeb', '#d8e6dd', '#c6d8d0')

    def rect(x,y,w,h,color=WHITE,r=7):
        art.rect((x,y,x+w,y+h),color,INK,4,radius=r)

    def dot(x,y,r,color=GOLD,outline=INK):
        art.ellipse((x-r,y-r,x+r,y+r),color,outline,3)

    def line(points,color=INK,width=5):
        art.line(points,color,width)

    def text(label, x, y, size, color=INK):
        font = ImageFont.load_default(size * SCALE)
        art.draw.text(art.box((x,y)),label,font=font,fill=color,anchor='mm')

    def times(x,y,size=7):
        line([(x-size,y-size),(x+size,y+size)],TEAL,4)
        line([(x+size,y-size),(x-size,y+size)],TEAL,4)

    def mark(x,y,yes=True):
        if yes:
            line([(x-12,y),(x-3,y+9),(x+12,y-11)],TEAL,6)
        else:
            line([(x-10,y-10),(x+10,y+10)],CORAL,5)
            line([(x-10,y+10),(x+10,y-10)],CORAL,5)

    def dog(x,y,s,fill):
        ear=(x-29*s,y-30*s,x+28*s,y+12*s)
        art.ellipse(ear,fill,INK,3)
        dot(x,y,24*s,TAN)
        dot(x+9*s,y-4*s,4*s,INK,None)
        art.ellipse((x+11*s,y+5*s,x+38*s,y+19*s),TAN,INK,3)

    def runner(x,y,s):
        dot(x,y-38*s,16*s,TAN)
        line([(x,y-20*s),(x-6*s,y+13*s),(x+20*s,y+39*s)],TEAL,9*s)
        line([(x-6*s,y+13*s),(x-34*s,y+43*s)],TEAL,9*s)
        line([(x-20*s,y+1*s),(x+26*s,y-12*s)],BLUE,6*s)

    rect(54,65,371,230)
    if kind in {'adjective','adverb','verb','preposition','antonym','synonym','syllable','punctuation','phrase','literature'}:
        if kind=='adjective':
            dog(144,190,.84,BLUE)
            dog(323,172,1.39,TEAL)
            line([(82,235),(208,235)],TEAL,5)
            line([(255,235),(384,235)],TEAL,5)
            arrow(art,(366,113),(367,234),CORAL,6)
        elif kind in {'adverb','verb'}:
            runner(147 if kind=='adverb' else 233,178,1)
            if kind=='adverb':
                runner(330,178,1)
                for y in (153,175,197):
                    line([(239,y),(277,y)],CORAL,4)
            else:
                arrow(art,(319,222),(319,119),CORAL,8)
                line([(109,252),(371,252)],TEAL,4)
        elif kind=='preposition':
            for x in (116,237,357):
                rect(x-33,156,67,66,'#bbd4ca')
            dot(116,130,15,GOLD)
            dot(238,186,15,GOLD)
            dot(399,187,15,GOLD)
        elif kind=='antonym':
            for x,p in ((155,137),(326,200)):
                rect(x-13,100,27,141,WHITE)
                dot(x,233,23,WHITE)
                line([(x,233),(x,p)],CORAL if x==155 else BLUE,9)
            line([(224,170),(253,170)],TEAL,5)
            line([(224,192),(253,192)],TEAL,5)
            line([(225,204),(253,158)],CORAL,5)
        elif kind=='synonym':
            motif(art,'speech',140,130,.9)
            motif(art,'speech',337,130,.92)
            for y in (117,137):
                line([(219,y),(257,y)],TEAL,5)
            draw_primary_cue(art,'book-outline',239,222,.91)
            arrow(art,(159,166),(194,192),TEAL,5)
            arrow(art,(315,169),(281,192),TEAL,5)
        elif kind=='punctuation':
            for x,label in zip((110,199,285,370),('.',',','?','!'),strict=True):
                text(label,x,181,81,CORAL if label in {'.',','} else TEAL)
        elif kind=='syllable':
            for x, part in ((153,'TA'),(325,'BLE')):
                rect(x-59,111,118,86,BLUE if x<240 else TEAL)
                text(part,x,154,43,WHITE)
                dot(x,243,12,CORAL)
            line([(153,243),(325,243)],TEAL,4)
        elif kind=='phrase':
            for x in (113,216,319):
                rect(x,137,66,60,BLUE)
                line([(x+10,167),(x+56,167)],WHITE,4)
            line([(143,222),(143,238),(349,238),(349,222)],CORAL,6)
        else:
            draw_primary_cue(art,'book-outline',211,187,1.62)
            motif(art,'document',112,138,.74)
            motif(art,'needle',333,169,.62)
    elif kind in {'algebra','equation','constant','formula','function','geometry','congruent','theorem','quantity',
                  'quality','mass','algorithm','unit','chapter','geometry-proof','intersection'}:
        if kind in {'algebra','equation','formula','constant'}:
            if kind=='algebra':
                text('x + 2 = 5',240,174,67,TEAL)
                line([(115,218),(154,218)],CORAL,6)
            elif kind=='equation':
                rect(91,146,68,65,None)
                text('x',125,177,47,CORAL)
                text('+ 3 = 7',278,179,62,TEAL)
            elif kind=='formula':
                rect(103,113,115,57,'#d0dfcc')
                arrow(art,(230,145),(273,145),TEAL,6)
                text('a',300,145,44,TEAL)
                times(331,145)
                text('b',365,145,44,TEAL)
                text('A = a',204,225,52)
                times(277,225,9)
                text('b',315,225,52)
            else:
                for x in (110,236,362):
                    number_label(art,4,x-11,130,1.82)
                line([(94,216),(384,216)],TEAL,5)
        elif kind in {'geometry','theorem','congruent','geometry-proof','intersection'}:
            if kind in {'geometry','congruent'}:
                for x in (138,337):
                    art.polygon([(x,123),(x-48,221),(x+48,221)],BLUE,INK,4)
                if kind=='geometry':
                    dot(239,184,28,GOLD)
                else:
                    for y in (164,193):
                        line([(216,y),(264,y)],TEAL,6)
            elif kind=='theorem':
                rect(108,126,68,68,TAN,0)
                rect(176,194,51,51,GREEN,0)
                art.polygon([(176,126),(244,75),(295,143),(227,194)],GOLD,INK,4)
                art.polygon([(176,126),(176,194),(227,194)],BLUE,INK,4)
                line([(176,178),(192,178),(192,194)],INK,4)
            elif kind=='intersection':
                dot(190,178,73,BLUE)
                dot(290,178,73,TEAL)
                lens=curve([(240,125),(209,149),(210,209),(240,232),
                            (269,210),(270,147),(240,125)])
                art.polygon(lens,GOLD,INK,4)
            else:
                motif(art,'list',142,178,1.1)
                arrow(art,(208,182),(268,182),TEAL,6)
                motif(art,'check',334,178,.9)
        elif kind=='function':
            for y,n in ((124,1),(220,2)):
                number_label(art,n,101,y,1.38)
                arrow(art,(161,y+22),(314,y+22),TEAL,6)
                number_label(art,n*2,341,y,1.38)
            rect(212,111,54,148,'#c1dacf',5)
            times(226,185,5)
            text('2',249,185,25,CORAL)
        elif kind=='algorithm':
            rect(84,151,73,57,BLUE)
            art.polygon([(240,125),(282,179),(240,231),(199,179)],GOLD,INK,4)
            rect(324,151,70,57,TEAL)
            arrow(art,(159,178),(195,178),TEAL,5)
            arrow(art,(284,178),(321,178),TEAL,5)
            line([(240,231),(240,260),(359,260),(359,211)],CORAL,4)
        elif kind=='quantity':
            for x in (112,160,208,256,304):
                dot(x,171,15,TEAL)
            number_label(art,5,349,143,1.6,CORAL)
        elif kind=='quality':
            rect(104,120,107,102,BLUE)
            rect(276,120,107,102,BLUE)
            line([(287,133),(320,153),(302,179),(356,201)],CORAL,6)
            mark(156,253)
            mark(333,253,False)
        elif kind=='mass':
            rect(166,113,150,88,TAN)
            line([(241,114),(241,199)],GOLD,11)
            rect(132,202,216,56,BLUE)
            rect(191,214,101,32,'#c4ded7',4)
            text('2 kg',241,230,29)
        elif kind=='unit':
            motif(art,'measure',239,154,1.92)
            for x in (128,184,239,294,350):
                line([(x,202),(x,216)],INK,5)
            line([(185,211),(185,239),(239,239),(239,211)],CORAL,6)
        else:
            for n,x in enumerate((99,204,309),1):
                rect(x,113,71,137,TAN if n!=2 else GOLD)
                number_label(art,n,x+23,133,.9)
                for y in (196,217):
                    line([(x+10,y),(x+60,y)],TEAL,4)
    elif kind in {'atmosphere','asteroid','ecosystem','biology','organism','algae','physics','inertia','momentum',
                  'energy','chemical','element','oxygen','hydrogen','nitrogen','calorie','voltage','pressure','maglev','xray'}:
        if kind in {'oxygen','hydrogen','nitrogen','element'}:
            color={'oxygen':CORAL,'hydrogen':WHITE,'nitrogen':BLUE,'element':GOLD}[kind]
            for x,y in ((147,133),(290,125),(214,223),(335,222)):
                if kind!='element':
                    line([(x-17,y),(x+17,y)],INK,8)
                    dot(x-17,y,13,color)
                    dot(x+17,y,13,color)
                else:
                    dot(x,y,18,color)
            if kind!='element':
                text({'oxygen':'O','nitrogen':'N','hydrogen':'H'}[kind],245,172,42,INK)
                number_label(art,2,261,171,.54,INK)
        elif kind in {'atmosphere','asteroid'}:
            if kind=='atmosphere':
                dot(241,174,94,'#a8ced6')
                dot(241,174,75,BLUE)
                art.polygon([(226,120),(249,109),(280,129),(266,164),(241,175),(222,152)],GREEN,INK,3)
                art.polygon([(190,189),(216,170),(224,196),(239,218),(210,233)],GREEN,INK,3)
                arrow(art,(391,114),(332,136),CORAL,6)
            else:
                dot(222,175,38,GOLD)
                art.ellipse((123,107,347,236),None,TEAL,5)
                art.polygon([(326,126),(345,102),(369,109),(383,129),(351,151)],TAN,INK,4)
        elif kind in {'ecosystem','organism','algae'}:
            rect(72,173,337,91,'#a8cbd0')
            for x in (151,283,359):
                motif(art,'plant',x,193,.7)
            if kind=='algae':
                for x in (106,178,274,343):
                    art.line(curve([(x,208),(x-22,186),(x+33,165),(x+8,148)]),GREEN,7)
            else:
                motif(art,'sun',327,115,.44)
                motif(art,'person' if kind=='organism' else 'water',119,124,.53)
                art.ellipse((170,205,219,234),BLUE,INK,3)
                art.polygon([(176,219),(153,207),(153,232)],GOLD,INK,3)
                dot(207,215,3,INK,None)
                if kind=='ecosystem':
                    arrow(art,(306,125),(278,165),TEAL,5)
                    arrow(art,(247,213),(206,219),TEAL,5)
        elif kind=='biology':
            line([(144,122),(167,162)],TEAL,16)
            art.line(curve([(165,150),(215,142),(211,238),(165,244)]),INK,6)
            line([(107,209),(186,209)],TEAL,8)
            line([(108,246),(206,246)],INK,8)
            oval_x,oval_y=316,186
            art.ellipse((237,129,392,241),'#c4ddc6',TEAL,4)
            dot(oval_x,oval_y,25,BLUE)
            motif(art,'leaf',345,101,.49)
        elif kind=='physics':
            line([(144,117),(349,117)],TEAL,8)
            line([(241,123),(291,215)],INK,5)
            dot(291,215,21,GOLD)
            art.line(curve([(179,190),(194,245),(281,260),(316,204)]),BLUE,5)
            arrow(art,(325,212),(325,266),CORAL,5)
        elif kind in {'inertia','momentum','pressure'}:
            if kind=='inertia':
                rect(96,182,108,37,BLUE)
                for x in (119,180):
                    dot(x,229,11,INK)
                rect(219,190,19,43,TAN,3)
                dot(165,161,15,GOLD)
                arrow(art,(195,153),(355,126),CORAL,7)
                line([(96,242),(380,242)],TEAL,4)
            elif kind=='momentum':
                for y,r,length in ((130,19,87),(226,30,143)):
                    dot(153,y,r,GOLD)
                    arrow(art,(198,y),(198+length,y),CORAL,6)
            else:
                rect(96,199,117,40,TAN)
                rect(296,171,34,66,TAN)
                for x in (154,313):
                    arrow(art,(x,107),(x,167),CORAL,6)
                line([(80,244),(264,244),(301,263),(360,244),(397,244)],TEAL,6)
        elif kind in {'energy','voltage'}:
            rect(101,163,79,49,BLUE)
            rect(179,177,15,20,GOLD,3)
            line([(107,167),(83,137),(83,115),(324,115),(324,147)],CORAL,5)
            line([(195,187),(355,187),(355,145)],TEAL,5)
            if kind=='energy':
                dot(339,142,25,GOLD)
                for a,b in ((310,111),(367,111),(370,161)):
                    line([(a,b),(a+(a-340)*.45,b-9)],GOLD,4)
            else:
                rect(280,130,105,113,'#c5ddd3')
                text('1.5 V',332,185,27)
        elif kind=='chemical':
            for y in (172,220):
                line([(115,y),(158,y)],INK,6)
            for x,y,color in ((115,172,BLUE),(158,172,BLUE),(115,220,CORAL),(158,220,CORAL)):
                dot(x,y,14,color)
            arrow(art,(194,193),(267,193),TEAL,6)
            for y in (153,221):
                line([(310,y),(357,y)],INK,10)
                dot(309,y,17,BLUE)
                dot(357,y,17,CORAL)
        elif kind=='calorie':
            draw_primary_cue(art,'one-drink',139,158,1.11)
            motif(art,'flame',329,143,.55)
            text('80 kcal',240,239,40,TEAL)
        elif kind=='maglev':
            rect(87,139,300,67,BLUE,21)
            for x in (125,179,233,287,341):
                rect(x,151,24,27,WHITE,4)
            line([(89,229),(395,229)],TEAL,10)
            for x in (129,239,356):
                arrow(art,(x,225),(x,207),CORAL,4)
        else:
            rect(101,85,280,195,INK)
            for i,x in enumerate((154,192,231,268,308)):
                for y in (127+i*4,166+i*3,203-i*2):
                    line([(x,y),(x-1,y+23)],WHITE,7)
            for x in (195,220,246,273):
                line([(x,239),(x+6,261)],BLUE,10)
    elif kind in {'bit','byte','processor','pc','laptop','tablet','hardware','software','programming','website',
                  'browser','code','input','output','audio','vcd','typewriter','typing','recorder','electronic','platform'}:
        if kind in {'bit','byte','code'}:
            if kind=='bit':
                for x,n in ((139,0),(313,1)):
                    rect(x-36,125,76,108,BLUE)
                    number_label(art,n,x-10,146,1.73,WHITE)
            elif kind=='byte':
                for i,n in enumerate((1,0,1,1,0,0,1,0)):
                    x=69+i*43
                    rect(x,141,37,69,TEAL)
                    number_label(art,n,x+11,155,.85,WHITE)
            else:
                rect(104,120,279,68,'#abcac9')
                for x in (148,207,265,326):
                    star(art,x,154,16,CORAL)
                motif(art,'lock',241,235,.52)
        elif kind in {'processor','electronic','hardware'}:
            rect(91,90,299,176,'#a5c5a7')
            rect(188,125,106,100,INK,12)
            for x in (204,226,250,273):
                line([(x,124),(x,106)],GOLD,6)
                line([(x,226),(x,245)],GOLD,6)
            for x,y in ((124,138),(142,216),(345,139),(341,220)):
                if kind!='processor':
                    rect(x-13,y-12,27,23,BLUE,3)
                    line([(x,y),(193 if x<240 else 291,y)],TEAL,4)
        elif kind in {'audio','vcd','recorder','typewriter'}:
            if kind=='audio':
                line([(87,184),(129,184),(142,143),(161,231),(190,119),(222,245),
                      (260,132),(279,208),(304,168),(322,184),(391,184)],TEAL,6)
                art.line(curve([(108,151),(118,75),(347,73),(370,151)]),INK,6)
                for x in (95,356):
                    rect(x,131,28,74,BLUE)
            elif kind=='vcd':
                dot(192,178,82,BLUE)
                dot(192,178,19,WHITE)
                art.ellipse((128,114,256,242),None,VIOLET,6)
                draw_primary_cue(art,'play-symbol',335,187,.8)
            elif kind=='typewriter':
                rect(127,141,222,106,BLUE)
                rect(160,87,157,80,WHITE)
                line([(124,161),(351,161)],INK,7)
                for y in (191,221):
                    for x in range(154,332,32):
                        dot(x,y,8,GOLD)
            else:
                rect(128,120,225,125,BLUE)
                for x in range(166,257,22):
                    line([(x,150),(x,212)],TEAL,5)
                dot(305,181,25,CORAL)
                dot(305,181,8,WHITE)
        else:
            rect(93,100,292,147,BLUE)
            rect(108,112,263,113,'#c2dbd6')
            if kind in {'pc','laptop','typing','input','output','programming'}:
                rect(122,247,231,28,TEAL,4)
                for x in range(140,338,24):
                    line([(x,254),(x,266)],WHITE,2)
                if kind in {'typing','input','programming'}:
                    for dx,y in ((0,143),(12,164),(22,184)):
                        line([(139+dx,y),(270+dx,y)],TEAL,4)
                    arrow(art,(343,243),(343,189),CORAL,5)
                elif kind=='output':
                    motif(art,'document',350,165,.58)
            elif kind=='platform':
                motif(art,'network',239,171,.85)
            elif kind=='tablet':
                dot(240,172,23,GOLD)
                arrow(art,(317,214),(256,184),CORAL,5)
            else:
                rect(121,120,229,23,WHITE,4)
                for x in (134,201,269):
                    rect(x,157,44,46,BLUE if x!=201 else TEAL,4)
                if kind=='software':
                    rect(247,149,92,63,'#f4dfac',7)
    elif kind in {'timetable','stationery','scissors','campus','university','reading-room','office','clinic'}:
        if kind=='timetable':
            rect(99,104,282,151,'#d4e3d7')
            for x in (140,191,241,291,342):
                line([(x,108),(x,250)],TEAL,3)
            for y in (136,173,211):
                line([(101,y),(379,y)],TEAL,3)
            for x,y,color in ((153,147,GOLD),(253,184,BLUE),(299,221,CORAL)):
                rect(x,y,35,21,color,3)
        elif kind=='stationery':
            draw_primary_cue(art,'book-outline',146,173,1)
            draw_primary_cue(art,'pen-mark',331,178,1.05)
            motif(art,'measure',244,235,.63)
        elif kind=='scissors':
            dot(153,227,30,CORAL)
            dot(153,227,16,WHITE)
            dot(151,135,28,CORAL)
            dot(151,135,15,WHITE)
            line([(176,210),(329,115)],BLUE,15)
            line([(175,151),(330,228)],TEAL,15)
            dot(227,177,9,GOLD)
        elif kind in {'campus','university'}:
            for x in (113,226,324):
                rect(x,110,58,77,TAN)
                for y in (129,154):
                    rect(x+12,y,33,12,BLUE,3)
            rect(107,212,266,49,'#abc9a8')
            if kind=='university':
                art.polygon([(179,208),(240,180),(301,208),(240,237)],INK,INK,4)
                line([(266,221),(266,256)],GOLD,5)
            else:
                line([(241,212),(241,261)],WHITE,4)
                art.ellipse((216,218,265,255),None,WHITE,4)
        elif kind=='reading-room':
            draw_primary_cue(art,'shelf-line',238,137,1.35)
            rect(133,213,211,45,TAN)
            draw_primary_cue(art,'book-outline',229,198,.58)
        elif kind=='office':
            rect(117,200,179,36,TAN)
            rect(148,111,106,70,BLUE)
            rect(158,122,86,48,'#c4dcd7')
            line([(201,181),(201,200)],INK,5)
            rect(317,122,66,132,BLUE)
            for y in (148,193,229):
                line([(327,y),(370,y)],INK,4)
        else:
            rect(106,178,164,54,BLUE)
            rect(111,169,65,42,WHITE)
            rect(289,126,89,93,TAN)
            line([(304,169),(363,169)],CORAL,9)
            line([(334,143),(334,199)],CORAL,9)
    else:
        raise ValueError(kind)
    return art.frame()
