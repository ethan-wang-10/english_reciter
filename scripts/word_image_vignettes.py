"""Compose short pictorial examples from objects and changes in state."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery, star


VIGNETTES = {
    ('tool', 'gear check', 'arrow'): ('用工具调好齿轮以后，设备可以运转', '利用|使用工具|运用|加以利用|使用|善用'),
    ('ordered', 'scattered', 'arrow'): ('原本整齐的物品散落成一团', '混乱|杂乱|杂乱的|凌乱|弄乱|凌乱的，肮脏的|混乱的|杂乱无章'),
    ('scattered', 'ordered', 'arrow'): ('散乱的物品被整理进有序的格子', '整理好|理顺|收拾整齐|使有条理'),
    ('seed', 'tree', 'focus-left'): ('箭头指向大树长成以前的那颗种子', '最初的状态|最早的|起初的'),
    ('sleep', 'awake', 'arrow'): ('熟睡中的人睁开眼，床边亮起太阳', '唤醒|叫醒|醒来|睡醒|醒着的|使醒来|醒'),
    ('person target', 'star mountain', 'arrow'): ('远处山顶上的目标让人想要努力到达', '渴望|渴求|向往|渴望得到|盼望|追求'),
    ('speech reject', 'person', 'arrow'): ('一段标有叉号的不实说法指向被谈论的人', '诽谤|中伤|诬蔑|恶意诽谤|毁谤'),
    ('walking', 'warning', 'pause'): ('行人到达警告牌之前先停下来观察', '谨慎的|小心谨慎的|谨慎地|慎重的|小心的|慎重'),
    ('lock document', 'unlock check', 'arrow'): ('拿到许可文件以后，被锁住的门才打开', '授权|许可进入|得到授权|授权许可'),
    ('question', 'clue', 'arrow'): ('问题边只露出线索的一小部分', '暗示|提示|线索|给出暗示|提示一下|暗示的信号'),
    ('cloud clock', 'rain', 'arrow'): ('乌云和时间标记预示接下来会下雨', '预示|预兆|预示着|前兆'),
    ('person parcel', 'person heart', 'arrow'): ('一人把包裹送给另一人，旁边有表示关爱的心形', '仁慈|仁慈的|慈善的|善心|慈悲|慈悲的|善意|善良的'),
    ('person speech', 'group', 'association'): ('被选中的一个人替小组发言', '代表|代表团成员|代表他人|代表发言'),
    ('mold-food', 'disgust', 'arrow'): ('看到有霉斑的食物后，尝食者露出厌恶的表情', '令人厌恶的|厌恶|恶心|使反感|感到厌恶|反感|憎恶|强烈厌恶|讨厌'),
    ('flower sun', 'joy', 'arrow'): ('看见花朵和阳光后，人露出愉快的表情', '令人愉快的|愉快|令人高兴的|愉悦的|带来快乐|使人愉快|享受'),
    ('cake', 'joy', 'arrow'): ('尝到美味的蛋糕以后，吃的人露出了笑容', '美味的|好吃的|可口的|味道好的|美味可口的'),
    ('spotlight', 'laugh', 'arrow'): ('舞台表演让观看的人笑起来', '有趣的|逗乐的|令人发笑的|好笑的|使发笑|娱乐|娱乐活动|逗乐'),
    ('question beaker', 'result-dotted', 'dotted'): ('把一个还没有验证的结果用虚线画出来', '假设|假定|假说|暂且假定'),
    ('person checklist', 'speech pointer', 'arrow'): ('一人发出指令，指向另一人需要做的任务', '命令|指令|发号施令|下命令|下达指令'),
    ('path-choice', 'stuck', 'pause'): ('有其他路可以选，原来的位置却一直没有改变', '固执的|固执|执拗的|死心眼的|一意孤行'),
    ('checklist', 'done-list', 'arrow'): ('任务清单上待做的项目依次变成完成', '执行|实施|办理|实行|贯彻|履行|落实|实施行动'),
    ('samples', 'one-chosen', 'arrow'): ('几个物件都被挑过，最后只留下合要求的一项', '挑剔的|挑剔|精挑细选|爱挑剔的|苛求'),
    ('path-choice', 'safe-choice', 'arrow'): ('看清两条路的标记后，选了一条安全的路', '明智的|明智|审慎判断|明智地|得当的'),
    ('small-tap', 'angry', 'arrow'): ('一点小动静就使旁边的人发火', '易怒的|暴躁的|好发火的|易怒|性情暴躁的'),
    ('half-gear', 'gear check', 'arrow'): ('把缺的部分补上后，原先卡住的齿轮转了起来', '促进|促成|助推|推动完成|使更容易|便利化'),
    ('balloon', 'burst', 'arrow'): ('完整的气球突然破开，碎片向外飞开', '爆发|爆开|突然爆开|突然发生|爆裂|炸裂'),
    ('star object', 'crowd', 'arrow'): ('越来越多的人涌向同一个受欢迎的物件', '狂热|风靡|热潮|迷恋成狂|狂热追逐'),
    ('mist-direction', 'hidden-object', 'dotted'): ('眼睛看向假线索，物件却藏在相反的一边', '狡猾的|狡黠的|诡计多端的|耍花招的|狡猾'),
    ('chapel', 'light-rays', 'association'): ('安静的小礼拜堂上方有光线照下来', '神圣的|神圣|被视为神圣的|神圣庄严'),
    ('view-a', 'view-b', 'association'): ('换到另一侧观察，同一个物件看到的面变了', '观点|视角|立场|看法|观察角度|不同视角'),
    ('timeline-gap', 'timeline-chain', 'arrow'): ('分开的标记变成一长串没有空隙的标记', '连续的|连绵不断的|接连的|接续的|连续不断的|接连不断'),
    ('spotlight', 'captivated', 'arrow'): ('舞台上的表演让观众目光一直停在上面', '迷人的|令人着迷的|使着迷|引人入胜的|令人入神'),
    ('consultant', 'path-choice', 'association'): ('一人给另一人指着方案说明可以怎么选', '顾问|咨询者|顾问人员|咨询专家|提供咨询'),
    ('person house', 'open-exit', 'arrow'): ('人被从原来的位置赶向门外', '驱逐|逐出|赶出|强制赶走|驱逐出去|逐离'),
    ('balance-biased', 'equal-balance', 'arrow'): ('比较两边的条件，让天平恢复平衡', '公正的|公平的|不偏不倚的|公正|公平无私的|公平地'),
    ('walking mountain', 'warning route', 'association'): ('去探访山里的人沿着有风险的路前进', '冒险|去冒险|冒险行动|涉险|冒险的经历'),
    ('document clock', 'done-list', 'arrow'): ('花上时间反复练习，并逐项完成学习计划', '勤奋的|勤勉的|用功的|勤奋|努力学习的'),
    ('person flag', 'ghost', 'association'): ('路上忽然出现一个吓人的影子', '可怕的|令人恐惧的|吓人的|令人害怕的|使恐惧|使害怕'),
    ('law-page', 'check', 'arrow'): ('把一项行为与规则对照后确认它符合规定', '合法的|合法|符合法律的|依照法律的|合规的'),
    ('parent-icons', 'children-icons', 'arrow'): ('家庭图从父母所在的一层指向下一代', '后代|子孙|子嗣|后来的一代|子女后代'),
    ('wallet lock', 'person coins', 'association'): ('装着钱的包紧紧锁住，当事人舍不得拿出来', '吝啬的|吝啬|小气的|不舍得花钱的|悭吝'),
    ('inhale', 'exhale', 'both'): ('空气沿两根箭头分别进出鼻口', '呼吸|呼气和吸气|进行呼吸|呼吸作用'),
    ('flowers memorial', 'sad', 'association'): ('人面对放着纪念花束的地方露出哀伤的表情', '哀悼|悼念|默哀|悼哀|哀思'),
    ('path-choice', 'dead-end', 'dotted'): ('走到岔路尽头，几条路都被挡住', '困境|窘境|两难境地|陷入困境|进退两难|难局'),
    ('pipe-clear', 'pipe-blocked', 'arrow'): ('管内流动的水在堵住的位置停下', '堵塞|堵住|塞住|堵住通道|使阻塞|阻塞'),
    ('speech person', 'question', 'association'): ('一个人说出某件事，听的人用问号表示还要核实', '声称|宣称|自称|主张已经发生|未经证实地声称'),
    ('document', 'two-documents', 'arrow'): ('同一页的内容复制到另一张纸上', '复制|复制品|复写|制成副本|复印|副本'),
    ('broadcast', 'group', 'arrow'): ('一条消息从一处传向多个人', '宣传|公开宣传|广而告之|推广宣传|宣传活动|宣传的'),
    ('loud-face', 'sound-waves', 'arrow'): ('张开的嘴旁边出现强而密的声波线', '尖叫|尖叫声|惊叫|惊叫声|发出尖叫'),
    ('two-opponents', 'hand-stop', 'arrow'): ('较量的一方举手停止抵抗', '屈服|投降|认输|屈从'),
    ('sample-circle', 'sample-square', 'different'): ('两个方框分别突出两种不同形状', '差异|有差别|不同之处|区别|差别'),
    ('bricks', 'house', 'arrow'): ('几块砖逐步搭成一座新建筑', '建立|创立|设立|创建|开始创办'),
    ('influence-source', 'influence-neighbor', 'arrow'): ('中间的物体靠近后，周围的摆向随之改变', '影响|对…产生影响|影响到|有影响的行为|对…有作用'),
    ('provisions', 'person check', 'association'): ('急救盒、饮水和食物被列为需要准备的物品', '必需品|必备用品|必备的东西|生活必需品'),
    ('speech', 'skeptic', 'dotted'): ('听到一种说法后，人物头旁仍画着问号', '怀疑的|持怀疑态度|表示怀疑|怀疑论的'),
    ('pieces', 'fitted', 'arrow'): ('所选中的形状正好嵌入合适的缺口', '恰当的|妥当的|适宜的|恰当'),
    ('broken-gear', 'reject', 'association'): ('不能正常转动的齿轮旁有叉号', '无效的|失去效力的|不起作用的|没有效用|失效的'),
    ('warning', 'walking check', 'arrow'): ('看到前方风险后，人物仍然坚定地迈步', '无畏的|勇敢无畏的|毫不畏惧|勇敢的|无所畏惧'),
    ('dot-statement', 'check-text', 'arrow'): ('含糊的说明改成重点标记明确的说明', '明确的|清楚明确的|明白无误的|确定无误的|表达明确的'),
    ('two-opponents', 'speech question', 'association'): ('两方对同一话题给出相反的回应', '有争议的|可争论的|引起争议的|有分歧的|有争论的'),
    ('rising-chart', 'star check', 'arrow'): ('发生了对计划有好处的变化，目标因而更容易达到', '有利的|有利|有利于|有优势的|势头有利的'),
    ('plain-page', 'page-heading', 'arrow'): ('页首的一行大字与下方正文区分开来', '标题|题头|标题栏|标头|条目标题|标题文字'),
    ('items', 'items-extra', 'arrow'): ('原先列出的几项后面又加上一项', '此外|另外|除此之外|加之|再者'),
    ('water', 'pollution', 'arrow'): ('清水旁的出口排出污物，水变成深色', '污染|受到污染|弄污|被污染的|污染物进入环境'),
    ('stone-do', 'stone-shape', 'arrow'): ('石块经一点点凿刻变成带轮廓的雕像', '雕刻|刻出|刻成|石雕|雕刻作品'),
    ('moving-ball', 'still-ball', 'arrow'): ('带移动痕迹的球停下后留在原地', '静止的|静止|一动不动|不动的|保持不动'),
    ('ordinary', 'remarkable', 'different'): ('一组相似物件里亮起一个格外突出的物件', '非凡的|卓越非凡|了不起的|显著出众的'),
    ('crate', 'parcel freight', 'arrow'): ('装好的一组货箱等着运走', '货物|货品|运载的物品|运输货物|托运货物'),
    ('person checklist', 'done-list', 'arrow'): ('个人负责一份任务清单，并把清单里的工作逐项完成', '责任|职责|担当|负责的事|工作职责'),
    ('law-page', 'courthouse', 'arrow'): ('案卷送到法院后进入诉讼程序', '起诉|提起诉讼|提起公诉|控告|诉讼'),
    ('locked-person', 'open-exit', 'arrow'): ('锁打开以后，原先被限制的人可以离开', '解放|获释|使自由|解除束缚|解脱束缚'),
    ('messy-person', 'clean-person', 'different'): ('一边的衣物散乱，另一边的衣物整理好', '邋遢的|衣冠不整的|不修边幅|不修边幅的|衣服凌乱'),
    ('day', 'dusk', 'arrow'): ('天边的太阳逐渐降到地平线附近，天空颜色变暗', '黄昏|暮色|薄暮|日暮|黄昏时分'),
}


def vignette(left, right, relation):
    art = scenery('#ecf0e7', '#dce6d9', '#c8d8cd')
    for x, panel in ((137, left), (343, right)):
        art.rect((x-91,83,x+91,275),WHITE,INK,3,radius=12)
        symbols = panel.split()
        locations = ((x,180,.98),) if len(symbols)==1 else ((x-32,165,.63),(x+36,205,.58))
        for name, (cx,cy,scale) in zip(symbols,locations,strict=True):
            cue(art,name,cx,cy,scale)
    if relation in {'arrow','dotted','pause','focus-left'}:
        if relation=='focus-left':
            arrow(art,(251,179),(218,179),TEAL,5)
        elif relation=='dotted':
            for x in (220,229,238):
                art.ellipse((x,176,x+4,180),TEAL)
            arrow(art,(244,179),(258,179),TEAL,4)
        else:
            arrow(art,(222,179),(257,179),CORAL if relation=='pause' else TEAL,5)
    elif relation=='both':
        arrow(art,(224,165),(257,165),TEAL,4)
        arrow(art,(257,195),(224,195),CORAL,4)
    elif relation=='different':
        art.line([(233,167),(247,167)],TEAL,4)
        art.line([(233,190),(247,190)],TEAL,4)
        art.line([(233,193),(248,162)],CORAL,4)
    else:
        art.line([(232,180),(248,180)],TEAL,4)
    return art.frame()


def cue(art, name, x, y, scale):
    def points(coords):
        return [(x+a*scale,y+b*scale) for a,b in coords]

    def p(a,b):
        return x+a*scale,y+b*scale

    def box(a,b,c,d,fill,radius=5):
        art.rect((*p(a,b),*p(c,d)),fill,INK,3,radius=radius)

    def dot(a,b,r,fill):
        art.ellipse((*p(a-r,b-r),*p(a+r,b+r)),fill,INK,2)

    def line(coords,fill=INK,width=4):
        art.line(points(coords),fill,width)

    def poly(coords,fill):
        art.polygon(points(coords),fill,INK,3)

    if name in {'ordered','scattered','items','items-extra','ordinary','remarkable','samples','one-chosen'}:
        coords = ((-40,-29),(0,-29),(40,-29),(-40,19),(0,19),(40,19))
        if name=='scattered':
            coords=((-51,28),(12,-39),(45,23),(-27,-14),(13,43),(54,-27))
        for n,(a,b) in enumerate(coords):
            if name=='items' and n>4:
                continue
            color = GOLD if name in {'items-extra','remarkable','one-chosen'} and n==5 else BLUE
            box(a-12,b-11,a+12,b+10,color,3)
            if name=='one-chosen':
                motif(art, 'check' if n==5 else 'reject', *p(a,b+16), .18*scale)
        if name=='remarkable':
            star(art,*p(47,44),12*scale,GOLD)
    elif name in {'sleep','awake'}:
        box(-65,-8,63,43,TAN)
        box(-54,-4,41,32,TEAL)
        box(-51,-10,-22,12,WHITE)
        dot(-40,-8,12,GOLD)
        if name=='awake':
            dot(-35,-10,2,INK)
            motif(art,'sun',*p(27,-46),.45*scale)
        else:
            line([(-47,-8),(-35,-9)],INK,2)
            motif(art,'cloud',*p(25,-50),.35*scale)
    elif name in {'joy','laugh','disgust','angry','sad','skeptic','captivated','clean-person','messy-person','loud-face'}:
        emotion = name if name in {'joy','laugh','disgust','angry','sad','loud-face'} else 'neutral'
        dot(0,-13,44,TAN)
        for a in (-16,16):
            dot(a,-20,3,INK)
        if emotion in {'joy','laugh'}:
            coords=curve(points([(-20,0),(-14,28),(16,26),(20,0)]))
            art.line(coords,CORAL,5)
        elif emotion in {'disgust','sad','angry'}:
            art.line(curve(points([(-18,16),(-9,-3),(10,-3),(19,15)])),CORAL,5)
        elif emotion=='loud-face':
            dot(5,10,16,CORAL)
        else:
            line([(-11,8),(11,8)],CORAL,4)
        if name=='angry':
            for a in (-1,1):
                line([(a*21,-37),(a*8,-29)],CORAL,5)
        elif name=='skeptic':
            motif(art,'question',*p(52,-47),.34*scale)
        elif name=='captivated':
            star(art,*p(51,-45),17*scale,GOLD)
        elif name in {'clean-person','messy-person'}:
            box(-37,31,36,60,TEAL if name=='clean-person' else BLUE)
            if name=='messy-person':
                for a in (-32,-11,12,33):
                    line([(a,37),(a-5,48),(a+6,55)],TAN,3)
    elif name in {'poles','timeline-gap','timeline-chain','moving-ball','still-ball','day','dusk','warning','walking','small-tap','burst','balloon','star'}:
        if name in {'day','dusk'}:
            sky = '#bbdcdc' if name=='day' else VIOLET
            box(-63,-52,63,47,sky)
            dot(0,-15 if name=='day' else 16,22,GOLD)
            line([(-63,22),(63,22)],TEAL,5)
        elif name=='warning':
            poly([(0,-59),(-61,45),(61,45)],GOLD)
            line([(0,-27),(0,10)],INK,7)
            dot(0,28,4,INK)
        elif name=='walking':
            dot(-8,-38,18,TAN)
            line([(-7,-19),(-4,18),(-31,53)],TEAL,11)
            line([(-4,18),(23,41),(42,40)],TEAL,11)
            line([(-17,-3),(9,-6),(37,-15)],TEAL,8)
        elif name in {'moving-ball','still-ball','small-tap'}:
            dot(24,0,32,BLUE)
            if name!='still-ball':
                for b in (-17,4,21):
                    line([(-61,b),(-22,b)],CORAL,4)
            line([(-55,42),(65,42)],INK,4)
        elif name in {'timeline-gap','timeline-chain'}:
            line([(-62,8),(63,8)],TEAL,5)
            ticks=(-47,0,47) if name=='timeline-gap' else tuple(range(-55,56,22))
            for a in ticks:
                dot(a,8,7,GOLD)
        elif name=='burst':
            star(art,x,y,47*scale,GOLD)
            for a,b in ((-58,-36),(58,-31),(-50,31),(49,38)):
                line([(a*.74,b*.78),(a,b)],CORAL,5)
        elif name=='balloon':
            dot(0,-9,38,CORAL)
            line(curve([(0,26),(19,43),(-16,48),(-6,65)]),INK,3)
        elif name=='star':
            star(art,x,y,51*scale,GOLD)
        else:
            line([(-33,-34),(-33,47)],INK,5)
            line([(33,-34),(33,47)],INK,5)
    elif name in {'pipe-clear','pipe-blocked','pollution','inhale','exhale','sound-waves','broadcast','mold-food','beaker','cake'}:
        if name in {'pipe-clear','pipe-blocked'}:
            box(-68,-29,68,29,'#c4ddda',8)
            arrow(art,p(-54,0),p(51 if name=='pipe-clear' else 3,0),BLUE,6)
            if name=='pipe-blocked':
                poly([(15,-24),(47,-14),(39,28),(14,24)],TAN)
        elif name=='mold-food':
            box(-55,-42,54,46,GOLD,14)
            for a,b in ((-24,13),(4,-12),(22,27),(30,-18)):
                dot(a,b,11,GREEN)
        elif name=='cake':
            box(-53,-8,54,40,TAN,10)
            box(-56,-18,56,10,CORAL,12)
            for a in (-32,0,33):
                line([(a,-23),(a,-39)],TEAL,5)
                dot(a,-46,5,GOLD)
        elif name in {'inhale','exhale','sound-waves','broadcast'}:
            if name in {'inhale','exhale'}:
                dot(-25,-11,31,TAN)
                poly([(-4,-20),(17,-3),(-3,5)],TAN)
                start,end=(63,20) if name=='inhale' else (20,63)
                arrow(art,p(start,6),p(end,6),TEAL,6)
            else:
                for r in (13,29,46):
                    art.line(curve(points([(8,-r),(8+r,-r),(8+r,r),(8,r)])),CORAL if name=='sound-waves' else TEAL,5)
                dot(-12,0,10,GOLD)
        elif name=='beaker':
            poly([(-34,-39),(34,-39),(28,42),(-27,42)],'#bad9d7')
            poly([(-28,5),(28,5),(26,39),(-26,39)],BLUE)
        else:
            box(-58,4,60,45,BLUE)
            line([(-16,-48),(-16,-15),(22,-10)],INK,14)
            line([(26,-5),(45,16),(29,35),(-4,26)],'#807857',9)
    elif name in {'clue','result-dotted','checklist','done-list','law-page','plain-page','page-heading','two-documents',
                  'dot-statement','check-text','consultant','rising-chart','equal-balance','balance-biased'}:
        if name in {'equal-balance','balance-biased'}:
            line([(0,-36),(0,51),(-27,51)],INK,6)
            tilt=14 if name=='balance-biased' else 0
            line([(-55,-21-tilt),(54,-21+tilt)],TEAL,5)
            for a in (-43,43):
                shift=tilt if a>0 else -tilt
                line([(a,-21+shift),(a-20,20+shift),(a+20,20+shift),(a,-21+shift)],INK,3)
                dot(a,21+shift,13,GOLD)
        elif name=='rising-chart':
            box(-57,-46,59,49,'#d9e7d8')
            arrow(art,p(-46,30),p(43,-29),TEAL,7)
        elif name=='result-dotted':
            for a,b in ((-41,-28),(0,-39),(41,-28),(-46,8),(45,8),(-34,43),(8,49),(37,34)):
                dot(a,b,5,TEAL)
            motif(art,'question',x,y,.38*scale)
        elif name=='clue':
            motif(art,'lens',*p(-10,0),.67*scale)
            dot(39,-32,11,GOLD)
        else:
            if name=='two-documents':
                box(-53,-29,31,57,BLUE)
            box(-40,-54,48,54,'#f1ecd7')
            for n,b in enumerate((-26,-5,19,39)):
                line([(-28,b),(24,b)],GOLD if name=='page-heading' and n==0 else TEAL,6 if n==0 else 3)
                if name=='checklist':
                    box(28,b-3,36,b+5,WHITE,1)
                elif name in {'done-list','check-text'}:
                    line([(27,b),(32,b+4),(40,b-6)],CORAL,3)
            if name=='law-page':
                motif(art,'shield',*p(30,27),.34*scale)
            elif name=='consultant':
                motif(art,'person',*p(-38,-27),.45*scale)
            elif name=='dot-statement':
                motif(art,'question',*p(34,18),.34*scale)
    elif name in {'parcel','crate','freight','bricks','house','chapel','courthouse','open-exit','locked-person',
                  'provisions','stone-do','stone-shape','spotlight','ghost','flowers','memorial'}:
        if name in {'parcel','crate','freight','bricks'}:
            locations=((-43,-24),(-7,3),(32,-17)) if name in {'bricks','freight'} else ((-37,-22),)
            for a,b in locations:
                box(a,b,a+68,b+47,TAN)
                line([(a+26,b),(a+26,b+18)],GOLD,6)
        elif name in {'house','chapel','courthouse','memorial'}:
            box(-49,-5,49,49,TAN)
            poly([(-62,-6),(0,-52),(62,-6)],CORAL)
            box(-17,12,17,49,TEAL)
            if name=='chapel':
                line([(0,-65),(0,-47)],INK,4)
                line([(-9,-59),(9,-59)],INK,4)
            elif name=='courthouse':
                for a in (-34,-12,12,34):
                    line([(a,3),(a,41)],WHITE,5)
            elif name=='memorial':
                motif(art,'flower',*p(48,36),.43*scale)
        elif name in {'open-exit','locked-person'}:
            box(-58,-51,27,51,BLUE)
            if name=='open-exit':
                poly([(-58,-51),(-9,-34),(-9,38),(-58,50)],TAN)
                arrow(art,p(-6,4),p(49,4),TEAL,6)
            else:
                motif(art,'person',*p(-31,0),.55*scale)
                motif(art,'lock',*p(21,31),.46*scale)
        elif name=='provisions':
            for a in (-33,30):
                box(a-18,-35,a+18,45,TEAL)
                box(a-13,-44,a+13,-35,WHITE)
            dot(0,26,14,GOLD)
        elif name in {'stone-do','stone-shape'}:
            if name=='stone-do':
                poly([(-53,42),(-52,-42),(38,-45),(50,39)],'#a5b4a7')
                line([(25,-38),(-8,19)],INK,8)
            else:
                dot(-4,-20,30,'#a6b8af')
                poly([(-45,49),(-31,8),(29,8),(43,49)],'#a6b8af')
        elif name=='spotlight':
            poly([(-21,-43),(22,-43),(56,43),(-55,43)],GOLD)
            dot(0,5,16,CORAL)
        elif name=='ghost':
            poly([(-49,51),(-47,-17),(-22,-52),(19,-55),(49,-21),(51,51),(24,35),(5,50),(-20,35)],WHITE)
            for a in (-16,16):
                dot(a,-15,5,INK)
        else:
            motif(art,'flower',x,y,1.01*scale)
    elif name in {'parent-icons','children-icons','people','crowd','two-opponents','hand-stop','pointer','person-gesture',
                  'target','starred','light-rays','work','flag','withdraw','half-gear','broken-gear'}:
        if name in {'parent-icons','children-icons','people','crowd','two-opponents'}:
            positions={'parent-icons':((-28,-2,.51),(30,-2,.54)), 'children-icons':((-28,6,.4),(30,6,.38)),
                       'people':((0,0,.8),),'crowd':((-34,24,.52),(39,24,.55),(0,-26,.62)),
                       'two-opponents':((-35,0,.56),(35,0,.56))}[name]
            for a,b,factor in positions:
                motif(art,'person',*p(a,b),scale*factor)
        elif name=='hand-stop':
            line([(-7,43),(-7,-8),(-31,-18),(-32,-34),(-17,-30),(-12,-58),(3,-55),(13,-18),(29,-27),(38,-6),(29,42)],TAN,12)
        elif name in {'half-gear','broken-gear','work'}:
            motif(art,'gear',x,y,.89*scale)
            if name!='work':
                poly([(0,-11),(34,-20),(53,-42),(56,14),(24,18)],WHITE)
                line([(-11,-11),(23,20),(42,16)],CORAL,5)
        elif name=='flag':
            line([(-27,-51),(-27,51)],INK,6)
            poly([(-23,-49),(55,-29),(-23,-5)],CORAL)
        elif name=='light-rays':
            for a in range(8):
                t=pi*a/4
                line([(23*cos(t),23*sin(t)),(62*cos(t),62*sin(t))],GOLD,5)
            dot(0,0,17,GOLD)
        else:
            arrow(art,p(-52,19),p(39,-19),TEAL,6)
    elif name in {'object','view-a','view-b','sample-circle','sample-square','pieces','fitted','path-choice','safe-choice',
                  'dead-end','stuck','mist-direction','hidden-object','influence-source','influence-neighbor'}:
        if name in {'path-choice','safe-choice','dead-end','stuck','mist-direction'}:
            line([(0,53),(0,7),(-50,-43)],TEAL,7)
            line([(0,7),(49,-43)],TEAL,7)
            if name in {'safe-choice','dead-end','stuck'}:
                motif(art,'reject' if name=='dead-end' else 'check',*p(48,-40),.32*scale)
            if name in {'dead-end','stuck'}:
                motif(art,'reject',*p(-47,-43),.32*scale)
            dot(0,34,10,GOLD)
        elif name in {'view-a','view-b'}:
            box(-32,-26,32,36,TAN)
            side=-1 if name=='view-a' else 1
            arrow(art,p(side*67,-43),p(side*37,-16),CORAL,5)
            dot(side*17,9,8,GOLD)
        elif name in {'pieces','fitted'}:
            box(-62,-37,-12,39,BLUE)
            box(9,-36,59,39,TAN)
            if name=='fitted':
                box(-14,-13,11,15,GOLD,3)
            else:
                box(-14,-67,11,-45,GOLD,3)
        elif name in {'influence-source','influence-neighbor'}:
            for a in (-40,0,40):
                line([(a,-31),(a + (19 if name=='influence-neighbor' else 0),23)],TEAL,7)
            if name=='influence-neighbor':
                arrow(art,p(-34,-53),p(47,-53),CORAL,6)
        elif name=='hidden-object':
            dot(-35,12,23,GOLD)
            box(-55,-17,59,36,TAN)
        elif name=='sample-circle':
            dot(0,0,47,BLUE)
        else:
            box(-48,-43,48,43,GOLD)
    elif name=='route':
        art.line(curve(points([(-59,28),(-29,-39),(13,46),(56,-43)])),TEAL,6)
    else:
        motif(art,name,x,y,scale)
