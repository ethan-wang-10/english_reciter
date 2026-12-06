"""Illustrate work through its setting, tools, and characteristic actions."""

from word_image_concepts import motif
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve,
    person, pointing_arm, scenery,
)


WORK_SCENES = {
    'announcer': ('播音员戴着耳机，在话筒和节目单前报幕', '播音员|广播节目播音员'),
    'commentator': ('坐在话筒前的评论员解说球场上的比赛', '评论员|体育评论员'),
    'auditor': ('审计员对照账页，用红圈标出不一致的一栏', '审计员|审计师|查账员'),
    'assessor': ('评估员对照房屋和估值表检查房产价值', '评估员|估价员|估价师'),
    'cashier': ('收银员把商品递到扫码枪前，收银机旁放着小票', '收银员|收款员'),
    'teller': ('银行柜台上的出纳员点数一叠现钞', '出纳员|银行出纳员|银行柜员'),
    'receptionist': ('前台接待员在登记簿旁迎接来客', '接待员|前台接待员|酒店接待人员'),
    'registrar': ('登记员把一张新登记表归入成排的档案', '登记员|注册登记人员'),
    'switchboard': ('电话接线员接听耳麦并接通交换台上的两端', '电话接线员|接线员'),
    'translator': ('翻译人员将一张纸上的内容写成另一种语言', '翻译员|笔译员|笔译人员|翻译人员'),
    'interpreter': ('口译员听一位讲话者说话，再用另一种语言传达给听众', '口译员|口译人员|口头翻译员'),
    'typist': ('打字员按下打字机的按键，一行行字出现在装入的纸上', '打字员|打字人员'),
    'developer': ('软件开发人员在一块屏幕上编辑程序，在另一块屏幕上检查运行效果', '软件开发人员|程序开发人员'),
    'banking': ('银行柜台办理存取款，柜台后有保险柜和记账设备', '银行业|银行业务'),
    'entrepreneur': ('创业者把自己开发的产品摆上新店的柜台', '创业者|企业家|创业经营者'),
    'salesperson': ('售货员从衣架上取下商品给顾客看', '售货员|女售货员|销售员|商品推销员'),
    'demonstrator': ('推销员当着顾客的面演示一台设备怎样运转', '推销员|产品推销员'),
    'buyer': ('买家在挑选商品后，把钱交给柜台另一边的人', '买家|购买者|买方'),
    'vendor': ('卖家站在摊位里面，向对方递出已经买下的商品', '卖家|卖方'),
    'hotel-porter': ('搬运工推着载有几只旅行箱的行李车', '行李搬运工|行李员'),
    'flight-attendant': ('飞机客舱里的乘务员把饮料递给坐在舷窗旁的旅客', '乘务员|女乘务员|空乘人员|空中乘务员'),
    'bus-driver': ('透过公交车的前窗可以看见司机握着方向盘', '公交车司机|公共汽车司机|巴士司机'),
    'sailor': ('海员站在甲板上，旁边是航海舵轮和绳索', '海员|水手'),
    'ship-crew': ('一艘船的甲板上站着一起工作的几位船员', '全体船员|全船船员'),
    'diver': ('潜水员戴着潜水面镜，背着气瓶在水下游过珊瑚', '潜水员|潜水者'),
    'balloonist': ('气球驾驶员站在热气球下面的吊篮里', '气球驾驶员|热气球驾驶员'),
    'lookout': ('瞭望员举起双筒望远镜，在船头观察远处的陆地', '瞭望员|守望员'),
    'explorer': ('探险家在远离道路的山地，对照指南针绘制路线', '探险家|探险者'),
    'mountaineer': ('登山家在有积雪的山坡上沿绳索攀登', '登山家|登山运动员'),
    'woodworker': ('木匠在工作台上用锯子切木板', '木匠|木工|木工师傅'),
    'artisan': ('工匠用刻刀修整一只木碗，工作台上留有木屑', '工匠|手工艺人|手艺人'),
    'stonemason': ('石匠把修整过的石块砌成一道石墙', '石匠|石工|石砌工'),
    'sculptor': ('雕塑家正在用工具把塑坯上的人像修出轮廓', '雕塑家|雕塑师'),
    'tailor': ('裁缝用软尺量放在工作台上的布料，旁边有一卷缝线', '裁缝|裁缝师'),
    'surgeon': ('外科医生在手术灯和无菌器械旁为病人做手术', '外科医生|外科医师'),
    'psychiatrist': ('精神科医生坐在诊室里询问来访者，并记录评估结果', '精神科医生|精神科医师'),
    'researcher': ('研究员在笔记本上记录实验测量值，并对照图表查看结果', '研究员|科研人员|研究人员'),
    'inventor': ('发明人把草图中的想法做成一个可以试用的原型', '发明家|发明者'),
    'inspector': ('检查员用清单逐项核查设备上的安全标志和防护罩', '检查员|检验员|稽查员'),
    'investigator': ('调查人员到现场测量脚印，并把发现记入调查表', '调查员|调查人员'),
    'pollster': ('民调员通过电话询问选项，在汇总表上记下一票', '民意调查员|民调员'),
    'ombudsman': ('申诉专员听取来访者的申诉并查阅相关文件', '申诉专员|申诉调查专员'),
    'officeholder': ('政府工作人员佩着工作证在公共服务柜台处理公文', '政府官员|政府工作人员'),
    'councillor': ('议会中一排有席位的成员正在审议提议', '议员|国会议员|市议员|地方议员|参议员'),
    'juror': ('几位陪审员坐在法院陪审席上听取证据', '陪审员|陪审团成员'),
    'orator': ('演说家站在讲台上面对一排听众，抬手讲话', '演说家|公众演说者'),
    'moderator': ('辩论主持人坐在两位发言者之间，示意一人先发言', '辩论主持人|讨论主持人'),
    'activist': ('活动家在人群前举着环保标志，向大家介绍保护树木的行动', '活动家|积极行动者|社会活动家'),
    'politician': ('政治人物在讲台上公布一项政务计划，背后有政府大楼', '政治家|政治人物|政界人士'),
    'book-collector': ('藏书家在书架前为一册珍本书套上保护套', '藏书家|珍本书收藏家'),
    'biographer': ('传记作者对照同一个人在不同年龄的照片写下其生平', '传记作者|传记作家'),
    'annalist': ('编年史家把发生的事逐条归入不同年份的记录', '编年史家|编年史作者'),
    'columnist': ('专栏作家的一篇稿件排进报刊固定的一纵栏', '专栏作家|专栏作者'),
    'cartoonist': ('漫画家拿着画笔，为纸上的分格漫画补上一格', '漫画家|连环漫画家'),
    'playwright': ('剧作家在写剧本，图中还画出演员排练这一幕的场景', '剧作家|剧本作者|戏剧作家'),
    'novelist': ('小说家在手稿旁排出几章内容，并把手稿装成一本书', '小说家|小说作者'),
    'film-critic': ('影评人在电影银幕旁，把对场景的评价记到纸上', '影评人|电影评论家'),
    'composer': ('作曲家用笔在五线谱上写下一组新的音符', '作曲家|作曲者'),
    'musician': ('音乐家用琴弓拉小提琴，面前立着乐谱', '音乐家|乐手'),
    'pianist': ('钢琴家坐在钢琴前，双手落在黑白琴键上', '钢琴家|钢琴演奏家'),
    'musicologist': ('音乐学家用放大镜对照几份来自不同时期的乐谱', '音乐学家|音乐学者'),
    'comedian': ('喜剧演员站在灯光照亮的舞台上说笑话，观众露出笑脸', '喜剧演员|喜剧表演者'),
    'artiste': ('舞台艺人穿表演服站在幕布和聚光灯中间', '艺人|舞台表演者'),
    'modeling': ('时装模特穿着新款衣服，从摄影机前的伸展台走过', '模特职业|时装模特工作'),
    'gourmet': ('美食家细闻并品尝桌上摆着的多道精心准备的食物', '美食家|美食鉴赏家'),
    'staff': ('一家机构的所有员工一同戴着工作证站在前台后面', '全体员工|全体职员'),
    'employee': ('一名戴工牌的员工坐在公司给他安排的工作台前', '雇员|受雇员工|公司员工'),
    'career': ('时间线上依次排着接受训练、独立工作、带领团队三个职业阶段', '职业生涯|从业生涯'),
    'industry': ('不同工厂生产同类商品，成品统一运往销售地点', '行业|产业|同类生产部门'),
}


WORK_SENSES = (
    ('clerk', 'n. 职员', 'receptionist'),
    ('comic', 'n. 喜剧演员；漫画书', 'comedian'),
    ('critic', 'n. 批评家', 'film-critic'),
    ('dev', 'n. 开发人员', 'developer'),
    ('entrepreneurial', 'adj. 企业家的', 'entrepreneur'),
    ('officer', 'n. 官员', 'officeholder'),
    ('official', 'n. 官员', 'officeholder'),
    ('operator', 'n. 操作员', 'switchboard'),
    ('personnel', 'n. 人员', 'staff'),
    ('porter', 'n. 搬运工', 'hotel-porter'),
    ('moderator', 'n. 主持人', 'moderator'),
)


def work_scene(kind):
    art = scenery('#e8efea', '#d4e0d7', '#b9d0c6')

    def box(x, y, w, h, color=WHITE, radius=7):
        art.rect((x, y, x+w, y+h), color, INK, 3, radius=radius)

    def dot(x, y, r, color):
        art.ellipse((x-r, y-r, x+r, y+r), color, INK, 2)

    def line(points, color=INK, width=4):
        art.line(points, color, width)

    def desk():
        box(46, 277, 389, 35, TAN)
        box(57, 300, 366, 44, '#b78365')

    def worker(x=101, y=110, facing=1, shirt=TEAL, skin='#c89468', hair='#454149'):
        person(art, x, y, facing, shirt, skin, hair)

    def ponytail(x, y):
        art.ellipse((x-57,y+6,x-29,y+59), '#454149', INK, 3)
        line([(x-41,y+9),(x-38,y+22)], GOLD, 4)

    def arm(end, x=106, y=220):
        ex, ey = end
        pointing_arm(art, [(x,y),(x+29,y+28),(ex-23,ey),(ex,ey),end], '#c89468', TEAL)

    def badge(x, y):
        box(x-12, y-8, 24, 29, WHITE, 2)
        dot(x, y, 4, BLUE)
        line([(x-5,y+11),(x+5,y+11)], TEAL, 2)

    def mic(x, y):
        line([(x+11,y+19),(x+17,y+73),(x+47,y+73)], INK, 7)
        box(x-11, y-28, 26, 56, '#718996', 12)
        for offset in (-17,-7,3):
            line([(x-5,y+offset),(x+9,y+offset)], '#d6e6e2', 2)

    def headset(x, y):
        line(curve([(x-35,y+38),(x-48,y-15),(x+17,y-42),(x+36,y+5)]), INK, 7)
        box(x-32,y+29,22,38,'#687b8d')
        line([(x-14,y+58),(x+13,y+69),(x+32,y+63)], INK, 5)
        dot(x+32,y+63,5,CORAL)

    def ledger(x, y, color=TEAL):
        box(x,y,135,102,WHITE)
        line([(x+68,y+7),(x+68,y+91)], '#93aeaa', 2)
        for offset in (24,43,62,80):
            line([(x+13,y+offset),(x+55,y+offset)], color, 3)
            line([(x+82,y+offset),(x+119,y+offset)], color, 3)

    def screen(x, y, width=121, height=101):
        box(x,y,width,height,INK)
        box(x+8,y+8,width-16,height-17,'#c6ddd9')
        line([(x+width/2,y+height),(x+width/2,y+height+12)], INK,8)
        line([(x+width*.3,y+height+13),(x+width*.7,y+height+13)], INK,5)

    def score(x, y, w=150, accent=TEAL):
        box(x,y,w,105,WHITE)
        for n in range(5):
            line([(x+12,y+27+n*11),(x+w-12,y+27+n*11)], '#a9bcb1', 2)
        for i, note_y in enumerate((66,50,62,40)):
            note_x = x+29+i*(w-60)/3
            art.ellipse((note_x-7,y+note_y-5,note_x+7,y+note_y+4),accent,INK,2)
            line([(note_x+6,y+note_y),(note_x+6,y+note_y-26)], accent,4)

    def crowd(y=291):
        for x in (61,135,209,283,357,431):
            motif(art,'person',x,y,.64)

    if kind in {'announcer','commentator','switchboard'}:
        worker()
        headset(101,110)
        desk()
        mic(174,185)
        if kind == 'switchboard':
            box(227,144,181,130,BLUE)
            for x in range(251,395,32):
                for y in (168,196,224):
                    dot(x,y,6,WHITE)
            for x,y in ((252,224),(316,196),(381,168)):
                line(curve([(x,y),(x+28,y+95),(x-50,y+80),(x-12,268)]), GOLD, 5)
        else:
            screen(255,97)
            if kind == 'announcer':
                line([(271,145),(287,145),(302,121),(316,172),(331,135),(349,146),(359,146)],TEAL,4)
            else:
                box(267,117,96,61,GREEN,3)
                line([(314,121),(314,174)],WHITE,3)
                dot(314,148,9,WHITE)
                dot(341,156,5,GOLD)
            motif(art,'document',335,245,.54)
    elif kind in {'auditor','assessor','registrar','researcher','inspector','investigator','pollster','ombudsman'}:
        worker()
        desk()
        if kind in {'auditor','registrar','pollster','ombudsman'}:
            ledger(180,153)
            if kind == 'auditor':
                ledger(278,96,BLUE)
                line([(358,160),(403,160)],CORAL,5)
                art.ellipse((348,146,410,172),None,CORAL,4)
                motif(art,'lens',337,204,.57)
            elif kind == 'registrar':
                for x in (315,351,387):
                    box(x,125,32,144,TEAL)
                    box(x+6,180,20,33,GOLD,2)
                    dot(x+15,244,5,WHITE)
                arm((314,199))
            elif kind == 'pollster':
                headset(101,110)
                motif(art,'chart',362,167,.74)
                motif(art,'check',361,233,.45)
            else:
                worker(384,96,-1,CORAL,'#e3ad84','#473c38')
                motif(art,'speech',287,105,.69)
                motif(art,'question',364,233,.66)
        elif kind == 'assessor':
            art.polygon([(244,137),(318,80),(397,137),(397,221),(244,221)],TAN,INK,4)
            box(304,160,34,61,TEAL)
            motif(art,'document',221,230,.62)
            motif(art,'coins',394,237,.47)
        elif kind == 'researcher':
            motif(art,'chart',348,114,.9)
            box(203,147,58,111,'#b6dcd7')
            for y in range(160,248,15):
                line([(204,y),(226,y)],TEAL,2)
            box(206,215,52,38,BLUE,3)
            motif(art,'document',341,233,.74)
            arm((281,222))
        elif kind == 'inspector':
            motif(art,'gear',315,153,1.12)
            art.ellipse((250,94,380,218),None,TEAL,5)
            motif(art,'list',201,222,.68)
            motif(art,'check',374,229,.49)
            arm((249,219))
        else:
            for x,y,direction in ((263,154,1),(339,209,-1)):
                def shoe_point(dx,dy):
                    return x+dx*direction, y+dy

                sole = [(-15,8),(-18,-7),(-29,-25),(-18,-34),(0,-37),(13,-25),(14,-6),(6,14)]
                art.polygon([shoe_point(dx,dy) for dx,dy in sole],TAN,INK,3)
                art.polygon([shoe_point(dx,dy) for dx,dy in ((-13,20),(6,24),(2,40),(-18,36))],
                            TAN,INK,3)
                for dx,dy in ((-19,-23),(-15,-13),(-11,-3)):
                    line([shoe_point(dx,dy),shoe_point(dx+23,dy+5)],INK,2)
            motif(art,'measure',304,242,.74)
            motif(art,'document',390,146,.62)
            arm((231,190))
    elif kind in {'cashier','teller','banking','buyer','vendor','receptionist','entrepreneur','salesperson','demonstrator'}:
        if kind in {'cashier','salesperson','entrepreneur'}:
            ponytail(101,110)
        worker()
        if kind in {'buyer','vendor','salesperson','demonstrator','receptionist','banking'}:
            worker(378,110,-1,CORAL,'#e3ad84','#473c38')
        desk()
        if kind == 'cashier':
            screen(291,124,111,75)
            box(268,236,148,41,INK)
            box(276,246,129,21,BLUE)
            box(205,174,48,86,TAN,4)
            for x in (216,222,226,232,239):
                line([(x,201),(x,226)],INK,2)
            line([(275,189),(266,202),(261,221)],CORAL,3)
            line([(278,188),(297,209)],INK,14)
            motif(art,'receipt',405,229,.45)
            arm((213,230))
        elif kind in {'teller','banking'}:
            for a,b in ((191,226),(265,199),(320,233)):
                box(a,b,95,39,GREEN,4)
                dot(a+46,b+19,10,'#d3e6b8')
            motif(art,'coins',161,240,.6)
            if kind == 'banking':
                box(197,76,93,89,BLUE)
                dot(244,120,22,WHITE)
                line([(229,120),(258,120)],TEAL,5)
            else:
                arm((243,213))
        elif kind == 'receptionist':
            ledger(172,183)
            motif(art,'speech',254,113,.8)
            dot(340,252,18,GOLD)
            line([(317,267),(363,267)],INK,5)
        elif kind in {'buyer','vendor'}:
            box(264,206,48,65,TAN,3)
            line([(280,207),(281,184),(299,184),(299,207)],INK,4)
            motif(art,'coin',216,223,.49)
            arrow(art,(193,189),(254,189),TEAL,5)
            if kind == 'vendor':
                art.polygon([(46,74),(421,74),(406,119),(63,119)],CORAL,INK,3)
                arrow(art,(278,158),(344,158),CORAL,5)
            else:
                motif(art,'price',299,153,.52)
        elif kind == 'entrepreneur':
            art.polygon([(179,152),(276,80),(391,152),(391,269),(179,269)],TAN,INK,4)
            box(200,150,167,43,TEAL)
            for x in (200,252,305):
                box(x,206,41,54,GOLD,5)
            motif(art,'tool',164,208,.55)
            arm((212,211))
        elif kind == 'salesperson':
            line([(254,110),(254,175)],INK,5)
            art.polygon([(201,191),(254,163),(308,191)],None,INK,4)
            art.polygon([(207,185),(236,174),(253,189),(274,174),(299,185),(321,214),
                         (294,230),(285,217),(285,273),(218,273),(218,218),(208,231),
                         (181,215)],VIOLET,INK,4)
            arm((211,184))
        else:
            motif(art,'gear',242,220,.91)
            motif(art,'spark',253,128,.56)
            arm((228,202))
    elif kind in {'diver','balloonist','bus-driver','sailor','ship-crew','lookout','mountaineer','explorer'}:
        if kind == 'diver':
            art.rect((0,62,480,383),'#a2d0d8')
            line(curve([(0,86),(113,60),(136,124),(237,87),(327,56),(411,103),(479,77)]),WHITE,5)
            box(139,128,122,38,GOLD,12)
            art.polygon([(165,154),(262,146),(295,179),(234,215),(165,196),(94,229),
                         (69,198),(146,171)],TEAL,INK,4)
            dot(292,158,35,TAN)
            box(288,144,44,23,BLUE)
            line(curve([(272,143),(251,120),(248,169),(320,174)]),INK,5)
            for x,y,r in ((345,148,8),(359,122,12),(374,93,7)):
                dot(x,y,r,WHITE)
            for x,h in ((90,69),(375,83),(435,51)):
                line([(x,343),(x,343-h),(x+16,329-h)],CORAL,9)
                line([(x,332),(x-22,313),(x-30,302)],CORAL,8)
        elif kind == 'balloonist':
            for x,y in ((60,112),(407,163)):
                motif(art,'cloud',x,y,.64)
            art.ellipse((119,30,359,244),CORAL,INK,4)
            art.ellipse((174,30,304,244),GOLD,INK,3)
            art.ellipse((216,30,262,244),'#f6da91',INK,3)
            for x in (201,279):
                line([(x,229),(x,292)],INK,4)
            motif(art,'person',236,288,.72)
            box(190,281,98,48,TAN,4)
        elif kind == 'bus-driver':
            box(60,75,359,259,GOLD,23)
            box(86,96,307,161,'#c2dbdc',13)
            for x in (138,355):
                dot(x,295,18,WHITE)
            worker(206,125)
            box(61,260,358,72,GOLD,11)
            box(90,216,300,42,BLUE,3)
            art.ellipse((261,176,345,236),None,INK,7)
            arm((270,193),212,182)
            for x in (138,355):
                dot(x,295,18,WHITE)
        elif kind in {'sailor','ship-crew','lookout'}:
            art.rect((0,243,479,383),'#abcfd7')
            art.polygon([(46,227),(444,227),(407,318),(91,318)],CORAL,INK,4)
            line([(102,286),(397,286)],WHITE,7)
            for x in (158,233,309,384):
                dot(x,258,10,WHITE)
            if kind == 'ship-crew':
                for x in (129,206,283,360):
                    motif(art,'person',x,187,.85)
            else:
                worker(169,85)
                box(112,206,152,27,BLUE)
                if kind == 'sailor':
                    art.ellipse((253,141,341,226),None,INK,8)
                    for a,b in (((297,124),(297,237)),((242,185),(354,185)),((260,146),(334,221))):
                        line([a,b],TAN,5)
                    dot(297,184,13,GOLD)
                else:
                    box(201,112,69,26,INK)
                    box(224,106,49,12,BLUE)
                    art.polygon([(315,227),(354,189),(393,225)],GREEN,INK,3)
        else:
            art.polygon([(22,308),(184,81),(305,237),(369,128),(460,310)],BLUE,INK,4)
            art.polygon([(143,138),(184,81),(239,152),(181,137)],WHITE,INK,3)
            if kind == 'mountaineer':
                line([(189,107),(228,168),(245,229),(274,267)],GOLD,6)
                motif(art,'person',240,224,.87)
                line([(242,245),(217,276),(206,269)],INK,7)
                line([(249,245),(260,269),(273,267)],INK,7)
            else:
                worker(133,114)
                ledger(236,194,GREEN)
                motif(art,'target',356,187,.64)
                arm((252,208))
    elif kind in {'woodworker','artisan','stonemason','sculptor','tailor','inventor','typist','developer'}:
        worker()
        desk()
        if kind in {'woodworker','artisan','stonemason','sculptor','tailor'}:
            if kind == 'woodworker':
                box(214,225,190,34,TAN,4)
                for x in (233,260,284):
                    line([(x,237),(x+69,237)], '#9e6c53',2)
                art.polygon([(201,154),(303,223),(282,230),(270,209),(247,211),
                             (230,188),(212,185),(184,164)],'#b2c7c9',INK,4)
                box(166,138,56,24,TEAL)
                arm((183,150))
            elif kind == 'artisan':
                art.polygon(curve([(209,191),(230,259),(344,272),(383,189),
                                   (355,160),(220,161),(209,191)]),TAN,INK,4)
                art.ellipse((213,166,382,215),'#f0c796',INK,4)
                line([(180,181),(260,235)],INK,11)
                line([(245,224),(271,242)],BLUE,6)
                arm((193,192))
            elif kind == 'stonemason':
                for y,offset,count in ((234,0,4),(192,25,3),(150,78,2)):
                    for i in range(count):
                        box(186+offset+i*56,y,54,39,'#b4bdac',8)
                arm((260,149))
                box(253,123,53,29,'#bdc8b9')
            elif kind == 'sculptor':
                box(223,236,143,37,TAN,4)
                art.polygon([(250,236),(250,204),(272,190),(271,168),(253,151),
                             (250,111),(286,90),(317,102),(332,134),(341,149),
                             (327,155),(319,174),(301,177),(307,196),(342,221),
                             (344,236)],'#ced6cd',INK,4)
                arm((252,163))
                line([(231,153),(267,169)],INK,5)
            else:
                box(214,176,174,91,VIOLET,4)
                art.polygon([(225,193),(271,180),(321,194),(360,249),(271,258)],
                            '#c4a6cb',INK,3)
                line(curve([(231,236),(260,194),(311,240),(371,194)]),GOLD,12)
                for dx in range(9):
                    dot(244+dx*14,222,2,INK)
                motif(art,'thread',390,223,.53)
                arm((245,227))
        elif kind == 'inventor':
            ledger(181,136,BLUE)
            arrow(art,(245,248),(315,248),TEAL,5)
            box(322,206,84,62,TAN)
            motif(art,'gears',360,186,.66)
            motif(art,'spark',379,100,.48)
            arm((246,179))
        elif kind == 'typist':
            box(226,88,130,133,WHITE)
            for y in (111,129,146,165):
                line([(244,y),(338,y)],TEAL,3)
            box(202,193,183,68,BLUE)
            line([(201,194),(383,194)],INK,8)
            for x in range(219,371,16):
                for y in (216,234):
                    dot(x,y,5,WHITE)
            arm((246,223))
        else:
            screen(190,117,106,111)
            screen(300,99,115,130)
            for x,y,count in ((207,141,61),(213,156,51),(220,173,54),(205,191,42)):
                line([(x,y),(x+count,y)],TEAL,3)
            box(322,127,69,54,BLUE)
            motif(art,'check',359,190,.36)
            arm((226,254))
    elif kind in {'surgeon','psychiatrist','translator','interpreter','moderator','juror','councillor','officeholder',
                  'politician','activist','orator','staff','employee','career','industry','flight-attendant','hotel-porter'}:
        if kind == 'surgeon':
            worker(153,91)
            box(155,129,43,30,WHITE,10)
            line([(127,90),(190,85)],BLUE,13)
            box(210,213,204,70,BLUE)
            art.ellipse((347,184,396,231),TAN,INK,3)
            box(183,244,234,54,TEAL)
            line([(298,59),(298,97)],INK,6)
            art.ellipse((222,85,374,130),GOLD,INK,4)
            arm((275,217),167,209)
        elif kind in {'translator','interpreter','moderator','psychiatrist','flight-attendant'}:
            if kind == 'flight-attendant':
                for x in (262,407):
                    box(x-28,58,56,82,'#c4e1eb',18)
                    line([(x-19,113),(x+19,113)],WHITE,4)
                ponytail(101,110)
            worker()
            worker(377,156 if kind=='flight-attendant' else 116,-1,CORAL,'#e3ad84','#473c38')
            if kind == 'translator':
                desk()
                ledger(179,137)
                box(302,179,99,84,WHITE)
                for x in (316,339,364,387):
                    line([(x,193),(x,248)],CORAL,3)
                arrow(art,(268,249),(308,251),TEAL,5)
                arm((211,217))
            elif kind == 'flight-attendant':
                box(361,259,77,99,BLUE,10)
                box(199,209,40,58,WHITE)
                box(203,215,32,43,'#efd691')
                arm((223,249),113,220)
            else:
                desk()
                motif(art,'speech',186,109,.81)
                if kind in {'interpreter','moderator'}:
                    motif(art,'speech',298,107,.79)
                    for a in (284,301,317):
                        line([(a,97),(a,114)],CORAL,3)
                    motif(art,'person',240,215,1.11)
                    if kind == 'interpreter':
                        arrow(art,(165,154),(211,177),TEAL,5)
                        arrow(art,(268,172),(322,152),CORAL,5)
                    else:
                        mic(229,220)
                else:
                    motif(art,'list',209,224,.76)
                    motif(art,'heart',291,171,.46)
                    box(69,187,29,20,WHITE,3)
                    line([(74,197),(94,197)],CORAL,3)
                    line([(84,190),(84,203)],CORAL,3)
        elif kind in {'juror','councillor','staff','officeholder','employee'}:
            art.rect((63,74,419,218),'#d6e1d7',INK,3)
            if kind in {'juror','councillor','staff'}:
                for x in (107,195,286,375):
                    motif(art,'person',x,195,1.15)
                    if kind == 'staff':
                        badge(x+13,207)
                    elif kind == 'councillor':
                        mic(x+22,237)
                desk()
                if kind == 'juror':
                    ledger(164,213,TAN)
                    motif(art,'lens',323,248,.52)
            else:
                worker(105,103)
                badge(113,218)
                desk()
                screen(268,102,122,110)
                motif(art,'document',229,209,.75)
                if kind == 'officeholder':
                    art.polygon([(173,98),(209,68),(245,98)],TEAL,INK,3)
                    for x in (180,203,226):
                        box(x,100,10,31,WHITE,1)
        elif kind == 'hotel-porter':
            worker(108,110)
            line([(182,183),(192,297),(417,297)],INK,8)
            for x in (226,383):
                dot(x,313,14,INK)
            for x,y,w,h,color in ((205,222,113,73,VIOLET),(313,180,97,115,TEAL),(237,158,65,64,TAN)):
                box(x,y,w,h,color)
                line([(x+w*.37,y),(x+w*.37,y-12),(x+w*.63,y-12),(x+w*.63,y)],INK,4)
            arm((183,186))
        elif kind in {'career','industry'}:
            if kind == 'career':
                for x,symbol in ((106,'document'),(240,'person'),(375,'group')):
                    box(x-57,110,114,124,WHITE)
                    motif(art,symbol,x,166,.79)
                    dot(x,268,10,TEAL)
                arrow(art,(68,268),(439,268),TEAL,5)
                for x in (106,240,375):
                    dot(x,268,10,GOLD)
            else:
                for x in (91,207,323):
                    art.polygon([(x-47,213),(x-47,148),(x-11,121),(x-11,149),
                                 (x+27,119),(x+27,146),(x+49,146),(x+49,213)],TAN,INK,3)
                    box(x+22,90,19,47,BLUE,2)
                    motif(art,'gear',x,181,.49)
                    arrow(art,(x,221),(x+28,262),TEAL,5)
                    box(x+15,270,41,29,GOLD,3)
        else:
            worker(204,81)
            box(155,211,165,70,TAN)
            mic(273,154)
            crowd(308)
            if kind == 'activist':
                box(324,98,99,72,GREEN)
                motif(art,'tree',375,133,.48)
                line([(375,169),(375,229)],INK,5)
            elif kind == 'politician':
                art.polygon([(320,137),(372,96),(427,137)],TEAL,INK,3)
                for x in (326,357,389):
                    box(x,139,21,49,TAN,2)
            else:
                arm((344,131),224,192)
    elif kind in {'book-collector','biographer','annalist','columnist','cartoonist','playwright','novelist','film-critic'}:
        worker()
        desk()
        if kind == 'book-collector':
            box(185,79,229,177,TAN)
            for y in (103,176):
                for i,color in enumerate((TEAL,VIOLET,CORAL,GOLD,BLUE)):
                    box(201+40*i,y+4*(i%3),26,51-4*(i%3),color,3)
                line([(191,y+56),(406,y+56)],INK,5)
            motif(art,'document',186,241,.62)
            arm((192,218))
        elif kind == 'biographer':
            ledger(205,174)
            for x,y,color in ((221,117,GREEN),(314,97,BLUE),(390,132,VIOLET)):
                box(x-31,y-36,61,72,WHITE,4)
                motif(art,'person',x,y,.52)
                line([(x-15,y+25),(x+16,y+25)],color,3)
            arm((239,232))
        elif kind == 'annalist':
            ledger(173,174)
            for i,x in enumerate((226,307,387)):
                motif(art,'calendar',x,124+i*10,.62)
            line([(224,173),(387,173)],TEAL,4)
            arm((218,189))
        elif kind in {'columnist','cartoonist'}:
            box(187,94,210,181,WHITE)
            if kind == 'columnist':
                box(312,111,67,143,'#d6e9d7',4)
                for x in (205,258,319):
                    for y in range(132,250,14):
                        line([(x,y),(x+39,y)],TEAL if x==319 else '#a3b6ae',3)
            else:
                for x,y,color in ((202,110,BLUE),(289,110,TAN),(202,189,GREEN),(289,189,GOLD)):
                    box(x,y,92,73,color,3)
                    motif(art,'speech' if x==289 and y==110 else 'person',x+46,y+40,.49)
            arm((222,215))
        elif kind in {'playwright','film-critic'}:
            screen(229,86,171,128)
            if kind == 'playwright':
                for x in (256,373):
                    box(x-15,103,31,80,CORAL,5)
                motif(art,'person',301,156,.65)
                motif(art,'person',331,159,.6)
            else:
                art.polygon([(297,112),(297,173),(349,142)],WHITE,INK,4)
                motif(art,'star',387,216,.53)
            motif(art,'document',225,225,.72)
            arm((225,209))
        else:
            for x,y in ((210,128),(232,147),(255,165)):
                box(x,y,107,90,WHITE)
                for offset in (19,36,54,71):
                    line([(x+13,y+offset),(x+85,y+offset)],TEAL,3)
            box(318,158,86,111,VIOLET)
            motif(art,'star',361,212,.45)
            arm((255,224))
    elif kind in {'composer','musician','pianist','musicologist','comedian','artiste','modeling','gourmet'}:
        worker()
        if kind in {'composer','musician','pianist','musicologist','gourmet'}:
            desk()
        if kind == 'composer':
            score(190,133,207)
            line([(233,241),(273,192)],INK,9)
            arm((233,241))
        elif kind == 'musician':
            art.ellipse((114,189,189,255),TAN,INK,4)
            art.ellipse((160,176,228,235),TAN,INK,4)
            line([(149,229),(260,174)],INK,10)
            line([(177,163),(223,244)],CORAL,6)
            score(271,131,130)
        elif kind == 'pianist':
            box(181,161,230,111,INK,10)
            for x in range(190,393,23):
                box(x,215,22,47,WHITE,1)
                if x not in (236,305,374):
                    box(x+16,214,11,25,INK,1)
            score(239,103,131)
            arm((218,242))
        elif kind == 'musicologist':
            score(196,104,136,BLUE)
            score(260,151,145)
            motif(art,'lens',224,212,.72)
            arm((262,239))
        elif kind == 'gourmet':
            art.ellipse((194,161,424,272),WHITE,INK,4)
            motif(art,'leaf',320,231,.65)
            for x,y in ((272,201),(323,203),(354,224)):
                dot(x,y,17,CORAL)
            line([(187,196),(234,226)],INK,5)
            line([(232,225),(249,230)],GOLD,9)
            arm((193,199))
        else:
            art.rect((0,73,479,309),'#5a647e')
            for x in (19,408):
                box(x,60,53,221,CORAL,10)
            art.polygon([(244,61),(135,281),(361,281)],'#f5dfaa')
            worker(221,106)
            if kind == 'comedian':
                mic(285,155)
                motif(art,'speech',314,121,.58)
                for x in (99,179,269,354):
                    dot(x,306,19,TAN)
                    line(curve([(x-9,308),(x-6,319),(x+6,319),(x+9,308)]),INK,3)
            elif kind == 'modeling':
                art.polygon([(196,237),(248,237),(386,330),(91,330)],'#d3a3b7',INK,4)
                art.polygon([(182,180),(237,180),(257,246),(278,285),(170,285)],VIOLET,INK,3)
                line([(210,283),(208,327)],TAN,8)
                line([(231,283),(249,316)],TAN,8)
                box(343,228,59,37,INK,4)
                dot(371,247,12,BLUE)
            else:
                motif(art,'star',287,140,.8)
                arm((321,180),210,212)
    else:
        raise ValueError(kind)
    return art.frame()
