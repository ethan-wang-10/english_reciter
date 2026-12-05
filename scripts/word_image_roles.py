"""Draw occupations with a characteristic work activity or tool."""

from word_image_concepts import motif
from word_image_science import science
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, WHITE, arrow, curve, person, scenery,
)


ROLE_SCENES = {
    'scholar': ('研究者在打开的书本和笔记旁查阅资料', '学者|研究学者|院士'),
    'accountant': ('工作人员用计算器核对两列账目', '会计师|会计人员|会计|记账员'),
    'actuary': ('精算师计算记录表中事件发生的概率和损失', '精算师|保险精算师'),
    'admin': ('管理员检查排班表和钥匙', '管理员|管理者|行政人员'),
    'analyst': ('分析人员放大查看折线图的一处数据变化', '分析师|分析人员'),
    'archaeologist': ('考古人员在发掘坑内用刷子清理埋在土中的陶罐', '考古学家|考古研究者|考古人员'),
    'architect': ('建筑师对照房屋的立面和设计图', '建筑师|建筑设计师'),
    'astronomer': ('观测人员用望远镜看星空中的行星', '天文学家|天文研究者'),
    'auctioneer': ('拍卖师在摆有待拍物品的桌旁举起拍卖槌', '拍卖师|拍卖人'),
    'banker': ('银行工作人员坐在有硬币和账册的柜台旁', '银行家|银行业务员|银行职员'),
    'barber': ('理发师拿着梳子和剪刀为客人修剪头发', '理发师|发型师|剪发师'),
    'lawyer': ('人物旁的案卷与法槌代表法律工作', '出庭律师|事务律师'),
    'biologist': ('研究者在显微镜下观察细胞样本', '生物学家|生物研究者'),
    'biochemist': ('研究者在烧瓶和分子结构图旁研究细胞内的反应', '生物化学家'),
    'pharmacist': ('药剂师核对药柜上的药品和处方', '药剂师|药师|执业药师'),
    'broker': ('经纪人站在买卖双方之间递交交易票据', '经纪人|交易经纪人|中间商'),
    'treasurer': ('负责财务的人核对钱箱和账册', '财务主管|财务负责人|司库'),
    'cartographer': ('制图人员在有等高线和道路的地图上标出位置', '制图师|地图制作者|制图员'),
    'carver': ('雕刻师用刻刀在木块上雕出弧线', '雕刻师|雕刻工|雕刻家'),
    'room-attendant': ('客房服务员在床边推着装床单和毛巾的小车', '客房女服务员|客房服务员'),
    'chemist': ('研究者在化学工作台上使用烧瓶', '化学家|化学研究者'),
    'miner': ('矿工戴着安全帽，在煤层旁举起镐', '煤矿工人|矿工|采矿工人'),
    'designer': ('设计师把草图和颜色样本放在工作台上', '设计师|设计人员'),
    'economist': ('经济学家查看价格和产量的变化趋势', '经济学家|经济研究者'),
    'engineer': ('工程师用图纸检查机械部件', '工程师|工程技术人员'),
    'farmhand': ('农场工人照顾成排的作物', '农场工人|农工|田间工人'),
    'geologist': ('地质学家用放大镜检查分层的岩石标本', '地质学家|地质研究者'),
    'historian': ('研究者用放大镜查阅旧卷轴上的记录', '历史学家|史学家|历史研究者'),
    'instructor': ('讲师面向讲台前的学生，身后画着黑板', '讲师|授课教师|讲课的人'),
    'linguist': ('语言学家比较几个语音片段，并用线标出它们的关系', '语言学家|语言研究者'),
    'manager': ('经理向团队分发工作任务', '经理|主管|部门主管|部门经理'),
    'mentor': ('导师把笔记递给坐在身边的学习者', '导师|指导老师|指导者|家庭教师'),
    'meteorologist': ('气象学家面前是标有风向和云雨的气象图', '气象学家|气象研究者|气象员'),
    'naturalist': ('博物学家在户外把叶片的形状记进笔记', '博物学家|自然观察者'),
    'oceanographer': ('海洋研究者查看船只下面的水深和海底剖面图', '海洋学家|海洋研究人员'),
    'physicist': ('物理学家在记录摆球运动的装置旁做观察', '物理学家|物理研究者'),
    'psychologist': ('心理工作者听来访者讲述自己的想法和感受', '心理学家|心理学工作者|心理咨询师'),
    'sociologist': ('社会学家用调查表研究几组人之间的关系', '社会学家|社会研究者'),
    'technician': ('技术员在工作台上检查仪器和零部件', '技术员|技师|技术员，技师'),
    'waiter': ('服务员把餐盘端到用餐的人面前', '服务员|餐厅服务员|男服务员|女服务员'),
    'collector': ('收藏者整理柜子里陈列的几件藏品', '收藏家|古物收藏家|收藏者|古董收藏家'),
    'photography': ('摄影师用相机取景，取景框里有一个被拍摄的人', '摄影|摄影的|拍摄照片|照相'),
    'curator': ('展馆人员为玻璃展柜里的藏品整理展签', '馆长|策展人|展览策划人'),
    'seller': ('店主站在商品架和收款柜台旁', '店主|商店老板|商店店主|店铺主人'),
    'cartography': ('不同色带绘出地图上的道路和等高线', '地图制作|制图学'),
}


def role(kind):
    art = scenery('#f0eee0', '#e1dfce', '#ced6bf')
    portrait = kind != 'cartography'
    x = 326 if portrait else 240
    if portrait:
        person(art, 108, 112, 1, TEAL, '#e3b27d', '#665251')
    art.rect((x-106,71,x+102,268),WHITE,INK,4,radius=12)

    def box(a,b,w,h,fill=WHITE):
        art.rect((a,b,a+w,b+h),fill,INK,3,radius=5)

    def disk(a,b,r,fill):
        art.ellipse((a-r,b-r,a+r,b+r),fill,INK,3)

    def line(points,fill=INK,width=4):
        art.line(points,fill,width)

    def ledger(a,b):
        box(a-63,b-50,126,100,TAN)
        for t in (-22,4,30):
            line([(a-47,b+t),(a+47,b+t)],WHITE,4)
        line([(a+15,b-44),(a+15,b+44)],INK,3)

    def map_chart(a,b):
        box(a-83,b-64,163,132,'#e5e5ce')
        for y in (-28,1,31):
            line(curve([(a-70,b+y),(a-26,b+y-32),(a+22,b+y+32),(a+68,b+y-3)]),GREEN,4)
        line([(a-54,b+48),(a-25,b+7),(a+48,b-45)],TEAL,6)
        disk(a+48,b-45,7,CORAL)

    def flask(a,b):
        art.polygon([(a-14,b-55),(a+14,b-55),(a+14,b-17),(a+45,b+43),
                     (a-45,b+43),(a-14,b-17)],'#bde0dd',INK,4)
        art.polygon([(a-24,b+11),(a+26,b+11),(a+39,b+39),(a-39,b+39)],BLUE,INK,2)
        disk(a-7,b+22,5,WHITE)

    if kind in {'scholar','historian','accountant','actuary','treasurer','economist','analyst','admin'}:
        if kind in {'economist','analyst','actuary'}:
            motif(art,'chart',x-4,170,1.19)
            if kind=='analyst':
                motif(art,'lens',x+41,203,.53)
            elif kind=='actuary':
                disk(x+49,214,24,GOLD)
                line([(x+49,190),(x+49,214),(x+68,225)],INK,4)
            else:
                motif(art,'coin',x+51,216,.52)
        else:
            ledger(x-15,171)
            if kind=='historian':
                motif(art,'lens',x+49,189,.65)
            elif kind=='treasurer':
                motif(art,'coins',x+53,197,.66)
            elif kind=='admin':
                motif(art,'calendar',x+48,213,.5)
            elif kind=='accountant':
                box(x+31,166,51,72,BLUE)
                box(x+38,173,37,19,'#d2e5d5')
                for u in (x+43,x+56,x+69):
                    for y in (203,218):
                        disk(u,y,3,WHITE)
            else:
                line([(x-14,215),(x+53,154)],TEAL,8)
    elif kind in {'cartographer','cartography','architect','designer','engineer','technician'}:
        if kind in {'cartographer','cartography'}:
            map_chart(x,166)
        elif kind in {'architect','designer'}:
            box(x-84,113,159,112,'#d0e0d8')
            if kind=='architect':
                art.polygon([(x-48,164),(x,123),(x+47,164),(x+47,207),(x-48,207)],TAN,INK,4)
                box(x-13,175,27,32,BLUE)
            else:
                art.polygon([(x-62,192),(x-46,133),(x+22,150),(x+13,207)],WHITE,INK,4)
                for i, color in enumerate((CORAL,GOLD,TEAL)):
                    disk(x+34+i*16,206,9,color)
            motif(art,'measure',x+43,218,.48)
        else:
            motif(art,'gear',x-23,160,.95)
            motif(art,'tool',x+44,199,.79)
            if kind=='technician':
                motif(art,'battery',x-57,224,.41)
    elif kind in {'archaeologist','carver','miner','geologist'}:
        if kind in {'archaeologist','miner','geologist'}:
            box(x-86,152,171,92,TAN)
            for i in range(3):
                line([(x-86,174+i*21),(x-19,188+i*19),(x+82,166+i*22)],'#9a745f',4)
            if kind=='archaeologist':
                motif(art,'jar',x-22,183,.57)
                line([(x+70,111),(x+16,163)],INK,10)
                line([(x+16,163),(x+5,176)],GOLD,15)
            elif kind=='miner':
                line([(x+47,129),(x-21,224)],INK,10)
                line(curve([(x-4,131),(x+24,103),(x+52,109),(x+76,147)]),BLUE,9)
            else:
                motif(art,'lens',x+30,179,.72)
        else:
            box(x-70,138,120,95,TAN)
            line(curve([(x-63,187),(x-23,142),(x+9,230),(x+46,174)]),CORAL,7)
            line([(x+79,119),(x+18,188)],INK,8)
    elif kind in {'chemist','pharmacist','biologist','biochemist','physicist','meteorologist','astronomer','naturalist',
                  'oceanographer'}:
        if kind=='chemist':
            flask(x,164)
        elif kind=='pharmacist':
            for a in (x-55,x,x+54):
                box(a-15,132,30,66,BLUE)
                box(a-13,122,26,17,WHITE)
            motif(art,'receipt',x+30,214,.5)
        elif kind in {'biologist','biochemist','physicist'}:
            example={'biologist':'cell','biochemist':'molecule','physicist':'pendulum'}[kind]
            visual = science(example).resize((179*SCALE, 143*SCALE))
            art.img.paste(visual, ((x-89)*SCALE, 100*SCALE))
            if kind=='biochemist':
                flask(x-54,204)
        elif kind=='meteorologist':
            motif(art,'storm',x-30,157,.82)
            motif(art,'wind',x+39,198,.53)
        elif kind=='astronomer':
            disk(x+43,128,21,GOLD)
            line([(x-56,198),(x+35,155)],TEAL,21)
            line([(x-9,178),(x-12,238),(x-40,242)],INK,5)
        elif kind=='naturalist':
            motif(art,'leaf',x-33,169,.92)
            motif(art,'document',x+44,188,.63)
        else:
            box(x-79,154,160,81,BLUE)
            art.polygon([(x-43,136),(x+46,136),(x+28,161),(x-25,161)],CORAL,INK,4)
            arrow(art,(x,171),(x,226),WHITE,6)
            line([(x-75,219),(x-27,208),(x+54,225),(x+79,210)],TAN,6)
    elif kind in {'instructor','linguist','manager','mentor','psychologist','sociologist'}:
        if kind=='instructor':
            box(x-79,96,156,69,TEAL)
            line([(x-55,138),(x-10,138),(x+26,117)],WHITE,4)
            motif(art,'group',x,211,1.08)
        elif kind=='linguist':
            for a,b,s in ((x-38,132,.64),(x+32,150,.56),(x,218,.57)):
                motif(art,'speech',a,b,s)
            line([(x-34,159),(x,187),(x+31,178)],TEAL,4)
        elif kind in {'manager','sociologist'}:
            motif(art,'group',x,188,1.06)
            motif(art,'list',x+42,123,.48)
            if kind=='manager':
                arrow(art,(x+29,148),(x+12,177),CORAL,6)
        else:
            motif(art,'person',x+46,184,.84)
            motif(art,'speech' if kind=='psychologist' else 'document',x-41,159,.72)
            if kind=='psychologist':
                motif(art,'heart',x-31,207,.42)
    elif kind in {'auctioneer','banker','broker','barber','lawyer','room-attendant','farmhand','waiter','collector',
                  'photography','curator','seller'}:
        if kind in {'auctioneer','lawyer'}:
            box(x-69,197,136,27,TAN)
            line([(x-5,176),(x+49,134)],INK,12)
            line([(x-37,137),(x-2,176)],CORAL,20)
            if kind=='lawyer':
                motif(art,'folder',x+40,201,.49)
            else:
                motif(art,'jar',x+42,204,.52)
        elif kind in {'banker','broker','seller'}:
            box(x-80,190,159,42,TAN)
            motif(art,'coins',x-28,174,.69)
            motif(art,'receipt',x+39,148,.58)
            if kind=='broker':
                motif(art,'handshake',x+5,216,.73)
        elif kind=='barber':
            motif(art,'person',x-35,178,.81)
            for a in (x+31,x+57):
                disk(a,195,11,BLUE)
            line([(x+31,184),(x+73,135)],INK,6)
            line([(x+57,185),(x+19,134)],INK,6)
        elif kind=='farmhand':
            for a in (x-58,x,x+57):
                motif(art,'plant',a,211,.53)
            motif(art,'sun',x+38,122,.43)
        elif kind in {'waiter','room-attendant'}:
            box(x-75,185,151,44,TAN)
            if kind=='waiter':
                art.ellipse((x-51,174,x+51,214),WHITE,INK,4)
                art.ellipse((x-30,181,x+29,206),GOLD,INK,4)
            else:
                for a,y in ((x-52,167),(x-28,140),(x-10,115)):
                    box(a,y,97,25,TEAL)
                for a in (x-53,x+53):
                    disk(a,235,10,INK)
        elif kind in {'collector','curator'}:
            box(x-78,180,157,65,TAN)
            motif(art,'jar',x-43,163,.56)
            motif(art,'coins',x+43,168,.53)
            if kind=='curator':
                box(x-38,219,76,19,WHITE)
        else:
            box(x-75,139,149,80,BLUE)
            box(x-52,123,45,22,TAN)
            disk(x+12,178,33,INK)
            disk(x+12,178,22,'#b4d7dc')
    else:
        raise ValueError(kind)
    return art.frame()
