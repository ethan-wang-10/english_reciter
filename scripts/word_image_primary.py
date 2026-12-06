"""Everyday illustrations for primary-school vocabulary."""

from math import cos, pi, sin

from PIL import ImageFont

from word_image_measures import number_label
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, VIOLET, WHITE, arrow, curve, star,
)

PRIMARY_VIGNETTES = {
    ('one-drink', 'add-to-cup', 'arrow'): ('一块糖沿箭头落进杯中', '加，增加|往杯里加入'),
    ('question', 'aha-face', 'arrow'): ('听懂后，人物睁大眼睛，头顶亮起灯泡', '啊（表感叹）|哦|恍然大悟的感叹'),
    ('one-drink', 'other-drink', 'arrow'): ('桌上一杯饮品之外，出现另一个可选择的饮品', '其他任何东西|还要别的东西'),
    ('phone-outline', 'phone-apps', 'arrow'): ('手机屏幕上出现数个可以打开的应用图标', '应用程序|手机应用|手机软件'),
    ('seed', 'fruitful-tree', 'arrow'): ('同一个物体由原来的形态变成另一种形态', '变成|变为|成为'),
    ('person speech', 'verified-speaker', 'association'): ('听者相信对方所说的话，并点头表示认可', '相信|信以为真|相信某人的话'),
    ('ordered', 'best-in-row', 'arrow'): ('几项作品经过比较后，获选的第一名旁有星形', '最好的|最好地|第一名的|最佳的'),
    ('cradle-empty', 'cradle-baby', 'arrow'): ('原先空着的小床里，后来出现了新生儿', '出生的|出生|生下来'),
    ('plain-page', 'read-carefully', 'arrow'): ('阅读者逐行用放大镜查看说明书上的细节', '仔细地|认真仔细地|细心地'),
    ('speech', 'confirmed-speaker', 'arrow'): ('人物点一下头，并用一个勾肯定地回答', '当然|确信的|当然会|肯定无疑地'),
    ('raised-axe', 'chopped-log', 'arrow'): ('斧头将一段木柴劈成两段', '砍|劈柴|砍柴|劈开木头'),
    ('classroom-board', 'class-in-room', 'association'): ('同一个教室里有一群共同上课的学生', '班级；课|班级|一班学生|班级里的学生'),
    ('paired-desks', 'two-students', 'association'): ('两名同班学生坐在相邻的课桌前', '同班同学|同班的同学|同学'),
    ('plain-shirt', 'colored-shirt', 'different'): ('原先浅色的衣服换成有鲜明颜色的衣服', '有颜色的|彩色的|色彩鲜艳的|五彩的|颜色鲜艳的'),
    ('blank-comma-line', 'comma-line', 'arrow'): ('一行文字中，两部分之间标亮了逗号', '逗号'),
    ('day', 'dark-room', 'different'): ('原先明亮的地方变得昏暗，物件只留出轮廓', '黑暗的|黑暗|没有光的'),
    ('calendar', 'diary-entry', 'association'): ('摊开的一本本子上，写下那天经历的事情', '日记|日记本|每天写的日记'),
    ('one-drink', 'drinking-glass', 'arrow'): ('人物把水杯举到嘴边喝水', '喝|喝下|喝水'),
    ('sleep', 'dream-cloud', 'association'): ('睡着的人上方出现带有景象的梦境气泡', '梦|睡着后做的梦|做梦'),
    ('simple-form', 'complex-form', 'association'): ('简单的入门步骤排在更复杂的步骤前面', '初级的|入门的|初级阶段的|基础入门'),
    ('empty-field', 'flowers-throughout', 'arrow'): ('画面的不同角落都长了花', '到处|各处|四处都有|遍地'),
    ('samples', 'chosen-book', 'arrow'): ('一排可以选的东西里，有一本书被爱心标出来', '最喜爱的|最喜欢的|最喜欢的人或事物|喜爱的人或物'),
    ('two-opponents', 'opponents-struggle', 'arrow'): ('两个人面对面起了冲突，中间画着碰撞线', '打架|打起来|争斗起来'),
    ('hidden-key', 'found-key', 'arrow'): ('原来被挡住的钥匙被发现，旁边出现勾号', '找到|找到了|找到东西'),
    ('quiet-water', 'fishing-line', 'arrow'): ('钓竿上的鱼线垂到水里，水下可见一条鱼', '钓鱼|垂钓|用钓竿钓鱼'),
    ('shoe-print', 'two-footmarks', 'arrow'): ('脚走过之后在地上留下两枚鞋印', '脚印|足迹|脚留下的印记'),
    ('world two-people', 'outside-border', 'association'): ('在地图边界另一侧的物件代表来自别国', '外国的|外来的（指外国）|国外的'),
    ('timeline-chain', 'endless-time', 'arrow'): ('时间线向右一直延伸，箭头伸出边界', '永远，总是|永远|永远地|永恒地'),
    ('two-people', 'friendly-pair', 'association'): ('两个朋友站在一起，身旁有代表友谊的心形', '朋友|好友|朋友关系|要好的朋友'),
    ('map-pin', 'departure-point', 'arrow'): ('地图上箭头从标出的地点出发，远离起点', '从|从某个点出发'),
    ('tail-outline', 'furry-tail', 'arrow'): ('尾巴的边缘有一圈细密而蓬松的毛', '毛茸茸的|多绒毛的|覆有绒毛'),
    ('empty-field', 'garden-beds', 'arrow'): ('小路两旁种着一片花和绿叶植物', '花园|园子|花圃|小花园'),
    ('green-grass', 'hay-bale', 'arrow'): ('晒干的草收成一捆，旁边还有几根散茎', '干草|成捆干草'),
    ('person', 'person bicycle-shape', 'association'): ('人物身旁的自行车用线连到他，表示他拥有它', '有|拥有某物|持有某物'),
    ('heart pulse', 'healthy-person', 'association'): ('正在活动的人身旁有正常跳动的心率线', '健康|健康的|身体健康|身体好'),
    ('two-people', 'greeting-wave', 'arrow'): ('两个人中的一个抬手招呼，脸旁有话语框', '嘿|嗨|招呼对方'),
    ('person', 'person-hidden', 'arrow'): ('先出现的人后来躲到挡板后，只露出一小部分', '躲藏|藏起来|藏身'),
    ('certificate', 'cheering-crowd', 'arrow'): ('获胜队伍举手，四周出现欢呼的声音线', '欢呼声|万岁（欢呼）|为胜利欢呼'),
    ('question', 'how-steps', 'arrow'): ('问号连接几个依次完成的步骤，询问做法', '如何|怎么做|怎么样的方法'),
    ('person thought', 'speech personal-view', 'arrow'): ('说话者发出自己的看法，并用手指向自己', '在我看来|依我看|在我眼里'),
    ('eye', 'intent-interest', 'arrow'): ('看到一本书后，人物的注意力停在书上', '感兴趣的|对…感兴趣|感到有兴趣'),
    ('world', 'world-handshake', 'association'): ('世界图旁的两方握手，表示跨国交流', '国际的|国与国之间的|跨国的'),
    ('checklist', 'listed-item', 'arrow'): ('清单所列的一项对应一个具体物品', '物品|一件东西|一项物品'),
    ('speech', 'language-exchange', 'both'): ('两个人用说话气泡交换意思', '语言|口头语言|人与人用的语言'),
    ('teacher-board', 'students classroom-board', 'association'): ('教师在黑板前给一组学生讲课', '课|一节课|一堂课'),
    ('person', 'allow-entry', 'arrow'): ('有人做出同意手势，另一人可以走入门口', '让|允许某人做某事'),
    ('life', 'person plant', 'association'): ('人物和植物都在生长，画面用心形表示生命', '生命|生命力'),
    ('cord-outline', 'cord-loop', 'arrow'): ('一根线弯成一个闭合的圈', '环，圈|使成环|绕成一个环|成环'),
    ('lotion-bottle', 'lotion-on-skin', 'arrow'): ('从瓶里倒出少量护肤液，涂在手部皮肤上', '护肤液|润肤露|护肤乳液'),
    ('magic-hat', 'magic-rabbit', 'arrow'): ('兔子从原先空着的魔术帽里冒出来', '神奇的|有魔力的|魔法般的'),
    ('item-single', 'countless', 'arrow'): ('一个物件旁边出现数量很多的一组物件', '许多|很多|好多|许许多多'),
    ('group', 'member-focus', 'arrow'): ('一组人里面的一位用圈标出', '成员|一名成员|团体成员'),
    ('two-people', 'happy-faces', 'arrow'): ('画框里的人都露出笑容，旁边有庆祝标记', '欢乐的|愉快欢乐|欢快的'),
    ('sleep', 'short-nap', 'association'): ('沙发上睡着的人旁有短时钟表标记', '小睡|打盹|打个盹|短时间睡一会儿'),
    ('worn-shirt', 'new-tagged-object', 'different'): ('用旧的上衣旁是刚买来、还挂着价签的上衣', '新的|新买的|全新的'),
    ('many-waves', 'cover-ears', 'arrow'): ('附近响起许多声音，人物用双手捂住耳朵', '噪音|噪声|吵人的声音'),
    ('world', 'compass-ne', 'arrow'): ('指南针的箭头指向北与东之间的位置', '东北方|东北方向'),
    ('world', 'compass-nw', 'arrow'): ('指南针的箭头指向北与西之间的位置', '西北方|西北方向'),
    ('check', 'reject', 'different'): ('叉号表示把前面的说法否定', '不|表示否定'),
    ('occupied-place', 'left-place', 'arrow'): ('两处建筑中，箭头指向左边一处', '在左边|左侧的位置|左边的'),
    ('computer-display', 'connected-computer', 'arrow'): ('电脑通过连线连接到网络', '在线的|在线地|联网状态下|连接到网络的'),
    ('placed-object', 'toe-pain', 'arrow'): ('脚碰到障碍后，脚趾旁出现痛感线', '哎哟|痛得叫出声|表示疼痛的感叹'),
    ('truck-outline', 'parking-space', 'arrow'): ('车开入白线标出的停车位，停在框内', '停车|停放车辆|车停好'),
    ('cake', 'birthday-party', 'association'): ('几位来宾围着摆有蛋糕和礼物的桌子庆祝', '聚会|生日聚会|派对|庆祝聚会'),
    ('person', 'pet-bowl', 'association'): ('住家旁的猫有项圈和装食物的小碗', '宠物|家养宠物|养来陪伴的动物'),
    ('phone-outline', 'contact-digits', 'association'): ('电话旁写着一串用来拨号的号码', '电话号码|联系电话|电话号码的数字'),
    ('cake', 'cake-piece', 'arrow'): ('蛋糕切开后放到碟子里的一小块', '块，片|一块切下来的东西'),
    ('chessboard', 'chess-players', 'association'): ('两名棋手面对有棋子的棋盘下棋', '下国际象棋|下棋,国际象棋'),
    ('two-people', 'shared-play', 'association'): ('两个孩子在一起玩球', '玩伴|一起玩的伙伴|玩耍伙伴'),
    ('house', 'playroom', 'arrow'): ('房间里有供孩子玩的球和积木', '游戏室|儿童游戏室|玩具室'),
    ('sad', 'gift joy', 'arrow'): ('收到礼物的人从原先的表情变为开心', '使高兴|让人高兴|使开心'),
    ('bare-field', 'plowed-field', 'arrow'): ('田里原先平整的地面被犁出几道垄沟', '犁地|用犁翻土|翻耕土地'),
    ('flat-paper', 'point-marked', 'arrow'): ('一张纸上用笔画出一个小点', '点|图纸上的点|几何中的点'),
    ('hand-open', 'pointed-view', 'association'): ('人物用手指向箭头标出的物件', '指向|指着|指给别人看'),
    ('mail', 'postal-address', 'arrow'): ('信封一角标出邮政编码所在的数字栏', '邮政编码|邮编|地址的邮政编码'),
    ('samples', 'best-in-row star', 'arrow'): ('几个好看的物件里，最美的一项单独亮起星形', '最漂亮的|最美的'),
    ('television-screen', 'video-program', 'arrow'): ('电视里出现一段正在播出的内容', '节目|电视节目|电影|影片'),
    ('rain', 'rain-puddle', 'arrow'): ('雨落下来后在地面低处形成一小片积水', '水坑|小积水坑|小水洼'),
    ('cat-face', 'purring-cat', 'arrow'): ('闭着眼睛的猫身旁有表示低低咕噜声的声波', '咕噜声|发出咕噜声的|猫发出的咕噜声'),
    ('cloud', 'rain', 'arrow'): ('云底落下雨滴，表示多雨的天气', '多雨的|下雨的|雨天的'),
    ('provisions', 'food-plate check', 'arrow'): ('准备的物品都齐全，旁边确认一切就绪', '准备好的|准备就绪的|已经备好'),
    ('plant', 'rod-outline', 'association'): ('单独摆着一根细而长的硬杆', '杆|细长的杆|棍状杆'),
    ('classroom-board', 'school-front', 'association'): ('教学楼的门窗和屋顶钟面从正面画出来', '学校建筑|校舍|学校用的建筑'),
    ('classroom-board', 'schoolgirl', 'association'): ('背着书包的女学生站在课桌旁', '女学生|在校女生'),
    ('plain-page', 'classwork', 'arrow'): ('桌上的课本旁有需要完成的练习纸', '学校功课|课业|学校布置的功课'),
    ('meetup', 'score-board', 'arrow'): ('比分板分成两栏，以两个数字记录参赛双方的得分', '得分|比分|比赛得分'),
    ('seat-outline', 'person-seated', 'arrow'): ('椅子上原先空着，后来有一人坐下', '座位|使就座|座席|指定的一个座位'),
    ('food-plate', 'served-food', 'arrow'): ('服务员将餐盘送到坐着的客人面前', '端上|端上饭菜|上菜|给客人上菜'),
    ('wall', 'wall-shelf', 'arrow'): ('墙上安装了一层放书和小物件的架子', '架子|搁架|置物架'),
    ('plants-and-ground', 'raised-shovel', 'association'): ('有一根柄和一片用来挖土的铲面', '铲子|铁铲|铲'),
    ('plain-road', 'road-signs', 'arrow'): ('路边立起有箭头和图形的交通标志', '标志|交通标志|路标|道路标志'),
    ('snow', 'snowball', 'arrow'): ('飘落的雪被团成一个雪球', '雪球|一团雪球'),
    ('cloud', 'snow', 'arrow'): ('云下画着一排飘落的雪花', '多雪的|下雪的|多雪天气'),
    ('sound-waves', 'small-sound', 'arrow'): ('声音从较大的波纹变成很短的小波纹', '轻柔地|轻声地|温柔地'),
    ('person', 'song-page', 'association'): ('人物旁的纸上有表示歌曲旋律的音符', '歌曲|歌|一首歌'),
    ('ordinary', 'remarkable', 'arrow'): ('相似的物件中，有一件被单独标为特别', '特别的|特殊的|与众不同的一项'),
    ('clothing-outline', 'long-stocking', 'association'): ('长袜的袜筒明显高过普通短袜', '长袜|长筒袜'),
    ('cloud', 'sun-with-clear-sky', 'arrow'): ('太阳出来后，天空开阔明亮', '晴朗的|晴天的|阳光明媚的'),
    ('shop-small', 'grocery-aisle', 'arrow'): ('货架上排着果蔬和日用食品，旁边有购物车', '超市|超级市场'),
    ('family-tree', 'surname-mark', 'association'): ('同一户家人旁的名牌都圈出相同的姓氏位置', '姓氏|姓|家族姓氏'),
    ('gift', 'surprise', 'arrow'): ('出乎意料的礼物使人睁大眼睛', '令人惊讶的|意外而惊喜的|使人吃惊的'),
    ('person', 'swimming', 'association'): ('人物在水里向前游，只有头和手臂露出水面', '游泳者|游泳的人'),
    ('person', 'dry-mouth', 'arrow'): ('人物嘴干，想着面前的一杯水', '口渴|渴得想喝水|干渴'),
    ('plain-shirt', 'tight-shirt', 'different'): ('衣服太贴身，两侧的箭头表示绷紧', '紧的|紧紧地|过紧的|绷紧的'),
    ('bell-shape', 'small-sound', 'arrow'): ('铃铛碰响后出现一圈轻微的声波', '叮当声|铃铛叮当响'),
    ('world', 'tourist-camera', 'association'): ('游客身旁有旅游地图和相机', '游客|旅行者|旅游者|观光者'),
    ('village', 'town-center', 'arrow'): ('道路两旁聚着许多店铺和住家，形成城镇', '城镇|小镇|镇上的聚落'),
    ('food-plate', 'ice-treat', 'association'): ('小孩得到一份冰淇淋作为特别的款待', '款待，乐事|特别的款待|一份小奖励'),
    ('person', 'want-object', 'arrow'): ('人物想得到一件东西，物品出现在他的想法气泡旁', '想要|想做某事|想得到某物|想去做'),
    ('person', 'sadder-face', 'arrow'): ('原来平常的脸上露出不快乐的表情', '不快乐的|不开心的|心情不快的'),
    ('house', 'upstairs-floor', 'arrow'): ('楼梯上方的楼层被箭头标出来', '在楼上|楼上的|上层的'),
    ('person route', 'museum-visit', 'arrow'): ('访客沿路线走到可以参观的建筑前', '参观|访问|到一个地方参观'),
    ('tail-outline', 'tail-wagging', 'both'): ('动物的尾巴从一边摇到另一边', '摇摆|摇尾|摇尾巴'),
    ('two-people', 'wave-at-other', 'arrow'): ('一个人朝对面的朋友举起手招呼', '向某人挥手|对人挥手'),
    ('office-block', 'weather-presenter', 'association'): ('预报员指着显示未来天气的屏幕', '天气预报员|气象播报员'),
    ('calendar', 'seven-day-repeat', 'arrow'): ('两周日历上，同一个星期的位置都被标出', '每周的|每周|一周一次'),
    ('house', 'greeting-wave house', 'arrow'): ('来到门口的访客收到屋里人的挥手迎接', '欢迎|迎接来客|欢迎到来'),
    ('hole-ground', 'water-well', 'arrow'): ('桶由绳子从一口井里提上来', '井|水井|打水用的井'),
    ('wheel-control', 'axle-wheel', 'association'): ('一个带轮圈、轮辐和中心轴的轮子', '轮子|车轮|轮'),
    ('face-profile', 'whistle-shape', 'arrow'): ('哨子发出细小尖锐的声音', '吹口哨|口哨声|吹哨|吹响哨子'),
    ('house', 'forest-animal', 'different'): ('生活在森林里的动物靠近树木和山地', '野生的|在野外生活的|野外生长的'),
    ('clock', 'future-call', 'arrow'): ('未来时间点上的电话表示将要做的事情', '将|将要|将会'),
    ('alphabet-tiles', 'formed-word', 'arrow'): ('几个字母排列成一个有意义的单词', '单词|一个词|词语'),
    ('happy-faces', 'declining-stars', 'arrow'): ('评分由较高变低，后面的结果更差', '更差的|较差的|更坏的'),
    ('samples', 'lowest-score', 'arrow'): ('并列评分中，最低的结果被单独标出', '最差的|最坏的|最糟的'),
    ('two-people', 'offer-tea', 'association'): ('一人向另一人递上茶，询问是否愿意接受', '愿意|乐意接受|愿意做'),
    ('question', 'confirmed-speaker', 'arrow'): ('提问后，人物点头回应，旁边画有勾号', '是的|是，是的|肯定回答'),
}


PRIMARY_CUES = {
    'aha-face': (('joy',-20,12,.81),('idea-lamp',37,-27,.57)),
    'add-to-cup': (('one-drink',8,19,.86),('down-pointer',-35,-22,.39),('item-single',-33,-33,.28)),
    'other-drink': (('one-drink',-30,9,.58),('juice-cup',33,16,.63),('question',0,-34,.29)),
    'phone-apps': (('phone-outline',0,4,1),('colored-icons',1,-2,.6)),
    'verified-speaker': (('person',-31,12,.62),('nod',38,7,.52),('check',43,38,.37)),
    'cradle-empty': (('cradle',0,19,1),),
    'cradle-baby': (('baby-bundle',0,-17,.64),('cradle',0,19,1)),
    'read-carefully': (('plain-page',-23,3,1),('lens',37,17,.66)),
    'confirmed-speaker': (('nod',-15,8,.83),('check',42,26,.58)),
    'raised-axe': (('axe-outline',0,2,.99),),
    'chopped-log': (('wood-pieces',-5,22,.85),('axe-outline',35,-29,.45)),
    'class-in-room': (('classroom-board',-9,-23,.66),('group',12,32,.78)),
    'two-students': (('paired-desks',-1,20,.95),('two-people',2,-29,.76)),
    'blank-comma-line': (('short-lines',0,3,1),),
    'comma-line': (('short-lines',-7,3,.84),('punct-comma',43,3,.71)),
    'dark-room': (('night-low',-4,9,1),),
    'diary-entry': (('plain-page',-10,4,.99),('pen-mark',42,24,.49)),
    'drinking-glass': (('face-profile',-23,-8,.86),('one-drink',37,22,.58)),
    'dream-cloud': (('question',-12,0,1.04),('world',23,7,.39)),
    'flowers-throughout': (('flower',-39,-25,.51),('flower',38,-25,.49),('flower',-40,26,.51),('flower',38,30,.52)),
    'chosen-book': (('book-outline',-25,1,.92),('heart',42,18,.51)),
    'opponents-struggle': (('two-people',0,4,.84),('burst',2,34,.41)),
    'hidden-key': (('key-mark',-24,11,.72),('box-mask',17,2,.72)),
    'found-key': (('key-mark',-13,5,.91),('check',45,27,.49)),
    'quiet-water': (('water',0,20,.91),),
    'fishing-line': (('water',4,28,.94),('rod-outline',-11,-38,.59),('hook-and-fish',18,3,.9)),
    'two-footmarks': (('shoe-print',-31,-11,.59),('shoe-print',31,28,.57)),
    'outside-border': (('cross-border',-9,9,.96),('flag',43,-27,.48)),
    'endless-time': (('timeline-chain',-6,18,.92),('right-arrow',42,-31,.5)),
    'departure-point': (('pin',-43,24,.5),('route',2,6,.84),('pointer',43,-19,.48)),
    'furry-tail': (('tail-outline',0,4,.94),('hair-strokes',-8,1,.86)),
    'garden-beds': (('flower',-37,4,.7),('plant',37,13,.68),('path-small',0,31,.48)),
    'green-grass': (('plant',-30,7,.59),('plant',34,11,.63)),
    'hay-bale': (('wood-pieces',0,11,.76),('banded-bale',-3,-5,1)),
    'healthy-person': (('walking',-15,2,.82),('heart',42,-21,.52)),
    'greeting-wave': (('person',-31,14,.67),('hand-open',25,-20,.43),('person',42,22,.45)),
    'person-hidden': (('person',-31,6,.77),('box-mask',14,2,.92)),
    'cheering-crowd': (('group',-18,20,.93),('star',38,-31,.44),('sound-waves',39,8,.4)),
    'how-steps': (('levels',0,15,.95),('question',39,-31,.47)),
    'personal-view': (('person',-22,14,.64),('left-pointer',31,-15,.54)),
    'intent-interest': (('book-outline',-25,11,.8),('eye',41,-11,.53),('star',38,29,.27)),
    'world-handshake': (('world',-31,-10,.66),('handshake',29,20,.78)),
    'listed-item': (('checklist',-18,0,.84),('item-single',37,17,.67)),
    'language-exchange': (('conversation',0,14,.91),),
    'allow-entry': (('door-shop',-19,12,.86),('check',42,-24,.57)),
    'cord-loop': (('rotate-arc',-9,2,1),('cord-outline',-19,24,.5)),
    'lotion-bottle': (('pump-bottle',0,9,.98),),
    'lotion-on-skin': (('hand-open',-16,7,.87),('drop',39,-16,.55)),
    'magic-hat': (('hat-outline',0,12,.96),),
    'magic-rabbit': (('hat-outline',0,28,.87),('rabbit-ears',0,-28,.88),('star',49,-24,.33)),
    'member-focus': (('group',-3,6,.95),('lens',36,23,.45)),
    'happy-faces': (('joy',-36,5,.63),('joy',34,8,.63),('star',0,-42,.34)),
    'short-nap': (('sleep',-19,17,.83),('clock',41,-24,.43)),
    'new-tagged-object': (('garment',-18,9,.9),('tag',43,18,.43),('star',34,-32,.28)),
    'cover-ears': (('sad',0,5,.86),('hand-open',-52,19,.29),('hand-open',47,18,.31)),
    'occupied-place': (('two-houses',-1,4,.95),),
    'left-place': (('two-houses',-1,17,.89),('left-pointer',-12,-28,.64)),
    'connected-computer': (('computer-display',-13,9,.82),('network',37,30,.38)),
    'toe-pain': (('shoe-print',-17,19,.82),('burst',42,-13,.53)),
    'parking-space': (('park-bay',2,14,1),('truck-outline',-6,10,.66)),
    'birthday-party': (('cake',-2,4,.73),('group',-39,44,.6),('gift',43,28,.49)),
    'pet-bowl': (('cat-face',-28,8,.71),('one-drink',39,27,.45)),
    'contact-digits': (('phone-outline',-31,7,.77),('number-symbols',34,27,.6)),
    'chess-players': (('chessboard',-4,21,.8),('two-people',8,-33,.69)),
    'shared-play': (('two-people',-4,12,.91),('sample-circle',-2,-31,.45)),
    'playroom': (('wide-room',-2,3,1),('toy-bear',26,27,.57)),
    'bare-field': (('landscape-scene',0,7,.96),),
    'plowed-field': (('furrow-lines',0,15,1),('raised-shovel',35,-24,.53)),
    'point-marked': (('flat-paper',-3,8,.9),('drawing-point',0,8,1)),
    'postal-address': (('mail',-29,9,.75),('number-symbols',45,15,.49)),
    'television-screen': (('computer-display',0,12,1),),
    'video-program': (('computer-display',-6,11,.99),('play-symbol',-2,-2,.6)),
    'rain-puddle': (('water',0,27,.93),('drop',21,-23,.53),('drop',-41,-13,.32)),
    'purring-cat': (('cat-face',-25,10,.82),('small-sound',41,9,.47)),
    'school-front': (('house',-4,12,.92),('clock',2,-8,.45)),
    'schoolgirl': (('person',-20,5,.77),('book-outline',38,17,.65)),
    'classwork': (('book-outline',-26,7,.78),('checklist',42,23,.57)),
    'meetup': (('two-opponents',0,4,.97),),
    'score-board': (('score-grid',-2,7,.98),),
    'seat-outline': (('soft-seat',0,9,.96),),
    'person-seated': (('soft-seat',0,24,.91),('person',-2,-14,.77)),
    'served-food': (('person',-38,12,.7),('food-plate',33,28,.66)),
    'wall': (('brick-wall',0,8,.94),),
    'wall-shelf': (('brick-wall',-1,8,.91),('shelf-line',4,20,1)),
    'plants-and-ground': (('plant',-33,14,.61),('flat-sheet',30,35,.58)),
    'plain-road': (('multi-lane',0,9,.95),),
    'road-signs': (('multi-lane',-21,17,.73),('warning',40,-17,.55)),
    'small-sound': (('sound-waves',0,3,.51),),
    'song-page': (('document',-26,7,.8),('musical-notes',37,16,.67)),
    'clothing-outline': (('garment',0,6,.92),),
    'sun-with-clear-sky': (('day',0,8,.92),('sun',16,-16,.6)),
    'shop-small': (('door-shop',0,7,.94),),
    'grocery-aisle': (('shelf-line',-10,21,.89),('small-fruit',-35,-12,.52),('leaf',36,5,.55)),
    'surname-mark': (('family-tree',-21,8,.82),('name-tag',40,10,.51)),
    'dry-mouth': (('sad',-22,13,.8),('one-drink',40,-22,.62)),
    'tight-shirt': (('garment',0,9,.89),('both-in',0,16,.93)),
    'tourist-camera': (('map-pin',-29,7,.72),('camera-outline',39,23,.67)),
    'town-center': (('office-block',5,1,.95),('house',-43,36,.41),('house',42,30,.41)),
    'ice-treat': (('icecream-cone',-17,7,.98),('joy',45,23,.47)),
    'want-object': (('thought',-20,7,.84),('gift',43,24,.51)),
    'sadder-face': (('sad',-7,9,.92),('drop',41,24,.43)),
    'upstairs-floor': (('house',-17,9,.87),('levels',34,20,.55),('up-pointer',45,-24,.34)),
    'museum-visit': (('courthouse',-11,10,.93),('person',43,25,.43)),
    'tail-wagging': (('tail-outline',-4,8,.88),('two-arrows',37,7,.58)),
    'wave-at-other': (('greeting-wave',-3,10,1),('pointer',18,-37,.47)),
    'weather-presenter': (('person',-40,15,.64),('cloud',29,-20,.57),('rain',33,22,.59)),
    'seven-day-repeat': (('calendar',-34,2,.57),('calendar',31,22,.56),('check',44,-28,.33)),
    'water-well': (('hole-ground',0,32,.95),('well-frame',-1,-11,1)),
    'axle-wheel': (('wheel-control',-4,6,.99),('rod-outline',45,30,.42)),
    'whistle-shape': (('whistle',-13,8,.84),('small-sound',41,14,.43)),
    'forest-animal': (('tree',-38,-16,.67),('cat-face',31,19,.74)),
    'future-call': (('future-clock',-25,10,.67),('phone-outline',42,-8,.6)),
    'alphabet-tiles': (('letter-tiles',0,5,.97),),
    'formed-word': (('sample-word',0,4,.96),),
    'declining-stars': (('star',-24,-11,.64),('down-pointer',40,3,.63)),
    'lowest-score': (('falling-chart',-14,6,.8),('reject',42,31,.43)),
    'offer-tea': (('two-people',-7,12,.91),('one-drink',0,43,.44)),
    'classroom-board': (('board',0,4,1),),
    'box-mask': (('appearing-panel',0,8,.94),),
    'path-small': (('route',0,11,.98),),
    'right-arrow': (('straight-arrow',0,4,1),),
    'worn-shirt': (('plain-shirt',0,9,.94),('crack',0,8,.54)),
}


def draw_primary_cue(art, name, x, y, scale):
    """Draw a single object or symbol in the local vignette coordinates."""
    def p(a, b):
        return x+a*scale, y+b*scale

    def line(points, fill=INK, width=4):
        art.line([p(*point) for point in points], fill, width)

    def box(bounds, fill, radius=5):
        a, b, c, d = bounds
        art.rect((*p(a,b), *p(c,d)), fill, INK, 3, radius=radius)

    def disk(a, b, rx, fill, ry=None):
        ry = rx if ry is None else ry
        art.ellipse((*p(a-rx,b-ry), *p(a+rx,b+ry)), fill, INK, 3)

    def shape(points, fill):
        art.polygon([p(*point) for point in points], fill, INK, 3)

    def label(text, a, b, size, fill=INK):
        font = ImageFont.load_default(max(9, round(size * scale * SCALE)))
        art.draw.text(art.box(p(a,b)), text, font=font, fill=fill, anchor='mm')

    if name in {'book-outline', 'phone-outline', 'camera-outline', 'pump-bottle',
                'one-drink', 'juice-cup', 'appearing-panel', 'park-bay', 'play-symbol'}:
        if name == 'book-outline':
            shape([(-59,-38),(-4,-45),(56,-37),(56,39),(-3,34),(-59,40)], BLUE)
            line([(-3,-42),(-3,35)], INK, 4)
            for b in (-18,-1,17):
                line([(-45,b),(-14,b-4)], WHITE, 4)
                line([(11,b-4),(42,b)], WHITE, 4)
        elif name == 'phone-outline':
            box((-29,-58,30,53), BLUE, 10)
            box((-24,-43,25,38), '#c4ddd7', 4)
            disk(1,46,3,WHITE)
        elif name == 'camera-outline':
            box((-61,-28,61,38), BLUE, 7)
            box((-35,-38,-9,-26), TAN, 2)
            disk(8,6,26,INK)
            disk(8,6,16,'#c3ddd8')
        elif name == 'pump-bottle':
            box((-28,-27,28,46), TEAL, 9)
            box((-22,1,22,27), WHITE, 5)
            line([(0,-24),(0,-49),(27,-49)], INK, 8)
        elif name in {'one-drink','juice-cup'}:
            shape([(-42,-40),(43,-40),(34,39),(-31,39)], '#c5ddda')
            shape([(-35,-8),(36,-8),(30,34),(-27,34)], BLUE if name == 'one-drink' else GOLD)
        elif name == 'appearing-panel':
            box((-35,-47,36,46), TAN, 4)
        elif name == 'park-bay':
            box((-58,-43,59,45), '#97aeac')
            line([(-52,33),(-52,-34),(52,-34),(52,34)], WHITE, 7)
        else:
            shape([(-22,-32),(-22,37),(38,0)], CORAL)
    elif name in {'best-in-row','colored-icons','short-lines','punct-comma','pen-mark','score-grid',
                  'chessboard','letter-tiles','sample-word','idea-lamp','compass-ne','compass-nw'}:
        if name == 'best-in-row':
            for i in range(3):
                a = -46 + i*46
                box((a-17,6,a+17,43), GOLD if i == 1 else BLUE, 4)
            star(art, *p(0,-18), 23*scale, GOLD)
        elif name == 'colored-icons':
            for i, fill in enumerate((TEAL,GOLD,CORAL,BLUE,VIOLET,TEAL)):
                a, b = -26+28*(i%2), -45+29*(i//2)
                box((a,b,a+21,b+20), fill, 4)
        elif name in {'short-lines','punct-comma','pen-mark'}:
            if name == 'short-lines':
                for b in (-23,2,27):
                    line([(-57,b),(37,b)], TEAL, 6)
            elif name == 'punct-comma':
                label(',', 4, -6, 101, CORAL)
            else:
                line([(-37,31),(41,-34)], GOLD, 12)
                shape([(-42,37),(-33,20),(-25,29)], INK)
        elif name == 'score-grid':
            box((-62,-38,62,38), INK)
            line([(0,-34),(0,34)], WHITE, 3)
            for a, n in ((-42, 2),(17,1)):
                number_label(art,n,*p(a,-23),1.31*scale,WHITE)
        elif name == 'chessboard':
            for row in range(8):
                for col in range(8):
                    a,b=-53+13*col,-53+13*row
                    art.rect((*p(a,b),*p(a+13,b+13)), TAN if (row+col)%2 else WHITE)
            for a,b,fill in ((-40,16,INK),(-13,-29,TEAL),(13,29,INK),(43,-14,TEAL)):
                disk(a,b,8,fill)
                line([(a-7,b+10),(a+7,b+10)],INK,3)
        elif name in {'letter-tiles','sample-word'}:
            letters = 'PNE' if name == 'letter-tiles' else 'PEN'
            for i, letter in enumerate(letters):
                a = -37 + i*37
                box((a-15,-23,a+15,27), TAN if name == 'letter-tiles' else GOLD)
                label(letter,a,1,30)
        elif name == 'idea-lamp':
            disk(0,-14,27,GOLD)
            box((-12,4,12,35), BLUE, 4)
            for angle in (-pi/2,-pi/5,pi,pi*1.18):
                line([(36*cos(angle),-14+36*sin(angle)),(51*cos(angle),-14+51*sin(angle))],GOLD,5)
        else:
            disk(0,0,60,WHITE)
            for a,b,text in ((0,-47,'N'),(44,0,'E'),(-44,0,'W'),(0,47,'S')):
                label(text,a,b,16)
            end = p(31 if name == 'compass-ne' else -31,-33)
            arrow(art,p(0,2),end,CORAL,6)
    elif name in {'axe-outline','banded-bale','wood-pieces','brick-wall','shelf-line','paired-desks',
                  'rod-outline','hook-and-fish','cord-outline','furrow-lines','well-frame','cradle',
                  'baby-bundle','drawing-point'}:
        if name == 'axe-outline':
            line([(-39,42),(25,-41)],TAN,12)
            shape([(6,-27),(22,-50),(46,-38),(37,-10)],BLUE)
        elif name in {'banded-bale','wood-pieces','furrow-lines'}:
            for i,b in enumerate((-20,0,20,40)):
                line([(-55,b),(35+i*5,b-23)],TAN if name!='furrow-lines' else '#a97756',9)
            if name == 'banded-bale':
                for a in (-14,16):
                    line([(a,-43),(a+8,39)],GOLD,5)
        elif name in {'brick-wall','shelf-line','paired-desks'}:
            if name == 'brick-wall':
                for row in range(3):
                    for col in range(3):
                        a,b=-61+39*col+row%2*8,-37+25*row
                        box((a,b,a+37,b+22),TAN,2)
            elif name == 'shelf-line':
                line([(-60,24),(60,24)],INK,8)
                for i,fill in enumerate((BLUE,GOLD,TEAL)):
                    a=-44+i*33
                    box((a,-24,a+25,19),fill,3)
            else:
                for a in (-34,34):
                    box((a-27,-24,a+26,13),TAN)
                    line([(a-19,14),(a-19,39)],INK,5)
                    line([(a+19,14),(a+19,39)],INK,5)
        elif name == 'rod-outline':
            line([(-48,37),(48,-40)],TAN,11)
        elif name == 'hook-and-fish':
            line([(-54,-12),(22,-52),(22,9),(34,18),(42,4)],INK,4)
            disk(-13,27,26,BLUE,12)
            shape([(-37,27),(-53,14),(-53,40)],GOLD)
            disk(3,25,3,INK)
        elif name == 'cord-outline':
            path=curve([p(-59,23),p(-20,-38),p(1,62),p(55,-22)])
            art.line(path,TEAL,8)
        elif name == 'cradle':
            shape([(-62,-17),(62,-17),(44,22),(-44,22)],TAN)
            line([(-54,31),(-30,38),(30,38),(54,31)],INK,5)
            for a in (-53,-27,0,27,53):
                line([(a,-17),(a*.7,20)],TEAL,3)
        elif name == 'baby-bundle':
            disk(-30,-5,17,TAN)
            shape([(-18,-14),(47,-16),(59,2),(33,19),(-20,22)],BLUE)
        elif name == 'drawing-point':
            disk(8,1,5,INK)
            line([(15,-5),(52,-39)],GOLD,8)
        else:
            line([(-48,31),(-48,-35),(48,-35),(48,31)],TAN,8)
            line([(0,-35),(0,24)],INK,4)
            box((-17,17,18,42),BLUE,3)
    elif name in {'plain-shirt','colored-shirt','long-stocking','hat-outline','rabbit-ears','cat-face',
                  'hair-strokes','tail-outline','bell-shape','whistle','cake-piece','icecream-cone',
                  'snowball','key-mark'}:
        if name in {'colored-shirt','plain-shirt'}:
            shape([(-19,-38),(-49,-29),(-62,-5),(-42,15),(-27,3),(-27,43),
                   (29,43),(29,3),(44,15),(63,-5),(48,-29),(20,-38),(0,-27)],
                  WHITE if name=='plain-shirt' else VIOLET)
            if name == 'colored-shirt':
                for b,color in ((-7,GOLD),(9,GREEN),(26,CORAL)):
                    line([(-25,b),(27,b)],color,10)
        elif name == 'long-stocking':
            shape([(-33,-52),(21,-52),(21,12),(49,23),(42,42),
                   (-21,42),(-33,24)],CORAL)
            line([(-30,-37),(20,-37)],WHITE,8)
        elif name == 'hat-outline':
            box((-38,-38,38,29),INK,7)
            line([(-58,29),(58,29)],INK,13)
            line([(-39,12),(39,12)],CORAL,8)
        elif name in {'rabbit-ears','cat-face'}:
            disk(0,12,38,TAN,32)
            for a in (-20,20):
                if name == 'rabbit-ears':
                    disk(a,-32,13,TAN,27)
                else:
                    shape([(a-18,-6),(a,-43),(a+18,-10)],TAN)
                disk(a,8,4,INK)
            disk(0,21,6,CORAL)
            if name == 'cat-face':
                for d in (-1,1):
                    for b in (20,29):
                        line([(d*20,b),(d*54,b-5)],INK,3)
        elif name in {'hair-strokes','tail-outline'}:
            if name == 'tail-outline':
                path=curve([p(-53,37),p(-1,43),p(45,18),p(49,-37)])
                art.line(path,TAN,14)
            else:
                for i in range(6):
                    a=-35+13*i
                    line([(a,41-i*4),(a-5,32-i*6)], '#936853', 4)
        elif name == 'bell-shape':
            shape([(-36,24),(-24,-26),(21,-26),(39,24)],GOLD)
            disk(0,33,8,CORAL)
            disk(0,-31,7,INK)
        elif name == 'whistle':
            box((-50,-15,23,18),BLUE,5)
            disk(24,4,22,TEAL)
            disk(26,4,7,WHITE)
        elif name == 'cake-piece':
            shape([(-43,30),(-21,-23),(51,4),(35,42)],TAN)
            line([(-26,8),(44,24)],CORAL,7)
        elif name == 'icecream-cone':
            shape([(-35,0),(38,0),(0,56)],TAN)
            disk(0,-19,37,CORAL,29)
        elif name == 'snowball':
            disk(0,9,46,WHITE)
            for a,b in ((-19,0),(12,17),(1,33)):
                disk(a,b,4,BLUE)
        else:
            disk(-32,-8,21,GOLD)
            disk(-32,-8,9,WHITE)
            line([(-9,-8),(52,-8),(52,11)],GOLD,11)
            line([(30,-8),(30,9)],GOLD,8)
    else:
        return False
    return True
