"""Illustrate transactions, school documents, and measurement units."""

from string import ascii_uppercase

from PIL import ImageFont

from word_image_concepts import motif
from word_image_measures import number_label
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, WHITE, arrow, curve, scenery, star


RECORD_SCENES = {
    'money': ('不同大小的钞票和硬币放在一起', '货币|纸币|钞票|货币单位|币种|现金货币'),
    'dollar': ('一张面值为一的美元纸币带有货币符号', '美元|一美元|美金|美钞'),
    'pound': ('纸币上有英镑的货币符号', '英镑|一英镑'),
    'dime': ('一枚刻着数字十的银色硬币', '一角硬币|十美分硬币|一角钱'),
    'token': ('一枚游戏代币有特殊的齿纹和图形', '代币|游戏币|兑换代币|替代货币的小币'),
    'coinage': ('送入模具的金属圆片压出了硬币图案', '造币|铸币厂|铸造硬币'),
    'account': ('一份有存入、取出和结余栏目的账户记录', '账户|银行账户|账目账户|户头'),
    'bill': ('列出各项费用的账单下方标出应付总额', '账单|费用单|结账单|账单票据'),
    'receipt': ('买家付款之后拿到写有交易记录的收据', '收条|付款凭据|交易收据'),
    'budget': ('把一叠的钱分到几项有计划的开支中', '预算|编预算|预算的|制订预算|制定预算|预算计划'),
    'pay': ('钱从付款者移交给对方，之后盖上确认标记', '支付|付款|付钱|付费|支付费用|结付|交费'),
    'charge': ('价格牌指向需支付的费用', '收费|收取费用|需付费|收费的|收取手续费'),
    'free': ('商品价签显示费用为零', '免费的|免费|免费使用|免费获得|不收费'),
    'discount': ('划掉原价之后，新的价格变得更低', '折扣|打折|折价|减价|优惠降价|降价出售'),
    'bargain': ('一件商品的标价比旁边的常规价签低', '便宜货|物美价廉的东西|廉价商品|低价好货'),
    'price': ('带绳子的商品价签显示一项价格', '标价|商品价格'),
    'sell': ('商品交给买家，钱币从相反方向交给卖家', '出售|售卖|卖|卖出|卖货'),
    'retail': ('整箱货物拆开后，顾客一次买走其中一件', '零售|零售商|零售的|零卖'),
    'wholesale': ('商家成箱购买一大批相同货物', '批发|批发的|批发商品|批发业务'),
    'promotion': ('商店橱窗展示醒目的促销价签', '促销|促销活动|商品推广活动|商品特惠'),
    'debt': ('两人之间立着一张未还清的欠款单', '债务|欠债|债务人|欠款|负债|欠钱'),
    'loan': ('收到一笔钱后，另有一份约定还款的文件', '贷款|借贷资金|借款|借贷|贷款业务'),
    'mortgage': ('房产图和有还款期限的贷款文件放在一起', '抵押贷款|房屋抵押贷款|按揭|房屋按揭'),
    'interest': ('借来的本金之外，还要额外还一小笔钱', '利息|借款利息|利息费用|额外的利息'),
    'deposit': ('交出少量作为保证的钱，旁边出现一把房门钥匙', '押金|保证金|抵押保证金|租房押金'),
    'bankruptcy': ('一叠待付账单旁边是空的钱包', '破产|破产的|使破产|倒闭|因破产关闭'),
    'insurance': ('保单上的护盾覆盖在可能受损的物品图标上', '保险|保险单|购买保险|保险合同|财产保险'),
    'premium': ('为得到保单上的保障，交了一笔保险费用', '保险费|保费|保险费用'),
    'compensate': ('受损的物件和为它付出的赔偿款画在一起', '赔偿|补偿；赔偿|赔付|补偿损失|赔偿金'),
    'grant': ('批准的项目文件领到一笔专门的资金', '拨款，补助金|拨款，占用|补助金|拨款|资助款'),
    'invest': ('投入的钱指向一项可以随时间增长的项目', '投资|投资者|投入资金|投资资金'),
    'portfolio': ('总资金分成不同份额，分别放进三类投资', '投资组合|资产组合|投资搭配'),
    'stock': ('股价图旁放着一份可交易的持股凭证', '股票|股票交易|股权凭证'),
    'bond': ('用还款文件、有期限的日历和币值表现债券', '债券|债券凭证|债务证券'),
    'profit': ('从收入中扣掉成本后，还剩下一些钱', '盈利的|利润|收益超过成本|赢利'),
    'loss': ('从投入的钱中损失了一些，剩下的金额较少', '损失|亏损|经济损失|亏损额'),
    'tax': ('个人收入中有一部分按规定交给公共机构', '税|税款|征税|税收|纳税|纳税人|缴税|收税'),
    'tariff': ('商品通过边界时，需要缴纳一笔关税', '关税|进口关税|货物关税'),
    'payroll': ('工资表按人员列出一笔笔需要发放的报酬', '工资单|薪资表|工资表|工资发放清单'),
    'pay-split': ('同一张账单分成两份，两个人各交一份', '各自付账|各付各的|各人付自己的账'),
    'degree': ('一份毕业文凭有绳带和印章，旁边是学位帽', '毕业文凭|文凭|学位证书|学历证书'),
    'graduation': ('几顶学位帽从毕业生上方向上飞起', '毕业典礼|毕业|毕业生|毕业仪式'),
    'exam': ('在计时条件下完成一张有多道题的试卷', '考试|小测验|测验|进行考试|考试考核'),
    'transcript': ('几门学科对应不同的分数，列在一张成绩单上', '成绩单|考试成绩|测验分数|考试成绩表|成绩记录'),
    'homework': ('家里的课桌上有摊开的练习纸和一支铅笔', '家庭作业|课后作业|作业|回家作业'),
    'course': ('按几次上课时间排好一门课程的学习内容', '课程|教学课程|一门课|课业课程'),
    'syllabus': ('一份文档把每一阶段要学的主题排成提纲', '教学大纲|课程大纲|授课提纲|课程纲要'),
    'elective': ('两门候选课程中选中了一门加进课表', '选修的|选修课|可选修的|选修'),
    'semester': ('两段相邻的学期各含若干上课周', '学期|半年学期|一学期|学期课程'),
    'thesis': ('一册有章节和引用线的论文旁放着查阅过的资料', '论文|学位论文|专题论文，专著|研究论文|论文正文'),
    'composition': ('一张有题目和几段正文的作文纸，旁边有写作用的笔', '作文|写作文|作文练习|习作'),
    'alphabet': ('一行一行地列出字母表中的字母', '字母表|字母的|按字母顺序的|英文字母表'),
    'initial': ('单词开头的第一个字母被用颜色标出', '首字母|起首字母|开头的字母|头一个字母|字母'),
    'abbreviation': ('一串字符在删掉中间部分后，保留了较短的写法', '缩写|缩略写法|简写|缩略语|简称写法'),
    'spelling': ('按正确的先后顺序排列几个字母', '拼写|正确拼写|拼出单词|拼字'),
    'glossary': ('两列内容中左边列词，右边列相应释义', '词汇表|词汇|术语表|词目表|词语汇总'),
    'grammar': ('句子从几个部分拼起来，并用下方的线条标出语法结构', '语法|语法的|句法|语法结构'),
    'grammar-error': ('句子中位置放错的一块用叉号指出', '语法错误|语法不正确|错误的句子结构'),
    'tense': ('几种时间的标记指向过去、现在与将来的三个点', '时态|语法时态'),
    'centimeter': ('标尺上从零点到下一大格的距离被标出', '厘米|公分|一厘米'),
    'millimeter': ('放大后的刻度尺上，只标出最相邻的两道小刻度', '毫米|一毫米|毫米长度'),
    'kilometer': ('地图上两个地点之间的路段标为一个千米长的单位', '千米|公里|一公里|一千米'),
    'liter': ('带刻度的容器里装到一升的位置', '升|公升|一升|一公升'),
    'kilogram': ('秤上放着一个用作标定的一千克砝码', '千克|公斤|一千克|一公斤'),
    'foot': ('十二道小格之间的一整段代表一英尺', '英尺|一英尺'),
    'inch': ('刻度尺上箭头标出一英寸的范围', '英寸|一英寸|寸（长度单位）'),
    'mile': ('地图上用一段路表示一个距离单位', '英里|一英里'),
    'ton': ('大吊钩下方悬挂一个表示一吨重的标准大砝码', '吨|一吨|吨位'),
}


def record_scene(kind):
    art = scenery('#eaf0e6', '#dbe5d7', '#c9d8ca')

    def panel(x,y,w,h,fill=WHITE):
        art.rect((x,y,x+w,y+h),fill,INK,4,radius=8)

    def oval(x,y,r,fill=GOLD):
        art.ellipse((x-r,y-r,x+r,y+r),fill,INK,3)

    def bill(x,y,w=120,h=59,fill=GREEN):
        panel(x,y,w,h,fill)
        art.rect((x+8,y+7,x+w-8,y+h-7),None,TEAL,3,radius=3)
        oval(x+w/2,y+h/2,min(w,h)*.21,TAN)

    def rows(x,y,count=3,spacing=26,color=TEAL,w=100):
        for i in range(count):
            art.line([(x,y+i*spacing),(x+w,y+i*spacing)],color,4)

    def check(x,y,color=TEAL):
        art.line([(x-10,y),(x-3,y+9),(x+13,y-11)],color,6)

    def cross(x,y):
        art.line([(x-9,y-9),(x+9,y+9)],CORAL,5)
        art.line([(x-9,y+9),(x+9,y-9)],CORAL,5)

    def cap(x,y,scale=1):
        art.polygon([(x-52*scale,y),(x,y-24*scale),(x+52*scale,y),(x,y+23*scale)],INK,INK,3)
        art.line([(x,y),(x+38*scale,y+15*scale),(x+38*scale,y+52*scale)],GOLD,4)

    def cube(x,y,w,color=TAN):
        panel(x,y,w,w*.76,color)
        art.line([(x+w/2,y+3),(x+w/2,y+w*.31)],GOLD,6)

    def label(text, x, y, size, fill=INK):
        font = ImageFont.load_default(size * SCALE)
        art.draw.text(art.box((x, y)), text, font=font, fill=fill, anchor='mm')

    if kind in {'money','dollar','pound','dime','token','coinage','price','bargain','discount','free','charge'}:
        if kind in {'money','dollar','pound'}:
            bill(94,112,254,123)
            if kind=='money':
                bill(169,171,189,105,BLUE)
                for x,y in ((93,236),(143,251),(344,239)):
                    oval(x,y,18)
            else:
                art.ellipse((172,132,273,216),TAN,INK,3)
                if kind=='dollar':
                    shape=curve([(239,149),(210,132),(186,171),(224,173),(256,175),
                                 (250,214),(203,202)])
                    art.line(shape,INK,7)
                    art.line([(221,142),(221,210)],INK,5)
                else:
                    label('£',222,172,69)
                number_label(art,1,286,169,.95)
        elif kind in {'dime','token','coinage'}:
            oval(240,173,99,BLUE if kind=='dime' else GOLD)
            oval(240,173,78,'#c6d7da' if kind=='dime' else '#e5bd68')
            if kind=='dime':
                number_label(art,10,196,138,2.1,INK)
            else:
                star(art,240,176,49,CORAL)
            if kind=='coinage':
                panel(171,74,143,28,BLUE)
                arrow(art,(240,102),(240,133),CORAL,6)
        else:
            positions=(95,272) if kind in {'bargain','discount'} else (154,)
            for x in positions:
                art.polygon([(x,128),(x+58,104),(x+139,142),(x+139,219),(x,219)],TAN,INK,4)
                oval(x+41,131,7,WHITE)
                price = 0 if kind=='free' else 12 if x==272 else 24
                number_label(art,price,x+24,154,1.22,INK)
            if kind in {'bargain','discount'}:
                arrow(art,(229,178),(267,178),TEAL,6)
                art.line([(108,193),(194,150)],CORAL,5)
            elif kind=='charge':
                oval(357,191,26)
                arrow(art,(301,191),(325,191),TEAL,6)
    elif kind in {'account','bill','receipt','budget','pay','pay-split','compensate','grant','payroll',
                  'tax','tariff','transcript','thesis','composition','glossary'}:
        panel(100,62,280,238)
        if kind=='budget':
            for x in (135,214,295):
                panel(x,161,54,88,BLUE)
                oval(x+27,197,15)
            bill(166,91,144,54)
        elif kind in {'pay','pay-split','compensate','grant','tax','tariff'}:
            bill(120,138,103,55)
            arrow(art,(231,165),(273,165),TEAL,6)
            motif(art, 'shield' if kind=='tax' else 'document', 318,171,.75)
            if kind=='pay-split':
                art.line([(240,100),(240,136)],INK,4)
                for x in (160,316):
                    oval(x,231,17)
            elif kind=='tariff':
                art.line([(245,100),(245,227)],INK,4)
                cube(270,216,47)
            elif kind=='compensate':
                art.polygon([(145,221),(173,226),(192,262),(134,259)],TAN,INK,4)
                art.line([(154,220),(159,236),(149,251)],CORAL,4)
            elif kind=='grant':
                star(art,318,232,18,GOLD)
        else:
            rows(126,103,1,w=151,color=CORAL)
            if kind in {'account','payroll','transcript','glossary'}:
                art.line([(233,125),(233,266)],INK,4)
                rows(124,144,4,w=89)
                rows(253,144,4,w=82,color=BLUE)
                if kind=='transcript':
                    for i, n in enumerate((96,91,97)):
                        label(str(n),312,136+i*34,27,CORAL)
                    for y in (153,187,221):
                        art.line([(252,y),(348,y)],'#a2bfb8',2)
            else:
                rows(125,140,4,w=183)
                if kind=='thesis':
                    panel(209,192,143,70,TEAL)
                    rows(220,211,2,w=103,color=WHITE)
                elif kind=='composition':
                    art.line([(329,139),(267,248)],CORAL,14)
                elif kind=='receipt':
                    check(326,246)
                else:
                    art.line([(130,244),(348,244)],INK,5)
                    number_label(art,36,277,255,.66)
    elif kind in {'sell','retail','wholesale','promotion','debt','loan','mortgage','interest','deposit','bankruptcy',
                  'insurance','premium','invest','portfolio','stock','bond','profit','loss'}:
        panel(58,80,364,203)
        if kind in {'retail','wholesale','promotion','sell'}:
            if kind=='wholesale':
                for x,y in ((111,130),(209,130),(309,130),(120,204),(221,204),(318,204)):
                    cube(x,y,47)
            elif kind=='retail':
                for x,y in ((99,176),(149,176),(116,128)):
                    cube(x,y,38)
                arrow(art,(196,183),(273,183),TEAL,6)
                cube(298,159,56)
            elif kind=='promotion':
                for x in (121,260):
                    panel(x,109,91,130,TAN)
                art.polygon([(109,107),(355,107),(374,143),(91,143)],CORAL,INK,4)
                star(art,236,208,40,GOLD)
            else:
                cube(109,117,82)
                bill(273,194,104,49)
                arrow(art,(204,149),(284,149),TEAL,6)
                arrow(art,(270,217),(196,217),CORAL,6)
        elif kind in {'bankruptcy','debt','loan','mortgage','interest','deposit','insurance','premium','bond'}:
            if kind=='bankruptcy':
                motif(art,'empty-wallet',148,181,.88)
                motif(art,'document',326,171,.84)
                cross(372,225)
            elif kind in {'insurance','premium'}:
                motif(art,'document',173,169,.95)
                motif(art,'shield',322,163,.85)
                if kind=='premium':
                    oval(318,232,20)
            elif kind in {'interest','deposit'}:
                bill(102,126,126,61)
                if kind=='interest':
                    bill(277,126,89,51)
                    for x in (297,330,362):
                        oval(x,220,11)
                    arrow(art,(231,156),(270,156),TEAL,5)
                else:
                    oval(315,158,25)
                    art.line([(336,170),(375,206),(387,192)],INK,11)
            else:
                motif(art,'document',147,175,.9)
                if kind=='mortgage':
                    art.polygon([(265,154),(321,106),(375,153),(375,233),(265,233)],TAN,INK,4)
                    panel(304,180,32,52,BLUE)
                elif kind=='bond':
                    motif(art,'calendar',327,157,.72)
                    oval(356,220,16)
                else:
                    bill(262,135,116,59)
                    if kind=='loan':
                        arrow(art,(290,223),(213,223),CORAL,6)
                    else:
                        cross(346,226)
        elif kind=='profit':
            for x,count in ((120,5),(236,3),(354,2)):
                for row in range(count):
                    oval(x,229-row*18,12)
            art.line([(169,185),(190,185)],INK,5)
            for y in (180,193):
                art.line([(288,y),(310,y)],INK,5)
        elif kind=='invest':
            bill(106,152,102,52)
            arrow(art,(211,181),(261,181),TEAL,6)
            motif(art,'plant',326,172,1.05)
        else:
            for i,x in enumerate((124,231,337)):
                n = {'loss':(5,3,2),'stock':(2,3,4),'portfolio':(3,5,2)}[kind][i]
                for row in range(n):
                    oval(x,228-row*18,13,GOLD if i!=1 else TAN)
            if kind=='portfolio':
                art.line([(122,128),(238,102),(337,139)],TEAL,5)
            elif kind=='stock':
                art.line([(109,163),(165,134),(240,154),(292,116),(364,105)],CORAL,6)
            else:
                arrow(art,(123,138),(342,120 if kind!='loss' else 190),CORAL,6)
    elif kind in {'degree','graduation','exam','homework','course','syllabus','elective','semester','alphabet',
                  'initial','abbreviation','spelling','grammar','grammar-error','tense'}:
        panel(65,72,350,219)
        if kind=='degree':
            motif(art,'document',158,176,1.16)
            cap(328,171,.88)
            oval(169,225,14,CORAL)
        elif kind=='graduation':
            for x,y in ((133,194),(241,122),(346,179)):
                cap(x,y,.66)
        elif kind in {'exam','homework','course','syllabus','elective','semester'}:
            if kind in {'exam','homework','syllabus'}:
                rows(101,128,5,w=192)
                if kind=='exam':
                    motif(art,'clock',344,140,.66)
                    for y in (172,200,229):
                        check(334,y)
                elif kind=='homework':
                    art.line([(352,114),(281,239)],TAN,17)
                else:
                    for i,y in enumerate((128,155,182,209,236),1):
                        number_label(art,i,324,y-11,.54)
            else:
                for i,x in enumerate((97,251)):
                    panel(x,113,131,126,TAN if i==0 else '#c5dbd0')
                    rows(x+17,151,3,w=80)
                if kind=='elective':
                    check(349,213)
                    cross(198,213)
                elif kind=='semester':
                    art.line([(240,104),(240,255)],CORAL,4)
        elif kind=='alphabet':
            for i, letter in enumerate(ascii_uppercase):
                row, column = divmod(i, 7)
                label(letter,106+44*column,114+43*row,30,TEAL)
        elif kind=='abbreviation':
            label('JANUARY',240,122,41,INK)
            arrow(art,(240,156),(240,190),TEAL,6)
            label('JAN',240,226,42,CORAL)
        elif kind in {'initial','spelling','grammar','grammar-error'}:
            values = [BLUE,TEAL,TAN,BLUE]
            if kind=='initial':
                values[0]=GOLD
            if kind=='grammar-error':
                values[2]=CORAL
            for i,(x,fill) in enumerate(zip((94,169,244,319),values,strict=True)):
                panel(x,129,53,62,fill)
                if kind in {'initial','spelling'}:
                    label('BEAR'[i],x+27,158,33)
            if kind in {'grammar','grammar-error'}:
                art.line([(116,216),(116,238),(340,238),(340,216)],TEAL,5)
                if kind=='grammar-error':
                    cross(270,215)
            elif kind=='spelling':
                arrow(art,(112,224),(362,224),TEAL,6)
        else:
            arrow(art,(91,193),(380,193),TEAL,6)
            for i,x in enumerate((124,237,348)):
                oval(x,193,11,(CORAL,GOLD,BLUE)[i])
                motif(art,'sun' if i==2 else 'clock',x,141,.47)
    elif kind in {'centimeter','millimeter','kilometer','liter','kilogram','foot','inch','mile','ton'}:
        panel(61,75,357,212)
        if kind in {'centimeter','millimeter','foot','inch'}:
            panel(83,128,313,81,TAN)
            count = 12 if kind in {'foot','inch'} else 10
            for i in range(count+1):
                x=98+i*(282/count)
                art.line([(x,132),(x,171 if i in {0,count} else 153)],INK,3)
            right = 380 if kind in {'centimeter','foot'} else 98+282/count
            art.line([(98,220),(98,240),(right,240),(right,220)],CORAL,5)
        elif kind in {'kilometer','mile'}:
            art.line(curve([(99,181),(141,106),(213,247),(365,181)]),TEAL,13)
            for x in (101,366):
                oval(x,180,18,GOLD)
            label('1000 m' if kind=='kilometer' else '≈ 1609 m',240,233,39)
        elif kind=='liter':
            art.polygon([(164,106),(317,106),(302,253),(177,253)],'#c3dfd9',INK,4)
            art.polygon([(171,155),(308,155),(299,249),(181,249)],BLUE,INK,3)
            for y in (147,173,201,231):
                art.line([(286,y),(306,y)],INK,3)
            number_label(art,1,214,165,1.44,WHITE)
        else:
            art.polygon([(170,249),(195,137),(284,137),(310,249)],BLUE,INK,4)
            art.ellipse((213,108,269,150),None,INK,9)
            number_label(art,1000 if kind=='ton' else 1,194 if kind=='ton' else 230,172,
                         .97 if kind=='ton' else 1.6,WHITE)
    else:
        raise ValueError(kind)
    return art.frame()
