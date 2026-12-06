"""Example scenes for actions, relationships, and changes in state."""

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
        return False
    return True
