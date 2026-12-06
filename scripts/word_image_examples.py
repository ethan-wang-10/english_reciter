"""Example scenes for actions, relationships, and changes in state."""

from word_image_example_details import draw_example_detail

EXAMPLE_SCENES = {
    ('awake-night', 'backward-step restless-steps', 'association'):
        ('等消息的人看着时钟，起身来回走动', '坐立不安|焦躁不安地来回走动'),
    ('assigned-task', 'late-finished-work', 'arrow'):
        ('接到自己负责的任务后，即使天晚了也把它做完', '责任感|职责感'),
    ('proud-person', 'low-regard', 'arrow'):
        ('一个人用尖刻的话贬低另一人，后者沮丧地低下头', '贬低|贬损人格|贬抑'),
    ('wrongdoing', 'embarrassed', 'arrow'):
        ('发现自己做错事后，人物窘迫地低头，脸颊泛红', '窘迫的|羞愧的|感到羞耻的|觉得难为情的'),
    ('person crown', 'crown handed-away', 'arrow'):
        ('戴着王冠的君主摘下王冠，把它交出去', '退位|放弃王位'),
    ('empty-throne', 'person crown', 'arrow'):
        ('继任者戴上王冠，坐到原本空着的王座上', '登基|即位|登上王位'),
    ('day', 'sleep clock', 'association'):
        ('天已亮了，人物仍然躺在床上', '在床上|躺在床上'),
    ('ordinary', 'one-deviates', 'different'):
        ('同样排列的几项里，有一项偏离了规律', '偏差|异常偏离'),
    ('boat', 'on-deck', 'arrow'):
        ('出发前站在码头的人已经上船，站在甲板上', '在交通工具上|在船上|登上交通工具|在船上或飞机上'),
    ('quiet-water', 'fish-school', 'arrow'):
        ('湖水中可以看到成群游动的鱼', '大量存在|数量众多地出现|大量具有'),
    ('ordered', 'one-important', 'arrow'):
        ('在需要遵守的多项要求中，用星标突出最重要的一项', '最重要的是|尤其重要的是'),
    ('moderate-meter', 'exceeds-average', 'arrow'):
        ('在刻度上标注平均位置和明显高于平均的位置', '高于平均水平|中等以上|超过平均水平'),
    ('two-people', 'abreast-figures', 'arrow'):
        ('两人肩并肩朝同一个方向行进', '并肩|并排而行|肩并肩地'),
    ('full-manuscript', 'short-manuscript', 'arrow'):
        ('从原稿中删去几段内容，印成页数更少的书', '删节|删节本|节略本|缩写的版本'),
    ('home-pin', 'foreign-stay', 'arrow'):
        ('一个人离开家乡，从边界另一侧的房子窗边向外看', '在国外|去国外|在海外|到海外'),
    ('class-roll', 'unoccupied-seat', 'association'):
        ('点名时名单上有一处空缺，教室对应的座位也空着', '缺席|缺勤|未到场'),
    ('thinking', 'forgotten-key', 'arrow'):
        ('人物心里想着别的事，出门就忘了带走门边的钥匙', '心不在焉的|心不在焉|容易走神的'),
    ('clinking-glasses', 'crossed-drink', 'arrow'):
        ('有人从过去喝酒，改为把酒杯推到一边', '戒绝|戒酒的|戒酒|停止饮酒'),
    ('food-plate', 'measured-portion', 'arrow'):
        ('面对一大份点心，人物只取适量的一小份', '有节制的|节制|适度克制|饮食有节制的'),
    ('two-houses', 'shared-wall', 'association'):
        ('同一排的两间房紧挨着，共用一面墙', '邻接，毗连|邻近的|毗邻，紧靠|相邻的|相毗邻|邻接的|紧临'),
    ('rock-slope', 'deep-gulf', 'arrow'):
        ('从岩石边缘向下看，下面的裂谷深到看不见底', '深渊|极深的峡谷'),
    ('apology', 'accepted-offer', 'arrow'):
        ('一方作出道歉，另一方点头接受并握手', '接受|欣然接受'),
    ('music-voice', 'voice-and-keys', 'association'):
        ('歌手演唱时，旁边的演奏者用键盘弹奏伴奏', '伴奏|伴奏者|伴奏，伴随物|为…伴奏'),
    ('alone', 'walk-with', 'arrow'):
        ('原本独自出发的人有了同行的伙伴', '陪伴|陪同|结伴同行'),
    ('novice', 'skilled-player', 'arrow'):
        ('从练习简单曲目到熟练演奏，人物获得演奏造诣', '有造诣的|造诣深的'),
    ('reference-rule', 'matched-rule', 'arrow'):
        ('实际做法与纸上列出的规则完全对应', '一致，依据|按照规则|与规定相符'),
    ('reference-rule', 'rule-change', 'arrow'):
        ('指示牌换了方向，后面的队伍也随之转向', '相应地|相应而变|作出相应调整'),
    ('person-seated', 'stranger-greeting', 'arrow'):
        ('不认识的人走到街边的一位路人旁，主动开口交谈', '搭讪|向陌生人搭话'),
    ('assigned-task', 'signed-completion', 'arrow'):
        ('任务上标出负责人，完成后由同一个人签字确认', '问责制|负有责任的|负有责任|对…负责|应负责任的'),
    ('marked-measure', 'ruler-aligned', 'association'):
        ('测量报告的数值与尺上物体的实际长度相吻合', '准确性|准确的|准确地|精确度|测量准确的'),
    ('treasure-closed', 'treasure-bad-luck', 'arrow'):
        ('故事中，打开传说受诅咒的宝箱后接连发生不幸', '被诅咒的|带来厄运的宝物'),
    ('author-statement', 'accused-replies', 'arrow'):
        ('一方指出一项过错，另一方表示自己受到指控', '指控|指责的，非难的|驳斥指控'),
    ('acid-before', 'acid-after', 'arrow'):
        ('中性的水加入酸后，表示酸度的指示纸变色', '使酸化|酸化|酸度|酸性程度'),
    ('face-profile', 'face-spots', 'association'):
        ('对照皮肤的小图，标出面颊上隆起的痤疮', '痤疮|青春痘|粉刺痤疮'),
    ('music-voice', 'reflected-sound', 'arrow'):
        ('声波从演奏处传播，在大厅的墙面反射', '声学的|声学|房间的声学效果'),
    ('formal-greeting', 'brief-introduction', 'association'):
        ('两个人认识并会互相问候，彼此交往不深', '熟人|认识的人|相识者'),
    ('laws', 'familiar-page', 'arrow'):
        ('人物反复阅读规则，已经熟悉其中的内容', '熟悉的|熟悉|熟悉某事|通晓|熟知规则'),
    ('novice', 'lesson-learned', 'arrow'):
        ('人物出生后才学会读书，图中画出练习到学会的变化', '后天获得的|后天养成的'),
    ('court-respondent', 'cleared-in-court', 'arrow'):
        ('法庭核对证据后宣告被告无罪，被告可以离开', '宣告无罪|无罪释放|判定无罪'),
    ('closed-door', 'pass-under-check', 'arrow'):
        ('通道原先关闭，持有通行证的人经检查后获准进入', '进入许可|获准进入|准许进入'),
    ('rock-slope', 'up-slope', 'arrow'):
        ('地面逐渐升高，箭头沿斜坡指向上方', '上坡|向上的斜坡'),
    ('draft-page', 'appendix-pages', 'arrow'):
        ('正文排印完后，另加的资料放到书的末尾', '附录|补遗|增补资料'),
    ('game-screen', 'game-stuck', 'arrow'):
        ('本想离开游戏的玩家反复回到同一台游戏机前', '上瘾者|上瘾的|成瘾|使人上瘾的|沉迷的'),
    ('food-plate', 'additive-drop', 'arrow'):
        ('少量配料用滴管滴进食物，改变成品的颜色', '添加剂|食物添加剂'),
    ('affinity-pair', 'membership-node', 'arrow'):
        ('一家小机构接到联盟的组织图上，成为附属成员', '使隶属|附属机构|隶属关系|隶属于'),
    ('two-pieces', 'fixed-pieces', 'arrow'):
        ('在两片材料之间点上胶水，两片材料便粘在一起', '粘附|粘合|粘结'),
    ('mail', 'posted-stamp', 'arrow'):
        ('一张邮票被贴到信封的角上', '粘贴|贴上|贴牢'),
    ('meeting', 'meeting-pause', 'pause'):
        ('会议暂停，议程移到下一次约定的时间', '休会，延期|休会|会议延期'),
    ('main-unit', 'attached-unit', 'arrow'):
        ('在主体的一侧加装一个起辅助作用的小部件', '附属物|附加部分|附属配件|附属物，附加部分'),
    ('family-home', 'adoptive-family', 'arrow'):
        ('一个孩子经正式登记被另一个家庭接纳为子女', '收养|领养'),
    ('new-tool', 'installed-check', 'arrow'):
        ('小组决定用一套新的工具，并正式投入工作', '采用|采纳方案|选用|投入使用新方法'),
    ('ordinary', 'well-chosen', 'different'):
        ('面对同一道难题，熟练的人挑出合适的工具并顺利完成', '灵巧的，熟练的|善于处理棘手情况的'),
    ('praise-extra', 'person crown', 'arrow'):
        ('一个人为了讨好有权力的人，把夸赞说得过头', '谄媚奉承|谄媚地夸赞'),
    ('milk-jar', 'diluted-milk', 'arrow'):
        ('在本应是纯牛奶的一壶液体里混入了水', '掺假|掺杂物|掺假的|掺入不应有的东西'),
    ('early-tools', 'advanced-device', 'arrow'):
        ('简单装置升级为更精密、能自动检测的设备', '先进的|先进技术'),
    ('easy-route', 'adventure-route', 'different'):
        ('爱冒险的人主动选择一条未知的山中路线', '爱冒险的|冒险家|有冒险精神的'),
    ('opponents-struggle', 'front-runner', 'association'):
        ('两位对手在同一场比赛争夺领先位置', '对手|竞争者|竞争对手|比赛对手'),
    ('hard-route', 'obstacles-overcome', 'arrow'):
        ('通往目标的路上有多重阻碍，人物仍继续努力通过', '逆境|困境逆境'),
    ('discussion-notes', 'specified-note', 'arrow'):
        ('说话时用手指出笔记里谈到的那一件事', '提及|在话中提到'),
    ('poster-product', 'advertised-screen', 'arrow'):
        ('为一件商品制作广告，并把宣传画面投到电视屏幕上', '做广告|广告商|投放广告|为商品做宣传'),
    ('advice-needed', 'advice-received', 'arrow'):
        ('遇到有疑问的事项，请向有经验的人问意见', '咨询的|提供建议的|咨询顾问服务'),
    ('green-grass', 'speak-for-cause', 'arrow'):
        ('有人拿起话筒，号召其他人支持保护绿地的计划', '倡导|提倡开展活动'),
    ('soil', 'aerated-soil', 'arrow'):
        ('土块松开后，空气可以进入土粒之间的孔隙', '充气，通气|使通气|给土壤透气'),
    ('television-screen', 'aerial-rods', 'association'):
        ('电视接收到屋顶的天线传过来的信号', '天线|电视天线'),
    ('flying-travel', 'aerial-view', 'arrow'):
        ('摄像机从空中朝下，拍到地面景物的全景', '航拍镜头|空中拍摄|航拍|俯拍地面'),
    ('person heart', 'oxygen-exercise', 'association'):
        ('跑步时持续呼吸，心脏把带氧的血液输往肌肉', '需氧的|有氧运动的|有氧运动'),
    ('flying-travel', 'airflow-diagram', 'association'):
        ('机翼附近画出气流线，旁边有研究飞行的图纸', '航空学|航空工程学'),
    ('metal', 'balloon-floats', 'different'):
        ('装有低密度气体的气球空中浮起，下面挂着吊舱', '浮空器|轻于空气的飞行器'),
    ('two-flags', 'envoy-credentials', 'arrow'):
        ('一国派出的代表向驻在国递交外交证书', '大使|女大使|驻外大使'),
    ('ordinary-room', 'matched-colors', 'different'):
        ('设计者调整房间的色彩和摆放，使外观有审美上的协调', '美学的|美学|审美学|审美上的'),
    ('friendly-pair', 'friendly-welcome', 'association'):
        ('人物带着笑意和对方友好打招呼，很容易与人交谈', '和蔼可亲的|平易近人的|和善的'),
    ('quiet-heart', 'showy-gesture', 'different'):
        ('平常轻松的举止变成刻意摆出的夸张姿态', '矫揉造作|做作的；受影响的|矫饰的|刻意做作'),
    ('heart', 'hugging', 'association'):
        ('两个人拥抱，动作表现了深情', '深情的|充满爱意的'),
    ('musical-notes', 'music-affinity', 'arrow'):
        ('人物听到音乐就自然地被吸引，愿意亲近它', '密切关系，吸引力|亲和力|自然倾向'),
    ('root-tile', 'added-word-piece', 'arrow'):
        ('表示词根的一段两边可以接上表示词缀的小块', '词缀|附加于词根的成分'),
    ('hopeless-night', 'pain awake-night', 'association'):
        ('难以忍受的痛楚使人物在夜晚无法入睡', '折磨人的|疼痛难忍的|极度痛苦的'),
    ('home-price', 'within-budget', 'association'):
        ('房屋的价格落在所准备的钱足以支付的范围内', '买得起|负担得起的|可负担性|负担得起|可负担的'),
    ('angry', 'offended', 'arrow'):
        ('当众发出的伤人评价使另一人受辱', '公开侮辱|公然冒犯'),
    ('ongoing-list', 'still-under-way', 'association'):
        ('一项计划正在开展，已经完成几步，余下几步仍待进行', '在进行中|正在进行|开展之中'),
    ('plain-page', 'earlier-paragraph', 'focus-left'):
        ('箭头从当前一段回指同页的上面一段', '上述的|上述|上文提到的'),
    ('failed-task', 'fresh-start', 'arrow'):
        ('一次尝试结束后，把进度归零，从起点重新开始', '重新|重新开始|从头再来'),
    ('bright-star', 'light-afterimage', 'arrow'):
        ('光已经消失，视野里还残留轮廓相同的淡淡光斑', '余像|视觉残像'),
    ('done-list', 'thought-late', 'arrow'):
        ('事情结束后，人物才想起一个当时没想到的办法', '事后想法|事后想到的办法'),
    ('mouth-open', 'surprise', 'association'):
        ('人物惊讶到嘴巴张开，眼睛瞪大', '目瞪口呆的|惊讶得张大嘴'),
    ('adult-child', 'older-adult', 'arrow'):
        ('时间向前经过，同一个人从年轻逐渐变老', '老化|变老的|年岁渐长|老龄化'),
    ('meeting', 'ordered-agenda', 'association'):
        ('会议旁列出从第一项到最后一项的讨论安排', '议程|会议议程'),
    ('person sad', 'wronged-person', 'arrow'):
        ('原本应由两人共享的奖励全给了一个人，另一人委屈地低头', '使委屈|受到不公而委屈'),
    ('surprise', 'fright-shock', 'arrow'):
        ('突然听到可怕的消息，人物瞪大眼睛并向后退', '惊骇的|感到惊骇'),
    ('gymnast-pose', 'agile-run', 'arrow'):
        ('体操运动员快速变换姿势，绕过训练用的障碍物', '敏捷的|敏捷，灵活|敏捷性|动作敏捷的'),
    ('plowed-field', 'season-harvest', 'arrow'):
        ('农田耕种之后长出成排作物，人们在田中收获', '农业|农业的|与农业有关的'),
    ('computer-display', 'vision-box', 'arrow'):
        ('计算机分析画面，在其中找到一件物品并标出位置', '人工智能|机器智能'),
    ('healthy-person', 'ill-bed', 'arrow'):
        ('人物从健康变得身体不适，躺到床上休息', '使不适|使身体不适'),
    ('planned-task', 'calendar-target', 'arrow'):
        ('把准备做的事记到日历上，并用箭头指向要实现的目标', '打算做某事|力求达到|打算做|打算完成'),
    ('airline-desk', 'flying-travel', 'association'):
        ('航空公司的柜台为本公司航班的旅客办理登机', '航空公司|航运飞机公司'),
    ('mail', 'mail-by-air', 'arrow'):
        ('信件被装上飞机，经航空运输送往另一地', '航空邮件|航空邮寄'),
    ('bordered-region', 'air-over-border', 'association'):
        ('虚线在地面边界向上延伸，标出飞机正在经过的领空', '领空|一个国家的领空'),
    ('grocery-aisle', 'aisle-marker', 'association'):
        ('两排货架之间留出让人经过的通道', '过道|行走通道'),
    ('lab-table', 'study-old-alchemy', 'arrow'):
        ('古代研究者设想在炉中把普通金属变成金子', '炼金术士|炼金术'),
    ('curved-wall', 'nook-bench', 'association'):
        ('房间墙面向后凹下去一块，刚好放得下一张阅读长凳', '凹室|壁龛小室'),
    ('name-tag', 'second-name', 'arrow'):
        ('同一个人物用另一张姓名牌办理登记', '化名|假名|以别名登记'),
    ('on-deck', 'foot-on-ground', 'arrow'):
        ('乘客下到停靠处，脚从踏板踏到地面', '下车，降落|下车|离开交通工具'),
    ('acid-before', 'basic-solution', 'different'):
        ('把试纸放入碱性液体，试纸的一段变为蓝色', '碱|碱性物质'),
    ('author-statement', 'statement-unconfirmed', 'arrow'):
        ('一段说法传出，旁边用问号表示消息尚未核实', '据称|据报道尚待核实'),
    ('food-plate', 'allergy-warning', 'arrow'):
        ('食用某种食物后出现不适，医护记录标出过敏原', '过敏的|对某物过敏|过敏反应'),
    ('two-houses', 'alley-pass', 'association'):
        ('两排建筑的墙之间有一条只能步行通过的小巷', '小巷|窄巷|巷弄'),
    ('work-week', 'periodic-pocket-money', 'arrow'):
        ('每过一个星期，就有固定的一笔钱发给领取的人', '津贴|定期补助|固定零用钱'),
    ('metal-samples', 'combined-alloy', 'arrow'):
        ('两种材料熔合后形成一块均匀的新金属材料', '合金|合金材料'),
    ('calendar', 'year-book-spread', 'association'):
        ('按月份装订的书里列出一年的历法和事项', '年鉴，历书|历书|年鉴|年历手册'),
    ('flag', 'flag-on-high', 'arrow'):
        ('旗帜升到高处，在上方迎风飘动', '在高处|在空中高处|高高在上方'),
    ('friendly-pair', 'distant-person', 'different'):
        ('人群互相问候时，一个人转身保持距离', '冷淡的|冷淡疏远的|疏远冷漠的'),
    ('speech', 'check hand-stop', 'association'):
        ('一人指着窗户征求同意，另一人用勾表示可以', '可以的，好的|可以的|好的'),
    ('left-lamp', 'right-lamp', 'arrow'):
        ('两个灯按顺序一个亮、一个灭，轮流交换', '交替地|轮流地|交替发亮'),
    ('measure-height', 'above-sea-line', 'association'):
        ('从海平面的基线量到飞行中的飞机，箭头标出海拔', '海拔|高出海平面的高度'),
    ('person heart', 'helps-without-pay', 'arrow'):
        ('有人把物资交给需要帮助的人，没有收回钱物', '利他主义|利他主义者|利他的|无私助人的'),
    ('two-hands-prep', 'both-hands-write', 'arrow'):
        ('两只手分别握笔，都能写出清楚的笔迹', '双手灵巧的|两手同样灵巧的'),
    ('audience-seats', 'hands-applaud', 'arrow'):
        ('现场的观众坐在舞台前，为表演鼓掌', '观众|现场观众|观看表演的人'),
    ('seat-outline', 'audition-stage', 'arrow'):
        ('参加者在小组评审面前试演一个场景', '试镜，试演|试镜|试演'),
    ('sound-waves', 'ears listening-ear', 'arrow'):
        ('声波朝着耳朵传播，表示通过听觉接收的声音', '听觉的|听觉|听觉相关'),
    ('ear-outline', 'outer-ear-focus', 'association'):
        ('箭头指向耳朵外面收集声音的耳廓', '耳廓|耳的，耳状的|耳廓形的'),
    ('office-block', 'funded-event', 'arrow'):
        ('一家机构给活动提供经费，帮助活动举行', '赞助，支持|活动赞助|提供活动经费'),
    ('resting plain-page', 'spare-room', 'association'):
        ('光线照进陈设简单的房间，里面只有一把椅子和一张桌子', '朴素的；严厉的|装饰朴素的|节俭朴素的'),
    ('shop-small', 'self-supplied', 'association'):
        ('同一个地方种植、生产并使用本地制成的物资', '自给自足|自给自足的'),
    ('signed-page', 'certified-book', 'association'):
        ('由专业机构审核并签章的书被作为可信的参考资料', '权威的|权威著作'),
    ('life-story', 'self-life-book', 'arrow'):
        ('作者按时间梳理自己的成长经历，把经历写成一本书', '自传体的|自传|自传式的'),
    ('government-seats', 'one-decider', 'arrow'):
        ('本来有许多席位的决策桌，最后只剩一个人作出决定', '独裁政体|独裁者|专制的，独裁的|专制统治'),
    ('hand-object', 'automated-line', 'arrow'):
        ('原本由人逐件搬运的工序换成自动运行的机械生产线', '使自动化|自动化|自动生产|生产自动化'),
    ('central-office', 'local-decides', 'different'):
        ('一个地方的居民能在自己的议事机构制定本地计划', '自治的|自治|自行治理'),
    ('summer-tree', 'fall-tree', 'arrow'):
        ('树叶变成暖黄色并开始落下，表示到了秋天', '秋天的|秋季的|属于秋天的'),
    ('occupied-place', 'available-slot', 'different'):
        ('几个时间或座位已被占用，另一个仍可使用', '可用性|可用的|有空的|可预订的'),
    ('snowy-ridge', 'snow-slides', 'arrow'):
        ('山脊上的大片积雪沿陡坡快速滑落', '雪崩|积雪崩落'),
    ('two-houses', 'wide-city-road', 'association'):
        ('两边成排的建筑物中间是一条宽阔的大街', '大街|林荫大道|城市大道'),
    ('bird-outside', 'bird-enclosure', 'arrow'):
        ('几只鸟在带网顶的大型围舍内飞翔', '大型鸟舍|鸟类展示围舍'),
    ('book-stack', 'enthusiastic-reader', 'association'):
        ('读者面带期待，已经看完好几册书并打开下一册', '热衷的，渴望的|热望|热衷的'),
    ('signed-page', 'public-confirmation', 'arrow'):
        ('人物在众人面前明确承认自己写下的声明', '公开承认|公开声明承认'),
    ('unchecked-mark', 'public-aware', 'arrow'):
        ('一则消息传给越来越多的人，知道这件事的人不断增加', '意识|知晓|对某事的认识'),
    ('small-person', 'vast-view', 'arrow'):
        ('人物站在宏大的自然景象前，带着惊叹向上仰望', '敬畏|心生敬畏'),
    ('family-home', 'baby-minder', 'arrow'): ('家长外出时，另一位成人暂时照看孩子', '临时照看小孩|代为照看小孩'),
    ('cradle-baby', 'many-births', 'arrow'): ('同一时期出生的婴儿明显增多，形成一个出生人口高峰', '婴儿潮|出生人口高峰'),
    ('many-births', 'birth-cohort', 'arrow'): ('出生人口高峰时出生的许多孩子后来一同长大', '婴儿潮一代|同一出生高峰的人群'),
    ('ordinary-room', 'party-table', 'arrow'): ('许多客人围着摆满菜肴的长桌聚餐庆祝', '宴会|盛宴|狂欢宴|大型宴会'),
    ('student-books', 'graduation-scroll', 'arrow'): ('完成本科课程后，毕业生手中拿着学位证书', '学士学位|本科毕业学士学位'),
    ('person-seated', 'aching-back', 'arrow'): ('坐了很久的人用手撑住腰背，疼痛位置用红线标出', '背痛|腰背痛|背部疼痛'),
    ('gymnast-pose', 'back-flip', 'arrow'): ('运动员起跳后身体朝后方向翻转一圈', '后空翻|做后空翻|向后翻腾'),
    ('standing-figure', 'lit-from-behind', 'association'): ('人物前面有深色剪影，明亮的光源在人物后方', '背光|后方照明'),
    ('stage', 'behind-curtain', 'arrow'): ('舞台前的幕布挡住正在后台候场的演员', '在后台|在舞台后面'),
    ('river-current', 'isolated-backwater', 'different'): ('和流动的河水相比，这一小块水域没有水流', '死水|停滞不流的水'),
    ('marked-microbes', 'soap-and-fewer-microbes', 'arrow'): ('标有清洁剂的一侧用消失的图形表示杀灭细菌', '杀菌的|能杀灭细菌的'),
    ('court-respondent', 'pledged-release', 'arrow'): ('法院收取保证金并允许等待审理的人离开等候区', '保释金|交保释金|获准保释'),
    ('boat-taking-water', 'scoop-from-boat', 'arrow'): ('船舱里积了水，有人把水舀到船外', '舀水|把水舀出'),
    ('worm-shape', 'hook-with-worm', 'arrow'): ('鱼钩上已经放了一条作为诱饵的蚯蚓', '诱饵|放诱饵|饵料'),
    ('young-hair', 'hairless-head', 'different'): ('两张头部侧面图中，头顶没有头发的那一张突出显示', '秃头的|秃头|秃顶的'),
    ('plowed-field', 'hay-on-truck', 'arrow'): ('将扎成大捆的干草搬到卡车上', '大捆|扎成捆的干草'),
    ('calm-look', 'hostile-glare', 'different'): ('人物眉头紧皱、眼神凶狠地盯着另一人', '恶毒的|凶狠的眼神'),
    ('story-events', 'ballad-score', 'arrow'): ('故事情节被写成一首跟着旋律演唱的歌', '民谣；叙事歌|叙事歌'),
    ('unsteady-boat', 'ballast-boat', 'arrow'): ('船舱底部装进压舱重物后，原先倾斜的船身变得平稳', '压舱物|压载物'),
    ('dusk', 'balmy-evening', 'association'): ('晴暖的傍晚，温和的风从岸边轻轻吹过', '温和的，芳香的|温暖舒适的天气'),
    ('closed-door', 'door-bangs', 'arrow'): ('门用力合拢，门框边出现又响又短的声波', '巨响|砰的一声|砰然巨响'),
    ('hand-object', 'struck-table', 'arrow'): ('人物用手猛击桌面，接触的位置画出冲击线', '猛击|重重敲击'),
    ('court-respondent', 'exiled-person', 'arrow'): ('受到放逐的人离开原住地，走过边境', '放逐|被放逐|流放'),
    ('musical-notes', 'bard-story', 'association'): ('吟游诗人拨着弦乐器，向围坐的人唱述故事', '吟游诗人|民间吟唱诗人'),
    ('shoe-print', 'bare-feet', 'different'): ('没有穿鞋的脚踩到地面并留下赤足脚印', '赤脚的|赤脚地|光着脚|赤足'),
    ('boat', 'cargo-barge', 'association'): ('河上有一艘露天载货、船底较平的驳船', '驳船|平底运货船'),
    ('closed-door', 'uninvited-entry', 'arrow'): ('有人没有等待屋内的人同意便径直推门进来', '闯入|擅自闯入'),
    ('garden-beds', 'dry-crop-field', 'different'): ('田地干硬贫瘠，地里很少有作物能长起来', '贫瘠的|贫瘠干旱的'),
    ('calendar-target', 'delay-exception', 'different'): ('原定按时到达，只有遇到标出的延误才改变安排', '除…之外|除非发生延误'),
    ('food-plate', 'goods-swap', 'both'): ('双方用自己带来的物品直接交换，左方换到右方的货物', '以物易物|用物品交换'),
    ('statue-on-base', 'foundation-arrow', 'association'): ('支撑雕像的底座被箭头单独标出', '基础|底座|物体的底部'),
    ('reference-rule', 'conclusion-supported', 'arrow'): ('几个已核实的事实如同支柱，作为上方观点的依据', '以…为基础|作为基础|建立在…基础上'),
    ('cat-window', 'cat-sunbeam', 'association'): ('猫在窗台上躺进一片阳光里，放松地晒太阳', '晒太阳，享受|晒太阳|享受暖阳'),
    ('roast-tray', 'spoon-over-roast', 'arrow'): ('烤盘里的肉上方，有一勺烹饪用的汁正在淋下', '（烹饪时）淋油汁|在烤制时淋汁'),
    ('food-plate', 'batch-of-trays', 'association'): ('烤盘上是同一炉次烤出来的一批饼干', '一批|同批制作的东西'),
    ('voice-and-keys', 'conductor-stick', 'association'): ('乐队前的指挥举起细细的指挥棒', '指挥棒|乐队指挥棒'),
    ('rock-slope', 'repeated-waves', 'arrow'): ('一波又一波海浪猛击岸边的石头', '连续猛击|反复打击'),
    ('mixing-bowl', 'poured-batter', 'arrow'): ('搅好的面糊从碗边流下来，落在平底锅上', '面糊|搅拌好的面糊'),
    ('decorated', 'hanging-bauble', 'association'): ('枝头挂着几枚小巧、颜色鲜亮的圆形装饰物', '小饰品|小装饰品'),
    ('thinking', 'confident-exam', 'arrow'): ('看见即将要做的试题，人物带着从容的表情拿起笔', '对某事有信心|对考试有信心'),
    ('two-people', 'regarded-as-skilled', 'association'): ('旁人评价一名学生时，给他附上代表才能的标记', '被认为是|被看作是'),
    ('art-display', 'drawn-to-picture', 'arrow'): ('看画的人被其中一幅作品吸引，转过脸朝它望过去', '被吸引|被某物吸引住'),
    ('two-houses', 'water-in-streets', 'arrow'): ('大雨后水位超过房门底部，街道被水淹没', '被水淹没|被洪水淹没'),
    ('paper-inbox', 'overfilled-inbox', 'arrow'): ('一批又一批来件到达，堆得超出了收件盘边缘', '充满大量某物|大量涌入'),
    ('two-people', 'impatient-wait', 'arrow'): ('还在等待另一个人做完时，人物皱眉反复指向时钟', '对某人没耐心|缺乏耐心的'),
    ('classwork', 'studied-carefully', 'arrow'): ('学习时专心阅读并核对作业，认真对待每一步', '认真对待|认真对待某事|严肃对待'),
    ('loose-beads', 'strung-beads', 'arrow'): ('几颗有孔的珠子穿到同一根线上', '珠子|串珠|小圆珠'),
    ('forest', 'forest-beast', 'association'): ('森林中一只大型野兽从树丛间出现', '野兽|野生兽类|未经驯养的野兽'),
    ('joy', 'deep-contentment', 'association'): ('人物平静地闭眼微笑，露出极其幸福的表情', '极乐的|至福|极乐'),
    ('two-people', 'romantic-pair', 'association'): ('一对情侣手牵手出席活动，男友走在伴侣身边', '男友，花花公子'),
    ('person', 'hand-signals-near', 'arrow'): ('人物手心朝里招手，示意远处的人过来', '招手示意|招手叫人过来|点头，招手'),
    ('garment', 'well-fitting', 'association'): ('人物穿着剪裁合身的衣服，镜子里可以看到整体效果', '合适的，好看的|穿起来合适的'),
    ('plain-wall', 'paint-smeared-wall', 'arrow'): ('滚筒把几片厚厚的颜料涂污在原来干净的墙上', '涂污|以颜料弄脏'),
    ('garment', 'soaked-dirtied', 'arrow'): ('衣服先被雨淋湿，衣角又沾满溅上来的泥点', '弄湿弄脏|浑身湿透又肮脏'),
    ('flower', 'hives-beekeeper', 'association'): ('养蜂人站在一排饲养蜜蜂的蜂箱旁', '养蜂|饲养蜜蜂'),
    ('honey-cell', 'wax-candle', 'arrow'): ('蜂巢旁放着用蜂蜡制成的一根蜡烛', '蜂蜡|蜜蜂分泌的蜡'),
    ('planned-task', 'prepared-before-event', 'arrow'): ('还没到活动开始的日期，所需的材料已经备齐', '事先|预先准备好'),
    ('class-in-room', 'new-friends', 'arrow'): ('两名原本不相识的同学一起活动，成为朋友', '与...交朋友|与人交朋友'),
    ('empty-bowl', 'asking-for-food', 'arrow'): ('缺少食物的人拿着空碗，向过路人请求帮助', '乞讨|乞求食物'),
    ('group chart', 'jealous-of-star', 'arrow'): ('奖项授给了别的人，旁观的人因嫉妒皱眉', '吝惜，嫉妒|嫉妒他人的成就'),
    ('classroom-board', 'classroom-behavior', 'association'): ('在课堂上举手发言、坐在自己的位置，表现遵守课堂规则', '表现|行为的（英式）|遵守规矩'),
    ('speech', 'same-topic-repeat', 'arrow'): ('会议中对同一个问题讲了又讲，迟迟没有进入下一项', '反复讨论；痛打|反复谈论'),
    ('calm-look', 'calm-conceals-worry', 'different'): ('脸上看起来平静，内心却有担忧和紧张', '掩饰，证明为假|掩饰内心'),
    ('question', 'trusted-idea', 'arrow'): ('一个人经过思考后始终相信某个想法，并愿意遵循它', '信念|信徒，相信者|坚定相信的人'),
    ('author-statement', 'evidence-backed', 'arrow'): ('几项相互印证的线索支持一个说法，使它显得可信', '可信的|能够相信的'),
    ('distant-person', 'welcomed-group', 'arrow'): ('新来的人被小组成员接纳，觉得自己是其中的一员', '归属感|属于一个群体的感受'),
    ('home-pin', 'packed-belongings', 'arrow'): ('人物把自己拥有的书、衣服和用品收进旅行箱', '所有物|个人物品|个人所有物'),
    ('romantic-pair', 'keepsake', 'association'): ('心形图案联系着所珍爱的伴侣和留作纪念的物件', '心爱的|心爱的人|心爱的人或物'),
    ('keepsake', 'mourning-speech', 'arrow'): ('人物想起一件已经失去的事物，难过地发出叹息', '哀叹|哀伤地叹息'),
    ('donor-support', 'public-good', 'arrow'): ('捐助者资助公共设施，带来帮助社会的善行', '捐助人|善行|行善的|公益捐助者'),
    ('signed-page', 'assigned-beneficiary', 'arrow'): ('遗嘱上点出一名在此安排中获得财产的人', '受益人|指定受益人'),
    ('healthy-person', 'healthy-progress', 'arrow'): ('坚持锻炼后，人物的健康指标有所改善', '好处|受益|从……受益|获得好处'),
    ('signed-page', 'heir-receives', 'arrow'): ('按照遗嘱，一件物品被交给被指定继承它的人', '遗赠|以遗嘱赠与'),
    ('family-tree', 'empty-memory-frame', 'arrow'): ('家庭旧照旁留有一处空位，表示亲人已经离世', '使丧失|失去亲人'),
    ('boat', 'docked-in-berth', 'arrow'): ('靠岸的船停在码头上一个指定位置', '泊位|停船位置'),
    ('locomotive-track', 'train-bunk', 'association'): ('车厢剖面上可以看到供人躺卧的上下铺', '卧铺|列车上的床铺'),
    ('person star', 'reputation-stain', 'arrow'): ('原先代表好名声的奖章蒙上污渍，暗示声誉受到败坏', '玷污，败坏|败坏名誉'),
    ('chosen-book', 'book-selling-fast', 'arrow'): ('书店里许多人在买同一本书，成摞的书很快卖掉', '畅销书|畅销的|销量很好的'),
    ('person crown', 'award-given', 'arrow'): ('典礼上，人物把奖章授予接受表彰的人', '授予|颁授'),
    ('flower', 'petals-on-path', 'arrow'): ('一片片花瓣撒在小径上，分布在路面各处', '撒满|撒遍'),
    ('riding', 'straddled-saddle', 'association'): ('骑车的人跨坐在车座上，两腿分到车架两边', '跨坐|跨骑|骑跨'),
    ('promise-kept', 'remembered', 'arrow'): ('看到提示后，人物想起了以前许下的承诺', '想起|重新想起'),
    ('dog-face', 'watch-out-dog', 'association'): ('路口的警告符号提醒路人留意前方的狗', '当心|当心某物|小心提防'),
    ('balanced-evidence', 'tipped-judgement', 'different'): ('两边证据一样重，判断的指针却没有居中', '偏见|使有偏见|有偏见的|偏袒的'),
    ('plain-page', 'reference-list', 'arrow'): ('正文的编号连接到文末列出的一条条来源', '参考文献|参考书目'),
    ('book-stack', 'books-everywhere', 'arrow'): ('爱收藏书的人把书堆满书架和房间，几乎无处摆放', '藏书癖|沉迷于收藏书籍'),
    ('calendar', 'every-other-year', 'arrow'): ('年份依次排列，每隔一年标出一次活动', '两年一次的|每两年一次'),
    ('two-flags', 'shared-document', 'arrow'): ('两个国家的代表共同在一份协议上确认各自的承诺', '双边的|双方参与的|条约；协定'),
    ('one-language-card', 'two-language-cards', 'arrow'): ('同一件事物在两张卡片中用两套不同的书写符号表示', '双语的|两种语言的'),
    ('coins', 'fraudulent-deal', 'arrow'): ('一方给出假的单据骗走另一方的钱', '欺骗，赖账|诈骗钱财'),
    ('banking-ledger', 'very-rich', 'association'): ('人物旁的账户记录和成摞财产表现出巨额财富', '亿万富翁|拥有巨额财富的人'),
    ('parcel', 'tied-parcel', 'arrow'): ('用一条绳子把叠在一起的物件捆牢', '捆绑；约束|用绳捆绑'),
    ('cell-outline', 'cell-chemistry', 'association'): ('细胞剖面里画出有变化箭头的分子，表示其中发生的化学反应', '生物化学的|生物化学|生化的'),
    ('flat-paper', 'broken-down-in-soil', 'arrow'): ('有机材料在土壤里逐渐分解成许多细小部分', '可生物降解的|能在自然环境中分解的'),
    ('biography-photos', 'life-story', 'arrow'): ('把同一个人在不同人生阶段的照片和记录整理为传记', '传记的|与传记有关的'),
    ('dark-shore', 'glowing-water', 'arrow'): ('黑暗的海面上，生物发出的蓝光亮成许多小点', '生物发光的|生物发光'),
    ('cell-outline', 'biology-product', 'arrow'): ('图中把对细胞的应用研究与要制造的医用产品连在一起', '生物技术|生物工程技术'),
    ('two-political-groups', 'shared-document', 'arrow'): ('来自两个政党的人分别确认共同支持的同一份议案', '两党的|跨党派的'),
    ('walking', 'two-footmarks', 'association'): ('直立行走的动物用两只脚支撑身体，留下两列脚印', '两足动物|两足行走的动物'),
    ('bird-outside', 'caged-bird', 'arrow'): ('笼中的栖杆上停着一只小鸟', '鸟笼|养鸟的笼子'),
    ('map-pin', 'newborn-place', 'association'): ('地图上的标记连到婴儿出生的地点', '出生地|出生的地方'),
    ('cradle-baby', 'rights-from-birth', 'association'): ('婴儿刚出生就与一份权利文件相连，表示这些权利与生俱来', '与生俱来的权利|生来具有的权利'),
    ('dog-face', 'mother-and-pups', 'association'): ('一只母狗旁有几只刚出生的小狗', '母狗|雌性成年犬'),
    ('cold-wind-person', 'bitter-cold', 'arrow'): ('冷风下的人裹紧衣服，低温计标出刺骨的天气', '刺骨地|寒冷刺骨'),
    ('food-plate', 'mild-taste', 'association'): ('尝普通清汤的人表情平静，味道刻度几乎为零', '平淡的|味道很淡'),
    ('plain-page', 'one-blank-line', 'association'): ('表格最上面留出一行，等待填写内容', '空白的|留白的|没有填写的'),
    ('noisy-area', 'cover-ears', 'arrow'): ('喇叭发出尖锐声波，听到的人捂住耳朵', '发出刺耳响声|刺耳地鸣响'),
    ('lavish-room', 'bored-of-luxury', 'arrow'): ('面对精美华丽的布置，人物仍打不起精神', '厌倦享乐的|对奢华享受无动于衷'),
    ('speech', 'long-incoherent-speech', 'arrow'): ('说话者发出一连串杂乱无关的话，旁人露出困惑表情', '胡扯|胡说|杂乱无关的话'),
    ('garment', 'dyed-to-white', 'arrow'): ('深色布片褪成浅色，旁边放着标出用途的漂白剂瓶', '漂白剂|漂白|变白褪色'),
    ('bandage-mark', 'drop-from-scratch', 'arrow'): ('手指有一处小划伤，伤口旁边落下一滴血', '流血|出血'),
    ('green-crop', 'blighted-crop', 'arrow'): ('原先健康的几株作物出现枯斑，叶子逐渐萎缩', '枯萎病，破坏因素|作物枯萎病'),
    ('eye', 'quick-blink', 'arrow'): ('眼睛很快闭合一下，再马上睁开', '眨眼|一瞬|眨一眨眼'),
    ('radio-screen', 'radio-blip', 'arrow'): ('雷达上的一点信号短暂显现，周围画出随即消失的虚线', '短暂信号|短时信号'),
    ('sun-with-clear-sky', 'carefree-day', 'association'): ('阳光下的人悠闲放松，脸上没有担忧', '愉快的，无忧无虑的|无忧无虑的'),
    ('two-flags', 'joined-flag-group', 'arrow'): ('几个国家组成协作集团，用相连的旗帜表示', '集团|结成的国家集团'),
    ('town-center', 'street-block', 'association'): ('道路在街区四周围成一圈，沿路排着多座建筑', '街区|城市街区'),
    ('stage', 'crowded-cinema', 'arrow'): ('热门电影吸引大量观众，多排座位都坐满了人', '轰动之作；大片|轰动的电影|热门大片'),
    ('person-seated', 'blond-portrait', 'different'): ('画出一个有明亮金色头发的人物侧面', '金发的|金发女郎|金色头发的'),
    ('plant', 'branch-in-bloom', 'arrow'): ('原来只有绿叶的枝条上陆续盛开好几簇花', '花簇|开花|一簇花'),
    ('ordinary', 'obvious-error', 'arrow'): ('一项明显出错的结果被画上显眼的叉，旁边的人很意外', '大错|犯大错|严重的错误'),
    ('face-profile', 'cheeks-blush', 'arrow'): ('人物的脸颊从平常的肤色变得通红', '脸红|脸颊泛红'),
    ('person', 'showing-off', 'arrow'): ('人物大声讲述自己的成绩，并把奖章一一摆出来炫耀', '吹嘘|自夸|吹牛者|自夸的'),
    ('boat', 'boat-under-roof', 'arrow'): ('小船被划进靠水面开口、有屋顶的船库内存放', '船库|存放小船的棚'),
    ('dock', 'ferry-rower', 'arrow'): ('船夫用桨把船从一侧岸边划到另一边', '船夫|划船的人'),
    ('speech question', 'bold-public-speech', 'arrow'): ('即使有人质疑，人物也抬头大胆说出自己的观点', '大胆地|勇敢发言'),
    ('tree', 'trunk-highlight', 'association'): ('箭头指向支撑树枝和树冠的粗树干', '树干|树的主干'),
    ('person-seated', 'many-questions', 'arrow'): ('许多提问的人围住同一位受访者，接连抛出问题', '轰炸，大量提问|接连提出大量问题'),
    ('quiet-heart', 'inflated-speech', 'different'): ('与简明的话相比，浮夸发言被金色装饰和响亮声波塞满', '浮夸言辞|浮夸的|华而不实的话'),
    ('audience-seats', 'audience-boos', 'arrow'): ('观看表演的人用不满的表情发出嘘声', '发出嘘声|嘘声'),
    ('door-shop', 'book-shop-worker', 'association'): ('书商站在书店柜台里，向来客推荐一本书', '书商|书籍销售者'),
    ('town-center', 'prosperity-curve', 'arrow'): ('城镇交易增多，代表经济活动的折线向上攀升', '繁荣期|经济繁荣期|生意兴隆'),
    ('dry-crop-field', 'rain-benefit', 'arrow'): ('雨落到干涸的田里，给农作物生长带来好处', '恩惠|有益的事物'),
    ('conversation', 'discourteous-guest', 'arrow'): ('聚会时，有人粗鲁地打断说话的人，令客人不悦', '粗野的|举止失礼粗野'),
    ('seed', 'plant-study', 'association'): ('用放大镜观察叶片和花的结构，并在纸上作记录', '研究植物|植物学|研究植物的学科'),
    ('rock-slope', 'road-blocked-by-rock', 'association'): ('一大块岩石滚下来停在路中央', '巨石|大块岩石'),
    ('flower', 'wrapped-bouquet', 'arrow'): ('多枝花绑在一起，外面裹了纸，扎成一束', '花束|包装成束的花'),
    ('full-manuscript', 'edited-for-audience', 'arrow'): ('为了给另一类读者阅读，原稿的几段内容被删改', '删改|为特定受众删改'),
    ('hat-outline', 'bowler-hat', 'different'): ('一顶帽檐卷起、帽顶圆拱的礼帽放在桌上', '圆顶礼帽；投球手|圆顶礼帽'),
    ('sample-square', 'inside-brackets', 'association'): ('成对的方括号围住一个图形', '括号|方括号'),
    ('wheel-control', 'wheel-brake', 'arrow'): ('车轮靠近刹车时，两块刹车片夹住轮圈，轮子减速', '刹车|使用制动器|刹车装置'),
    ('small-twig', 'thorny-bramble', 'association'): ('带刺的几根枝条弯曲交缠，构成一丛荆棘', '荆棘|多刺灌木丛'),
    ('garment', 'brand-label', 'association'): ('两件商品贴有相同的独特标志，表示同一个品牌', '品牌，商标|商标|商品品牌标志'),
    ('old-tool', 'wrapped-new-item', 'different'): ('物件刚拆掉包装，与已经有磨损痕迹的旧物件形成对照', '崭新的|全新的'),
    ('grape-cluster', 'grape-spirit', 'association'): ('一只矮脚杯里的琥珀色酒液旁摆着葡萄', '白兰地|葡萄蒸馏酒'),
    ('fright-shock', 'feigned-confidence', 'different'): ('人物内心害怕，外表却故意摆出大声斥责别人、很有胆量的样子', '虚张声势|装出来的勇敢姿态'),
    ('unsafe-choice', 'person shield', 'arrow'): ('看见需要帮助的人后，人物鼓起勇气迎向困难', '勇敢|勇敢的行动'),
    ('donkey-head', 'donkey-sound', 'arrow'): ('驴张开嘴，旁边画出它响亮的叫声', '驴叫|驴发出叫声'),
    ('metal-samples', 'brazed-seam', 'arrow'): ('两块金属之间的接缝填上另一种颜色的金属，表示钎焊结合', '铜焊|铜钎焊'),
    ('flame', 'charcoal-brazier', 'association'): ('几个人取暖用的金属盆里有正在发红的炭块', '火盆|炭火盆'),
    ('device-ok', 'broken-vehicle', 'arrow'): ('路上的汽车发生故障，停在路边并亮起警示标志', '故障|车辆抛锚|机械故障'),
    ('whole', 'parts-of-total', 'arrow'): ('总金额以一整条表示，把它分成若干项具体开支', '细分|明细分解'),
    ('fast-run', 'panting-person', 'arrow'): ('跑步后的人弯腰喘气，口前画出急促的气流', '气喘吁吁的|上气不接下气'),
    ('adult-child', 'animal-family', 'arrow'): ('成年的动物有了几只幼崽，画面表示繁殖', '繁殖|繁育后代'),
    ('forest-animal', 'breed-comparison', 'different'): ('同一种动物的两个品种有不同的耳朵和体形', '品种|动物培育品种'),
    ('long-incoherent-speech', 'short-focused-speech', 'different'): ('右侧的话只保留最重要的几点，篇幅明显变短', '简洁|简短精练'),
    ('ceremony', 'wedding-couple', 'association'): ('婚礼上的一对新人，分别戴着头纱和胸花', '新娘|新郎|结婚的一方'),
    ('raw-brick', 'wall', 'arrow'): ('一块红砖放在由同类砖块砌好的墙边', '砖|砖块|红砖'),
    ('quiet-water', 'dissolved-salt', 'arrow'): ('盐粒溶入水里，变成用来保存食物的盐水', '盐水|浓盐水'),
    ('small-bar', 'wider-span', 'arrow'): ('原来的横条两侧向外延伸，表示范围增大', '拓宽|变得更宽'),
    ('plain-page', 'folded-brochure', 'arrow'): ('旅游资讯和景点小图印在能折叠的小册子上', '小册子|宣传册|旅游小册子'),
    ('lungs-outline', 'branching-airways', 'association'): ('肺里面从气管分出的两条管道继续分支，表示支气管', '支气管|支气管道'),
    ('branching-airways', 'inflamed-airway', 'arrow'): ('支气管内壁发红并变厚，标示出发炎的部位', '支气管炎|支气管发炎'),
    ('two-people', 'brothers-together', 'association'): ('两位一起长大的兄弟相互搭着肩膀，表示彼此情谊', '兄弟情谊|兄弟般的情谊'),
    ('angry', 'backing-away', 'arrow'): ('一个人用大声呵斥给对方施压，对方缩起身体后退', '威吓|以恐吓迫使屈服'),
    ('book-stack', 'browse-shelf', 'arrow'): ('在书店随手抽出几本书，逐本翻看', '浏览|翻阅|随意翻看'),
    ('forest-animal', 'deer-browses', 'association'): ('一只鹿从树枝上啃食几片嫩叶', '吃草|啃食嫩叶'),
    ('falling-person', 'purple-bruise', 'arrow'): ('跌倒碰到的皮肤出现紫青色的淤伤', '淤青|使淤伤|淤伤'),
    ('morning-meal', 'late-breakfast', 'arrow'): ('时间接近中午，盘中摆着兼作早饭和午饭的一餐', '早午餐|早午两餐合一'),
    ('paintbrush-mark', 'visible-strokes', 'association'): ('画上留有一笔一笔沿刷毛方向的彩色痕迹', '笔触|一道绘画笔迹'),
    ('country-house', 'rural-meadow', 'association'): ('乡间小屋旁有草地、林木和田地，呈现田园景色', '田园的|乡村田园的'),
    ('incense-cue', 'buddhist-temple', 'association'): ('佛教寺院里画着坐佛和参拜的人', '佛教徒|佛教的|佛教礼拜者'),
    ('performer', 'buffoon-on-stage', 'arrow'): ('演员故意把动作夸张做歪，台下的人因滑稽举止而发笑', '滑稽行为；蠢行|故意滑稽的举动'),
    ('sample-circle', 'bulbous-outline', 'association'): ('细长物体的一端膨起，呈球茎状的圆鼓形', '球茎状的|有圆鼓膨大部的'),
    ('coins', 'stacked-gold-bars', 'association'): ('几块有削角和金色高光的金条叠放在一起', '金条|金锭'),
    ('two-students', 'school-bullying', 'arrow'): ('一名学生反复针对另一名学生，旁边的人出面制止', '欺凌者|欺负|校园欺凌'),
    ('quiet-water', 'reed-bank', 'association'): ('岸边的水中长着细长芦苇和挺立的穗', '芦苇|水边的芦苇'),
    ('truck-outline', 'marked-bumper', 'association'): ('汽车前部最外缘的横条被标亮，指出保险杠', '保险杠|汽车防撞横杆'),
    ('season-harvest', 'full-harvest-crates', 'arrow'): ('当季收成很好，已经收满了好几箱农产品', '丰收的|收成非常好的'),
    ('office-block', 'single-storey-home', 'different'): ('与多层建筑相比，平房只有一层，沿平地展开', '平房|单层住宅'),
    ('planned-task', 'botched-result', 'arrow'): ('原本简单的工作被做错，成品歪倒且留有错误的标记', '搞砸|把事情办坏'),
    ('walking', 'weighted-person', 'arrow'): ('人物肩上背着一个很沉的包，走路时被压得弯腰', '负担|使负担|加重负担'),
    ('central-office', 'public-desk', 'association'): ('办理某个行业事务的公共机构前设有服务窗口', '局，办事处|办事处|公共业务局'),
    ('reference-rule', 'excessive-paperwork', 'arrow'): ('办一件小事要经过好几层窗口和表格，工作人员按程序逐级盖章', '官僚机构|官僚|官僚的|层层审批的'),
    ('small-fruit', 'rapid-growth', 'arrow'): ('折线向上变陡，表现数量短时间内迅速增长', '迅速增长|快速发展起来'),
    ('town-center', 'town-resident', 'association'): ('当地居民一起聚在城镇广场上', '市民|城镇居民'),
    ('quiet-heart', 'laughter-starts', 'arrow'): ('原本安静的人听到话后突然张嘴大笑', '突然开始做|突然开始大笑'),
    ('face-profile', 'bushy-eyebrows', 'association'): ('人物眼睛上方画出一对宽而浓密的眉毛', '浓密的|毛发浓密的'),
    ('documents-group', 'work-partners', 'association'): ('两位商业伙伴并肩讨论账目并交换一份工作文件', '商业伙伴|生意伙伴|女商人'),
    ('sculpted-figure', 'stone-bust', 'association'): ('展示架上只有头和胸肩部分的雕塑', '半身像|胸像雕塑'),
    ('two-houses', 'street-bustle', 'arrow'): ('许多人走动、交谈和交易，街上十分繁忙喧闹', '喧闹|街市的繁忙喧哗'),
    ('food-plate', 'meat-counter', 'association'): ('卖肉的人在冰台后摆出不同部位的肉块', '屠夫|肉铺卖肉的人'),
    ('flame', 'discarded-filter', 'arrow'): ('剩下的短短一段香烟只留滤嘴和灰烬', '烟蒂|烟头'),
    ('animal-eating', 'head-bump', 'arrow'): ('山羊把头向前抵住栅栏，接触处突出标出', '用头撞|用头顶撞'),
    ('quiet-field', 'lone-table-rock', 'association'): ('平原上独立矗立着顶面较平的高地', '孤山|平原中的孤立山丘'),
    ('small-change', 'large-chain-effect', 'arrow'): ('前面的微小变化通过一系列环节，引出很大的变化', '蝴蝶效应|小变化引发很大的连锁结果'),
    ('flower', 'bee-vibrates', 'arrow'): ('蜜蜂靠近花朵振翅，周围发出连续的嗡嗡声', '嗡嗡声|嗡嗡响|连续嗡鸣'),
    ('thread', 'hand-knitting', 'association'): ('两只手一起用针和线编出一块布料', '用手工|用手完成的'),
    ('mail', 'delivered-in-person', 'arrow'): ('邀请函由一人当面递到收件人手里', '亲自递交|亲手交付'),
    ('family-tree', 'custom-passed-on', 'arrow'): ('一个长辈把固定方式做给下一代看，后者继续照着做', '按照传统|遵循传统方式'),
    ('street-bustle', 'witness-scene', 'association'): ('站在一旁的人目睹正在发生的事，自己没有参与', '旁观者|在场旁观的人'),
}


EXAMPLE_CUES = {
    'restless-steps': (('walking',-29,9,.66),('left-pointer',33,-21,.48),('right-arrow',37,35,.42)),
    'late-finished-work': (('done-list',-20,11,.78),('night-low',40,-24,.55)),
    'low-regard': (('sad',29,25,.63),('speech',-37,-22,.64),('down-pointer',30,-32,.42)),
    'handed-away': (('two-people',4,-13,.94),('passed-object',7,24,.55)),
    'empty-throne': (('soft-seat',0,17,1),('empty-outline',-2,-31,.34)),
    'one-deviates': (('ordinary',-8,3,.83),('sample-circle',46,-26,.46),('pointer',36,36,.4)),
    'on-deck': (('boat',0,23,.92),('person',9,-37,.49)),
    'exceeds-average': (('moderate-meter',-6,14,.87),('up-pointer',27,-33,.69)),
    'abreast-figures': (('walking',-31,-4,.69),('walking',34,-4,.69)),
    'full-manuscript': (('stack',0,0,1),('plain-page',-5,-18,.66)),
    'short-manuscript': (('plain-page',-32,7,.68),('crossed-item',32,-18,.47),('short-summary',36,30,.45)),
    'foreign-stay': (('leaving-border',-25,-12,.66),('house',35,19,.57),('person',43,-26,.43)),
    'class-roll': (('students',22,-25,.66),('list',-20,13,.77)),
    'unoccupied-seat': (('soft-seat',1,16,.98),('missed-item',33,-30,.56)),
    'forgotten-key': (('closed-door',-26,8,.71),('found-key',39,19,.42),('thought',23,-35,.44)),
    'crossed-drink': (('drinking-glass',-17,8,.9),('reject',35,-24,.52)),
    'measured-portion': (('food-plate',-12,14,.78),('small-fruit',38,16,.52),('check',36,-27,.37)),
    'shared-wall': (('house',-37,2,.75),('house',36,2,.75),('wall',1,17,.33)),
    'deep-gulf': (('rock-slope',-38,-6,.7),('rock-slope',43,-6,.65),('down-pointer',3,31,.63)),
    'accepted-offer': (('handshake',-7,18,.91),('check',31,-36,.51)),
    'music-voice': (('face-profile',-30,4,.7),('musical-notes',35,-13,.63)),
    'voice-and-keys': (('musical-notes',28,-36,.58),('keyboard-cue',7,21,.83)),
    'walk-with': (('walking',-32,8,.7),('walking',34,11,.7),('heart',3,-40,.39)),
    'skilled-player': (('keyboard-cue',-5,23,.83),('musical-notes',-27,-28,.59),('star',42,-29,.4)),
    'reference-rule': (('list',-30,1,.68),('right-arrow',30,20,.62)),
    'matched-rule': (('done-list',-32,1,.68),('right-arrow',29,20,.62)),
    'rule-change': (('list',-30,1,.68),('curve-turn',30,20,.62),('check',39,-30,.32)),
    'stranger-greeting': (('two-people',-3,14,.92),('speech',13,-32,.5)),
    'signed-completion': (('signed-page',-17,7,.9),('person',42,18,.43),('check',35,-32,.4)),
    'marked-measure': (('measure',-5,23,.93),('document',10,-30,.58)),
    'treasure-closed': (('parcel',-4,23,.95),('coins',0,-32,.59)),
    'treasure-bad-luck': (('container-open',-15,19,.86),('warning',29,-32,.54),('angry',40,32,.33)),
    'author-statement': (('person',-38,21,.56),('speech',26,-5,.79),('pointed-view',28,41,.36)),
    'accused-replies': (('two-people',7,14,.91),('reject',5,-36,.51)),
    'acid-before': (('beaker',-17,9,.79),('test-strip-neutral',31,22,.53)),
    'acid-after': (('beaker',-18,9,.79),('test-strip-acid',30,21,.54),('drop',22,-32,.36)),
    'face-spots': (('face-profile',-9,-7,.9),('skin-spots',43,19,.49)),
    'reflected-sound': (('sound-waves',-28,7,.64),('wall',20,0,.62),('left-pointer',-4,41,.47)),
    'brief-introduction': (('two-people',-3,13,.96),('speech',12,-31,.5)),
    'lesson-learned': (('person',-38,16,.49),('chosen-book',29,9,.71),('check',41,-30,.38)),
    'cleared-in-court': (('verdict',-22,7,.79),('check',40,-20,.44),('door-shop',46,29,.42)),
    'pass-under-check': (('passed-gate',7,8,.82),('credentialed',-38,-27,.44)),
    'draft-page': (('document',-14,4,.87),('plain-page',34,16,.69)),
    'appendix-pages': (('plain-page',-38,1,.77),('document-check',35,12,.73)),
    'game-screen': (('computer-display',5,-13,.87),('direction-pad',6,38,.48)),
    'game-stuck': (('game-screen',-17,1,.78),('rotate-arc',43,-17,.46),('person',43,31,.43)),
    'additive-drop': (('food-plate',-10,21,.8),('drop',20,-23,.55),('down-pointer',40,-27,.37)),
    'affinity-pair': (('office-block',-31,9,.6),('office-block',39,7,.66)),
    'membership-node': (('joined-network',-5,3,.95),('office-block',31,36,.39)),
    'two-pieces': (('flat-sheet',-28,-18,.67),('flat-sheet',31,25,.63)),
    'fixed-pieces': (('flat-sheet',-12,-8,.85),('drop',29,-24,.47),('check',41,31,.45)),
    'posted-stamp': (('mail',-10,7,.94),('stamp-corner',28,-16,.48)),
    'meeting-pause': (('meeting',-13,11,.79),('future-clock',35,-27,.42)),
    'main-unit': (('gear',-8,4,1.03),),
    'attached-unit': (('gear',-12,5,.91),('gear',43,33,.44)),
    'family-home': (('house',-26,8,.79),('cradle-empty',39,25,.53)),
    'adoptive-family': (('newborn-family',-14,9,.84),('document-check',40,-25,.5)),
    'installed-check': (('installed',-8,5,1.0),('check',42,-32,.42)),
    'well-chosen': (('tool',-30,-13,.73),('finished-object',29,21,.71),('check',45,-25,.34)),
    'milk-jar': (('beaker',-4,14,.94),('drop',37,-18,.47)),
    'diluted-milk': (('beaker',-11,16,.9),('water',31,-25,.62),('down-pointer',40,-31,.35)),
    'advanced-device': (('gear',-33,21,.66),('computer-display',31,2,.7),('check',42,-31,.35)),
    'adventure-route': (('rock-slope',-14,5,1),('walking',38,23,.55),('route',27,-32,.4)),
    'obstacles-overcome': (('hard-route',-7,11,.9),('check',38,-29,.45)),
    'discussion-notes': (('speech',-29,-14,.66),('plain-page',34,14,.72)),
    'specified-note': (('underlined-page',-7,0,.94),('pointer',37,31,.41)),
    'advertised-screen': (('television-screen',0,0,.98),('poster-product',5,-2,.43)),
    'advice-needed': (('person',-38,12,.6),('question',32,0,.64)),
    'advice-received': (('two-people',-1,14,.87),('idea-shape',12,-31,.55)),
    'speak-for-cause': (('person',-33,18,.65),('tree',33,17,.66),('speech',11,-32,.53)),
    'aerated-soil': (('soil',-6,19,.88),('wind',-4,-21,.58),('down-pointer',37,-17,.43)),
    'aerial-rods': (('house',-5,26,.83),('antenna-cue',-3,-28,.66)),
    'aerial-view': (('map-grid',-11,13,.84),('lens',25,-24,.54)),
    'oxygen-exercise': (('fast-run',-14,10,.85),('deep-inhale',39,-23,.58)),
    'airflow-diagram': (('plane-shape',-9,10,.79),('wind',39,-31,.55),('map-grid',33,24,.42)),
    'balloon-floats': (('balloon-basket',-2,4,.95),('up-pointer',49,-25,.45)),
    'envoy-credentials': (('two-people',-2,15,.87),('document-check',18,-27,.59)),
    'matched-colors': (('ordinary-room',-11,9,.89),('matching-features',36,-25,.46)),
    'friendly-welcome': (('friendly-pair',-3,7,.88),('greeting-wave',34,-27,.46)),
    'showy-gesture': (('gesture-pair',-13,10,.91),('light-rays',39,-15,.54)),
    'music-affinity': (('music-voice',-17,2,.86),('heart',36,13,.64)),
    'hopeless-night': (('pain',-17,5,.84),('night-low',37,-25,.53)),
    'home-price': (('house',-18,3,.87),('price',29,27,.58)),
    'within-budget': (('wallet',-18,11,.76),('coins',32,24,.56),('check',35,-26,.47)),
    'still-under-way': (('ongoing-list',-19,-2,.82),('walking',38,13,.51)),
    'earlier-paragraph': (('plain-page',0,0,.89),('up-pointer',40,-10,.55)),
    'failed-task': (('done-list',-16,-6,.8),('reject',35,21,.48)),
    'fresh-start': (('route',-5,12,.83),('rotate-arc',34,-26,.5)),
    'light-afterimage': (('eye',-35,16,.66),('faded-star',30,-10,.78)),
    'thought-late': (('thinking',-22,10,.76),('clock',41,-21,.58)),
    'ordered-agenda': (('list',-22,4,.86),('clock',42,-17,.51)),
    'wronged-person': (('sad',-28,14,.65),('star',37,-22,.48),('person',46,22,.5)),
    'fright-shock': (('surprise',-16,7,.84),('warning',40,19,.48)),
    'agile-run': (('fast-run',-23,2,.84),('joined-path',32,24,.55)),
    'planned-task': (('document',-30,0,.75),('target',37,14,.54)),
    'calendar-target': (('calendar',-19,4,.84),('target',36,22,.58)),
    'airline-desk': (('check-in-desk',-13,13,.94),('plane-shape',36,-29,.52)),
    'mail-by-air': (('plane-shape',-5,-15,.93),('mail',11,30,.57)),
    'air-over-border': (('bordered-region',-10,20,.83),('plane-shape',17,-32,.8)),
    'lab-table': (('beaker',-28,18,.75),('flame',29,15,.64)),
    'study-old-alchemy': (('beaker',-25,12,.79),('coins',33,18,.66),('question',33,-34,.49)),
    'curved-wall': (('wall',-3,12,1),('view-a',-6,-13,.51)),
    'second-name': (('person',-37,14,.54),('copy-name',32,5,.75)),
    'foot-on-ground': (('foot-print',0,15,.9),('down-pointer',-20,-31,.43)),
    'basic-solution': (('beaker',-17,9,.79),('test-strip-base',31,22,.54)),
    'statement-unconfirmed': (('speech',-26,-6,.71),('question',33,6,.57)),
    'allergy-warning': (('face-spots',-23,1,.77),('warning',38,-16,.46)),
    'alley-pass': (('narrow-room',4,-1,.96),('walking',0,20,.55)),
    'periodic-pocket-money': (('calendar',-22,-3,.79),('coins',38,21,.59)),
    'metal-samples': (('metal',-31,-17,.62),('metal',30,24,.69)),
    'combined-alloy': (('metal',0,16,1),('spark',38,-27,.47)),
    'year-book-spread': (('calendar',-31,-4,.63),('calendar',29,-5,.61),('plain-page',23,30,.55)),
    'flag-on-high': (('flag',-11,-14,.88),('up-pointer',37,22,.62)),
    'distant-person': (('group',-34,8,.57),('person',45,19,.64)),
    'measure-height': (('measure',-13,6,.87),('up-pointer',36,9,.7)),
    'above-sea-line': (('plane-shape',-13,-31,.71),('water',-1,37,.9),('up-pointer',34,-4,.69)),
    'helps-without-pay': (('helped-person',-8,10,.93),('crossed-coin',35,-30,.48)),
    'two-hands-prep': (('hand-open',-36,7,.53),('hand-open',29,8,.53)),
    'both-hands-write': (('signed-page',-33,12,.62),('signed-page',30,11,.62),('two-ticks',0,-33,.44)),
    'audience-seats': (('crowd',-6,11,.9),('stage',12,-26,.58)),
    'hands-applaud': (('cheering-crowd',-16,16,.86),('hands-cupped',39,-11,.55)),
    'audition-stage': (('stage',6,-12,.88),('person',-5,-10,.52),('checklist',-4,39,.54)),
    'outer-ear-focus': (('ear-outline',-1,-2,.95),('pointer',41,7,.6)),
    'funded-event': (('coins',-27,-15,.64),('ceremony',27,20,.74)),
    'spare-room': (('ordinary-room',-6,4,.92),('plain-page',38,19,.41)),
    'self-supplied': (('plowed-field',-27,17,.59),('house',25,10,.64),('rotate-arc',10,-30,.53)),
    'certified-book': (('chosen-book',-16,5,.85),('certificate',36,15,.61)),
    'life-story': (('person',-36,13,.56),('photo-frame',34,4,.72),('clock',33,-31,.31)),
    'self-life-book': (('person',-27,16,.67),('chosen-book',35,10,.75)),
    'government-seats': (('committee-table',0,6,.93),),
    'one-decider': (('person',-11,15,.86),('crown',-11,-48,.45),('single-check',44,17,.56)),
    'automated-line': (('factory',-23,1,.82),('gears',35,14,.54)),
    'central-office': (('office-block',0,16,1),('flag',0,-28,.48)),
    'local-decides': (('committee-table',-18,7,.77),('document-check',36,19,.57)),
    'available-slot': (('seat-outline',-19,4,.77),('check',38,-22,.58)),
    'snowy-ridge': (('mountain',2,14,1.03),('snow',2,-24,.7)),
    'snow-slides': (('rock-slope',-13,16,.95),('snow',-17,-31,.58),('down-pointer',40,23,.66)),
    'wide-city-road': (('motorway-road',1,25,.91),('office-block',-41,1,.5),('office-block',40,1,.5)),
    'bird-outside': (('bird-mark',-6,9,.92),),
    'bird-enclosure': (('enclosure-net',0,11,.99),('bird-mark',2,9,.69)),
    'book-stack': (('chosen-book',-31,-11,.74),('chosen-book',26,23,.74)),
    'enthusiastic-reader': (('focus-reader',-12,0,.9),('star',40,-28,.55)),
    'public-confirmation': (('spreading-signal',-7,7,.87),('check',39,-23,.5)),
    'unchecked-mark': (('eye',-20,9,.71),('question',34,14,.59)),
    'public-aware': (('crowd-many',-6,17,.87),('light-rays',26,-22,.59)),
    'small-person': (('person',-13,29,.61),('eye',28,-17,.51)),
    'vast-view': (('mountain',0,7,1.08),('person',-40,48,.34),('star',32,-32,.43)),
    'baby-minder': (('adult-child',-17,10,.88),('cradle-baby',38,23,.51),('clock',33,-31,.45)),
    'many-births': (('cradle-baby',-38,-23,.54),('cradle-baby',34,-11,.57),('cradle-baby',-19,38,.55)),
    'birth-cohort': (('parent-icons',-22,9,.77),('person',36,17,.58),('clock',36,-30,.38)),
    'party-table': (('dining-group',-9,-8,.9),('food-plate',-29,39,.47),('food-plate',34,36,.45)),
    'student-books': (('school-front',-28,-9,.66),('chosen-book',34,26,.59)),
    'graduation-scroll': (('person',-40,15,.69),('certificate',25,3,.8)),
    'aching-back': (('leaning-figure',-11,0,.96),('pain',39,11,.48)),
    'standing-figure': (('person',0,10,1),),
    'behind-curtain': (('performer',27,21,.69),('curtain-panel',-36,-5,.88)),
    'marked-microbes': (('microbe-array',-4,9,.95),('lens',27,-25,.42)),
    'soap-and-fewer-microbes': (('soap-cue',-30,4,.69),('microbe-single',33,22,.51),('reject',35,-24,.5)),
    'pledged-release': (('coins',-38,2,.6),('passed-gate',31,13,.75)),
    'boat-taking-water': (('boat',-6,27,.95),('drop',3,-28,.57)),
    'scoop-from-boat': (('boat',-21,28,.78),('scoop-cue',29,-5,.7),('drop',46,-35,.4)),
    'hay-on-truck': (('truck-outline',5,27,.91),('hay-bale',-15,-26,.62)),
    'calm-look': (('calm',3,7,.88),),
    'hostile-glare': (('angry',-18,2,.89),('eye',42,25,.5)),
    'ballad-score': (('song-page',-18,2,.84),('musical-notes',39,31,.46)),
    'balmy-evening': (('dusk',-20,12,.83),('wind',33,-11,.63)),
    'door-bangs': (('closed-door',-15,0,.86),('sound-waves',39,6,.66),('impact',41,-29,.33)),
    'struck-table': (('raised-tool',-22,-13,.71),('hand-object',33,-11,.55),('impact',4,29,.64)),
    'exiled-person': (('leaving-border',-11,5,.91),('walking',35,26,.52)),
    'bard-story': (('person',-41,12,.68),('lyre-cue',23,17,.78),('musical-notes',37,-38,.41)),
    'bare-feet': (('bare-foot',-29,1,.69),('foot-print',38,12,.59)),
    'uninvited-entry': (('door-shop',-26,10,.68),('walking',23,16,.65),('impact',47,-24,.38)),
    'dry-crop-field': (('bare-field',-8,25,.99),('sun',36,-34,.52),('wilted',-41,-17,.43)),
    'delay-exception': (('clock',-25,12,.73),('warning',33,-18,.58)),
    'goods-swap': (('parcel-between',-1,13,.95),('two-arrows',0,-29,.65)),
    'foundation-arrow': (('statue-on-base',-14,4,.95),('pointer',42,32,.56)),
    'conclusion-supported': (('same-statement',1,-23,.77),('support-small',-1,30,.71)),
    'cat-sunbeam': (('cat-window',-9,17,.83),('sun',42,-27,.55)),
    'roast-tray': (('food-plate',-11,15,.92),('flame',35,-31,.49)),
    'spoon-over-roast': (('roast-tray',-11,15,.8),('scoop-cue',32,-20,.57),('drop',25,0,.27)),
    'batch-of-trays': (('cookie-tray',-18,-24,.84),('cookie-tray',26,31,.71)),
    'conductor-stick': (('person',-33,11,.63),('rod-cue',22,-26,.66),('musical-notes',41,25,.42)),
    'repeated-waves': (('rock-slope',23,23,.76),('motion-water',-29,11,.66),('wind',-20,-28,.48)),
    'mixing-bowl': (('beaker',-17,20,.77),('scoop-cue',34,-14,.72)),
    'poured-batter': (('food-plate',-18,29,.83),('beaker',30,-26,.58),('drop',16,3,.4)),
    'hanging-bauble': (('branches-outline',-21,-14,.75),('ornament-cue',30,14,.75)),
    'confident-exam': (('classwork',-32,7,.68),('joy',36,15,.64),('check',36,-32,.38)),
    'regarded-as-skilled': (('person',-40,15,.66),('speech',20,-20,.65),('star',33,30,.47)),
    'art-display': (('photo-frame',-25,7,.77),('photo-frame',40,10,.57)),
    'drawn-to-picture': (('eye',-41,14,.62),('photo-frame',24,6,.83),('light-rays',41,-35,.42)),
    'paper-inbox': (('mail',-18,-6,.89),('box-open',31,33,.52)),
    'overfilled-inbox': (('box-open',-4,27,.83),('mail',-29,-15,.64),('mail',34,-25,.62)),
    'impatient-wait': (('angry',-36,11,.68),('clock',31,20,.69),('warning',36,-29,.37)),
    'studied-carefully': (('focus-reader',-12,-2,.95),('done-list',41,29,.51)),
    'forest-beast': (('forest',-24,-4,.71),('wild-bear',27,21,.72)),
    'deep-contentment': (('calm-look',-10,6,.97),('heart',44,18,.5)),
    'romantic-pair': (('two-people',-6,15,.86),('heart',4,-34,.56)),
    'hand-signals-near': (('hand-open',-20,9,.7),('left-pointer',34,-20,.61),('person',47,29,.47)),
    'well-fitting': (('garment',-16,3,.98),('check',37,-32,.51)),
    'plain-wall': (('flat-sheet',0,12,1.0),),
    'paint-smeared-wall': (('flat-sheet',-10,13,.87),('ink-spot',3,16,.71),('paintbrush-mark',41,-21,.47)),
    'soaked-dirtied': (('garment',-8,9,.91),('rain',31,-31,.53),('ink-spot',37,32,.56)),
    'hives-beekeeper': (('hive-box',-27,23,.81),('person',35,18,.64),('bee-cue',26,-34,.48)),
    'wax-candle': (('honey-cell',-36,11,.61),('candle-cue',28,11,.82)),
    'prepared-before-event': (('calendar',-23,-7,.74),('stack',37,24,.55),('check',37,-29,.39)),
    'new-friends': (('two-students',-2,13,.91),('handshake',4,-29,.53)),
    'asking-for-food': (('person',-38,10,.6),('empty-bowl',18,25,.63),('question',30,-29,.49)),
    'jealous-of-star': (('angry',-36,15,.61),('person',40,24,.61),('star',39,-28,.5)),
    'classroom-behavior': (('class-in-room',-16,11,.85),('hand-open',38,-18,.46),('check',41,33,.36)),
    'same-topic-repeat': (('speech',-33,-5,.64),('speech',34,15,.65),('rotate-arc',11,-35,.44)),
    'calm-conceals-worry': (('calm-look',-34,17,.67),('fright-shock',36,-16,.56)),
    'trusted-idea': (('person',-36,13,.67),('idea-shape',33,-23,.59),('check',35,25,.47)),
    'evidence-backed': (('signed-page',-30,13,.66),('lens',30,-11,.65),('check',36,32,.39)),
    'welcomed-group': (('group',-21,24,.74),('person',34,16,.66),('heart',13,-33,.5)),
    'packed-belongings': (('box-open',1,28,.8),('chosen-book',-27,-17,.56),('garment',37,-24,.6)),
    'mourning-speech': (('sadder-face',-29,13,.69),('speech',33,-19,.62)),
    'donor-support': (('person',-37,8,.66),('coins',36,24,.68),('heart',32,-30,.4)),
    'public-good': (('group',17,22,.78),('school-front',-24,-25,.56),('heart',43,-29,.47)),
    'assigned-beneficiary': (('person',-35,9,.66),('passed-object',19,30,.55),('check',35,-29,.48)),
    'healthy-progress': (('healthy-person',-25,11,.81),('rising-chart',37,14,.59)),
    'heir-receives': (('family-tree',-17,-15,.76),('gift',31,25,.68)),
    'empty-memory-frame': (('photo-frame',-26,6,.78),('empty-outline',37,17,.61)),
    'docked-in-berth': (('dock',-16,21,.88),('boat',35,14,.61),('check',38,-28,.39)),
    'reputation-stain': (('award-medal',-14,2,.85),('ink-spot',26,19,.66)),
    'book-selling-fast': (('chosen-book',-29,12,.71),('coins',36,31,.58),('crowd',19,-20,.55)),
    'award-given': (('two-people',1,22,.83),('award-medal',10,-25,.65)),
    'petals-on-path': (('plain-road',-3,17,.9),('scattered-petals',7,9,.72)),
    'straddled-saddle': (('riding',-8,7,.94),('pointer',39,27,.49)),
    'watch-out-dog': (('dog-face',-23,9,.77),('warning',42,13,.54)),
    'reference-list': (('list',-24,1,.8),('plain-page',38,25,.56),('chosen-book',40,-29,.39)),
    'books-everywhere': (('bookshelf-cue',-18,-1,.97),('book-stack',41,35,.55)),
    'shared-document': (('two-people',-6,21,.91),('document-check',1,-27,.63)),
    'fraudulent-deal': (('document',-26,5,.78),('reject',33,-13,.51),('coins',37,29,.43)),
    'banking-ledger': (('chart',-28,0,.72),('coins',35,28,.67)),
    'very-rich': (('person',-37,12,.64),('stacked-gold-bars',31,22,.75)),
    'tied-parcel': (('parcel',-8,15,.95),('cord-loop',33,-18,.58)),
    'cell-chemistry': (('cell-outline',-7,10,.97),('molecule-cue',2,2,.6)),
    'broken-down-in-soil': (('soil',-6,26,1),('fragment',-16,-15,.67),('plant',37,-26,.39)),
    'biography-photos': (('photo-frame',-41,4,.63),('photo-frame',25,12,.74)),
    'dark-shore': (('night-low',-6,-9,.98),('water',8,42,.68)),
    'biology-product': (('cell-outline',-32,4,.66),('medicine-tablet',37,20,.65),('gear',39,-28,.4)),
    'two-political-groups': (('group',-38,19,.55),('group',38,19,.55),('flag',-38,-31,.51),('blue-flag',37,-31,.51)),
    'newborn-place': (('cradle-baby',-22,19,.75),('home-pin',40,-11,.56)),
    'rights-from-birth': (('cradle-baby',-30,20,.72),('document-check',38,-12,.64)),
    'mother-and-pups': (('dog-face',-38,4,.72),('dog-face',34,-19,.46),('dog-face',40,31,.46)),
    'cold-wind-person': (('person',-28,18,.76),('wind',34,-13,.69)),
    'bitter-cold': (('cold-wind-person',-10,11,.82),('thermometer',38,0,.62)),
    'mild-taste': (('tongue-taste',-16,11,.82),('small-bar',41,26,.53)),
    'bored-of-luxury': (('lavish-room',-19,14,.78),('bored',41,-13,.58)),
    'long-incoherent-speech': (('speech',-29,-24,.61),('speech',36,12,.61),('question',-28,32,.5)),
    'dyed-to-white': (('garment',-8,13,.94),('pale-shirt',-9,15,.66),('jar',42,25,.47)),
    'drop-from-scratch': (('hand-open',-26,2,.77),('red-drop',36,24,.6)),
    'green-crop': (('plant',-38,16,.66),('plant',37,13,.67)),
    'blighted-crop': (('wilted',-24,15,.86),('skin-spots',41,9,.43)),
    'quick-blink': (('wink-face',-25,7,.76),('clock',40,22,.58)),
    'carefree-day': (('resting',-8,21,.94),('sun',27,-31,.51)),
    'joined-flag-group': (('flag',-38,15,.64),('blue-flag',32,14,.65),('handshake',2,-30,.48)),
    'crowded-cinema': (('stage',-6,-22,.71),('crowd-many',0,26,.69)),
    'branch-in-bloom': (('branches-outline',-14,15,.73),('flower',-29,-14,.5),('flower',29,-13,.51),('flower',42,19,.44)),
    'obvious-error': (('list',-22,7,.85),('reject',43,21,.57)),
    'showing-off': (('person',-34,15,.68),('praise-extra',31,-22,.65),('award-medal',40,35,.46)),
    'boat-under-roof': (('house',-12,-12,.95),('boat',7,37,.68)),
    'ferry-rower': (('boat',-19,26,.77),('person',-9,-13,.53),('rod-cue',35,15,.63)),
    'bold-public-speech': (('person',-30,14,.69),('speech',34,-19,.7),('crowd',32,36,.37)),
    'trunk-highlight': (('tree',-14,-5,1),('pointer',37,40,.53)),
    'many-questions': (('person',-16,9,.7),('question',-38,-28,.48),('question',40,-7,.58),('question',29,31,.44)),
    'inflated-speech': (('speech',-12,2,.94),('spark',39,-30,.47),('loud',38,34,.51)),
    'audience-boos': (('crowd',-22,15,.77),('sound-waves',28,-26,.65),('angry',36,28,.43)),
    'book-shop-worker': (('person',-36,16,.64),('bookshelf-cue',30,0,.66),('chosen-book',31,36,.42)),
    'prosperity-curve': (('town-center',-25,17,.78),('rising-chart',31,-18,.61),('coins',47,29,.36)),
    'rain-benefit': (('rain',8,-30,.72),('plant',-29,25,.62),('plant',31,25,.65)),
    'discourteous-guest': (('two-people',-8,18,.92),('angry',31,-28,.55)),
    'plant-study': (('plant',-24,9,.91),('lens',33,3,.65),('plain-page',40,32,.4)),
    'road-blocked-by-rock': (('plain-road',-4,23,.92),('boulder-cue',7,8,.9)),
    'wrapped-bouquet': (('flower',-26,-19,.56),('flower',27,-15,.64),('bouquet-wrap',3,24,.88)),
    'edited-for-audience': (('plain-page',-23,7,.8),('crossed-item',31,13,.6),('students',34,-28,.47)),
    'hat-outline': (('ordinary-hat',0,13,1.0),),
    'thorny-bramble': (('thorny',-27,-6,.74),('thorny',32,22,.77)),
    'brand-label': (('garment',-36,10,.7),('garment',34,10,.71),('brand-mark',-35,16,.41),('brand-mark',34,16,.41)),
    'wrapped-new-item': (('hand-object',-14,9,.87),('package-wrap',28,22,.62),('star',41,-27,.44)),
    'grape-spirit': (('snifter',-25,8,.88),('grape-cluster',37,24,.61)),
    'feigned-confidence': (('proud-person',-25,11,.79),('loud',38,14,.6)),
    'donkey-sound': (('donkey-head',-26,12,.68),('sound-waves',41,-13,.65)),
    'brazed-seam': (('metal-joined',1,11,1.0),),
    'broken-vehicle': (('truck-outline',-4,18,.93),('warning',35,-28,.55),('crack',-31,-24,.5)),
    'panting-person': (('leaning-figure',-23,12,.8),('sound-waves',37,-8,.6),('sweat',32,31,.42)),
    'animal-family': (('wild-bear',-27,6,.77),('wild-bear',30,29,.45),('wild-bear',48,-12,.35)),
    'breed-comparison': (('dog-face',-37,7,.58),('long-ear-dog',34,8,.62)),
    'short-focused-speech': (('speech',-17,6,.78),('check',39,19,.46)),
    'wedding-couple': (('veiled-person',-33,11,.78),('person',37,12,.72),('wedding-band',34,39,.39)),
    'dissolved-salt': (('beaker',-20,15,.83),('salt-grains',40,-5,.63)),
    'wider-span': (('large-bar',-4,10,.98),('two-arrows',4,-29,.64)),
    'brothers-together': (('two-people',-1,14,.95),('handshake',2,24,.68)),
    'backing-away': (('backward-step',22,13,.88),('angry',-34,-22,.54)),
    'browse-shelf': (('bookshelf-cue',-19,-4,.84),('chosen-book',38,26,.59)),
    'deer-browses': (('deer-head',-12,16,.9),('leaf',44,26,.46)),
    'falling-person': (('fallen-object',-16,35,.64),('walking',19,-9,.87),('down-pointer',43,13,.43)),
    'morning-meal': (('food-plate',-24,17,.82),('sun',34,-25,.57)),
    'late-breakfast': (('food-plate',-27,25,.84),('late-morning-clock',29,-18,.76),('drinking-glass',42,37,.39)),
    'paintbrush-mark': (('raised-tool',-14,-14,.85),('ink-spot',24,31,.67)),
    'country-house': (('small-house',-5,17,1),),
    'rural-meadow': (('small-house',-14,20,.87),('plowed-field',30,30,.59),('sun',38,-28,.36)),
    'incense-cue': (('steam',-5,-23,.76),('candle-cue',6,19,.71)),
    'performer': (('person',-10,15,.8),('light-rays',35,-27,.54)),
    'buffoon-on-stage': (('stage',-9,6,.89),('one-foot-hop',-6,13,.61),('laugh',42,39,.42)),
    'stacked-gold-bars': (('gold-bar',-20,31,.72),('gold-bar',31,9,.77),('gold-bar',-11,-15,.61)),
    'school-bullying': (('angry',-23,-16,.76),('person',36,19,.59),('hand-stop',44,-29,.41)),
    'marked-bumper': (('truck-outline',-8,5,.96),('pointer',31,34,.65)),
    'full-harvest-crates': (('food-plate',-26,12,.77),('nonempty-box',31,22,.82)),
    'botched-result': (('fallen-object',-20,11,.84),('reject',39,-10,.54)),
    'weighted-person': (('leaning-figure',-13,-7,.94),('large-parcel',23,-18,.65)),
    'public-desk': (('check-in-desk',-13,10,.98),('document',39,18,.53)),
    'excessive-paperwork': (('documents-group',-19,0,.82),('seal',38,18,.63),('clock',31,-34,.38)),
    'town-resident': (('town-center',-22,8,.85),('person',41,31,.57)),
    'laughter-starts': (('laugh',-7,6,.93),('light-rays',39,-22,.53)),
    'work-partners': (('two-people',-7,19,.91),('document',5,-28,.54)),
    'sculpted-figure': (('person',-1,18,1.03),),
    'street-bustle': (('grocery-aisle',-17,-11,.76),('crowd-many',20,27,.8)),
    'meat-counter': (('person',-42,15,.63),('roast-tray',32,15,.78)),
    'head-bump': (('goat-head',-24,12,.79),('wall',31,15,.55),('impact',20,-14,.4)),
    'small-change': (('butterfly-cue',-16,-1,.91),('wind',33,25,.57)),
    'large-chain-effect': (('shock-wave',28,3,.79),('cause-effect',-24,23,.66)),
    'bee-vibrates': (('bee-cue',-23,15,.82),('sound-waves',39,-10,.65)),
    'hand-knitting': (('hands-cupped',-15,20,.83),('thread',35,25,.51),('needle',16,-20,.69)),
    'delivered-in-person': (('two-people',-1,13,.94),('mail',7,27,.61)),
    'custom-passed-on': (('adult-child',-30,15,.74),('ceremony',29,5,.75)),
}


def draw_example_cue(name, box, dot, line, poly):
    if name == 'antenna-cue':
        line([(-55,35),(45,35)], width=5)
        line([(-7,52),(-7,-6),(25,-40)], width=5)
        for x in (-38,-18,2,22):
            line([(x,-31),(x+13,29)], width=5)
    elif name == 'balloon-basket':
        poly([(-50,-11),(-43,-45),(-18,-64),(18,-64),(43,-45),(50,-11),
              (36,13),(-36,13)], '#db8f71')
        line([(-7,-64),(-21,-32),(-17,13)], '#f3bf59', 5)
        line([(7,-64),(20,-32),(17,13)], '#f3bf59', 5)
        for x in (-16,16):
            line([(x,15),(x,38)], width=4)
        box(-24,37,24,61,'#d3a177',4)
    elif name in {'bird-mark', 'fish-school'}:
        if name == 'bird-mark':
            for x,y in ((-36,19),(5,-19),(37,16)):
                poly([(x-22,y+9),(x-13,y+12),(x-13,y+2),(x-1,y-7),(x+4,y-21),
                      (x+12,y-3),(x+18,y-8),(x+24,y-3),(x+30,y+1),(x+20,y+5),
                      (x+12,y+17),(x-3,y+20),(x-14,y+17)], '#669eb8')
                dot(x+19,y-3,1.8,'#243948')
        else:
            box(-72,-60,69,60,'#c2e0e5',5)
            for x,y in ((-34,-30),(18,-32),(-40,17),(9,20),(40,11)):
                poly([(x-21,y),(x-5,y-9),(x+10,y),(x-5,y+9)],'#669eb8')
                poly([(x+10,y),(x+22,y-8),(x+22,y+8)],'#79a56c')
                dot(x-13,y,2,'#243948')
    elif name == 'enclosure-net':
        poly([(-61,49),(-61,-33),(0,-60),(61,-33),(61,49)], '#d5e5dd')
        for x in (-45,-22,0,22,45):
            line([(x,-53+abs(x)*.39),(x,47)], '#9bbab7', 3)
        for y in (-24,-1,22):
            line([(-59,y),(59,y)], '#9bbab7', 3)
    elif name == 'direction-pad':
        box(-50,-21,50,26,'#9675ac',12)
        line([(-34,3),(-9,3)], width=5)
        line([(-22,-10),(-22,14)], width=5)
        dot(30,3,9,'#f3bf59')
    elif name == 'keyboard-cue':
        box(-66,-23,66,26,'#fffbee',3)
        for x in (-49,-32,-15,2,19,36,53):
            line([(x,-21),(x,25)], width=2)
        for x in (-49,-32,2,19,36):
            box(x-4,-21,x+4,4,'#243948',0)
    elif name == 'skin-spots':
        dot(0,0,37,'#edba91')
        for x,y,r in ((-16,-12,6),(13,-10,5),(-2,10,8),(19,21,4)):
            dot(x,y,r,'#c96b56')
    elif name == 'stamp-corner':
        box(-24,-29,24,29,'#f3bf59',5)
        poly([(-17,15),(0,-14),(18,15)],'#79a56c')
    elif name in {'test-strip-acid','test-strip-base','test-strip-neutral'}:
        color = {'test-strip-acid':'#ce7569','test-strip-base':'#669eb8','test-strip-neutral':'#79a56c'}[name]
        box(-53,-11,53,11,'#fffbee',3)
        box(13,-10,52,10,color,2)
    elif name in {'left-lamp','right-lamp'}:
        for x, active in ((-35,name == 'left-lamp'),(35,name == 'right-lamp')):
            dot(x,0,23,'#f3bf59' if active else '#aebdbd')
            box(x-9,23,x+9,36,'#669eb8',2)
            if active:
                for dx,dy in ((-32,-21),(0,-39),(32,-21)):
                    line([(x+dx,dy),(x+dx*1.2,dy*1.24)], '#e6a447', 4)
    elif name in {'bright-star','faded-star'}:
        points = [(0,-41),(12,-11),(45,-8),(20,13),(27,41),(0,25),
                  (-27,41),(-20,13),(-45,-8),(-12,-11)]
        poly(points, '#f3bf59' if name=='bright-star' else '#f4e9c8')
    elif name in {'root-tile','added-word-piece'}:
        for x in (-19,5,28):
            box(x-10,-13,x+10,14,'#669eb8',3)
        if name == 'added-word-piece':
            for x in (-43,53):
                box(x-10,-13,x+10,14,'#f3bf59',3)
                line([(x,-47),(x,-25)], '#c96b56', 4)
                line([(x-8,-31),(x,-25),(x+8,-31)], '#c96b56', 4)
    elif name == 'older-adult':
        dot(-17,-17,27,'#e2ad83')
        poly([(-43,-21),(-44,-36),(-32,-49),(-12,-52),(9,-41),(11,-28),
              (-4,-34),(-20,-28),(-26,-31)], '#c6c8ca')
        box(-49,12,12,49,'#9675ac',13)
        dot(-25,-14,2,'#243948')
        dot(-7,-14,2,'#243948')
        line([(-29,-3),(-24,-2)],'#ad735e',2)
        line([(-9,-1),(-4,-3)],'#ad735e',2)
        dot(43,24,19,'#fffbee')
        line([(43,10),(43,24),(53,28)],width=3)
    elif name == 'ruler-aligned':
        box(-63,11,64,36,'#f3bf59',3)
        for x in range(-54,60,13):
            line([(x,12),(x,24)],width=2)
        box(-54,-22,37,2,'#669eb8',4)
        for x in (-54,37):
            line([(x,4),(x,30)],'#c96b56',3)
    elif name == 'vision-box':
        box(-65,-51,65,44,'#243948',6)
        box(-56,-42,56,35,'#d5e5dd',4)
        poly([(-42,21),(-27,-2),(-14,21)],'#79a56c')
        dot(28,-8,14,'#f3bf59')
        for x,dx in ((3,12),(51,-12)):
            for y,dy in ((-32,10),(16,-10)):
                line([(x+dx,y),(x,y),(x,y+dy)],'#c96b56',3)
        line([(0,46),(0,61),(-23,61),(22,61)],width=4)
    elif name == 'aisle-marker':
        for x in (-62,26):
            box(x,-49,x+36,54,'#d3a177',4)
            for y in (-36,-8,20):
                box(x+4,y,x+16,y+19,'#79a56c',2)
                box(x+18,y,x+31,y+19,'#f3bf59',2)
        line([(0,49),(0,-39)],'#427d7b',6)
        line([(-12,-25),(0,-39),(12,-25)],'#427d7b',5)
    elif name == 'nook-bench':
        poly([(-65,43),(-65,-51),(65,-51),(65,43),(43,43),(43,-29),
              (-43,-29),(-43,43)],'#c3d7ce')
        box(-33,8,34,36,'#d3a177',6)
        line([(-26,35),(-26,53)],width=4)
        line([(27,35),(27,53)],width=4)
        poly([(-23,10),(-19,-11),(2,-5),(22,-11),(26,10),(1,15)],'#fffbee')
        line([(1,-4),(1,14)],width=2)
    elif name in {'summer-tree','fall-tree'}:
        autumn = name == 'fall-tree'
        poly([(-12,52),(-7,-16),(11,-16),(15,52)],'#d3a177')
        shade = '#e8ad59' if autumn else '#79a56c'
        for x,y,r in ((-29,-19,24),(0,-41,28),(32,-20,27),(4,-8,24)):
            dot(x,y,r,shade)
        if autumn:
            for x,y in ((-45,23),(44,29),(33,57)):
                poly([(x-11,y-3),(x+7,y-8),(x+12,y-1),(x+1,y+7)],'#c96b56')
    else:
        return draw_example_detail(name, box, dot, line, poly)
    return True
