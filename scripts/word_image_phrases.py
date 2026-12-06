"""Pictorial examples for common phrases and missing everyday meanings."""

from math import cos, pi, sin

from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, WHITE, curve

PHRASE_SCENES = {
    ('person', 'remembered-many', 'arrow'): ('同一个人回忆出几张看过的图画', '好记性|记忆力好|记忆力强'),
    ('photo-frame', 'joy photo-frame', 'association'): ('人物看着过去的合照，回忆中的事情让他微笑', '美好的回忆|愉快回忆|美好回忆'),
    ('plain-page', 'document-check', 'arrow'): ('照着一份写好的资料来判断下一件事', '根据|依据|依照|依照已有资料'),
    ('two-people', 'giant-person', 'different'): ('一个巨人站在两个人之间，身高明显更高', '一个巨人|巨人|高大的巨人'),
    ('speech question', 'handshake check', 'arrow'): ('讨论一项要做的事后，双方握手表示同意', '同意做某事|赞成做某事|同意去做'),
    ('running-pair', 'front-runner', 'arrow'): ('跑步的人中，领先的那一位已经到了前方', '在……前面|在…前面|领先于|走在前面'),
    ('closed-door', 'open-opportunity', 'arrow'): ('原来关着的门打开后，人物可以向目标前进', '做某事的机会|有机会做某事|机会|机遇'),
    ('calendar', 'person meeting', 'arrow'): ('按日程安排，一个人来到会议桌旁参加会议', '参加会议|出席会议|参加会谈'),
    ('warning route', 'go-around', 'arrow'): ('人物绕开面前的危险路段', '避免做某事|避开某项行为|尽量不做'),
    ('plain-page', 'landscape-scene document', 'association'): ('正文前的一幅场景图提供故事的背景资料', '背景信息|背景资料|背景知识'),
    ('cradle-baby', 'gift musical-notes', 'association'): ('新生儿身旁的音符代表与生俱来的才能', '天生具有|与生俱来的|天生有这种能力'),
    ('helped-person', 'friendly-pair joy', 'arrow'): ('愿意帮忙的人笑着走向需要帮助的人', '乐意做某事|很乐意做|愿意帮助做某事'),
    ('small-parts', 'tool certificate', 'arrow'): ('人物熟练地完成工作，并获得确认凭证', '擅长|善于|擅长做某事|有本领做'),
    ('walking', 'healthy-person heart', 'arrow'): ('完成运动以后，图中的心形表示对身体有益', '对…有益|有益|有益于|益处'),
    ('calendar', 'season-harvest', 'association'): ('日历选中一段时间，此时水果已成熟上市', '当季的|应季的|正合时令|在上市季节'),
    ('small-parts', 'formed-shape', 'arrow'): ('多个小部件合起来，构成一个整体', '由……构成|由…组成|由…构成|由若干部件组成'),
    ('food-plate', 'planned-meals', 'arrow'): ('盘中食物份量按计划重新分配', '节食|控制饮食|减少饮食量'),
    ('factory', 'job-ended', 'arrow'): ('工厂关门后，原先上班的人手里没有工牌', '失业|失去工作|没有工作的'),
    ('two-people', 'polite-greeting', 'arrow'): ('一人向另一人点头问候，表示对他有礼貌', '对某人有礼貌|有礼貌的行为|讲礼貌'),
    ('person', 'cheering-crowd heart', 'association'): ('大家面向同一个人并表示欢迎', '受...欢迎|受欢迎|广受欢迎|受到爱戴'),
    ('plain-page', 'required-task', 'arrow'): ('规则文件上的项目由醒目的符号标为必须完成', '被要求做某事|按规定必须做|被要求做|按要求完成'),
    ('person document', 'strict-standard', 'association'): ('有人按清晰标准核对对方的每项表现', '对…严格|严格要求某人|对人要求严格'),
    ('repeat-ticks', 'bored', 'arrow'): ('同样的事情重复太多次后，人物显得厌倦', '厌倦|厌烦|对…感到厌烦|倦于'),
    ('person checklist', 'done-list check', 'arrow'): ('人物把应该遵守的几项要求全部做到', '表现良好|行为表现好|表现出色|做好本职工作'),
    ('house', 'check-in-desk', 'arrow'): ('旅馆入口处的客人把凭证交给前台，旁边放着房间钥匙', '办理入住|登记入住|入住登记'),
    ('check-in-desk', 'return-key', 'arrow'): ('客人在离开旅馆时把房间钥匙还给前台', '退房|办理退房'),
    ('one-drink one-drink', 'clinking-glasses', 'arrow'): ('两只装满的杯子碰到一起，旁边出现庆祝的线条', '干杯|举杯庆祝|碰杯'),
    ('speech', 'language-exchange', 'both'): ('两个说话气泡从交谈双方传向对方', '与某人交流|与人沟通|彼此沟通'),
    ('samples', 'focused-one', 'arrow'): ('把注意力集中到多件物品中的一件', '集中精力于|专注于|把注意力放在某事上|专心于'),
    ('separate-nodes', 'joined-network', 'arrow'): ('原先分开的两处经过连接线连到一起', '与…建立联系|与…相连|与对方建立联系'),
    ('flat-sheet', 'decorated', 'association'): ('原先素净的物品加上用于装饰的图案', '用某物装饰|用…来装饰'),
    ('warning', 'quiet-heart', 'arrow'): ('先出现导致伤害的原因，随后心跳停止', '死于|因…死亡|因某事去世'),
    ('food-plate', 'washing-dishes', 'arrow'): ('水槽上方的盘子正在用清水洗净', '洗碗|洗餐具|洗盘子'),
    ('person thought', 'future-hope star', 'association'): ('人物想象自己将来完成很想做的一件事', '梦想做某事|梦想实现某事|渴望做某事'),
    ('large-parcel', 'small-carry', 'different'): ('人物可以用一只手带走体积较小的物品', '便于携带|易于携带|携带方便|便携的'),
    ('ordered', 'ongoing-list', 'arrow'): ('已经画了几件物品，后面的小点表示还有别的', '等等|以及其他|诸如此类'),
    ('two-opponents', 'equal-balance check', 'association'): ('比赛的两方遵从同一组规则，用平衡的天平表示公平', '公平竞赛|公平比赛|公平竞争'),
    ('map-pin', 'distant-pins', 'different'): ('同一张地图里的两个地点相隔很远', '遥远|遥远的|在远处|距离很远'),
    ('checklist', 'done-list', 'association'): ('待办清单上的最后一项打了勾，表示事情已经做完', '完成做某事|做完某件事情|事情做完'),
    ('walking route', 'kite-on-string', 'arrow'): ('人在地面上拉着一根线，另一端是飞起来的风筝', '放风筝|放飞风筝'),
    ('samples', 'example-focus', 'arrow'): ('从一组事物中标出一个具体例子', '例如|比如说|举例来说'),
    ('warning', 'person shield', 'association'): ('看到危险提示的人先使用防护物品', '为了安全|为安全起见|出于安全考虑'),
    ('document', 'debate-table', 'association'): ('准备过讲稿的人向现场听众发言', '发表演讲|做报告|演讲发言'),
    ('mold-food', 'disgust reject', 'arrow'): ('食物令人厌烦，人物用叉号表示不喜欢做这件事', '讨厌做某事|不喜欢做某事|很不愿做'),
    ('eye', 'scene-overview check', 'arrow'): ('眼睛对远处景物有通畅的视线', '清楚看到|看得清楚|看得很清楚'),
    ('person', 'tool star', 'association'): ('人物展现某项出色的技能，用星形标出天赋', '有…天赋|对…有天赋|有天赋|有某项天赋'),
    ('path-choice', 'hard-route', 'arrow'): ('一条有障碍的路线说明做一件事遇到困难', '做...有困难|做某事有困难|做起来有困难'),
    ('two-people', 'shared-play joy', 'arrow'): ('两个人做同一项游戏时都露出笑容', '做某事开心|开心地做某事|玩得开心'),
    ('hand-object', 'person tool check', 'association'): ('人物使用合适的工具把面前的任务做成了', '有能力做|有能力做某事|具备做事的能力'),
    ('ordered', 'scattered', 'different'): ('整齐的一排物件变得乱七八糟', '乱七八糟|杂乱无序|一团乱'),
    ('mixed-shapes', 'aligned-row', 'arrow'): ('几个物件沿着一根直线连续摆好', '连续地|排成一排|接连出现|连续排列'),
    ('rain sun', 'walking umbrella', 'association'): ('不管是晴天还是雨天，人物都照常出门', '风雨无阻|在各种天气下|不论什么天气'),
    ('rain question', 'umbrella check', 'arrow'): ('想到有可能下雨，先把伞准备好', '以防万一|以防出现问题|为防万一'),
    ('sample-circle', 'matching-features', 'association'): ('两个不同物件共有的那一部分用相同颜色标出', '共同点|共有的特征|相同之处'),
    ('hand-object', 'two-arrows parcel', 'both'): ('两件东西朝相反方向交给对方', '作为交换|用来交换|作为交换条件|交换物品'),
    ('scattered', 'overview', 'association'): ('多项具体内容同时放到一个框里观察整体', '总的来说|总体来说|一般来说|从总体上看'),
    ('star target', 'walking route', 'arrow'): ('先给出要到达的目标，再看到为此采取的行动', '为了|为的是|为了达到目的'),
    ('speech', 'reworded-speech', 'arrow'): ('同一个意思先后用不同样式的话语框表达', '换句话说|用另一种说法|换一种说法'),
    ('pieces', 'fitted', 'association'): ('小部件已经放进事先准备好的位置', '就位|处于适当位置|到了应在的位置'),
    ('plain-page', 'short-summary', 'arrow'): ('一张较长的说明压缩成几行简短的要点', '简言之|简而言之|简单地说|简短概括'),
    ('map-grid', 'area-mark', 'arrow'): ('地图上一片有边界的区域被圈出来', '在该地区|附近一带|在附近地区|所在区域'),
    ('map-grid', 'middle-point', 'association'): ('几个点中正中间的一个用醒目标记圈出', '在……中间|在…中间|位于…中间|处于中间'),
    ('large-parcel', 'certificate star', 'arrow'): ('付出努力完成任务后，得到有意义的结果', '值得|值得这么做|值得付出努力'),
    ('repeat-ticks', 'unbroken-action', 'arrow'): ('同一个动作沿时间线连续做下去', '继续做|持续做某事|继续做某事|接着做'),
    ('person', 'leaning-figure', 'arrow'): ('人物的上半身在脚的前方倾斜', '身体前倾|身子向前倾|向前倾斜'),
    ('phone-outline', 'message-saved', 'arrow'): ('在电话旁留下一条能被另一人读到的消息', '留言|留下一条消息|给人留口信'),
    ('large-bar', 'falling-chart', 'arrow'): ('折线持续下降，后面的数量越来越少', '越来越少|数量逐渐变少|日益减少'),
    ('speech', 'mask reject', 'arrow'): ('说出来的话罩着一层伪装，表示欺骗对方', '欺骗某人|对某人说谎|向某人撒谎'),
    ('lamp-off', 'bright-lamp', 'arrow'): ('灯原先没有发亮，接通之后向外散发光线', '点亮|照亮|把灯点亮|使亮起来'),
    ('plant food-plate', 'animal-eating', 'arrow'): ('小动物依靠面前的植物获得食物', '靠某物为生|依靠某物生活|以特定食物为生'),
    ('name-tag', 'copy-name', 'arrow'): ('原有名字被示意为新对象选择名字的来源', '以…命名|以…的名字命名|借用…的名字'),
    ('people', 'any-person', 'different'): ('任何一位人物都可以是指向的那个人', '无论你是谁|不管你是谁'),
    ('nonempty-box', 'all-removed', 'arrow'): ('框里剩下的物件移出后，再也没有其他东西', '没有别的|没有其他东西|仅此而已'),
    ('house', 'house flame', 'arrow'): ('房屋外侧出现火焰，表示着火的状态', '着火|起火|处于着火状态'),
    ('view-a', 'view-b', 'different'): ('从另一侧看同一个东西，出现另一面', '另一方面|从另一方面看|换个方面看'),
    ('two-houses', 'facing-opposite', 'association'): ('两栋房子分别位于道路的两侧，彼此正对', '在…对面|对面的位置|彼此相对'),
    ('samples', 'out-of-line', 'arrow'): ('一组物件中，其中一件偏离原来排定的位置', '位置不当|不在原位|离开了原位|放错位置'),
    ('small-parts', 'one-important', 'arrow'): ('组成物件的几个部件里，有一块对整体作用很大', '起重要作用|发挥重要作用|起主要作用'),
    ('document', 'pin pointed-view', 'arrow'): ('说清一件事后，箭头明确指向所指出的细节', '指出|说明所指的部分|明确指出'),
    ('samples', 'single-check heart', 'arrow'): ('两个备选项目中，更喜欢的一项被心形标出来', '更喜欢做某事|宁愿选择做某事|更喜欢|偏好某种活动'),
    ('person clock', 'walking pointer', 'arrow'): ('一个人用时间标记催促另一个人快点行动', '催促某人做某事|催促别人赶紧做'),
    ('path-choice', 'safe-choice reject', 'arrow'): ('两个可选做法中，选择了其中一种', '而不是|与其…不如|选择做这个而非另一个'),
    ('speech', 'person hand-stop', 'different'): ('一人发出请求，另一人抬手表示不能答应', '拒绝做某事|拒绝答应做某事|不肯做'),
    ('clock', 'fast-run', 'association'): ('人物看见时间快到了，匆忙向前跑', '匆忙做某事|赶忙做某事|赶紧行动'),
    ('person parcel', 'parcel-between', 'arrow'): ('一人把包裹交给另一人', '送给某人某物|送给别人某物|赠送某物'),
    ('parcel', 'parcel mail', 'arrow'): ('包裹贴上邮件信息后，沿箭头送向收件人', '寄某物给某人|邮寄给某人|把物品寄出'),
    ('score-board', 'record-high', 'arrow'): ('新的成绩超过原来的最高标记，旁边出现星形', '创纪录|创造纪录|打破旧纪录'),
    ('night-low', 'firework-sky', 'arrow'): ('夜空里出现向外展开的烟花图案', '燃放烟花|放烟花|放焰火'),
    ('cake', 'shared-cake', 'arrow'): ('一整个蛋糕分成几小块，由几个人一起分享', '分享蛋糕|分蛋糕给别人'),
    ('person', 'self-praise star', 'arrow'): ('人物举起展示自己的物件，周围用星形强调', '炫耀|卖弄|展示给别人看以自夸'),
    ('two-people', 'museum-visit pointer', 'arrow'): ('其中一人给访客指路，引领他参观建筑', '带某人参观|带别人四处看看|领着人参观'),
    ('two-people', 'speech topic-focus', 'association'): ('两个人的话语气泡指向同一个谈论主题', '谈论某事|就某事交谈|讨论一件事'),
    ('clock', 'clock classwork', 'association'): ('时钟和做的事情摆在一起，表示花了一段时间做它', '花时间做某事|花费时间在某事上|花时间做'),
    ('heart', 'symbol-samples', 'arrow'): ('用一个熟悉的图形表示看不见的事物', '某事物的象征|代表某种事物的标志'),
    ('phone-outline', 'tapped-screen', 'arrow'): ('手指碰到屏幕上的触点，触点旁出现一圈波纹', '轻触屏幕|点按屏幕|用手指触屏'),
    ('cause-effect', 'cause-highlight', 'association'): ('箭头连起前因和结果，并把起因单独标亮', '做某事的原因|某件事的原因|导致这样做的缘由'),
    ('clock', 'time-portal', 'arrow'): ('人物由一处时间标记进入另一处时间标记', '穿越时空|穿越时间|从一个时代跨到另一个时代'),
    ('samples', 'random-choice', 'association'): ('在一排物件中，每一个都可以任意选择', '无论什么|不管什么|任意事物|任何事'),
    ('calendar', 'any-hour', 'association'): ('时钟旁标出多个都可以选择的时间点', '无论何时|不管什么时候|任何时候'),
    ('map-grid', 'random-pins', 'association'): ('地图上有多个可作为目标的地点', '无论何处|任何地方|不管去哪里|任意地点'),
    ('two-people tag', 'question-tag', 'arrow'): ('物件和两个可能的主人放在一起，问号询问归属', '谁的|属于谁|是谁的'),
    ('night-low', 'evening-clock', 'association'): ('钟表与地平线旁的新月一起表示较晚时间', '在傍晚|到了晚上|在晚上|晚上时'),
    ('calendar', 'work-week', 'arrow'): ('一周中前五天有工作标记，周末两格用另一种颜色', '工作日|平日工作日|上班日'),
    ('calendar', 'one-year-repeat', 'arrow'): ('两张日历在同一月份标出每年一次的活动', '每年的|每年地|每年一次|每年|一年一度'),
    ('world', 'around-world', 'arrow'): ('几根箭头围绕地球延伸到不同的地方', '全球的|在世界范围内|世界各地的|遍及全球'),
    ('clock', 'time-limit', 'association'): ('一段时间被两条边界括住，表示在这一范围之内', '在…之内|在规定时间内|在…范围内'),
    ('eye', 'witness-scene', 'association'): ('人物亲眼看见身边发生的事情', '目击者|目击|亲眼看到|亲眼看到的人'),
    ('hand-object', 'package-wrap', 'arrow'): ('物件外面多了一层彩色包装纸', '包装材料|包装纸|包上包装材料'),
    ('walking rain', 'windproof-jacket', 'association'): ('一件防风夹克挡住吹过来的气流', '防风夹克|防风外套|风衣外套'),
    ('window-frame', 'window-ledge', 'arrow'): ('窗户底部伸出一段可以搁物件的台面', '窗台|窗沿|窗底台面'),
    ('eye', 'wink-face', 'arrow'): ('人物一只眼睛睁着，另一只闭起来示意', '眨眼示意|眨一只眼|使眼色'),
    ('fan-shape', 'fan-noise', 'arrow'): ('转动中的风扇两侧出现持续的声音线', '呼呼作响|发出呼呼声|嗡嗡地转动'),
    ('two-people', 'single-widow', 'different'): ('相邻的两个家庭位置中留下一处空位和一枚婚戒', '寡妇|丧偶女性'),
    ('cat-face tree', 'forest-animal', 'association'): ('生活在户外林地里的动物用树木做背景', '野生动物|野外生存的动物'),
    ('thought', 'good-judgement', 'arrow'): ('人物考虑多种做法后作出明智决定', '智慧|才智|有智慧'),
    ('village', 'fantasy-garden', 'different'): ('梦幻的花园里有不同寻常的颜色和星形', '仙境|奇境|梦幻之地|梦幻世界'),
    ('pipe-clear', 'flowing-pipe', 'arrow'): ('水沿着由阀门控制的管道流向出口', '水流量|由管道输送的水流'),
    ('straight-strip', 'uneven-ground', 'different'): ('同样的一段地面，另一边有凹凸高低', '不平坦的|崎岖的|坑洼不平的'),
    ('water', 'below-surface', 'arrow'): ('物品透过浅蓝水面看得见，表示处在水下', '水下的|在水下|水面以下的'),
    ('clean-person', 'messy-person', 'different'): ('人物的衣着和旁边的物品不再整齐', '不整洁的|没收拾整齐的|不整齐'),
    ('equal-balance', 'balance-biased reject', 'different'): ('本来平衡的天平向一侧偏，表示分配不公平', '不公平的|不公平|不公正的|有失公允'),
    ('bad-conduct', 'reject', 'association'): ('不合要求的行为旁标出不接受的符号', '不可接受的|不能接受的|难以接受的'),
    ('comfortable-chair', 'uncomfortable-chair', 'different'): ('柔软的坐垫旁是一张带有突出硬边的椅子', '不舒服的|坐着不舒服|使人不舒适的'),
    ('item-single', 'unused-item', 'association'): ('物品还装在原来的包装里，使用标记是空白', '未使用的|没有用过的|从未使用的'),
    ('item-single', 'crossed-item', 'arrow'): ('一件东西在清单中过滤掉并打了叉', '不需要的|不想要的|用不上的'),
    ('short-page', 'marked-importance', 'different'): ('一项次要细节被画小，另一项重要内容被突出', '不重要的|无关紧要的|不太重要的'),
    ('device-ok', 'device-broken', 'arrow'): ('本可使用的装置出了故障，旁边画叉表示无用', '无用的|没用的|没有用处的|不管用的'),
    ('gift parcel', 'certificate coins', 'association'): ('使用确认凭证表明这个物品价格很高', '贵重的|值钱的|珍贵值钱的'),
    ('ordinary', 'mixed-shapes', 'different'): ('一边物件全一样，另一边有多种形状和颜色', '多样的|各种各样的|多样|多种多样的|彼此多种不同'),
    ('empty-field', 'landscape-scene', 'association'): ('开阔的地面向远处伸展，占据一大片画面', '广阔的|宽广的|辽阔的|方圆很广的'),
    ('food-plate', 'plant-food', 'different'): ('人物选择由蔬菜、谷物和豆类组成的一餐', '素食者|素食的|吃素的人|不含肉的食物'),
    ('computer-display', 'version-pair', 'arrow'): ('旧版的画面旁有标记时间更近的新版本', '版本|新版|新版本|软件版本|更新到新的版本'),
    ('house', 'village-person', 'association'): ('一个人站在村里的住宅旁，代表居住的村民', '村民|乡村居民|住在村子里的人'),
    ('gift', 'receive-help', 'arrow'): ('有人主动拿出帮助用品，另一个人把它接过来', '乐意的|乐意帮忙|自愿提供帮助'),
    ('drop', 'plant drop', 'association'): ('一小滴水珠停在一片绿叶上', '小水滴|很小的水滴|细小水滴|一小滴水'),
    ('weather-presenter', 'whirlwind-sky', 'arrow'): ('天气图显示从云下延伸到地面的漏斗状涡旋', '龙卷风|漏斗状的强旋风'),
    ('housing', 'tall-tower', 'different'): ('低层房屋旁有一座很高的窄塔', '塔|塔楼|高塔|钟塔'),
    ('straight-rails', 'locomotive-track', 'association'): ('一列火车沿平行的两根铁轨运行', '轨道|铁路轨道|铁轨|铁道轨道'),
    ('parcel', 'tracked-parcel', 'arrow'): ('包裹的位置沿地图上的路线一处处被标出来', '追踪|跟踪追查|查找经过的路线|继续跟踪'),
    ('path-small', 'curve-turn', 'arrow'): ('在同一条路上，用箭头标出改变方向的拐角', '转弯处|拐弯的地方|道路转角|拐角'),
    ('tree', 'small-twig', 'arrow'): ('细枝从大树枝上分出，表面带一个小芽', '细枝|小枝条|细小树枝|小树枝'),
    ('jar', 'unscrewed-lid', 'arrow'): ('罐盖沿弯箭头旋转，慢慢离开罐口', '扭，拧|拧|拧旋|扭转|转动拧开'),
    ('plain-page', 'underlined-page', 'arrow'): ('用线画在指定的横行下面', '在…下划线|给关键词加下划线|在下面划线'),
    ('two-houses', 'housing-range', 'association'): ('多个可住的房屋组成一处居住区', '住房|房屋住宅|居住用房'),
    ('person question', 'unknown-object', 'association'): ('只画出虚线位置，并用问号表示对象目前未知', '未知的|未知事物|尚不知道的|未知之物'),
    ('required-task', 'unnecessary-task', 'different'): ('清单里的一项被识别为可以省掉的步骤', '不必要的|没有必要的|多余的步骤'),
    ('warning', 'unsafe-bridge', 'association'): ('有缺口的桥旁画出警告标记', '不安全的|不够安全的|有危险的场所'),
    ('joy', 'sad question', 'arrow'): ('人物的表情由平静变成眉头紧皱的样子', '心烦的|心烦意乱的|烦恼不安'),
    ('one-drink', 'spilled-cup', 'arrow'): ('杯子倒在桌上，里面的水已经洒出', '打翻|把杯子打翻|碰倒后洒出'),
    ('person speech', 'answer-with-actions', 'arrow'): ('人物做一个动作来示范某件东西的具体用法', '用法|使用方式|如何用|该怎么使用'),
    ('walking', 'injured-leg', 'arrow'): ('人物受伤之后，把伤处用绷带标出', '受伤的|伤了的|受到伤害的'),
    ('worm-shape', 'wiggling-worm', 'both'): ('软体动物身体有弯曲的变化，箭头表示扭动', '扭动|蠕动|扭动身体|屈曲扭动'),
    ('wet-piece', 'towel-wring', 'arrow'): ('两端向相反方向拧，湿毛巾里挤出水', '拧干|把湿布拧干|拧挤出水'),
    ('room', 'marked-area', 'arrow'): ('一片范围由边线划出，表示划分的区域', '区域|地区范围|划分区域|分区'),
}


PHRASE_CUES = {
    'remembered-many': (('photo-frame',-32,11,.64),('photo-frame',33,27,.58),('check',31,-28,.47)),
    'document-check': (('plain-page',-17,5,.87),('check',42,9,.55)),
    'giant-person': (('person',-41,29,.59),('person',6,-9,1.16),('person',55,30,.47)),
    'front-runner': (('walking',-32,18,.54),('walking',36,-3,.78),('star',46,-42,.32)),
    'closed-door': (('door-shop',0,8,.93),),
    'open-opportunity': (('open-exit',-10,10,.94),('star',43,-22,.43)),
    'go-around': (('route',-17,18,.89),('warning',40,-23,.48)),
    'season-harvest': (('fruitful-tree',-17,13,.9),('calendar',42,-24,.47)),
    'planned-meals': (('food-plate',-18,13,.79),('checklist',42,-18,.51)),
    'job-ended': (('person',-25,10,.69),('factory',33,11,.55),('reject',44,-33,.39)),
    'required-task': (('checklist',-18,9,.9),('warning',35,-24,.45)),
    'check-in-desk': (('person',-39,2,.63),('plain-page',11,23,.51),('key-mark',45,-17,.45)),
    'return-key': (('hand-object',-27,17,.62),('key-mark',35,3,.54),('pointer',6,-28,.39)),
    'clinking-glasses': (('one-drink',-29,18,.55),('juice-cup',31,18,.55),('light-rays',0,-32,.43)),
    'focused-one': (('samples',-15,13,.81),('lens',34,-11,.68)),
    'joined-network': (('network',-6,3,.94),('check',43,30,.38)),
    'washing-dishes': (('food-plate',-12,16,.82),('drop',38,-19,.55),('drop',15,-31,.33)),
    'small-carry': (('person',-35,4,.7),('parcel',24,14,.49),('hand-open',26,34,.46)),
    'ongoing-list': (('items',-21,2,.73),('three-dots',45,22,.58)),
    'distant-pins': (('pin',-43,-18,.55),('route',4,16,.77),('pin',43,26,.55)),
    'kite-on-string': (('person',-44,21,.54),('kite',18,-7,.89)),
    'aligned-row': (('timeline-chain',-7,9,.98),),
    'matching-features': (('sample-circle',-32,4,.52),('sample-square',35,9,.51),('item-single',3,26,.38)),
    'overview': (('picture-border',0,5,.98),('scattered',-3,8,.69)),
    'reworded-speech': (('speech',-31,-7,.49),('speech',35,17,.57),('check',33,43,.32)),
    'short-summary': (('plain-page',-15,8,.91),('small-bar',35,-20,.43)),
    'area-mark': (('map-grid',-6,8,.97),('pin',22,18,.59)),
    'leaning-figure': (('bow-figure',0,12,1),),
    'message-saved': (('phone-outline',-18,2,.81),('mail',38,19,.57)),
    'bright-lamp': (('idea-lamp',0,5,.96),('light-rays',0,-10,.69)),
    'copy-name': (('tag',-36,13,.69),('tag',34,10,.7),('pointer',0,-30,.48)),
    'nonempty-box': (('container-open',-4,10,.85),('item-single',10,-5,.43)),
    'all-removed': (('empty-outline',-28,2,.7),('right-arrow',38,11,.54)),
    'facing-opposite': (('houses-across',0,8,1),),
    'out-of-line': (('timeline-chain',-13,12,.85),('item-single',38,-22,.47)),
    'one-important': (('complex-form',-11,7,.93),('star',39,-31,.46)),
    'single-check': (('one-chosen',-3,12,.92),),
    'parcel-between': (('person',-39,8,.62),('parcel',1,-5,.55),('person',41,19,.56)),
    'record-high': (('rising-chart',-18,5,.86),('star',43,-21,.42)),
    'firework-sky': (('night-low',-8,5,.91),('burst',-26,-14,.42),('light-rays',32,10,.49)),
    'shared-cake': (('cake-piece',-33,1,.6),('cake-piece',37,17,.63),('group',0,44,.44)),
    'tapped-screen': (('phone-outline',-18,3,.93),('long-finger',32,24,.5)),
    'cause-effect': (('rain',-36,0,.61),('water',42,18,.62)),
    'cause-highlight': (('rain',-36,0,.61),('water',42,18,.62),('star',-40,43,.33)),
    'time-portal': (('clock',-35,9,.56),('moving-ball',28,18,.62),('clock',44,-32,.38)),
    'random-choice': (('samples',-12,3,.8),('question',41,-32,.52)),
    'any-hour': (('clock',-21,1,.75),('question',37,-27,.54),('timeline-chain',35,33,.52)),
    'random-pins': (('map-grid',-7,7,.91),('pin',-34,-19,.38),('pin',30,22,.42)),
    'question-tag': (('tag',-28,9,.83),('question',39,-6,.61)),
    'evening-clock': (('night-low',-29,-8,.7),('clock',38,19,.57)),
    'work-week': (('work-week-strip',0,10,1),('tool',2,-31,.41)),
    'one-year-repeat': (('seven-day-repeat',-12,7,.89),('star',40,-22,.44)),
    'around-world': (('world',-10,7,.89),('rotate-arc',-5,4,1)),
    'time-limit': (('clock',-27,5,.77),('extended-bar',37,19,.56)),
    'witness-scene': (('person',-40,12,.61),('eye',25,-20,.5),('time-event',43,24,.5)),
    'package-wrap': (('gift',-10,9,1),('flat-sheet',43,-23,.44)),
    'windproof-jacket': (('garment',-14,9,.9),('wind',40,-19,.56)),
    'window-ledge': (('window-frame',-10,2,.96),('shelf-line',14,35,.75)),
    'wink-face': (('winking-head',-7,7,.96),),
    'fan-noise': (('fan-shape',-22,6,.86),('sound-waves',41,19,.6)),
    'single-widow': (('person',-31,13,.67),('empty-outline',34,9,.5),('wedding-band',29,34,.38)),
    'good-judgement': (('path-choice',-17,10,.8),('check',41,-20,.5)),
    'fantasy-garden': (('garden-beds',-8,11,.9),('star',33,-31,.55)),
    'flowing-pipe': (('pipe-clear',-7,6,.9),('drop',45,31,.44)),
    'uneven-ground': (('rock-slope',-7,9,.91),('crack',26,24,.59)),
    'below-surface': (('submerged',-2,10,1),),
    'comfortable-chair': (('soft-seat',-5,9,.94),),
    'uncomfortable-chair': (('soft-seat',-5,9,.94),('warning',39,-27,.36),('small-rays',0,17,.56)),
    'unused-item': (('parcel',-17,9,.82),('empty-outline',41,-11,.46)),
    'crossed-item': (('item-single',-18,7,.94),('reject',44,-12,.56)),
    'device-ok': (('phone-outline',-11,8,.9),('check',39,22,.45)),
    'device-broken': (('phone-outline',-13,7,.94),('crack',-14,9,.5),('reject',40,-18,.41)),
    'plant-food': (('food-plate',-12,20,.85),('leaf',26,-23,.54),('bean-curve',-40,-17,.41)),
    'version-pair': (('computer-display',-23,10,.61),('computer-display',35,25,.56),('clock',27,-32,.46)),
    'village-person': (('village',-16,-11,.82),('person',41,29,.47)),
    'receive-help': (('person',-35,9,.57),('beaker',10,27,.45),('person',41,9,.51)),
    'whirlwind-sky': (('cloud',-9,-25,.82),('vortex-lines',9,22,.99)),
    'housing': (('two-houses',-10,10,.89),),
    'tall-tower': (('office-block',-2,9,1.02),('house',43,32,.44)),
    'locomotive-track': (('straight-rails',1,13,.96),('truck-outline',5,-23,.57)),
    'tracked-parcel': (('route',-26,9,.75),('parcel',41,-20,.59)),
    'curve-turn': (('route',-4,7,1),('pointer',11,-19,.56)),
    'small-twig': (('thorny',-2,11,.88),('leaf',38,-27,.48)),
    'unscrewed-lid': (('jar',-17,12,.8),('rotate-arc',24,-22,.66)),
    'underlined-page': (('plain-page',-8,2,.89),('underline-stroke',2,8,.98)),
    'housing-range': (('two-houses',-4,13,.96),('house',-24,-23,.51)),
    'unknown-object': (('empty-outline',-19,8,.78),('question',35,-21,.59)),
    'unnecessary-task': (('checklist',-17,6,.88),('reject',43,16,.44)),
    'unsafe-bridge': (('bridged-slats',-15,15,.85),('crack',20,6,.59),('warning',41,-23,.36)),
    'spilled-cup': (('tipped-glass',0,0,1),),
    'answer-with-actions': (('tool',-23,11,.79),('check',37,19,.47)),
    'injured-leg': (('bandage',-9,6,.86),('small-rays',37,-15,.53)),
    'worm-shape': (('cord-outline',0,5,.96),),
    'wiggling-worm': (('twisted-strip',-11,11,.89),('two-arrows',35,21,.52)),
    'towel-wring': (('twisted-strip',-13,-9,.81),('drop',32,31,.52)),
    'room': (('wide-room',-1,9,1),),
    'marked-area': (('bordered-region',-4,7,.95),('check',38,-29,.42)),
}


def draw_phrase_cue(art, name, x, y, scale):
    def p(a,b):
        return x+a*scale,y+b*scale

    def line(points,color=INK,width=5):
        art.line([p(*point) for point in points], color, width)

    def dot(a,b,r,color):
        art.ellipse((*p(a-r,b-r),*p(a+r,b+r)), color, INK, 3)

    def polygon(points,fill):
        art.polygon([p(*point) for point in points],fill,INK,3)

    def box(a,b,c,d,fill,radius=4):
        art.rect((*p(a,b),*p(c,d)),fill,INK,3,radius=radius)

    if name == 'bean-curve':
        points=[(-36,-13),(-17,-43),(38,-42),(37,-14),
                (25,12),(2,17),(-12,31),(-31,35),(-52,9),(-36,-13)]
        art.polygon(curve([p(*a) for a in points]),GREEN,INK,4)
    elif name == 'fan-shape':
        dot(0,-11,46,WHITE)
        for i in range(3):
            a=i*2*pi/3
            polygon([(0,-11),(36*cos(a),-11+36*sin(a)),
                     (27*cos(a+.7),-11+27*sin(a+.7))],BLUE)
        dot(0,-11,7,GOLD)
        line([(0,34),(0,54),(-24,54)],TEAL,6)
    elif name == 'kite':
        polygon([(1,-55),(-38,-15),(3,33),(41,-12)],CORAL)
        line([(1,-55),(3,33)],INK,3)
        line([(-38,-15),(41,-12)],INK,3)
        art.line(curve([p(3,34),p(23,51),p(-18,47),p(-45,52)]),TEAL,5)
    elif name == 'three-dots':
        for a in (-20,0,20):
            dot(a,1,5,TEAL)
    elif name == 'underline-stroke':
        line([(-43,18),(29,18)],CORAL,5)
    elif name == 'vortex-lines':
        for b,w in ((-43,58),(-26,47),(-9,33),(9,20),(29,8)):
            art.line(curve([p(-w,b),p(-w*.47,b+10),p(w*.55,b+9),p(w,b-3)]),TEAL,6)
    elif name == 'winking-head':
        dot(-3,0,45,TAN)
        dot(-21,-13,5,INK)
        line([(5,-8),(14,-16),(25,-8)],INK,5)
        art.line(curve([p(-20,13),p(-9,36),p(11,31),p(23,14)]),CORAL,5)
    elif name == 'lamp-off':
        dot(0,-15,27,'#aeb9ae')
        box(-11,7,11,36,BLUE)
    elif name == 'work-week-strip':
        for i in range(7):
            a = -61+i*18
            box(a,7,a+14,34,TEAL if i<5 else '#dce9de',3)
    elif name == 'houses-across':
        for a in (-44,44):
            box(a-16,1,a+16,43,TAN,2)
            polygon([(a-21,2),(a,-23),(a+21,2)],CORAL)
        box(-14,-50,14,51,BLUE,2)
        for b in (-38,-10,18,45):
            line([(0,b),(0,b+7)],WHITE,3)
        dot(-31,19,4,GOLD)
        dot(31,19,4,GOLD)
    elif name == 'tipped-glass':
        polygon([(-58,-40),(-16,-38),(26,2),(-8,28)],'#bad8d8')
        art.ellipse((*p(-10,23),*p(58,46)), BLUE, INK, 3)
        art.line(curve([p(12,7),p(21,12),p(12,21),p(30,27)]),BLUE,7)
    else:
        return False
    return True
