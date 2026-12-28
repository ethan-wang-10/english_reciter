#!/usr/bin/env python3
"""Build original Shanghai 2026 grade-four mathematics practice catalogs."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / 'subject_content/math'
STATIC = ROOT / 'static/subject-content/math'
EDITION = '2026秋沪教版数学四年级上册（五·四学制，2024年审核通过的新版）'
NOTE = '前30题为基础练习90分，最后2题为思维拓展10分，合计100分，可分层完成。按各答题栏的最终答案自动计分，分栏小题可分别得分；解题过程供订正参考，不计入自动评分。展开思路提示不扣分。'
REFERENCES = [
    {'label': '上海教育出版社五四学制数学四上新版封面', 'url': 'https://3wm.seph.com.cn/Uploads/2026-09-01/854353a7e9304748be5cd9e44bb627cb.jpg'},
    {'label': '2026秋沪教五四四上数学公开目录', 'url': 'http://www.dzkbw.com/books/hjb/shuxue/wsz4s_2026/'},
    {'label': '新版章节目录交叉核对', 'url': 'https://guchenlong.github.io/'},
]
UNITS = [
    ('运算关系与运算律', [
        '加法各部分的关系：一个加数=和−另一个加数；减法中，被减数=差+减数，减数=被减数−差。',
        '乘法各部分的关系：一个因数=积÷另一个非零因数；除法中，被除数=商×除数（有余数时还要加上余数）。',
        '加法交换律与结合律可改变运算顺序、组合方式：a+b=b+a，(a+b)+c=a+(b+c)。',
        '乘法交换律与结合律：a×b=b×a，(a×b)×c=a×(b×c)；常见凑整搭配有25×4=100、125×8=1000。',
        '乘法分配律：(a+b)×c=a×c+b×c。自编例：36×99+36=36×(99+1)=3600。',
        '同级运算按从左往右计算。减法、除法不能随意交换或结合：72÷8×3=27，不等于72÷(8×3)。',
        '检验未知数时把求出的数代回原式。自编例：□+276=1000，□=724，检验724+276=1000。',
    ]),
    ('四面八方的学问', [
        '四个主要方向是东、南、西、北，四个中间方向是东北、东南、西南、西北。',
        '先确认图上的方向标识；本套示意图均明确标注“上北下南，左西右东”，不能把屏幕上的左右直接当作人的左右。',
        '描述位置先确定观察点。同一位置关系换一个观察点，方向相反：甲在乙东北，乙就在甲西南。',
        '相对的方向成对记忆：东与西、南与北、东北与西南、西北与东南。',
        '判断转向先想清原来的朝向。自编例：面向东时左转，转后面向北；面向南时左手指向东。',
        '读路线图时逐段核对出发点、行进方向和目的地；不要把终点相对起点的方向当作每一段的行进方向。',
    ]),
    ('整数的四则运算与应用题', [
        '没有括号时先乘除、后加减；同级运算从左往右。有括号先算括号里面，再按顺序计算。',
        '自编例：4800−(1680+920)=4800−2600=2200。括号改变了运算顺序，不能漏算。',
        '单价×数量=总价；总价÷数量=单价；总价÷单价=数量。每个数都要带着它的含义思考。',
        '工作效率×工作时间=工作量。多台相同机器同时工作时，先明确给出的效率是每台效率还是总效率。',
        '分析应用题按“求什么→需要什么条件→先算哪一步”进行；可画线段图、列表或分步列式辅助理解。',
        '有余数除法要满足余数小于除数；检验用“商×除数+余数=被除数”。',
        '分装问题要结合实际：求装满几盒可取整数商；求全部装完最少几盒，有剩余时还要增加一盒。',
        '估算用于检查数量级是否合理，不能代替题目明确要求的准确计算。注意结果的单位。',
    ]),
    ('大数的认识与改写', [
        '十进制相邻计数单位间的进率为10；分级读数时，从右向左每四位分为一级，依次是个级、万级、亿级。',
        '数位表示数字所在的位置，计数单位表示这个位置上的一个单位，数字的数值等于数字乘相应计数单位。',
        '自编例：7305040中的3在十万位，表示3个十万，即300000。中间的0也要占据相应数位。',
        '按组成写数先确定高位，再逐位填数，缺少的数位补0。自编例：36个万和508个一组成360508。',
        '整万数改写为“万”作单位，去掉末尾4个0，再写单位“万”；整亿数改写同理去掉末尾8个0。改写不改变原数大小。',
        '四舍五入到万位，观察千位；到亿位，观察千万位。被观察的数字小于5舍去，大于或等于5向保留位进1。',
        '自编例：495600≈50万；39995000≈4000万。连续进位时，保留位之前也可能发生变化。',
        '区分“=”与“≈”：整万数改写用等号，省略尾数得到近似数用约等号。题目要求以万为单位时要写清对应单位。',
    ]),
    ('度量衡的故事', [
        '本单元主题关注度量单位及统一计量的意义：度与长短有关，量与容量有关，衡与轻重有关。',
        '同一种量需要使用统一单位，才能公平比较和交流；不同年代的同名传统单位不一定相同，不随意套用现代换算。',
        '配套基础复习：1千米=1000米，1吨=1000千克，1千克=1000克，1升=1000毫升。完整单位范围以本版课本和教师要求为准。',
        '大单位换成小单位乘进率，小单位换成大单位除以进率；先辨别是长度、质量还是容量，不能跨不同种类直接比较。',
        '自编例：4吨35千克=4035千克；3050毫升=3升50毫升。复名数量先分别换算，再合并或比较。',
        '选择单位要结合实际：一杯果汁的容量常用毫升，一辆货车的载质量可用吨，城市间的距离可用千米。',
    ]),
    ('分数的初步认识', [
        '分数建立在平均分的基础上。分母表示平均分成几份，分子表示取了这样的几份；没有平均分时，不能直接写成对应的几分之几。',
        '同分母分数比较大小，分子大的分数较大；同分子分数比较时，要保证表示的是同一个整体。',
        '同分母分数相加减，分母不变，分子相加减。自编例：3/8+2/8=5/8，不是5/16。',
        '表示一个完整的整体时，可写成分子与分母相同的分数，例如1=8/8；读题时先明确单位“1”是什么。',
        '分数与长度结合时注意单位。自编例：一条彩带长9/10米，用去3/10米和2/10米，还剩4/10米。',
        '本套答题栏用a/b输入分数，例如5/8；不要求必须约分，等值分数按相同大小判断。',
    ]),
    ('线与角', [
        '线段有两个端点，能量出长度；射线有一个端点，可向一端无限延伸；直线没有端点，可向两端无限延伸。',
        '角由一个顶点和从这个顶点引出的两条射线组成；角的大小与两边张开的程度有关，与画出的边长无关。',
        '常见角的大小：直角90°、平角180°、周角360°。锐角小于90°，钝角大于90°且小于180°。',
        '用量角器时，中心对准角的顶点，零刻度线对准角的一条边，再看另一条边经过的刻度；注意内外两圈读数。',
        '角的计算先确定整体角与部分角。自编例：一个平角被分成68°和另一个角，另一个角为180°−68°=112°。',
        '看图不能只凭“看起来像直角”判断；图上已知角度、直线条件和明确标记才是计算依据。',
    ]),
    ('数学广场', [
        '将已学的数量关系、运算和图形知识联系起来，先整理条件，再选择列表、尝试、逆推或检验等方法解决新问题。',
        '遇到条件较多的题，先整理总数、总量等限制条件，再有顺序地尝试，避免重复或遗漏。',
        '自编方法例：10枚1元和5元硬币共34元，先把10枚都看作1元，共10元；相差24元，每换一枚5元多4元，所以5元有6枚。',
        '找到答案后同时检查所有条件，不能只满足其中一个条件；可用另一种方法或实际含义再次验证。',
    ]),
    ('复习', [
        '先复习运算关系与运算顺序，再复习方向、大数、计量、分数和角；把易错原因写成一句提醒。',
        '填空只填题目所问的数或方向；多栏题逐栏作答，特别检查商与余数、不同单位的两个数。',
        '应用题先在纸上列式并写答句，再填写在线答题栏；在线成绩只反映已公布的答题栏计分，不等同于教师对解题过程的评分。',
        '本套练习是自编的复习材料，期中划分为第1–4单元；学校教学进度不同，以教师划定范围为准。',
    ]),
]


def field(value, *, label='答案', points=2, unit='', fmt='integer', identifier='answer', accepted=None):
    answer = str(value)
    return {'id': identifier, 'label': label, 'points': points, 'unit': unit, 'format': fmt,
            'answer': answer, 'accepted_answers': accepted or [answer],
            'unit_aliases': {'度': ['°'], '毫升': ['mL', 'ml'], '升': ['L', 'l'], '千米': ['km'], '米': ['m'], '千克': ['kg'], '吨': ['t']}.get(unit, []),
            'hint': '用a/b输入分数，可不约分。' if fmt == 'fraction' else '按上面的单位填写数字。' if fmt != 'text' else '填写方向或题目要求的文字。'}


def choice(prompt, options, correct, explanation, unit, diagram=None):
    result = {'type': 'choice', 'prompt': prompt, 'options': [{'id': chr(97+i), 'text': text} for i,text in enumerate(options)],
              'answer': chr(97+correct), 'points': 2, 'explanation': explanation, 'unit': unit}
    if diagram: result.update(diagram_url=f'/static/subject-content/math/{diagram[0]}.svg', diagram_alt=diagram[1])
    return result


def written(kind, prompt, fields, explanation, unit, diagram=None):
    result = {'type': kind, 'prompt': prompt, 'fields': fields, 'points': sum(item['points'] for item in fields), 'explanation': explanation, 'unit': unit}
    if diagram: result.update(diagram_url=f'/static/subject-content/math/{diagram[0]}.svg', diagram_alt=diagram[1])
    return result


MID_MAP = ('math-g4-midterm-map', '示意图上北下南，学校在中央，图书馆在学校东北，公园在学校正南，书店在学校正东。')
FINAL_MAP = ('math-g4-final-map', '示意图上北下南，校门在操场的西北。')
ANGLE = ('math-g4-straight-angle', 'A、O、B在同一直线上，射线OC在直线上方，角COB为68度，角AOC待求。')


def midterm():
    q = [
        choice('(25+37)+63=25+(37+63)，这里运用的是哪条运算律？', ['加法交换律','加法结合律','乘法结合律','乘法交换律'], 1, '只改变三个加数的组合方式，没有交换加数位置，运用加法结合律。',1),
        choice('下面哪个算式与48×25相等？', ['48×(20+5)','48×20+5','40×25+8','48+25'],0,'25=20+5，因此48×25=48×(20+5)。展开时20和5都要分别乘48。',1),
        choice('如图，从图书馆看，学校在图书馆的哪个方向？', ['东北','西北','东南','西南'],3,'图书馆在学校东北，换到图书馆观察，学校就在相反的西南方向。',2,MID_MAP),
        choice('小明原来面向东，向左转后面向北。这时他的后方是哪个方向？',['东','西','南','北'],2,'转后面向北，后方与北相反，是南。',2),
        choice('420÷35×2的正确结果是多少？',['6','12','24','420'],2,'除法和乘法是同级运算，从左往右：420÷35=12，12×2=24。',3),
        choice('总价不变，商品单价由8元降为4元，能买到的数量怎样变化？',['保持不变','变为原来的一半','比原来多4件','变为原来的2倍'],3,'单价变为原来的一半，总价不变，数量变为原来的2倍。',3),
        choice('7305040中的数字3在哪个数位上？',['十万位','万位','百万位','千位'],0,'从右往左数，第六位是十万位。3表示3个十万，即300000。',4),
        choice('495600四舍五入到万位，约是多少万？',['49万','50万','496万','500万'],1,'495600的千位是5，万位上的9要进1，并向十万位继续进位，得到50万。',4),
        written('fill','□+276=1000，□里应填多少？',[field(1000-276)],'1000−276=724，代回检验：724+276=1000。',1),
        written('fill','□÷16=25，□里应填多少？',[field(25*16)],'被除数=商×除数，25×16=400。',1),
        written('fill','125×8×37=________。',[field(125*8*37)],'先算125×8=1000，再算1000×37=37000。',1),
        written('fill','如图，站在学校面向公园时，左手指向哪个方向？',[field('东',fmt='text',label='左手方向',accepted=['东','东方','东面','正东'])],'面向公园就是面向南；面向南时左手指向东。',2,MID_MAP),
        written('fill','一个数由36个万和508个一组成，这个数是多少？',[field(36*10000+508)],'36个万是360000，再加508，得到360508。',4),
        written('fill','80004006是几位数？它最高位的计数单位是什么？',[field(8,label='位数',points=1,identifier='digits'),field('千万',label='最高位的计数单位',points=1,fmt='text',identifier='counting_unit')],'从最高位数到个位，共8个数位；最高位是千万位，对应的计数单位是千万。“千万位”是数位名称，不是计数单位。',4),
        written('fill','46000000=________万。',[field(46000000//10000,unit='万')],'整万数改写：46000000÷10000=4600，所以等于4600万。',4),
        written('fill','700000000=________亿。',[field(7,unit='亿')],'700000000含有7个亿，改写成7亿，数的大小不变。',4),
        written('fill','39995000四舍五入到万位，约是________万。',[field(4000,unit='万')],'千位为5，向万位进1，连续进位得到40000000，即4000万。',4),
        written('fill','一台机器每分钟加工18个零件，5分钟加工多少个？',[field(18*5,unit='个',label='零件数')],'工作量=工作效率×时间，18×5=90（个）。',3),
        written('fill','540本图书，每箱装18本，需要多少箱？',[field(540//18,unit='箱')],'总本数÷每箱本数=箱数，540÷18=30（箱）。',3),
        written('fill','81×(40+2)=81×40+81×□，□里应填多少？',[field(2)],'运用乘法分配律，括号里的40和2都分别乘81。',1),
        written('calculation','计算：4800−(1680+920)。',[field(4800-(1680+920),points=5)],'先算括号：1680+920=2600；再算4800−2600=2200。',3),
        written('calculation','用合适的方法计算：625×16。',[field(625*16,points=5)],'可把16分成8×2：625×8×2=5000×2=10000。',1),
        written('calculation','计算：3600÷(25×8)。',[field(3600//(25*8),points=5)],'先算25×8=200，再算3600÷200=18。',3),
        written('calculation','计算：(720−480)×35。',[field((720-480)*35,points=5)],'720−480=240，240×35=8400。',3),
        written('calculation','计算987÷24，分别填写商和余数。',[field(987//24,label='商',points=3,identifier='quotient'),field(987%24,label='余数',points=2,identifier='remainder')],'24×41=984，987−984=3，商41余3；3小于24。',3),
        written('calculation','计算：704÷32。',[field(704//32,points=5)],'32×22=704，因此704÷32=22。可用乘法检验。',3),
        written('calculation','用简便方法计算：36×99+36。',[field(36*99+36,points=5)],'把36看作36×1，36×99+36×1=36×(99+1)=3600。',1),
        written('calculation','计算：684÷(57−19)。',[field(684//(57-19),points=5)],'先算括号57−19=38，再算684÷38=18。',3),
        written('application','每本练习本8元，购买24本，付给营业员200元。总价是多少元？应找回多少元？',[field(8*24,label='总价',points=2,unit='元',identifier='total'),field(200-8*24,label='找回的钱',points=3,unit='元',identifier='change')],'先求总价：8×24=192（元）；再求找零：200−192=8（元）。',3),
        written('application','3台相同的机器同时工作，每台每小时加工18个零件。4小时一共加工多少个零件？',[field(3*18*4,label='加工总数',points=5,unit='个')],'每小时总效率为18×3=54（个）；4小时共54×4=216（个）。',3),
    ]
    return q


def final():
    return [
        choice('计算125×32时，把32写成8×4，再先算125×8，主要运用了哪条运算律？',['乘法交换律','加法结合律','乘法分配律','乘法结合律'],3,'把125×(8×4)改为(125×8)×4，改变的是因数的组合方式，运用乘法结合律。',1),
        choice('如图，从校门看操场，操场在校门的哪个方向？',['东南','东北','西南','西北'],0,'校门在操场西北，从校门观察操场，方向相反，是东南。',2,FINAL_MAP),
        choice('30506000四舍五入到万位，正确结果是哪个？',['3050万','305060万','3051万','3060万'],2,'千位为6，向万位进1，30506000≈30510000=3051万。',4),
        choice('表示一杯橙汁的容量，下面哪个单位最合适？',['吨','毫升','千米','克'],1,'容量要用容量单位，一杯橙汁通常用毫升表示。吨、克是质量单位，千米是长度单位。',5),
        choice('3/8+2/8的结果是多少？',['5/16','5/8','1','1/8'],1,'同分母分数相加，分母8不变，分子3+2=5，结果是5/8。',6),
        choice('一个角是75°，再增加多少度就成为平角？',['15°','75°','105°','285°'],2,'平角为180°，180°−75°=105°。',7),
        choice('只有一个端点，并能向一端无限延伸的是哪个？',['射线','线段','直线','角'],0,'射线有一个端点，能向一端无限延伸；线段有两个端点，直线没有端点。',7),
        choice('把498看作500、21看作20来估算498×21，估算结果是多少？',['1000','5000','2000','10000'],3,'500×20=10000。估算得到大约10000，不能把估算值当作准确积。',9),
        written('fill','□−385=615，□里应填多少？',[field(615+385)],'被减数=差+减数，615+385=1000。',1),
        written('fill','864÷(9×8)=________。',[field(864//72)],'先算9×8=72，再算864÷72=12。',3),
        written('fill','65070803中的数字7在哪个数位上？',[field('万',fmt='text',label='数位',accepted=['万','万位'])],'从右向左分级为6507万0803，7在万位，表示7个万。',4),
        written('fill','409050000=________万。',[field(409050000//10000,unit='万')],'409050000÷10000=40905，所以等于40905万。',4),
        written('fill','80996000四舍五入到万位，约是________万。',[field(8100,unit='万')],'千位是6，要向万位进1，并连续进位，得到81000000，即8100万。',4),
        written('fill','4吨35千克=________千克。',[field(4*1000+35,unit='千克')],'4吨=4000千克，再加35千克，得到4035千克。',5),
        written('fill','3050毫升=________升________毫升。',[field(3,label='升数',points=1,unit='升',identifier='litres'),field(50,label='余下的毫升数',points=1,unit='毫升',identifier='millilitres')],'1升=1000毫升，3050毫升=3000毫升+50毫升=3升50毫升。',5),
        written('fill','7千米80米=________米。',[field(7080,unit='米')],'7千米=7000米，再加80米，得到7080米。',5),
        written('fill','8个1/10合起来是多少？',[field('8/10',fmt='fraction')],'分数单位是1/10，8个这样的单位合起来是8/10；等值分数也正确。',6),
        written('fill','7/9−2/9=________。',[field('5/9',fmt='fraction')],'同分母分数相减，分母9不变，分子7−2=5，结果为5/9。',6),
        written('fill','一周角是多少度？',[field(360,unit='度')],'围绕顶点完整转一周形成周角，为360°。',7),
        written('fill','如图，A、O、B在同一直线上，∠COB=68°。∠AOC是多少度？',[field(180-68,unit='度')],'∠AOC与∠COB合起来是平角180°，所以∠AOC=180°−68°=112°。',7,ANGLE),
        written('calculation','用合适的方法计算：408×25。',[field(408*25,points=5)],'(400+8)×25=400×25+8×25=10000+200=10200。',1),
        written('calculation','计算：7200÷(24×5)。',[field(7200//(24*5),points=5)],'24×5=120，7200÷120=60。',3),
        written('calculation','计算：5632÷64。',[field(5632//64,points=5)],'64×88=5632，所以5632÷64=88。',3),
        written('calculation','计算：1025−(375+248)。',[field(1025-(375+248),points=5)],'先算括号375+248=623，再算1025−623=402。',3),
        written('calculation','计算900÷28，分别填写商和余数。',[field(900//28,label='商',points=3,identifier='quotient'),field(900%28,label='余数',points=2,identifier='remainder')],'28×32=896，900−896=4；商32余4，余数4小于28。',3),
        written('calculation','用简便方法计算：37×102−37×2。',[field(37*102-37*2,points=5)],'提取共同因数37：37×(102−2)=37×100=3700。',1),
        written('calculation','计算：5/12+4/12−2/12。',[field('7/12',points=5,fmt='fraction')],'同分母分数加减，分母12不变，分子5+4−2=7，得到7/12。',6),
        written('calculation','计算：180°−(35°+48°)。',[field(180-35-48,points=5,unit='度')],'先算35°+48°=83°，再算180°−83°=97°。',7),
        written('application','48人平均分成4组开展活动。每组购买3袋材料，每袋25元。每组有多少人？四组材料总共需要多少元？',[field(48//4,label='每组人数',points=2,unit='人',identifier='people'),field(4*3*25,label='材料总价',points=3,unit='元',identifier='cost')],'每组48÷4=12（人）。总材料费按4组计算：25×3×4=300（元），不再乘48。',3),
        written('application','有5升果汁，每瓶装250毫升，恰好装完。能装满多少瓶？把这些瓶子平均装入4盒，每盒多少瓶？',[field(5000//250,label='总瓶数',points=2,unit='瓶',identifier='bottles'),field(5000//250//4,label='每盒瓶数',points=3,unit='瓶',identifier='per_box')],'5升=5000毫升；5000÷250=20（瓶）；20÷4=5（瓶）。',5),
    ]


def challenge_questions(kind):
    hints_division = ['先看被除数相差多少，以及商相差多少。两个余数相同，差量来自几个完整的除数。',
                      '用被除数的差除以商的差，求出除数，再代回原来的被除数求余数；最后检验余数小于除数。']
    hints_transfer = ['从最后一步开始，按相反的运算顺序倒着推回原来的人数。',
                      '先求另一组人数。每有1人从一组转到另一组，两组的人数差会减少2人。',
                      '找出两组人数相等的情况，再判断是否满足“少于”；相等还不符合要求。']
    if kind == 'midterm':
        first = written('application','思维拓展①：一个有余数的除法，误把被除数527写成587，得到的商比正确的商大5，余数恰好相同。原来的除数和余数分别是多少？',
                        [field(12,label='除数',points=3,identifier='divisor'),field(11,label='余数',points=2,identifier='remainder')],
                        '两个被除数相差587−527=60，商多5而余数相同，说明多出了5个除数；除数为60÷5=12。527÷12=43……11，所以原余数是11。检验：587=12×48+11，且11<12。',3)
        second = written('application','思维拓展②：420位同学全部只在A、B两组中选择一组。A组人数先除以2，再乘3，最后加36，得到420。A组原来有多少人？现在从A组改选B组，要使A组人数少于B组，至少需要多少人改选？',
                         [field(256,label='A组原来人数',points=2,unit='人',identifier='original_a'),field(47,label='至少改选人数',points=3,unit='人',identifier='transfer')],
                         '逆推：(420−36)÷3×2=256（人），B组为420−256=164（人）。原来相差92人，每改选1人，两组差减少2。改选46人后两组都是210人，还没有“少于”；改选47人后A组209人、B组211人，因此至少47人。',3)
    else:
        first = written('application','思维拓展①：小林计算有余数的除法时，把被除数873误写成789，得到的商比正确的商小6，余数相同。正确的除数和余数分别是多少？',
                        [field(14,label='除数',points=3,identifier='divisor'),field(5,label='余数',points=2,identifier='remainder')],
                        '被除数减少873−789=84，商减少6而余数相同，说明减少了6个除数；除数是84÷6=14。873÷14=62……5，所以余数是5。检验：789=14×56+5，且5<14。',3)
        second = written('application','思维拓展②：科技社和阅读社共有504人，每人只参加一个社团。科技社人数先除以3，再加24，最后乘2，得到272。科技社原来有多少人？若只从科技社转入阅读社，要使科技社人数少于阅读社，至少转入多少人？',
                         [field(336,label='科技社原来人数',points=2,unit='人',identifier='original_a'),field(85,label='至少转入人数',points=3,unit='人',identifier='transfer')],
                         '先逆推：(272÷2−24)×3=336（人），阅读社为504−336=168（人）。原来相差168人，转入84人后两社都是252人，还不符合“少于”。转入85人后科技社251人、阅读社253人，所以至少转入85人。',8)
    first.update(difficulty='challenge',hints=hints_division)
    second.update(difficulty='challenge',hints=hints_transfer)
    return [first,second]


# One entry for each row in the publisher's learning-content table, in textbook order.
# Page ranges refer to the printed student book, not the online reader's page counter.
UNIT_TOPICS = {
    4: [
        ('40-42', '数位顺序表', '从个位起每四位分一级，依次是个级、万级、亿级。亿级有亿、十亿、百亿、千亿，向左每一位的计数单位都是右边的10倍。数位表示位置，数字乘计数单位才是它表示的数值。'),
        ('42-43', '多位数的读法', '先从右向左分级，再从高位读起。亿级和万级读完加上级名。每级末尾的0不读，中间连续的0只读一个“零”。'),
        ('44-45', '多位数的写法', '先写最高一级，其余每级都要写满四位，缺哪一位就补0。比如36个万和508个一，分级写成36 | 0508，合起来是360508。'),
        ('47', '整万、整亿数的改写', '以万或亿为单位，就是数一数有多少个万或亿。整万数去掉末尾4个0添“万”，整亿数去掉末尾8个0添“亿”。大小不变，用等号。'),
        ('48-49', '大数的近似数', '四舍五入到万位看千位，到亿位看千万位。小于5就舍去，满5向保留位进1，遇到9要继续进位。近似数用约等号，反推范围时用相邻的数检查两端。'),
    ],
    5: [
        ('52-54', '历史中的度量衡', '度量长短，量测容量，衡称轻重。古人用手掌、谷粒等作标准，单位大小不一，交易容易起争议。秦始皇统一了度量衡。同一个量包含多少个单位，就记作几。'),
        ('55-56', '成语中的度量衡', '先找出成语中的单位，再按当时的进率解释。古今的尺、斤、两不一定一样大。换算时要先查准采用哪套标准，再计算和比较。'),
        ('57', '主题墙报展', '把资料按长度、容量、质量分类，注明年代、单位和依据。同类的量先统一单位再比较。1千米等于1000米，1吨等于1000千克，1千克等于1000克，1升等于1000毫升。'),
    ],
    6: [
        ('58-59', '认识几分之一', '把一个物体平均分成几份，其中一份就是它的几分之一。每份必须同样大，只数块数不能判断。'),
        ('60-61', '认识几分之几', '分数线上面的分子表示取几份，下面的分母表示平均分成几份。3个1/5是3/5，先读分母，再读分子，读作“五分之三”。'),
        ('62', '同分母分数比较', '分母相同，每份一样大，分子越大，取的份数越多，分数越大。比较实际取出的量，还要看原来的整体是否一样大。'),
        ('63', '同分子分数比较', '分子相同且不为0，分母越大，分数越小。把同样大的饼分得越细，每份越小，取同样多份得到的也越少。'),
        ('64-65', '同分母分数加减', '每份的大小不变，只合并或拿走若干份，所以分母不变，只把分子相加减。比如2/9加3/9得到5/9。'),
        ('65-66', '凑成1与从1里减', '一个整体的所有份数合起来就是1。算1减几分之几时，先把1写成与它同分母的分数，如1等于8/8。'),
        ('69-70', '把一组物品看成整体', '一盒东西也可以看成一个整体。平均分成4组，一组占总数的1/4，三组占3/4。每一组可以有好几个物品。'),
        ('71-72', '部分占整体的几分之几', '先确定谁是整体，再看部分有多少。既可以逐个数，也可以按同样多的物品分组来数。例如10枚中有4枚，4/10和2/5一样大。'),
        ('73', '求整体的几分之几', '用总数除以分母，求出一份的数量，再乘分子，求出所取几份的数量。最后检查所求的量和单位。'),
        ('74-75', '带单位的分数', '几分之几米是具体的长度，整体是1米。比如1米有100厘米，1/4米就是25厘米。按同样的道理，1/2小时是30分钟。'),
    ],
    7: [
        ('78-80', '线段、直线和射线', '线段有两个端点，直线没有端点，射线有一个端点。线段AB与BA相同，直线AB与BA也相同。写射线时端点在前，射线AB和BA方向相反。'),
        ('81-83', '圆心、半径和直径', '圆上各点到圆心O的距离相等。圆心连到圆上的线段是半径，经过圆心且两端在圆上的线段是直径。同一个圆里，直径是半径的2倍。'),
        ('84', '用圆规画圆', '两脚间距取半径，针尖固定在圆心，笔尖绕一周。圆心决定位置，半径决定大小。画完换几个方向检查半径。'),
        ('85', '角的顶点和两条边', '从同一点引出的两条射线组成一个角。角AOB的顶点是O，边是射线OA和OB。边画长一些，张开的程度不变，角的大小就不变。'),
        ('86-87', '角度和特殊角', '角的计量单位是度。直角90°，平角180°，周角360°。锐角大于0°且小于90°，钝角大于90°且小于180°。要根据条件、标记或度数判断。'),
        ('88-89', '用量角器量角', '中心对顶点，零刻度线对一条边，从这条边的0°起读另一条边经过的刻度。先估计是锐角还是钝角，可以发现读错内外圈。'),
        ('90', '按要求画角', '先画一条射线，对齐量角器的中心和零刻度线，从0°起找到指定刻度并点上记号。移走量角器，从顶点经过记号画第二条射线。'),
        ('91-92', '三角形的内角和', '把三角形的三个内角剪下，顶点重合、不留空隙地拼起来，恰好是一个平角。用180°减去两个已知内角，就能求出第三个角。'),
        ('95-96', '尺规作图与周长', '用无刻度直尺画射线，用圆规量取线段的长度，保持开口不变，以射线端点为圆心画弧截取等长线段。首尾相接依次移三条边，总长就是三角形的周长。'),
        ('97-100', '三角形三边关系与距离', '连接两点的所有连线中，线段最短。线段的长度叫这两点之间的距离。三角形任意两边长度的和都大于第三边，恰好相等时三点在同一直线上。'),
    ],
}


# The response boxes are graded automatically. Construction and discussion need a separate check.
UNIT_ACTIVITIES = {
    7: ('用同一对点A、B，分三行画出线段AB、直线AB和射线BA，标清端点。',
        '线段只画到两端，直线越过两点向两边延长，射线BA从B出发经过A并继续延长。'),
    19: ('用圆规按题意画圆，标出圆心O、直径AB和另一条半径OP。',
         '圆规两脚相距3厘米。AB经过O，两端都在圆上。换几个方向检查，半径都应为3厘米。'),
    20: ('从右向左画一条射线作起始边，用量角器在上方画一个75°的角。',
         '起始边向左，从左侧0°读起，另一边应朝左上方。重测得到75°，若为105°应换一圈读。'),
    27: ('任画一个三角形并标记三个内角。在另外一张纸上剪下三个角，把顶点拼到一起。',
         '三个内角依次拼接后，外侧两条边在同一直线上，拼成一个平角。换一个形状的三角形再试，结果不变。'),
    28: ('在操作纸上用无刻度直尺和圆规，把AB、BC、CA依次移到同一条射线上，保留圆弧。没有打印时可先在纸上画三角形。',
         '从射线端点起，后一段从前一段的终点接着画。三段分别和原边等长，弧线保留，合起来等于原三角形的周长。'),
    29: ('设计一张度量衡小墙报。把“尺、斗、斤”按三类排好，再选一个成语，写出含义、换算依据和算式，讲给同伴听。',
         '尺归长度、斗归容量、斤归质量。写明资料出处和时代，算式要带单位。例如“半斤八两”比喻彼此差不多，按旧制一斤十六两，半斤就是八两。'),
}


def unit_practice():
    """Item numbers refer to the publisher's table for each unit, starting at 1."""
    def covers(question, *items):
        return dict(question, knowledge_items=list(items))

    def pair(a, b):
        return [field(a[1], label=a[0], unit=a[2], identifier='first', points=1),
                field(b[1], label=b[0], unit=b[2], identifier='second', points=1)]

    def word(key, label, answer, *other):
        return field(answer, label=label, fmt='text', identifier=key, points=1, accepted=[answer, *other])

    questions = [
        covers(choice('503020040 的正确读法是哪一个？', [
            '五亿三千零二万零四十', '五亿零三百零二万零四十',
            '五亿零三百二十万零四十', '五亿零三百零二万四千'],
            1, '从右往左分成 5 | 0302 | 0040。万级读“零三百零二万”，个级读“零四十”。连着的两个 0 只读一个“零”，末尾的 0 不读。', 4), 1, 2),
        covers(choice('2400000 ○ 240万，2396800 ○ 240万。两个圆圈依次填什么符号？', [
            '＝，＝', '≈，＝', '＝，≈', '≈，≈'],
            2, '240万就是2400000。2396800 比它少 3200，四舍五入到万位才得到240万，所以第二个圆圈用约等号。', 4), 4, 5),
        covers(choice('古人用尺量布长，用斗量米的容量，用秤称铜块的轻重。这三次测量依次对应什么？', [
            '度、量、衡', '量、度、衡', '衡、量、度', '度、衡、量'],
            0, '先辨认测量的对象。布的长短用“度”，斗能容纳多少米用“量”，铜块有多重用“衡”。', 5), 1),
        covers(choice('秦始皇统一度量衡。试想两地都写“布长五尺”，怎样判断两块布是否一样长？', [
            '数字相同，直接认定一样长', '所在地越远，布就一定越短',
            '都按今天的一尺来算', '查清两地尺的标准，统一单位后比较'],
            3, '如果两地的一尺长短不同，同是五尺也可能不一样长。秦朝统一度量衡，方便各地按共同的标准交易、比较和交流。', 5), 1),
        covers(choice('哪种分法能保证涂色部分占整张纸的 3/5？', [
            '随意分成5块，涂其中3块', '平均分成5份，涂其中3份',
            '平均分成8份，涂其中3份', '平均分成5份，涂其中2份'],
            1, '把同一张纸平均分成 5 份，每份才是整张纸的 1/5。涂 3 份就是 3/5。随意分成 5 块时，每块的面积可能不同。', 6), 1, 2),
        covers(choice('小宁喝了自己杯中原有果汁的 1/2，小雨喝了自己杯中原有果汁的 1/3。谁喝得多？', [
            '小宁一定多', '小雨一定多', '原来的果汁量未知，无法确定', '两人一样多'],
            2, '若两杯原来各有 300 毫升，小宁喝 150 毫升，小雨喝 100 毫升。若小雨杯中原有 600 毫升，他就喝了 200 毫升。比较实际喝掉的量还要看各自的整体。', 6), 4, 8),
        covers(choice('从 A 出发，经过 B，沿这个方向无限延伸。应该怎样表示这条线？', [
            '线段 AB', '直线 AB', '射线 BA', '射线 AB'],
            3, '只有一个端点的是射线，端点要写在前面。射线AB从A出发，射线BA从B出发，两条射线的方向相反。', 7), 1),
        covers(choice('一个角的两条边沿原方向画得更长了。小亮说它现在看起来像直角。下面哪句话正确？', [
            '张开的程度没变，是否为直角还需要依据', '边变长，角就变大',
            '只要看起来像直角，就是90°', '两条边一样长，才是直角'],
            0, '沿原方向延长不改变两条射线的方向。判断是不是直角，要看测量结果、已知条件或明确的直角标记。', 7), 4, 5),

        covers(written('fill', '几个一百亿合起来是一千亿？从个位向左数，千亿位是第几位？',
            pair(('一百亿的个数', 10, '个'), ('从右数第几位', 12, '位')),
            '每10个百亿是一千亿。个级、万级各有四位，再往左是亿位、十亿位、百亿位、千亿位，共12位。', 4), 1),
        covers(written('fill', '5803060 中，数字 8 在哪个数位上？这个数位的计数单位是什么？',
            [word('place', '数位', '十万位'), word('unit', '计数单位', '十万')],
            '写成 580 | 3060，万级的 8 在十万位。计数单位是十万，这个 8 表示 8 个十万，即 800000。', 4), 1),
        covers(written('fill', '一个数由 407 个万和 36 个一组成。写出这个数和其中数字 4 表示的数值。',
            pair(('组成的数', 4070036, ''), ('4 表示的数值', 4000000, '')),
            '万级写 407，个级要写满四位，36 前面补两个 0。4070036 的 4 在百万位，表示 4000000。', 4), 1, 3),
        covers(written('fill', '补上合适的单位。一杯果汁约 250（ ），上海到杭州的公路里程约 180（ ）。',
            [word('drink', '果汁容量', '毫升', 'mL', 'ml'), word('road', '公路里程', '千米', '公里', 'km')],
            '一杯饮料的容量通常用毫升表示，城市之间的路程通常用千米表示。先看量的种类，再看实际大小。', 5), 3),
        covers(written('fill', '古人曾借助手来量长短。量同一块90厘米长的木板，小宁一拃15厘米，小扬一拃18厘米。各量得几拃？',
            pair(('小宁', 6, '拃'), ('小扬', 5, '拃')),
            '用木板的长度除以每一拃的长度。90÷15＝6，90÷18＝5。同一块木板，作标准的一拃越短，量得的拃数越多。', 5), 1),
        covers(written('fill', '“半斤八两”说的是旧制。一斤旧制为16两，现制为10两。半斤按两种标准各是多少两？',
            pair(('旧制', 8, '两'), ('现制', 5, '两')),
            '旧制的一半是16÷2＝8两，现制的一半是10÷2＝5两。成语中的两种说法按旧制一样重，所以可用来比喻彼此差不多。', 5), 1, 2),
        covers(written('fill', '图中每一格占整条的几分之几？涂色部分占几分之几？写出并读一读这两个分数。',
            [field('1/8', label='一格', identifier='one', fmt='fraction', points=1),
             field('3/8', label='涂色部分', identifier='shaded', fmt='fraction', points=1)],
            '平均分成8格，每格占1/8，读作八分之一。涂色的3格占3/8，读作八分之三。分母是8，分子是3。', 6,
            ('math-g4-u47-strip', '从左到右依次为涂色、涂色、空白、空白、涂色、空白、空白、空白，各格等宽。')), 1, 2),
        covers(written('fill', '每组分数表示同一条绳子的一部分。分别写出每组较大的分数。',
            [field('7/9', label='4/9 和 7/9', identifier='same_bottom', fmt='fraction', points=1),
             field('3/5', label='3/8 和 3/5', identifier='same_top', fmt='fraction', points=1)],
            '同分母时每份一样大，7 份比 4 份多。同分子时都取 3 份，平均分成 5 份时每份比平均分成 8 份时大。', 6), 3, 4),
        covers(written('fill', '一盒24枚徽章，蓝色占总数的3/8。蓝色有几枚？其余徽章占总数的几分之几？',
            [field(9, label='蓝色', identifier='blue', unit='枚', points=1),
             field('5/8', label='其余占总数', identifier='rest', fmt='fraction', points=1)],
            '把24枚作为一个整体，平均分成8组，每组24÷8＝3枚。蓝色占3组，共3×3＝9枚。其余有15枚，占15/24，也就是5/8。', 6), 7, 8, 9),
        covers(written('fill', '把一个周角分成三个角，其中一个是平角，另一个是91°。第三个角是多少度？是什么角？',
            [field(89, label='度数', identifier='size', unit='度', points=1),
             word('type', '角的类别', '锐角')],
            '周角是360°，平角是180°。第三个角是360°－180°－91°＝89°，比直角小1°，是锐角。91°比直角大1°，是钝角。', 7), 5),
        covers(written('fill', '圆心是O，直径AB长6厘米，P是圆上另一点。OP长多少厘米？画这个圆时圆规两脚相距多少厘米？',
            pair(('OP', 3, '厘米'), ('两脚间距', 3, '厘米')),
            '直径AB经过圆心O，可分成两条等长的半径。OP也是半径，所以OP＝6÷2＝3厘米，圆规要张开3厘米。', 7), 2, 3),
        covers(written('fill', '量角器中心与 O 重合，OA 向右对准 0°。读出角 AOB 的度数。',
            [field(60, unit='度')], '从 OA 所在的右端 0° 起读，沿内圈到 OB 是 60°。外圈的 120° 是从左端起读的结果。', 7,
            ('math-g4-u47-protractor', '半圆量角器右端内圈为0度，外圈为180度。OB经过外圈120度与内圈60度的同一刻线。')), 4, 5, 6, 7),

        covers(written('calculation', '把 43000000 改写成以万为单位的数，把 5200000000 改写成以亿为单位的数。',
            [field(4300, label='第一项', unit='万', identifier='wan', points=2),
             field(52, label='第二项', unit='亿', identifier='yi', points=3)],
            '每 10000 个一组成一万，43000000＝4300万。每 100000000 个一组成一亿，5200000000＝52亿。两次改写都没有改变数的大小。', 4), 4),
        covers(written('calculation', '把 39996000 四舍五入到万位，把 749600000 四舍五入到亿位。',
            [field(4000, label='第一项约', unit='万', identifier='wan', points=3),
             field(7, label='第二项约', unit='亿', identifier='yi', points=2)],
            '3999万后面的千位是 6，进 1 后连续进位，得到约4000万。749600000 的千万位是 4，直接舍去尾数，约7亿。要一次看准所求数位，不要逐级取近似数。', 4), 5),
        covers(written('calculation', '古书写“长二十尺”。若一尺按23厘米或33厘米估算，分别长多少厘米？两种结果相差多少厘米？',
            [field(460, label='按23算', unit='厘米', identifier='old', points=2),
             field(660, label='按33算', unit='厘米', identifier='now', points=2),
             field(200, label='相差', unit='厘米', identifier='diff', points=1)],
            '20×23＝460厘米，20×33＝660厘米，660－460＝200厘米。也可以先看每尺相差10厘米，再乘20。选用哪把尺，要看资料的年代。', 5), 1, 2, 3),
        covers(written('calculation', '“雷霆万钧”形容威力极大。按1钧约合15千克算，万钧约合多少千克？约合多少吨？',
            [field(150000, label='约合', unit='千克', identifier='kg', points=3),
             field(150, label='约合', unit='吨', identifier='tons', points=2)],
            '万钧是10000钧。10000×15＝150000千克，150000÷1000＝150吨。成语借用重量来形容巨大的威力。', 5), 2, 3),
        covers(written('calculation', '计算 3/11＋5/11－2/11。',
            [field('6/11', fmt='fraction', points=5)], '每一份都是 1/11。3 份加上 5 份，再减去 2 份，还剩 6 份，因此结果是 6/11。', 6), 5),
        covers(written('calculation', '计算 1－3/10－1/10。再求给所得的分数加上几分之几就等于1。',
            [field('6/10', label='差', identifier='remain', fmt='fraction', points=3),
             field('4/10', label='还要加', identifier='add', fmt='fraction', points=2)],
            '把1写成10/10。10份减3份再减1份，剩6份，即6/10。再加4/10就凑满1。两空也可以填3/5和2/5。', 6), 5, 6),
        covers(written('calculation', '一个三角形有两个角分别是35°和39°。第三个角是多少度？属于哪一类角？',
            [field(106, label='第三个角', identifier='angle', unit='度', points=3),
             field('钝角', label='角的类别', identifier='type', fmt='text', points=2)],
            '三角形的三个内角合起来是一个平角。180°－35°－39°＝106°，大于90°且小于180°，所以这个角是钝角。', 7), 5, 8),
        covers(written('calculation', '三角形三边AB、BC、CA长4、5、7厘米。求周长及从A经B到C比直走多出的路程。把7改为9，还能围成三角形吗？',
            [field(16, label='周长', unit='厘米', identifier='perimeter', points=2),
             field(2, label='多走', unit='厘米', identifier='extra', points=2),
             word('possible', '能否围成', '不能', '不可以', '否', '不能围成', '不能围成三角形')],
            '周长4＋5＋7＝16厘米。A、C间距离是7厘米，绕行多走4＋5－7＝2厘米。换边后4＋5＝9，三点只能排成直线，不能围成三角形。', 7,
            ('math-g4-u47-triangle', '三角形的底边AC长7厘米，左边AB长4厘米，右边BC长5厘米。')), 9, 10),

        covers(written('application', '水壶里原有 2 升水。每杯倒 300 毫升，最多能倒满几杯？还剩多少毫升？',
            [field(6, label='倒满', unit='杯', identifier='cups', points=3),
             field(200, label='剩余', unit='毫升', identifier='left', points=2)],
            '先统一单位，2 升＝2000 毫升。2000÷300＝6……200。商是满杯数，余数是剩下的毫升数。200 毫升少于一杯，不能再算一整杯。', 5), 1, 3),
        covers(written('application', '书签彩带长1米，先用去3/10米，再用去2/10米。共用去几分之几米？剩下的彩带长多少厘米？',
            [field('5/10', label='用去', unit='米', fmt='fraction', identifier='used', points=2),
             field(50, label='剩下', unit='厘米', identifier='left', points=3)],
            '两次共用去5个1/10米，也就是5/10米。原长1米，还剩5/10米。把100厘米平均分成10份，每份10厘米，剩5份就是50厘米。', 6), 5, 6, 10),
        covers(written('application', '科技馆把一年参观总人次四舍五入到万位，公布为“约100万人次”。实际参观人次最少是多少？最多是多少？填精确的整数。',
            [field(995000, label='最少', unit='人次', identifier='least', points=2),
             field(1004999, label='最多', unit='人次', identifier='most', points=3)],
            '从 99 万开始，尾数至少达到 5000 才会进到 100 万，最小是 995000。超过 100 万后，尾数最多是 4999，所以最大是 1004999。再少 1 人次约为 99 万，再多 1 人次约为 101 万。', 4), 5),
        covers(written('application', 'A、O、B 在同一直线上，O 在 A 和 B 之间。平角内的射线从 OA 到 OB 依次为 OC、OD。已知角 AOD 是 112°，角 COB 是 123°。求角 COD 和角 AOC 的度数。',
            [field(55, label='角 COD', unit='度', identifier='overlap', points=3),
             field(57, label='角 AOC', unit='度', identifier='left', points=2)],
            '两个已知角拼起来覆盖整个平角，角 COD 被算了两次。112°＋123°－180°＝55°，这就是重复的部分。角 AOC＝112°－55°＝57°。也可以用 180°－123° 检验。', 7,
            ('math-g4-u47-overlap', 'OA 和 OB 是方向相反的射线，平角内从 OA 到 OB 依次是 OC、OD。角 AOD 和角 COB 共享角 COD。')), 4, 5),
    ]
    questions[-2].update(difficulty='challenge', hints=[
        '先想比100万少的数。从99万起，尾数至少是多少才能进一？',
        '再想比100万多的数。什么时候会进到101万？把这个数减1。'])
    questions[-1].update(difficulty='challenge', hints=[
        '沿着图中的两条弧线走一遍，哪一部分走了两遍？',
        '两个已知角相加后，比一个平角多出的度数恰好是重叠的角。'])
    for number, q in enumerate(questions, 1):
        q['id'] = f'q{number:02d}'
        if number in UNIT_ACTIVITIES:
            q['activity'], q['self_check'] = UNIT_ACTIVITIES[number]
    sections = []
    for unit, topics in UNIT_TOPICS.items():
        title = UNITS[unit - 1][0]
        points = [f'{name}（教材第{page}页）  {detail}' for page, name, detail in topics]
        here = [q for q in questions if q['unit'] == unit]
        assert len(here) == 8 and sum(q['points'] for q in here) == 25
        assert {n for q in here for n in q['knowledge_items']} == set(range(1, len(points) + 1))
        sections.append({'unit': unit, 'title': f'第{unit}单元 · {title}', 'items': points})
    return questions, sections


def add_unit_practice(papers, knowledge):
    questions, sections = unit_practice()
    pid = 'math-shanghai-grade4-term1-units4-7-2026'
    kid = 'math-grade4-term1-units4-7-points'
    common = dict(grade=4, term=1, scope='第4–7单元', edition=EDITION)
    meta = dict(common, id=pid, title='上海四年级上册数学 · 2026新版单元练习（第4–7单元）', time_minutes=50)
    references = [{'label': '上海教育出版社《数学教学参考资料 四年级上册》电子版第10-11、86、107、119、153页',
                   'url': 'https://www.iseph.com/377775673404100608/channel?pageId=597341'},
                  {'label': '上海教育出版社《数学 四年级上册》五·四学制，第40至102页',
                   'url': 'https://www.iseph.com/'}]
    note = '前30题90分，最后2道思维拓展共10分。各空分别计分，分数可不约分。另有6项动手任务，可在纸上完成，交卷后自检，不计入分数。'
    data = dict(meta, schema_version=1, subject='math', grading_note=note, references=references,
                knowledge_sections=sections, questions=questions)
    (CONTENT / 'papers' / f'{pid}.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    base = '/static/subject-content/math/math-grade4-term1-units4-7'
    papers.append(dict(meta, exam_kind='practice', question_count=len(questions), interactive=True, knowledge_id=kid,
                       description='每单元8题、25分，含2道思维拓展。另配6项动手任务。交卷后按单元回顾28个知识点，查看题目解析和操作自检。',
                       pdf_url=base + '-2026.pdf'))
    knowledge.append(dict(common, id=kid, title='上海四年级上册数学 · 第4–7单元知识点梳理（2026新版）',
                          description='对照上教版教学参考资料，整理13节的28项学习内容，标注教材页码。',
                          pdf_url=base + '-knowledge-2026.pdf',
                          sections=[{'title': s['title'], 'items': s['items']} for s in sections]))


def build():
    (CONTENT/'papers').mkdir(parents=True,exist_ok=True)
    STATIC.mkdir(parents=True,exist_ok=True)
    papers, knowledge = [], []
    for kind, scope, start, end, questions in [('midterm','第1–4单元',1,4,midterm()),('final','全册第1–9单元',1,9,final())]:
        questions.extend(challenge_questions(kind))
        paper_id=f'math-shanghai-grade4-term1-{kind}-2026'
        title=f'上海四年级上册数学 · 2026新版{ "期中练习（第1–4单元）" if kind=="midterm" else "期末综合练习（全册）"}'
        for i,question in enumerate(questions,1): question['id']=f'q{i:02d}'
        assert len(questions)==32 and sum(question['points'] for question in questions)==100
        data={'schema_version':1,'subject':'math','id':paper_id,'title':title,'grade':4,'term':1,'scope':scope,'edition':EDITION,
              'time_minutes':45 if kind=='midterm' else 60,'grading_note':NOTE,'references':REFERENCES,'questions':questions}
        (CONTENT/'papers'/f'{paper_id}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
        knowledge_id=f'math-grade4-term1-{kind}-points'
        papers.append({'id':paper_id,'title':title,'grade':4,'term':1,'exam_kind':kind,'scope':scope,'edition':EDITION,
                       'description':'32道原创题：8道选择、12道填空、8道计算、4道应用，其中最后2题为思维拓展。基础90分、拓展10分；分栏小题可分别得分。',
                       'question_count':32,'time_minutes':data['time_minutes'],'interactive':True,'knowledge_id':knowledge_id,
                       'pdf_url':f'/static/subject-content/math/math-grade4-term1-{kind}-2026.pdf'})
        knowledge.append({'id':knowledge_id,'title':f'上海四年级上册数学 · {"期中" if kind=="midterm" else "期末"}知识点梳理（2026新版）',
                          'grade':4,'term':1,'scope':scope,'edition':EDITION,
                          'description':'按2026秋新版公开目录整理核心方法和易错点，例题均为原创；完整课本内容与学校进度以教师要求为准。',
                          'pdf_url':f'/static/subject-content/math/math-grade4-term1-{kind}-knowledge-2026.pdf',
                          'sections':[{'title':f'第{i}单元 · {UNITS[i-1][0]}','items':UNITS[i-1][1]} for i in range(start,end+1)] + [
                              {'title':'思维拓展 · 差量、逆推与临界条件','items':[
                                  '拓展练习用来挑战思考。可以先完成前30题的基础部分，再尝试最后两题；基础90分、拓展10分，合计100分。',
                                  '商与余数：被除数=除数×商+余数。同一除数、相同余数时，被除数的差=除数×商的差。先求除数，再代回原式求余数。',
                                  '逆推：从最后得到的结果出发，按相反顺序做相反运算。例如先除再乘、最后加数，倒着推时先减去最后加数。',
                                  '人数转移：1人从A组转到B组时，A少1、B多1，两组人数之差减少2；不是只减少1。',
                                  '临界判断：“少于”不包括相等。找到人数相等或刚好跨过相等的位置，再检验转移前后人数和总数是否都满足条件。',
                                  '遇到较难题，可先完成基础部分，再依次查看思路提示。订正时说清为什么少转1人不行，比只记住答案更重要。',
                              ]}]})
    add_unit_practice(papers, knowledge)
    (CONTENT/'catalog.json').write_text(json.dumps({'schema_version':1,'subject':'math','papers':papers,'knowledge':knowledge},ensure_ascii=False,indent=2)+'\n')
    svg_start='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 300"><rect width="420" height="300" rx="18" fill="#f4f8ff"/><g font-family="sans-serif" fill="#24436d" font-size="16">'
    compass='<path d="M376 72V26l-8 12m8-12 8 12" fill="none" stroke="#3768a9" stroke-width="3"/><text x="367" y="20">北</text><text x="20" y="286" font-size="13">上北下南，左西右东（位置示意）</text>'
    def label(x,y,name):
        return f'<circle cx="{x}" cy="{y}" r="7" fill="#4b82d2"/><text x="{x+12}" y="{y+5}">{name}</text>'
    (STATIC/'math-g4-midterm-map.svg').write_text(svg_start+compass+label(160,150,'学校')+label(290,65,'图书馆')+label(160,240,'公园')+label(290,150,'书店')+'</g></svg>')
    (STATIC/'math-g4-final-map.svg').write_text(svg_start+compass+label(95,80,'校门')+label(225,190,'操场')+'</g></svg>')
    (STATIC/'math-g4-straight-angle.svg').write_text('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 240"><rect width="420" height="240" rx="18" fill="#f4f8ff"/><g stroke="#3768a9" stroke-width="3" fill="none"><path d="M30 180H390M210 180L270 32"/><path d="M265 180A55 55 0 0 0 230.6 129" stroke-width="2"/><path d="M145 180A65 65 0 0 1 234.3 119.7" stroke-width="2" stroke="#d87a42"/></g><g font-family="sans-serif" font-size="18" fill="#24436d"><text x="25" y="207">A</text><text x="202" y="207">O</text><text x="384" y="207">B</text><text x="275" y="30">C</text><text x="265" y="137">68°</text><text x="144" y="122">?°</text><text x="30" y="230" font-size="13">A、O、B在同一直线上；图形不按角度精确绘制。</text></g></svg>''')
    print(f'Built {len(papers)} papers and matching knowledge booklets.')


if __name__=='__main__': build()
