"""Compose short pictorial examples from objects and changes in state."""

from math import cos, pi, sin

from word_image_actions_catalog import ACTION_CUES, ACTION_SCENES
from word_image_changes import CHANGE_CUES
from word_image_change_details import draw_change_detail
from word_image_concepts import motif
from word_image_context_scenes import CONTEXT_CUES, CONTEXT_SCENES
from word_image_examples import EXAMPLE_CUES, draw_example_cue
from word_image_examples_a1 import CUES_A1
from word_image_examples_a2 import CUES_A2
from word_image_examples_a3 import CUES_A3
from word_image_examples_a_details import draw_detail_a
from word_image_examples_b import CUES_B
from word_image_examples_bc_details import draw_detail_bc
from word_image_examples_c1 import CUES_C1
from word_image_examples_c2 import CUES_C2
from word_image_examples_e import MORE_CUES
from word_image_examples_e_details import draw_more_detail
from word_image_examples_f import CUES_F
from word_image_examples_f_details import draw_detail_f
from word_image_examples_gh import CUES_GH
from word_image_examples_gh_details import draw_detail_gh
from word_image_examples_ijk import CUES_IJK
from word_image_examples_ijk_details import draw_detail_ijk
from word_image_examples_lm import CUES_LM
from word_image_examples_lm_details import draw_detail_lm
from word_image_examples_no import CUES_NO
from word_image_examples_no_details import draw_detail_no
from word_image_examples_p import CUES_P
from word_image_examples_p_details import draw_detail_p
from word_image_examples_r import CUES_R
from word_image_examples_r_details import draw_detail_r
from word_image_examples_s1 import CUES_S1
from word_image_examples_s1_details import draw_detail_s1
from word_image_examples_s2 import CUES_S2
from word_image_examples_s2_details import draw_detail_s2
from word_image_examples_st import CUES_ST
from word_image_examples_st_details import draw_detail_st
from word_image_examples_t2 import CUES_T2
from word_image_examples_t2_details import draw_detail_t2
from word_image_examples_tail1 import CUES_TAIL1
from word_image_examples_tail2 import CUES_TAIL2
from word_image_examples_tail_details import draw_detail_tail
from word_image_examples_u import CUES_U
from word_image_examples_uvw_details import draw_detail_uvw
from word_image_examples_v import CUES_V
from word_image_examples_w import CUES_W
from word_image_measures import number_label
from word_image_phrases import PHRASE_CUES, draw_phrase_cue
from word_image_primary import PRIMARY_CUES, draw_primary_cue
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery, star
from word_image_transformations import TRANSFORMATION_CUES, TRANSFORMATION_SCENES
from word_image_word_details import draw_word_detail
from word_image_word_examples import WORD_CUES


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

VIGNETTES.update({
    ('result-dotted', 'question rising-chart', 'dotted'): ('读完掌握的线索后，对可能出现的趋势作出推测', '推测|推想|猜测|揣测|推测结果'),
    ('pieces', 'fitted', 'dotted'): ('一个小方块向下插进两个物体之间的空位', '插入|嵌入|插入到中间|把…插进去|插进|插入动作'),
    ('target', 'joy star', 'arrow'): ('人物见到期待参与的活动后露出热切而高兴的表情', '热情|热情的|热心的|充满热情的|满怀热情|热情高涨'),
    ('speech pointer', 'person hand-stop', 'arrow'): ('一人一再向另一人发号施令', '专横的|专横|蛮横专断|强硬专断'),
    ('warning', 'warning light-rays', 'different'): ('一个小问题变成需要高度留意的警报', '严重的|严重地|程度严重|情况严重|严峻的|严峻'),
    ('mold-food', 'sad', 'arrow'): ('碰到让人不舒服的事物时露出不快的表情', '令人不快的|不愉快的|不愉快|令人不悦的'),
    ('balance-biased', 'rising-chart', 'association'): ('其中一方在比较和变化趋势上占上风', '优势|占优势|占上风|处于优势|主导优势'),
    ('person speech', 'many-speeches', 'arrow'): ('一个人接连说了很多话，旁边有好几个话语框', '健谈的|爱说话的|话多的|多话的|善于交谈的'),
    ('path-choice', 'decided', 'arrow'): ('事情到关键处时，从两条路中明确选出一条', '决定性的|起决定作用的|举足轻重的决定|决定性'),
    ('path-choice', 'warning', 'association'): ('前方路口标出一道危险的警示符号', '危险的|危险性高的|险恶的|有危险的|险峻的'),
    ('time-empty', 'time-event', 'arrow'): ('时间线上原本空白的一格出现了一件事的标记', '发生|发生了|事件发生|事变发生'),
    ('ordinary', 'odd', 'different'): ('几件形状相近的物品中，有一件与周围格外不同', '古怪的|奇特的|怪异的|怪诞的|稀奇古怪的'),
    ('person clock', 'target heart', 'arrow'): ('一个人把时间和心力投入在同一个目标上', '奉献|献身于|献给|献出|贡献自己|全心投入|专心致力于'),
    ('two-opponents', 'conflict', 'arrow'): ('两个人向中间逼近，准备用对抗解决分歧', '好斗的|好争斗的|爱争斗|喜好争吵'),
    ('empty-outline', 'present-object', 'different'): ('左边只有空轮廓，右边确实有一个可见的物体', '存在|存在的事实|确实存在|实际存在|存在着'),
    ('spread-small', 'spread-large', 'arrow'): ('图形从一个小区域扩展到四周大片区域', '广泛的|遍及各处的|广泛|范围广的|遍布的|广泛分布的'),
    ('eye heart', 'person', 'association'): ('眼睛和心形分别代表知觉和感受', '感觉|感受|体感|感到|感觉到|知觉'),
    ('scattered', 'lens check', 'arrow'): ('在散落的物件中仔细搜寻，直到找到目标', '搜寻|寻找|找寻|查找|寻觅|搜找|摸索寻找'),
    ('hand-object', 'placed-object', 'arrow'): ('手把举起的小物件放到平面上', '放置|放下|放到某处|置于|摆放到|把…放好'),
    ('path-choice', 'joined-path', 'arrow'): ('不同路线绕行过后仍然通往同一个终点', '无论如何|无论怎样|不管怎样|不管如何|无论怎样都|无论哪种情况'),
    ('joy', 'walking light-rays', 'arrow'): ('人物带着愉快的表情，动作幅度大而有精神', '活泼的|有活力的|活跃的|活泼|活泼有生气|充满活力的'),
    ('two-opponents', 'conflict light-rays', 'arrow'): ('两边激烈对峙，中间的线条表现紧张程度增大', '激烈的|激烈|激烈地|激烈程度高|激烈激动的'),
    ('speech pointer', 'crowd light-rays', 'arrow'): ('向多个人喊话，带动整群人的情绪和行动', '煽动|挑动|煽动起来|怂恿他人'),
    ('tool document', 'finished-object', 'arrow'): ('制作人熟练使用工具，把设计做成整齐的成品', '熟练的|熟练|娴熟的|精通的|有技能的|技术熟练的|熟练地'),
    ('samples', 'selected-feature', 'arrow'): ('众多属性中，用箭头指出最能识别物体的一处', '特征|鲜明特征|特质|特性|独有特征|标志性特征'),
    ('person heart', 'star gift', 'arrow'): ('用心形和一份礼物表达对另一人的祝愿', '祝福|祝愿|祈福|为…祝福|美好的祝愿'),
    ('hidden-object', 'question', 'dotted'): ('有一个被遮住的物件，暂时不清楚是什么', '神秘的|神秘|难解的|谜一般的|隐秘难解的'),
    ('hand-object', 'fallen-object', 'arrow'): ('手没有拿稳东西，小物件从手边滑落', '笨拙的|笨手笨脚的|不灵巧的|动作不灵活的|拙劣笨拙'),
    ('large-parcel', 'person sweat', 'association'): ('尺寸过大的箱子让搬运它的人很难移动', '笨重的|庞大笨重的|难移动的|搬起来很费力的'),
    ('person checklist', 'group chart', 'arrow'): ('负责人对照计划给团队安排任务和时间', '管理|组织管理|管理工作|管理活动|行政管理|统筹管理'),
    ('person', 'tool document', 'association'): ('一个人物和日常工作用的工具、资料放在一起', '职业|工作职业|从事的工作|专业职业'),
    ('question tool', 'person check', 'arrow'): ('遇到问题时，当事人有办法把任务完成', '能力|胜任能力|才干|才能|有能力的|能够胜任的|胜任的'),
    ('warning', 'reject life', 'arrow'): ('一种危险旁边标出生命中断的示意', '致命的|可能致命的|会致死的|致命危险'),
    ('warning', 'person shield', 'arrow'): ('人物面对危险，举起护具保护其他人', '英勇的|英雄般的|英勇|表现英勇|英勇无畏的'),
    ('person', 'walking hand-object', 'association'): ('人物做出的走路和拿东西等动作放在一组', '行为|行为举止|举止行为|行动表现'),
    ('coins', 'grab-all', 'arrow'): ('有人伸手把几份钱都往自己这边拉', '贪婪的|贪心的|贪得无厌的|贪婪|贪心|贪欲'),
    ('person crown', 'house flag', 'association'): ('有冠饰的人站在传统的宅邸和家族标志旁', '贵族|贵族的|贵族阶层|贵族身份'),
    ('food-plate', 'person', 'association'): ('餐盘上有几类日常食物', '食物|食品|可食用的东西|吃的食物|食用之物'),
    ('small-parts', 'lens check', 'arrow'): ('做一件细小的工作时，逐项检查是否准确', '一丝不苟的|十分仔细的|细致的|细致入微的|严谨细致'),
    ('eye', 'flash-object', 'arrow'): ('视线只短暂扫过一个很快移走的物件', '一瞥|瞥见|扫一眼|短暂一看|一眼看见'),
    ('ordered', 'matched', 'association'): ('两排物件的形状、位置和颜色都相同', '一致性|统一性|一致|互相吻合'),
    ('rising-chart', 'falling-chart', 'different'): ('对比原有趋势和不利的下降趋势', '不利的|不利|不利于|有负面影响的'),
    ('person hand-stop', 'walking', 'pause'): ('有人被要求出发，先伸手表示犹豫和不愿意', '不情愿的|不愿意|勉强的|心不甘情不愿|不愿意的'),
    ('laws', 'angry', 'association'): ('严厉的人板着脸指出规则不可违背', '严厉的|严厉|严苛的|严厉地|态度严厉'),
    ('group', 'chairperson', 'arrow'): ('围在桌边的几个人中，主持会议的人被标记出来', '主席|会议主席|主持会议的人|会议主持'),
    ('plain-page', 'theme-focus', 'arrow'): ('一页内容中与同一个主题相关的几处被标出', '主题|中心主题|主旨|主要题材|中心思想|主要话题'),
    ('people', 'gesture-pair', 'association'): ('一个人的身体朝向和手势显示其举止', '举止|仪态|举止仪态|举止表现'),
    ('calendar', 'time-event', 'association'): ('日程上标出发生的一件事', '事件|发生的一件事|事情|一个事件'),
    ('person speech', 'two-voices', 'both'): ('两个人把各自说的话交换给对方', '交流|交流信息|互相交流|沟通交流|交谈沟通|交流沟通'),
    ('seed', 'factory output', 'arrow'): ('由最初的投入输出一件新的成品', '产生|生成|生成的过程|形成产物|把…生产出来'),
    ('family-tree', 'relative-focus', 'association'): ('一张有连接线的家庭图圈出其中一位亲属', '亲属|亲戚|亲族|亲人|有亲属关系的人'),
    ('ceremony', 'people', 'association'): ('几个人到场一起完成一种有顺序的仪式', '仪式|礼仪仪式|典礼|举行仪式|仪式活动'),
    ('two-people', 'handshake', 'association'): ('两个伙伴站在一起并握手', '伙伴|同伴|搭档|一起做事的伙伴|结伴的人'),
    ('calendar', 'meeting', 'arrow'): ('日程上安排的时间到了，参与者围在一张桌旁开会', '会议|开会|会议会谈|聚会讨论|举行会议'),
    ('document check', 'document reject', 'different'): ('一份带确认标记的真文件旁是一份仿造的文件', '伪造|伪造文件|伪造的|伪造品|仿冒|造假'),
    ('map-grid', 'map-pin', 'arrow'): ('网格平面上标出一个特定的点', '位置|地点|所处位置|所在处|所在的位置'),
    ('calendar', 'repeat-ticks', 'arrow'): ('同一个动作反复出现在好几天的日程中', '使习惯|适应习惯|养成习惯|惯于|习惯于'),
    ('walking', 'bandage', 'arrow'): ('人原先在走路，受伤后脚踝缠上绷带', '使受伤|伤害到身体|弄伤|受了伤|造成受伤'),
    ('gear check', 'broken-gear reject', 'arrow'): ('原本运转的设备失去正常作用', '使失效|使不起作用|使无效化|使丧失功能'),
    ('plain-page', 'familiar-page', 'arrow'): ('同一份资料在多次接触后变得认识和熟悉', '使熟悉|使了解|让…熟悉|熟悉起来|熟悉某物'),
    ('speech', 'surprise', 'arrow'): ('突如其来的消息使人物睁大双眼、张开嘴', '使震惊|使惊愕|让人震惊|使感到惊讶'),
    ('rock-slope', 'eroded', 'arrow'): ('水多次冲过岩石，表面逐渐磨出凹槽', '侵蚀|侵蚀作用|冲蚀|水流侵蚀|逐渐侵蚀'),
    ('parcel', 'hidden-grab', 'arrow'): ('一双手趁无人留意时悄悄拿走物件', '偷窃|偷走|盗窃|窃取|偷取'),
    ('person group', 'chin-up', 'different'): ('两个人站在一起，抬着下巴的人显出傲慢的姿态', '傲慢的|自大的|傲慢|倨傲|目中无人的|高傲的'),
    ('walking', 'door-shop', 'arrow'): ('一位来客走向向顾客开放的商店', '光顾|来店|到店光顾|经常光顾'),
    ('plain-page', 'focus-reader', 'arrow'): ('正在阅读的人一直看着书，身边的动静没有打断阅读', '全神贯注的|全神贯注|专注的|专心的|注意力集中的'),
    ('two-people', 'lock speech', 'association'): ('两个人把共同商议的一段话保密起来', '共谋|串通|合谋|秘密合谋|密谋合作'),
    ('speech', 'topic-focus', 'association'): ('话语中用记号指出正在谈的主题', '关于|有关|就某主题而言|与…有关|涉及该主题'),
    ('two-people', 'wave-goodbye', 'arrow'): ('原本见面的两个人分别离开，其中一人挥手告别', '再见|告别|道别|辞别|挥手道别'),
    ('speech pointer', 'offended', 'arrow'): ('一句话说出来后，旁边的人露出被冒犯的表情', '冒犯|冒犯别人|惹人不快|得罪|冒犯行为'),
    ('person parcel', 'value-offer', 'arrow'): ('对摆出来的物件，买方提出愿意支付的价格', '出价|报价|提出价格|对…出价|竞价'),
    ('raised-tool', 'impact', 'arrow'): ('举起的工具落下，并在接触的地方画出撞击线', '击打|打击一下|敲打|击中物体|敲击'),
    ('law-page', 'verdict', 'arrow'): ('查阅案卷后，用法槌和结论文件表示作出裁决', '判决|裁决|司法判决|定罪判决|作出判决'),
    ('sample-circle', 'lens check', 'arrow'): ('看清眼前的事物以后作出判断', '判断|断定|作出判断|判断力'),
    ('pointed', 'punctured', 'arrow'): ('尖物穿过薄片，薄片上留下一个小孔', '刺穿|刺破|穿孔|穿透薄片|扎穿'),
    ('sound-waves', 'ears', 'arrow'): ('尖锐的声波出现后，旁边的人捂住耳朵', '刺耳的|尖而刺耳的|刺耳|声音尖利的|声音刺耳'),
    ('large-bar', 'small-bar', 'arrow'): ('原来标出的一整段被缩减，只剩下一段较短部分', '削减|裁减|减少开支|缩小规模|削去一部分'),
    ('warning', 'warning stack', 'arrow'): ('原先的一项警告加重成多项警告', '加剧|恶化加剧|更加严重|使更严重|加重事态'),
    ('bridged-slats', 'reinforced', 'arrow'): ('桥板下原先单独的一条支撑增加为两条', '加强|加固|增强|强化|使更牢固'),
    ('walking', 'hill-climb', 'arrow'): ('人物朝着山顶费力攀登，一步一步接近目标', '努力|作出努力|尽力|尽力而为|付出努力'),
    ('mixed-shapes', 'distinct-shapes', 'arrow'): ('混在一起的圆形和方形按形状分到两处', '区分|分辨|辨别|区别开|区别对待|辨认不同之处'),
    ('lower-level', 'upper-level', 'arrow'): ('同一物件从原有级别移动到更高一级', '升级|升级了|升级过的|上升一级|升一级|提高档次'),
    ('speak-mouth', 'sound-waves', 'arrow'): ('人的嘴唇张开，声音从口部发出', '发音|用嘴发音|读音|发出语音|语音发声'),
    ('event-pair', 'speech', 'arrow'): ('先后发生的几件事用话语按顺序讲出来', '叙述|讲述|记述|讲一个事情|叙说|复述故事'),
    ('toy-bear', 'heart joy', 'arrow'): ('看见一只圆圆的玩具熊时露出喜爱的表情', '可爱的|惹人喜爱的|讨人喜欢的|可爱迷人的'),
    ('plain-page question', 'check-text', 'arrow'): ('本来不明白的说明经过理解后，每一点都读懂了', '可理解的|能理解的|可以理解的|读得懂的'),
    ('shield', 'equal-balance check', 'association'): ('有保护作用的物件经过多次检查仍然稳定可靠', '可靠的|可信赖的|值得信赖的|能够依靠的|可靠|靠得住'),
    ('two-people', 'work group', 'association'): ('两人在同一处工作，旁边摆着团队使用的工具', '同事|同事关系|工作伙伴|共事的人'),
    ('plain-page', 'critical-page', 'arrow'): ('有人把一份文件里每一点小瑕疵都圈出来批评', '吹毛求疵的|挑毛病的|吹毛求疵|过分挑剔的'),
    ('person', 'name-tag', 'arrow'): ('人物旁贴上一个表示名字的标签', '命名|取名|给…命名|为…起名|起名字'),
    ('path-choice', 'turn-back', 'both'): ('在左右两条选择之间来回改变决定', '善变的|反复无常的|变来变去的'),
    ('crowd', 'many-waves', 'arrow'): ('几个人聚在一起发出很多响声', '喧闹的|喧嚣的|吵闹的|吵吵嚷嚷的|喧嚷'),
    ('person', 'jail', 'arrow'): ('有人被关在有栏杆的房间里', '囚犯|犯人|被关押的人|监禁|关押|被监禁'),
    ('person question', 'dead-end', 'dotted'): ('几道难题阻碍一个人继续做下去', '困扰|使困扰|使受困'),
    ('group', 'among', 'association'): ('金色的小人在一群小人的中间', '在…之中|在…之间的一群中|位于…当中|当中|在…当中'),
    ('path-choice', 'decided person', 'arrow'): ('即使还有另一条路，人也明确决定走选中的这一条', '坚决的|坚定的|坚定不移的|下定决心的|坚决|果断'),
    ('many-stores', 'one-store', 'arrow'): ('原先有几家供应者，最后只有一家控制供应', '垄断|市场垄断|独家控制|独占市场'),
    ('grave', 'memorial flowers', 'association'): ('墓穴已经被覆土，旁边摆着纪念花朵', '埋葬|下葬|安葬|土葬'),
    ('simple-form', 'complex-form', 'focus-left'): ('先画出的几个简单部件是后续整体的基础', '基本的|基础的|最基本的|根本的组成|基础性的'),
    ('soft-shape', 'formed-shape', 'arrow'): ('一团软材料被捏成有清楚轮廓的形状', '塑造|成形|使成形|把…塑成|造型'),
    ('law-page', 'penalty', 'arrow'): ('规则一侧的叉号导致需要交一项罚金', '处罚|惩罚|罚款|受罚|受到处罚'),
    ('wilted', 'sprout sun', 'arrow'): ('枯萎过的地方重新长出新芽', '复兴|恢复生机|重获生机|再次兴盛'),
    ('seed', 'fruitful-tree', 'arrow'): ('树长成之后结出了许多果实', '多产的|丰产的|产量高的|多结果的'),
    ('plant', 'thorny', 'different'): ('和普通叶子相比，右边植物有许多突出的小刺', '多刺的|有刺的|带刺的'),
    ('small-bar', 'exaggerated', 'arrow'): ('原本不大的高度被画得比实际值大许多', '夸大|夸张|夸说|夸大其词|言过其实'),
    ('gift', 'surprise star', 'arrow'): ('一个出乎预料的好结果令人惊叹', '奇迹|惊奇的事|不可思议的事|令人惊叹的事'),
    ('person speech', 'praise-extra', 'arrow'): ('讲话的人用多颗星形表示过分的称赞', '奉承|吹捧|阿谀|谄媚|恭维'),
    ('adult-child', 'mother-focus', 'association'): ('家庭里的孩子站在母亲身边，母亲被标出', '妈妈|母亲|母亲的|母亲本人'),
    ('group', 'committee-table', 'association'): ('几名成员围着一张桌子讨论并作记录', '委员会|专门委员会|议事委员会|委员会成员组成'),
    ('crowd', 'alone', 'different'): ('人群之外有一个独自坐在一边的人', '孤独的|孤单的|孤独|孤独地|独自一人的'),
    ('noisy-area', 'peaceful-garden', 'different'): ('与嘈杂的一边相比，花园的一边安静下来', '宁静的|静谧的|宁静|寂静无声的'),
    ('tool', 'installed', 'arrow'): ('零件已经嵌到指定位置并固定好', '安装|装设|安装好|安装过程|把…装上'),
    ('parcel', 'container-open', 'association'): ('打开的容器里装着几个待收纳的物件', '容器|盛物的器具|盛装用的器皿|容纳器具'),
    ('narrow-room', 'wide-room', 'different'): ('同样的两件物品放在宽敞的房间里，周围仍留有空地', '宽敞的|宽大的|空间宽阔的|地方宽裕的'),
    ('small-house', 'landscape-scene', 'association'): ('一间带尖屋顶的小房子坐落在树和草地之间', '小屋|小木屋|茅舍|乡间小屋|简陋小屋'),
    ('speech pointer', 'offended reject', 'arrow'): ('尖刻的话像一根细箭一样伤到了旁边的人', '尖刻的|尖刻|刻薄的|言辞尖刻|说话刻薄的'),
    ('house', 'people in-house', 'association'): ('房屋内的几个人在这里生活', '居民|居住者|当地人|当地居民|居住的人'),
    ('person', 'owned-tag', 'association'): ('标签把这一件物品和它的主人连在一起', '属于|归…所有|归属|属于某人|所有权归于'),
    ('house', 'collapsed', 'arrow'): ('原本立着的房屋塌下来成为断裂的几块', '崩溃|垮塌|倒塌|塌陷|坍塌|垮下来'),
    ('broadcast', 'poster-product', 'arrow'): ('醒目的招贴展示需要向公众推广的商品或活动', '广告|商业广告|广告宣传|公开的招贴宣传'),
    ('small-bar', 'extended-bar', 'arrow'): ('原来较短的一段沿同一直线延伸为更长的一段', '延长|加长|拉长|延长长度|延长时间|延伸长度'),
    ('large-parcel', 'strong-person', 'arrow'): ('人物用力举起了沉重的箱子', '强大的|力量强的|有很大力量的|有力的|强壮有力的'),
    ('heart person', 'promise-kept', 'arrow'): ('重视承诺的人一直守着原先答应的事', '忠诚的|忠实的|忠诚|忠贞的|守信而忠诚'),
    ('offended', 'angry clock', 'arrow'): ('受到冒犯后过了较久仍然心里生气', '怨恨|记恨|愤懑不平|负有怨气|怨忿'),
    ('items', 'total-bar', 'arrow'): ('把分开的几项合在一起后得到总数', '总计|合计|合起来的数量|合计起来|总量|总数'),
    ('person', 'bowing', 'arrow'): ('人物微微低头，向身旁的人郑重行礼', '恭敬的|有礼貌地尊敬|恭敬|恭敬地|礼敬的'),
    ('food-plate', 'bad-smell', 'arrow'): ('臭气从变坏的食物上升起，人物捂住鼻子', '恶臭的|有恶臭的|恶臭|臭气|难闻的'),
    ('musical-notes', 'joy ears', 'arrow'): ('有旋律的音符使听的人露出愉快的表情', '悦耳的|动听的|优美动听的|好听的|声音悦耳'),
    ('sad', 'tears', 'arrow'): ('难过的人眼睛下流下眼泪', '悲伤|悲哀|悲痛|悲痛的|忧伤'),
    ('empty-outline', 'remarkable surprise', 'arrow'): ('从未预料到的东西突然出现，让人非常吃惊', '惊人的|令人惊奇的|令人吃惊的|让人惊讶的|惊人'),
    ('coins', 'gift person', 'arrow'): ('人物把一部分有价值的东西大方地送给别人', '慷慨的|慷慨|大方的|乐意给予的|慷慨地'),
    ('checklist', 'sleep', 'association'): ('眼前有没做的事情，人却躺下呼呼睡觉', '懒惰的|懒惰|懒散的|懒散|懒得做事'),
    ('unripe', 'fruitful-tree', 'arrow'): ('树上的果实从生青色变成成熟的颜色', '成熟|变成熟|熟透|果实成熟|熟了'),
    ('straight-strip', 'twisted-strip', 'arrow'): ('原来笔直的带子被转出了弯曲的形态', '扭曲|歪曲形状|使弯扭|扭曲变形|扭转变形'),
    ('question clue', 'check-text', 'arrow'): ('从几条先前掌握的线索推到一个结果', '推断|推论|推出结论|由此推断|据此推知'),
    ('object', 'description-page', 'arrow'): ('先看清物品，再把它的不同细节写出来', '描述|描写|叙述细节|描述出来|详细描写'),
    ('dull-sample', 'shining-sample', 'arrow'): ('擦拭一块原本发暗的表面后，反光变得明亮', '擦亮|抛光|磨光|使有光泽|擦拭发亮'),
    ('teacher-board', 'students', 'association'): ('教师在黑板前讲解，学生坐在课桌前听课', '教学|上课教学|课堂教学|讲课|授课|用于教学'),
    ('number-symbols', 'counted', 'association'): ('用数字记录所数出的几个点', '数字|数字符号|用数字表示|数值符号'),
    ('tool', 'novice', 'association'): ('刚开始学一项技能的人拿着入门工具和练习纸', '新手|初学者|刚学的人|生手|新手，初学者'),
    ('empty-wallet', 'no-value', 'different'): ('一件东西旁的标价被划掉，表示不值钱', '无价值的|毫无价值|不值钱的|没有价值的'),
    ('ordered', 'countless', 'arrow'): ('点的数量大到在眼前一时数不完', '无数的|数不清的|不可胜数|多得数不过来|成千上万的'),
    ('path-choice', 'endless', 'arrow'): ('路线越过画面边界还在继续，没有画出终点', '无限的|无穷的|无尽的|没有边界的|没有尽头的'),
    ('old-page', 'new-page', 'arrow'): ('一份已经变旧的资料被换为新版本', '更新|翻新|换新|更新版本|使焕然一新'),
    ('broken-gear', 'gear check', 'arrow'): ('尝试一种做法之后，齿轮成功转动，效果出现了', '有效的|起作用的|有成效的|有效果的|见效'),
    ('warning', 'toxic', 'association'): ('瓶子的毒性标志提示接触这种东西有害', '有毒的|有毒|毒性的|含毒素的|毒性强的'),
    ('food-plate', 'heart pulse', 'association'): ('多样的食物旁配有表示身体健康的图案', '有益健康的|有益身体的|有益健康|健康有益的'),
    ('question document', 'other-convinced', 'arrow'): ('听者看完几条证据后，对主张表示认可', '有说服力的|令人信服的|令人相信的|说服力强的'),
    ('checklist', 'certificate', 'arrow'): ('各项条件都核对完毕后授予合格凭证', '有资格的|符合资格的|有资格|合乎资格条件|具备条件的|符合要求'),
    ('small-parts', 'complex-form', 'arrow'): ('几件小部件组成一个完整的图形', '构成|组成|组成部分结合|构成整体|形成组合'),
    ('question', 'idea-shape', 'arrow'): ('一个新概念通过脑海里的具体形状表示出来', '概念|观念|基本概念|抽象概念|形成观念'),
    ('mold-food', 'bad-smell', 'arrow'): ('物体上方的波浪形线条代表闻到的气味', '气味|味道（嗅觉）|气息|闻到的气味|发出的气味'),
    ('person', 'thinking', 'association'): ('人安静地思考问题，旁边出现思考气泡', '沉思的|静静思考的|陷入沉思'),
    ('water', 'submerged', 'arrow'): ('水面上涨，原来露在水面外的物件被盖住', '淹没|浸没|使没入水下|被水盖住|没入水中'),
    ('dot-statement', 'clear-page', 'arrow'): ('看不清的原稿换成字形清楚、容易阅读的版本', '清晰的|清楚易读的|清清楚楚|清晰可辨'),
    ('angry', 'gentle-hand', 'different'): ('与激烈的表情相比，另一边用温和平缓的动作', '温和的|温柔的|和缓的|态度温和|温和地'),
    ('ordered', 'rapid-growth', 'arrow'): ('最初只有几项，很快增加到许多项', '激增|猛增|快速增长|骤增|迅速增多'),
    ('landscape-scene', 'photo-frame', 'arrow'): ('把眼前的风景拍进一张有边框的照片', '照片|相片|摄影照片|拍下的相片'),
    ('balloon', 'burst shock-wave', 'arrow'): ('气球突然破裂，空气和碎片向外扩散', '爆炸|爆炸了|发生爆炸|突然炸开|爆炸声'),
    ('walking', 'fast-run', 'arrow'): ('人物突然加快速度，朝着同一方向猛冲', '猛冲|冲刺|飞奔|急冲过去|猛然冲过去'),
    ('hand-object', 'grip', 'arrow'): ('手的几根手指合紧，把物件牢牢抓住', '紧握|握紧|抓紧|紧紧抓住|牢牢握着'),
    ('checklist', 'missed-item', 'arrow'): ('检查中有一个该做的项目被忽略，留下醒目的空格', '疏忽的|粗心的|失察|疏于照看'),
    ('two-people', 'separated', 'arrow'): ('原本靠得近的两个人逐渐各走各的路', '疏远|使疏远|关系疏远|离间|渐渐疏远'),
    ('person', 'ill-bed', 'arrow'): ('生病的人躺在床上休息，身边放着温度计', '疾病|生病|病症|病患|身体不适|患病'),
    ('person', 'pain', 'arrow'): ('人物扶着疼痛处，旁边画出痛感线', '痛苦|疼痛|很痛苦|难受|遭受痛苦'),
    ('person lens', 'work group', 'association'): ('监督的人观察团队是否按工作清单行动', '监督|督导|督察|监视工作|监督过程'),
    ('gear', 'coupled', 'arrow'): ('两只齿轮接触，并互相带动转动', '相互作用|相互影响|互动|相互影响作用|交流互动'),
    ('topic-focus', 'related', 'association'): ('同主题的几项用连线连成一组', '相关的|有关联的|有关系的|相联系的|相关联的|彼此相关'),
    ('question', 'real-check', 'arrow'): ('有疑问的事物经过核对，确认与事实相符', '真实的|确实的|真的|与事实相符的|真实可靠的'),
    ('two-voices', 'contradiction', 'different'): ('相同问题收到两个互相冲突的回答', '矛盾的|互相矛盾|相互冲突的|自相矛盾的'),
    ('boat', 'dock', 'arrow'): ('小船靠在伸进水中的码头平台旁边', '码头|栈桥码头|停船码头|港口码头'),
    ('teacher-board', 'meeting question', 'association'): ('参与者围桌就一项内容提问讨论', '研讨会|专题讨论会|学术讨论会|研讨活动'),
    ('old-page', 'tattered-building', 'association'): ('年久失修的房屋墙面出现裂缝和缺角', '破旧的|破败的|陈旧破损的|年久失修的|衰败破旧的'),
    ('rough-strip', 'worn-strip', 'arrow'): ('材料经过反复接触，原来的边缘磨平了', '磨损|磨耗|磨掉|磨损的|磨损过程'),
    ('family-tree', 'ancestor-focus', 'arrow'): ('家族图上方圈出较早的一代长辈', '祖先|先祖|祖辈|祖先世系|祖上'),
    ('person', 'lock document', 'association'): ('需要保密的文件被锁住，只有指定的人接触它', '秘密的|保密的|机密的|隐蔽的秘密|暗中的'),
    ('item-single', 'items', 'arrow'): ('一个物品反复添加，渐渐堆积成一组', '积累|累积|聚积|积聚|大量积攒'),
    ('still-ball', 'moving-ball', 'arrow'): ('放在地面的球从原位置移开', '移动|搬移|移位|移开|移动中的|使移动'),
    ('house person', 'cross-border', 'arrow'): ('人离开原先居住地，搬往地图边界的另一侧', '移居国外|迁居国外|移民到外国|移居他国'),
    ('cross-border', 'person house', 'arrow'): ('跨越边界来到新的地方后，在那里安家生活', '移民|迁入|迁入者|外来移民'),
    ('plain-page', 'short-page', 'arrow'): ('较长的资料提炼成一张只写几个要点的简报', '简报|情况简报|简要报告|简讯|简短通报'),
    ('speech', 'offended hand-stop', 'arrow'): ('听到无礼的话之后，谈话对象用手示意停止', '粗鲁的|无礼的|粗鲁|粗鲁无礼|行为无礼'),
    ('sleep', 'fast-run joy', 'different'): ('与休息时相比，活动的人看起来精力充沛', '精力充沛的|有精神的|劲头十足的|朝气蓬勃的|精神饱满的'),
    ('sprout', 'town-thrives', 'arrow'): ('从几个新事物起步，逐渐发展得茂盛、兴旺', '繁荣|兴旺|兴盛|欣欣向荣|繁荣发展'),
})

CUE_COMPOSITIONS = {
    'adult-child': (('person',-28,-7,.74),('person',33,21,.45)),
    'alone': (('person',0,21,.6),('cloud',0,-39,.4)),
    'bad-smell': (('mold-food',-26,23,.59),('steam',1,-31,.47),('disgust',38,2,.53)),
    'bandage': (('walking',-25,1,.75),('bandage-mark',35,35,.49)),
    'bowing': (('bow-figure',-31,9,.65),('person',39,6,.64)),
    'ceremony': (('people',-27,14,.65),('memorial',38,-15,.6),('star',11,-37,.21)),
    'certificate': (('page-heading',-8,0,1),('seal',36,31,.45)),
    'chairperson': (('meeting',0,13,1),('star',0,-50,.35)),
    'chin-up': (('person',-32,22,.6),('raised-face',35,-8,.74)),
    'clear-page': (('plain-page',0,0,1.04),('check',43,29,.33)),
    'committee-table': (('meeting',0,0,1),('document',41,44,.33)),
    'contradiction': (('speech',-33,-7,.51),('check',-36,27,.29),('speech',33,5,.51),('reject',34,42,.29)),
    'coupled': (('gear',-35,-13,.59),('gear',32,23,.61)),
    'critical-page': (('plain-page',-13,0,.92),('lens',37,12,.46),('reject',37,-37,.27)),
    'decided': (('safe-choice',0,0,1),('star',42,-32,.28)),
    'description-page': (('document',-15,0,.83),('eye',35,-26,.45),('small-parts',40,31,.38)),
    'endless': (('route',-5,12,1.0),('pointer',47,-31,.43)),
    'eroded': (('rock-slope',-3,9,.93),('water',27,17,.43)),
    'event-pair': (('time-event',-27,-20,.54),('time-event',29,24,.61)),
    'factory': (('house',-20,14,.66),('gears',39,3,.61)),
    'fallen-object': (('item-single',15,44,.47),('pointer',-20,0,.45)),
    'familiar-page': (('two-documents',-13,0,.82),('eye',39,9,.4)),
    'fast-run': (('walking',14,1,.9),('speed-lines',-31,12,.55)),
    'finished-object': (('formed-shape',-12,0,.8),('check',45,28,.42)),
    'flash-object': (('object',0,4,.59),('light-rays',0,-5,.84)),
    'focus-reader': (('person',-31,3,.77),('plain-page',31,14,.67),('lens',31,-38,.27)),
    'gentle-hand': (('hand-object',-9,6,.89),('heart',42,-26,.39)),
    'gesture-pair': (('walking',-32,5,.63),('bow-figure',35,5,.64)),
    'gift': (('parcel',2,9,1),('star',-1,-28,.37)),
    'grab-all': (('hand-object',-29,10,.8),('coins',32,3,.78)),
    'grip': (('hand-object',-10,4,.92),('check',42,25,.29)),
    'hidden-grab': (('parcel',2,26,.75),('hand-object',-26,-22,.54),('blindfold',34,-34,.42)),
    'hill-climb': (('mountain',3,4,.98),('walking',-18,25,.5),('star',37,-33,.17)),
    'idea-shape': (('question',-27,11,.62),('formed-shape',38,-13,.59),('light-rays',36,-13,.55)),
    'ill-bed': (('sleep',-7,7,1.0),('thermometer',41,-34,.49)),
    'impact': (('raised-tool',0,-24,.73),('placed-object',8,35,.62),('burst',12,2,.42)),
    'in-house': (('house',0,5,1),('person',3,19,.34)),
    'installed': (('fitted',-9,0,.9),('check',42,30,.29)),
    'laws': (('law-page',-13,0,.9),('shield',39,26,.39)),
    'life': (('heart',-13,0,.85),('pulse',32,27,.45)),
    'lower-level': (('levels',-8,10,.86),('item-single',-41,36,.43)),
    'many-speeches': (('speech',-38,19,.49),('speech',5,-33,.59),('speech',40,17,.51)),
    'many-stores': (('door-shop',-36,23,.57),('door-shop',34,23,.57),('door-shop',0,-31,.51)),
    'many-waves': (('sound-waves',-34,0,.56),('sound-waves',32,6,.64)),
    'map-pin': (('map-grid',0,0,.95),('pin',23,-19,.52)),
    'matched': (('ordinary',-11,3,.88),('check',49,35,.42)),
    'missed-item': (('done-list',-10,0,.95),('reject',36,29,.45)),
    'name-tag': (('person',-26,2,.65),('tag',34,22,.59)),
    'new-page': (('plain-page',-6,0,.94),('light-rays',40,-26,.31)),
    'no-value': (('price',-7,7,.88),('reject',39,-28,.42)),
    'noisy-area': (('crowd',-12,13,.72),('sound-waves',32,-29,.65)),
    'novice': (('person',-28,0,.68),('checklist',35,15,.56),('question',31,-44,.28)),
    'offended': (('angry',-8,2,.88),('reject',42,-29,.39)),
    'old-page': (('plain-page',-9,5,.95),('clock',41,37,.41)),
    'one-store': (('door-shop',-6,5,.96),('star',40,-41,.34)),
    'other-convinced': (('person',-30,13,.67),('speech',33,-16,.57),('check',38,33,.37)),
    'output': (('parcel',-10,12,.77),('pointer',39,-25,.53)),
    'owned-tag': (('object',-17,4,.72),('name-tag',35,13,.55)),
    'pain': (('sad',-20,-5,.86),('burst',33,-18,.38)),
    'peaceful-garden': (('tree',-31,-2,.64),('flower',39,21,.5),('silent',33,-38,.33)),
    'penalty': (('coins',-28,12,.67),('reject',34,-22,.55)),
    'photo-frame': (('picture-border',0,0,1),('landscape-scene',0,5,.78)),
    'poster-product': (('picture-border',0,0,1),('parcel',0,2,.86),('light-rays',35,-31,.31)),
    'praise-extra': (('speech',-21,0,.69),('star',38,-27,.35),('star',41,7,.3),('star',24,32,.24)),
    'present-object': (('formed-shape',0,0,.9),),
    'promise-kept': (('handshake',-14,5,.82),('check',42,-14,.4)),
    'real-check': (('lens',-19,0,.75),('check',38,12,.48)),
    'related': (('network',-2,0,.95),),
    'repeat-ticks': (('calendar',-12,2,1.04),('done-list',34,25,.51)),
    'selected-feature': (('distinct-shapes',0,0,.96),('lens',34,-33,.38)),
    'separated': (('person',-46,9,.57),('person',46,9,.53),('two-arrows',0,12,.36)),
    'shock-wave': (('light-rays',0,0,.87),),
    'short-page': (('page-heading',-3,0,.82),('pointer',44,-27,.35)),
    'small-house': (('house',-15,15,.88),('tree',43,8,.53)),
    'speak-mouth': (('loud-face',0,0,.88),),
    'stack': (('parcel',-24,-20,.62),('parcel',0,5,.64),('parcel',36,28,.62)),
    'students': (('person',-38,13,.56),('person',5,-9,.56),('person',47,13,.56)),
    'strong-person': (('walking',-15,10,.92),('large-parcel',27,-25,.62)),
    'surprise': (('loud-face',-16,6,.91),('light-rays',39,-30,.49)),
    'sweat': (('drop',6,-21,.47),('drop',-17,20,.32)),
    'tattered-building': (('house',-8,5,.93),('crack',8,23,.64)),
    'teacher-board': (('person',-38,18,.6),('board',32,-4,.83)),
    'tears': (('sad',-19,1,.94),('drop',32,18,.39)),
    'theme-focus': (('plain-page',-7,0,.92),('target',42,-20,.39)),
    'thinking': (('person',-22,17,.73),('question',31,-24,.59)),
    'topic-focus': (('speech',-12,0,.83),('lens',36,22,.45)),
    'town-thrives': (('house',-32,19,.62),('house',38,17,.57),('rising-chart',4,-30,.54)),
    'toxic': (('jar',0,3,.87),('warning',-2,6,.39)),
    'turn-back': (('path-choice',0,4,.91),('two-arrows',0,-25,.51)),
    'two-people': (('person',-32,0,.69),('person',35,0,.7)),
    'two-voices': (('speech',-30,-15,.66),('speech',34,17,.66)),
    'unripe': (('small-fruit',-31,-9,.74),('small-fruit',28,25,.65)),
    'upper-level': (('levels',-9,10,.86),('item-single',38,-18,.46)),
    'value-offer': (('parcel',-25,8,.77),('price',36,-11,.54),('coins',39,28,.42)),
    'verdict': (('law-page',-26,-2,.66),('mallet',37,9,.58)),
    'wave-goodbye': (('person',-36,5,.64),('hand-stop',16,-18,.48),('pointer',35,42,.42)),
    'wilted': (('stump',-13,10,.68),('leaf',33,27,.49)),
}

VIGNETTES.update(CONTEXT_SCENES)
CUE_COMPOSITIONS.update(CONTEXT_CUES)
VIGNETTES.update(ACTION_SCENES)
CUE_COMPOSITIONS.update(ACTION_CUES)
VIGNETTES.update(TRANSFORMATION_SCENES)
CUE_COMPOSITIONS.update(TRANSFORMATION_CUES)
CUE_COMPOSITIONS.update(PRIMARY_CUES)
CUE_COMPOSITIONS.update(PHRASE_CUES)
CUE_COMPOSITIONS.update(EXAMPLE_CUES)
CUE_COMPOSITIONS.update(WORD_CUES)
CUE_COMPOSITIONS.update(CHANGE_CUES)
CUE_COMPOSITIONS.update(MORE_CUES)
CUE_COMPOSITIONS.update(CUES_F)
CUE_COMPOSITIONS.update(CUES_GH)
CUE_COMPOSITIONS.update(CUES_IJK)
CUE_COMPOSITIONS.update(CUES_LM)
CUE_COMPOSITIONS.update(CUES_NO)
CUE_COMPOSITIONS.update(CUES_P)
CUE_COMPOSITIONS.update(CUES_R)
CUE_COMPOSITIONS.update(CUES_S1)
CUE_COMPOSITIONS.update(CUES_S2)
CUE_COMPOSITIONS.update(CUES_ST)
CUE_COMPOSITIONS.update(CUES_T2)
CUE_COMPOSITIONS.update(CUES_U)
CUE_COMPOSITIONS.update(CUES_V)
CUE_COMPOSITIONS.update(CUES_W)
CUE_COMPOSITIONS.update(CUES_A1)
CUE_COMPOSITIONS.update(CUES_A2)
CUE_COMPOSITIONS.update(CUES_A3)
CUE_COMPOSITIONS.update(CUES_B)
CUE_COMPOSITIONS.update(CUES_C1)
CUE_COMPOSITIONS.update(CUES_C2)
CUE_COMPOSITIONS.update(CUES_TAIL1)
CUE_COMPOSITIONS.update(CUES_TAIL2)


def vignette(left, right, relation):
    art = scenery('#ecf0e7', '#dce6d9', '#c8d8cd')
    if relation == 'scene':
        art.rect((55,55,425,300),WHITE,INK,4,radius=12)
        cue(art,left,240,178,1.83)
        return art.frame()
    for x, panel in ((137, left), (343, right)):
        art.rect((x-91,83,x+91,275),WHITE,INK,3,radius=12)
        symbols = panel.split()
        locations = {
            1: ((x,180,.98),),
            2: ((x-32,165,.63),(x+36,205,.58)),
            3: ((x-34,153,.55),(x+35,154,.55),(x,221,.55)),
        }[len(symbols)]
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
    if name in CUE_COMPOSITIONS:
        for part, dx, dy, size in CUE_COMPOSITIONS[name]:
            cue(art, part, x+dx*scale, y+dy*scale, scale*size)
        return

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

    if draw_example_cue(name, box, dot, line, poly):
        return
    if draw_word_detail(name, box, dot, line, poly):
        return
    if draw_change_detail(name, box, dot, line, poly):
        return
    if draw_more_detail(name, box, dot, line, poly):
        return
    if draw_detail_f(name, box, dot, line, poly):
        return
    if draw_detail_gh(name, box, dot, line, poly):
        return
    if draw_detail_ijk(name, box, dot, line, poly):
        return
    if draw_detail_lm(name, box, dot, line, poly):
        return
    if draw_detail_no(name, box, dot, line, poly):
        return
    if draw_detail_p(name, box, dot, line, poly):
        return
    if draw_detail_r(name, box, dot, line, poly):
        return
    if draw_detail_s1(name, box, dot, line, poly):
        return
    if draw_detail_s2(name, box, dot, line, poly):
        return
    if draw_detail_st(name, box, dot, line, poly):
        return
    if draw_detail_t2(name, box, dot, line, poly):
        return
    if draw_detail_uvw(name, box, dot, line, poly):
        return
    if draw_detail_a(name, box, dot, line, poly):
        return
    if draw_detail_bc(name, box, dot, line, poly):
        return
    if draw_detail_tail(name, box, dot, line, poly):
        return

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
    elif name in {'large-bar','small-bar','exaggerated','extended-bar','total-bar','falling-chart','spread-small',
                  'spread-large','countless','counted','rapid-growth','number-symbols','time-empty','time-event',
                  'levels','map-grid','board','two-arrows','joined-path','cross-border','small-parts',
                  'simple-form','complex-form','empty-outline','odd','mixed-shapes','distinct-shapes','item-single'}:
        if name in {'large-bar','small-bar','exaggerated','extended-bar','total-bar'}:
            widths={'large-bar':111,'small-bar':47,'exaggerated':128,'extended-bar':122,'total-bar':114}
            width=widths[name]
            box(-61,-18,-61+width,20,GOLD if name in {'exaggerated','total-bar'} else BLUE,6)
            line([(-62,30),(65,30)],TEAL,3)
        elif name in {'falling-chart','time-empty','time-event','map-grid','board'}:
            box(-65,-48,65,47,'#daebe1')
            if name=='falling-chart':
                arrow(art,p(-44,-24),p(44,28),CORAL,6)
            elif name=='map-grid':
                for u in (-38,-12,13,39):
                    line([(u,-43),(u,41)],TEAL,3)
                for v in (-24,0,24):
                    line([(-61,v),(61,v)],TEAL,3)
            else:
                line([(-49,1),(49,1)],TEAL,4)
                if name=='time-event':
                    dot(16,1,12,GOLD)
                elif name=='board':
                    line([(-38,24),(12,-4),(46,-17)],BLUE,4)
        elif name in {'spread-small','spread-large','countless','counted','rapid-growth','number-symbols'}:
            if name=='number-symbols':
                number_label(art,123,*p(-44,-18),scale*1.22,TEAL)
            else:
                total={'spread-small':4,'spread-large':16,'countless':36,'counted':3,'rapid-growth':18}[name]
                cols=6 if total>=18 else 4 if total>4 else total
                for i in range(total):
                    col,row=i%cols,i//cols
                    a=(col-(cols-1)/2)*(21 if total>=18 else 31)
                    b=(row-(total/cols-1)/2)*18
                    dot(a,b,5 if total>=18 else 8,GOLD if total<=4 else TEAL)
                if name=='rapid-growth':
                    arrow(art,p(42,36),p(67,-30),CORAL,5)
        elif name in {'joined-path','cross-border','two-arrows','levels'}:
            if name=='joined-path':
                for side in (-1,1):
                    art.line(curve(points([(side*61,45),(side*36,21),(side*32,-32),(0,-48)])),TEAL,5)
                dot(0,-44,8,GOLD)
            elif name=='cross-border':
                line([(0,-59),(0,58)],INK,4)
                line([(-58,28),(-6,4),(6,4),(57,-31)],TEAL,6)
                arrow(art,p(28,-11),p(57,-31),CORAL,5)
            elif name=='two-arrows':
                arrow(art,p(-5,-13),p(-56,-13),CORAL,5)
                arrow(art,p(7,15),p(58,15),TEAL,5)
            else:
                line([(-62,49),(-11,49),(-11,7),(31,7),(31,-33),(65,-33)],TEAL,7)
        else:
            counts={'small-parts':2,'simple-form':3,'complex-form':4,'empty-outline':1,'odd':4,
                    'mixed-shapes':4,'distinct-shapes':4,'item-single':1}
            count=counts[name]
            if name=='empty-outline':
                art.polygon(points([(0,-49),(53,-7),(34,42),(-41,42),(-54,-7)]),None,INK,3)
            elif name=='item-single':
                box(-18,-17,19,19,GOLD,5)
            else:
                for i in range(count):
                    a,b=(-31+62*(i%2),-24+49*(i//2))
                    fill=GOLD if i==count-1 else BLUE
                    round_items = {'mixed-shapes': (0, 3), 'distinct-shapes': (1, 3), 'odd': (1,)}
                    if i in round_items.get(name, ()):
                        dot(a,b,15,fill)
                    else:
                        box(a-16,b-14,a+16,b+14,fill,4)
    elif name in {'hand-object','placed-object','formed-shape','soft-shape','pointed','punctured','dull-sample',
                  'shining-sample','straight-strip','twisted-strip','rough-strip','worn-strip','raised-tool','mallet',
                  'bow-figure','speed-lines','pulse','crack','thermometer','bandage-mark','conflict',
                  'ears','seal','pin','small-fruit','toy-bear','thorny'}:
        if name in {'hand-object','placed-object','formed-shape','soft-shape','toy-bear','small-fruit'}:
            if name=='hand-object':
                line([(-56,8),(-10,27),(18,13),(28,-8)],TAN,15)
                box(6,-38,51,-2,GOLD,6)
            elif name=='placed-object':
                box(-20,-31,23,23,GOLD)
                line([(-61,26),(61,26)],TEAL,5)
            elif name=='formed-shape':
                poly([(0,-49),(53,-7),(34,42),(-41,42),(-54,-7)],BLUE)
            elif name=='soft-shape':
                poly([(-56,28),(-39,-1),(-51,-24),(-8,-34),(11,-47),(49,-16),(54,33),(-3,50)],TAN)
            elif name=='toy-bear':
                for a in (-37,37):
                    dot(a,-35,19,TAN)
                dot(0,-4,46,TAN)
                dot(-16,-11,3,INK)
                dot(16,-11,3,INK)
                dot(0,14,13,GOLD)
            else:
                dot(0,6,35,GREEN)
                line([(1,-29),(12,-47),(25,-42)],TEAL,5)
        elif name in {'pointed','punctured','raised-tool','mallet'}:
            if name in {'pointed','punctured'}:
                box(-52,10,53,41,BLUE)
                poly([(-9,-53),(9,-53),(0,31 if name=='punctured' else -6)],CORAL)
                if name=='punctured':
                    dot(1,26,4,INK)
            else:
                line([(-35,33),(34,-29)],TAN,10)
                line([(12,-43),(47,-15)],CORAL,23)
        elif name in {'straight-strip','twisted-strip','rough-strip','worn-strip','dull-sample','shining-sample'}:
            if name=='twisted-strip':
                coords=curve(points([(-60,7),(-23,-59),(22,58),(60,-6)]))
                art.line(coords,TEAL,18)
            elif name=='rough-strip':
                line([(-61,11),(-42,-9),(-16,5),(11,-19),(33,7),(58,-2)],TEAL,11)
            else:
                line([(-59,2),(58,2)],'#809e99' if name=='dull-sample' else TEAL,18)
                if name=='shining-sample':
                    for a in (-35,0,35):
                        line([(a-5,11),(a+7,-9)],WHITE,4)
        elif name in {'speed-lines','pulse','crack','conflict','thorny'}:
            sequences={
                'speed-lines':[((-53,-23),(-5,-23)),((-61,3),(-19,3)),((-43,26),(-5,26))],
                'pulse':[((-58,5),(-20,5),(-8,-20),(9,27),(21,5),(56,5))],
                'crack':[((-10,-50),(6,-29),(-7,-14),(14,12),(-4,44))],
                'conflict':[((-62,-12),(-24,-5),(-6,-23)),((62,18),(20,12),(4,29))],
                'thorny':[((-46,40),(-13,-20),(24,-35),(52,-6)),((-31,7),(-56,-5)),
                          ((-8,-19),(-19,-48)),((27,-31),(32,-56)),((42,-18),(61,-40))],
            }[name]
            for path in sequences:
                line(path,CORAL if name in {'crack','conflict'} else TEAL,6)
        elif name in {'bow-figure','ears','thermometer','bandage-mark','pin','seal'}:
            if name=='bow-figure':
                dot(29,-15,17,TAN)
                line([(-31,45),(-13,5),(13,-15)],TEAL,11)
                line([(-18,16),(12,27),(35,23)],TEAL,7)
            elif name=='ears':
                for side in (-1,1):
                    dot(side*32,-7,21,TAN)
                    line([(side*51,9),(side*27,31),(side*16,13)],TEAL,7)
            elif name=='thermometer':
                box(-12,-51,12,28,WHITE,8)
                dot(0,31,14,WHITE)
                line([(0,31),(0,-23)],CORAL,6)
            elif name=='bandage-mark':
                box(-39,-12,39,13,TAN,5)
                box(-12,-11,12,12,WHITE,5)
            elif name=='pin':
                dot(0,-17,21,CORAL)
                poly([(-16,-13),(16,-13),(0,32)],CORAL)
                dot(0,-17,6,WHITE)
            else:
                dot(0,-8,27,GOLD)
                poly([(-21,7),(22,7),(17,48),(0,33),(-17,48)],CORAL)
    elif name in {'boat','dock','door-shop','family-tree','ancestor-focus','relative-focus','mother-focus','meeting',
                  'among','jail','grave','narrow-room','wide-room','rock-slope','landscape-scene','collapsed',
                  'bridged-slats','reinforced','food-plate','fruitful-tree','picture-border'}:
        if name in {'boat','dock','rock-slope','landscape-scene','collapsed','fruitful-tree'}:
            if name in {'boat','dock'}:
                box(-62,13,62,45,BLUE,4)
                poly([(-55,-2),(3,-2),(-11,19),(-44,19)],TAN)
                line([(-26,-4),(-26,-37)],INK,5)
                if name=='dock':
                    box(2,-12,61,4,TAN,3)
                    line([(11,2),(11,36)],INK,4)
            elif name=='rock-slope':
                poly([(-62,43),(-39,-8),(12,-21),(39,-41),(63,43)],TAN)
                line([(-51,24),(-9,1),(28,-3),(53,-17)],BLUE,5)
            elif name=='landscape-scene':
                poly([(-61,34),(-26,-17),(5,22),(34,-31),(61,34)],GREEN)
                dot(-13,-32,12,GOLD)
            elif name=='collapsed':
                poly([(-56,35),(-34,-6),(-5,8),(19,-31),(57,31)],TAN)
                line([(-8,4),(11,17),(-3,35)],CORAL,5)
            else:
                motif(art,'tree',x,y,.96*scale)
                for a,b in ((-29,-19),(15,-38),(29,-13),(3,-4)):
                    dot(a,b,8,CORAL)
        elif name in {'family-tree','ancestor-focus','relative-focus','mother-focus','meeting','among'}:
            if name=='meeting':
                art.ellipse((*p(-59,-19),*p(59,42)),TAN,INK,3)
                for a,b in ((-48,1),(0,-34),(49,2),(0,50)):
                    dot(a,b,12,TEAL)
            elif name=='among':
                for a,b in ((-40,-22),(40,-22),(-41,34),(41,34),(0,7)):
                    motif(art,'person',*p(a,b),.39*scale)
                art.ellipse((*p(-19,-16),*p(19,31)),None,CORAL,4)
            elif name=='mother-focus':
                box(-49,6,-5,39,TEAL,11)
                art.ellipse((*p(-48,-37),*p(-6,15)),'#695453',INK,2)
                dot(-27,-11,15,TAN)
                motif(art,'person',*p(35,18),.44*scale)
                art.ellipse((*p(-57,-47),*p(3,47)),None,CORAL,4)
            else:
                line([(0,-38),(0,-8),(-43,-8),(-43,9)],TEAL,5)
                line([(0,-8),(43,-8),(43,9)],TEAL,5)
                for a,b in ((0,-35),(-43,27),(43,27)):
                    motif(art,'person',*p(a,b),.43*scale)
                mark=(0,-35) if name=='ancestor-focus' else (-43,27) if name=='relative-focus' else None
                if mark:
                    a,b=mark
                    art.ellipse((*p(a-19,b-25),*p(a+19,b+25)),None,CORAL,4)
        elif name in {'door-shop','jail','grave','narrow-room','wide-room','picture-border'}:
            if name=='door-shop':
                box(-51,-13,50,46,TAN)
                poly([(-60,-18),(-48,-43),(49,-43),(60,-18)],CORAL)
                box(16,-10,38,46,TEAL,2)
            elif name=='jail':
                box(-54,-48,55,49,'#b0bdbe')
                motif(art,'person',x,y,.67*scale)
                for a in (-32,-11,11,32):
                    line([(a,-46),(a,46)],INK,5)
            elif name=='grave':
                art.ellipse((*p(-61,18),*p(62,46)),TAN,INK,3)
                box(-22,-36,23,25,BLUE,10)
                motif(art,'flower',*p(39,23),.32*scale)
            else:
                a=38 if name=='narrow-room' else 64
                box(-a,-47,a,47,'#d4e1d1')
                if name!='picture-border':
                    dot(-22,14,11,GOLD)
                    box(7,-4,28,25,BLUE,3)
        elif name in {'bridged-slats','reinforced'}:
            box(-63,-17,63,3,TAN,2)
            for a in ((0,) if name=='bridged-slats' else (-29,29)):
                line([(a,-2),(a,43)],TEAL,8)
        else:
            art.ellipse((*p(-63,-38),*p(62,48)),WHITE,INK,3)
            for a,b,fill in ((-24,-4,GREEN),(14,15,TAN),(27,-9,CORAL)):
                dot(a,b,14,fill)
    elif name=='container-open':
        poly([(-51,-11),(53,-11),(44,41),(-42,41)],TAN)
        poly([(-49,-11),(-63,-35),(-10,-31),(4,-15),(29,-37),(67,-32),(54,-9)],GOLD)
        dot(-17,-15,10,BLUE)
        dot(17,-14,12,TEAL)
    elif name=='submerged':
        box(-65,-24,65,57,BLUE,5)
        box(-24,-4,24,42,TAN,4)
        line([(-58,-24),(58,-24)],TEAL,5)
    elif name=='large-parcel':
        box(-64,-48,64,51,TAN,5)
        line([(1,-45),(1,50)],GOLD,14)
        line([(-61,-2),(59,-2)],GOLD,7)
    elif name=='musical-notes':
        for a,b in ((-35,27),(1,9),(36,25)):
            dot(a,b,12,TEAL)
            line([(a+10,b),(a+10,b-44),(a+26,b-35)],INK,5)
    elif name=='raised-face':
        dot(3,-4,37,TAN)
        line([(-15,-26),(-4,-28)],INK,4)
        dot(-10,-17,3,INK)
        line([(-12,8),(8,4),(20,-6)],CORAL,4)
        arrow(art,p(45,29),p(45,-30),CORAL,5)
    elif name in {'left-pointer','down-pointer','up-pointer'}:
        start,end={
            'left-pointer': ((57,9),(-63,9)),
            'down-pointer': ((0,-53),(0,48)),
            'up-pointer': ((0,51),(0,-54)),
        }[name]
        arrow(art,p(*start),p(*end),CORAL,6)
    elif name=='moderate-meter':
        for i in range(5):
            a=-53+25*i
            box(a,-7,a+20,14,GOLD if i==2 else '#c7ddd1',3)
        arrow(art,p(5,-51),p(5,-15),CORAL,5)
    elif name=='straight-arrow':
        arrow(art,p(-59,26),p(55,-31),TEAL,8)
    elif name=='beat-pattern':
        line([(-60,31),(58,31)],TEAL,3)
        for a, top in ((-54,-34),(-22,-13),(6,-34),(40,-13)):
            line([(a,26),(a,top)],CORAL if top==-34 else TEAL,9)
    elif name=='world':
        dot(0,0,42,BLUE)
        art.ellipse((*p(-17,-40),*p(17,39)),None,WHITE,3)
        line([(-40,1),(40,1)],WHITE,3)
    elif name=='garment':
        poly([(-20,-41),(-45,-29),(-62,-7),(-43,12),(-33,0),(-32,45),
              (32,45),(34,0),(49,12),(62,-6),(45,-28),(21,-41),(0,-31)],VIOLET)
    elif name=='flat-sheet':
        poly([(-59,-28),(45,-36),(63,37),(-43,44)],'#c1d7ce')
    elif name=='dented-sheet':
        poly([(-59,-28),(45,-36),(63,37),(-43,44)],'#c1d7ce')
        art.line(curve(points([(-53,-4),(-27,-16),(-31,34),(0,29),
                               (22,25),(22,-13),(52,-15)])),TEAL,6)
        arrow(art,p(1,-50),p(1,-13),CORAL,5)
    elif name=='refilled':
        poly([(-34,-39),(34,-39),(28,42),(-27,42)],'#bad9d7')
        poly([(-30,-25),(30,-25),(26,39),(-26,39)],BLUE)
    elif name=='blue-flag':
        line([(-27,-51),(-27,51)],INK,6)
        poly([(-23,-49),(55,-29),(-23,-5)],BLUE)
    elif name=='ink-spot':
        for a,b,r in ((0,0,27),(-19,-9,12),(16,-11,15),(20,11,10),(26,-27,5)):
            dot(a,b,r,'#8b715f')
    elif name=='soft-seat':
        box(-59,-13,54,37,BLUE,14)
        box(-52,-45,47,3,TEAL,15)
        for a in (-42,41):
            line([(a,37),(a,49)],INK,5)
    elif name=='truck-outline':
        box(-58,-27,18,26,TAN)
        box(19,-10,59,26,BLUE)
        for a in (-37,40):
            dot(a,31,12,INK)
    elif name=='multi-lane':
        poly([(-19,-49),(18,-49),(66,49),(-66,49)],'#8fa7a4')
        for a in (-1,1):
            line([(a*11,-42),(a*15,-14)],WHITE,4)
            line([(a*20,-4),(a*29,25)],WHITE,4)
    elif name in {'ink-signature','curve-mark'}:
        local=[(-49,20),(-44,-42),(-12,33),(8,3),(23,-16),(27,-4),(57,-28)]
        art.line(curve(points(local)),TEAL,6)
        if name=='ink-signature':
            line([(-53,39),(55,39)],INK,3)
    elif name=='circles-spread':
        for a,b,r in ((0,0,11),(-29,-23,9),(34,-19,9),(-27,28,9),(35,30,9)):
            dot(a,b,r,CORAL)
    elif name=='office-block':
        box(-43,-53,45,49,TAN,5)
        for a in (-27,5):
            for b in (-38,-8,22):
                box(a,b,a+17,b+15,BLUE,2)
    elif name=='small-rays':
        for a,b in ((-16,-28),(28,-20),(36,19)):
            line([(a*.76,b*.69),(a,b)],CORAL,5)
    elif name=='close-barrier':
        box(-59,-41,56,42,TAN,5)
        for a in (-38,-11,11,38):
            line([(a,-37),(a,38)],INK,4)
    elif name=='computer-display':
        box(-61,-44,60,35,BLUE,6)
        box(-51,-33,51,24,'#c9ddda',4)
        line([(0,35),(0,48),(-28,48)],INK,5)
    elif name=='ear-outline':
        path=curve(points([(-33,3),(-59,-54),(39,-72),(45,-15),
                           (52,15),(20,25),(8,45),(-5,65),(-31,48),(-25,24)]))
        art.polygon(path,TAN,INK,4)
        art.line(curve(points([(-21,-10),(-24,-37),(35,-32),(21,1),
                               (16,13),(-6,13),(-7,30)])),TEAL,5)
    elif name=='deep-inhale':
        dot(-31,-13,30,TAN)
        poly([(-10,-24),(13,-7),(-10,3)],TAN)
        for a in (1,14):
            arrow(art,p(69,a),p(14,a),TEAL,5)
    elif name in {'straight-rails','off-rails'}:
        for v in (-18,19):
            line([(-59,v),(60,v)],TEAL,6)
        for a in range(-47,54,24):
            line([(a,-18),(a,19)],INK,3)
        if name=='off-rails':
            arrow(art,p(-6,1),p(45,-49),CORAL,6)
            dot(40,-43,10,GOLD)
        else:
            dot(-30,0,10,GOLD)
    elif name=='crossed-coin':
        dot(0,3,38,GOLD)
        line([(-31,35),(32,-31)],CORAL,7)
    elif name=='decimal-mark':
        number_label(art,12,*p(-48,-23),1.2*scale,TEAL)
        dot(9,17,5,CORAL)
        number_label(art,3,*p(24,-23),1.2*scale,TEAL)
    elif name=='cutoff-line':
        line([(7,-43),(7,48)],CORAL,8)
        arrow(art,p(-36,22),p(1,22),CORAL,5)
    elif name=='branches-outline':
        line([(0,49),(0,-14),(21,-49)],TEAL,7)
        line([(0,11),(-35,-14),(-51,-39)],TEAL,6)
        line([(-35,-14),(-31,-47)],TEAL,4)
        line([(5,-24),(39,-28),(51,-52)],TEAL,5)
        line([(0,26),(34,8),(57,2)],TEAL,6)
    elif name in {'low-density','high-density'}:
        box(-60,-44,60,45,WHITE,5)
        columns=2 if name=='low-density' else 4
        for i in range(columns*columns):
            a=(i%columns-(columns-1)/2)*26
            b=(i//columns-(columns-1)/2)*18
            dot(a,b,5,TEAL)
    elif name in {'three-sign','two-ticks','both-in','rotate-arc','future-clock'}:
        if name=='three-sign':
            number_label(art,3,*p(-15,-37),1.9*scale,TEAL)
        elif name=='two-ticks':
            line([(-60,22),(60,22)],TEAL,5)
            for a in (-28,28):
                dot(a,21,11,GOLD)
            number_label(art,2,*p(-13,-46),1.45*scale)
        elif name=='both-in':
            arrow(art,p(-63,8),p(-17,8),TEAL,6)
            arrow(art,p(63,8),p(17,8),CORAL,6)
        elif name=='rotate-arc':
            coords=curve(points([(-48,28),(-72,-43),(59,-51),(52,12)]))
            art.line(coords,TEAL,6)
            arrow(art,coords[-4],coords[-1],TEAL,5)
        else:
            motif(art,'clock',*p(-26,11),.63*scale)
            arrow(art,p(14,9),p(64,9),TEAL,6)
    elif name in {'face-profile','dog-head','tongue','hand-open','long-finger','hands-cupped',
                  'hugging','one-foot-hop','shoe-print','swim-arm','stomach-symbol'}:
        if name=='face-profile':
            dot(-8,-9,37,TAN)
            poly([(15,-26),(46,-11),(18,3)],TAN)
            dot(9,-23,4,INK)
            line([(18,13),(31,15)],CORAL,5)
        elif name=='dog-head':
            dot(-9,-7,37,TAN)
            poly([(-45,-25),(-56,-48),(-27,-47),(-16,-19)],'#956751')
            box(4,1,54,34,TAN,13)
            dot(42,9,9,INK)
            dot(3,-22,5,INK)
        elif name=='tongue':
            art.ellipse((*p(-55,-20),*p(52,29)), '#ad665a',INK,3)
            box(-17,7,41,37,CORAL,13)
        elif name in {'hand-open','long-finger','hands-cupped'}:
            if name=='hands-cupped':
                for direction in (-1,1):
                    line([(direction*58,-1),(direction*30,31),(direction*6,42)],TAN,14)
                    line([(direction*53,-10),(direction*33,13),(direction*11,20)],INK,3)
            elif name=='long-finger':
                line([(-61,22),(-27,8),(29,5),(54,6)],TAN,16)
                line([(-29,8),(-4,28),(20,29)],TAN,13)
            else:
                line([(-57,33),(-23,18),(17,15),(47,8)],TAN,16)
                for a in (-18,4,24):
                    line([(a,13),(a+13,-19)],TAN,10)
        elif name=='hugging':
            motif(art,'person',*p(-26,0),.61*scale)
            motif(art,'person',*p(28,0),.65*scale)
            line([(-41,14),(-9,34),(14,23),(41,11)],CORAL,10)
        elif name=='one-foot-hop':
            dot(-7,-40,16,TAN)
            line([(-6,-21),(-5,10),(-18,37),(-37,37)],TEAL,10)
            line([(-5,10),(19,15),(27,-1)],TEAL,10)
            line([(-30,54),(40,54)],INK,4)
            arrow(art,p(54,34),p(54,-21),CORAL,5)
        elif name=='shoe-print':
            art.ellipse((*p(-48,-25),*p(26,35)),BLUE,INK,4)
            box(13,-13,52,27,TEAL,9)
            for a in (-22,-2,19):
                line([(a,-11),(a,20)],WHITE,4)
        elif name=='swim-arm':
            line([(-47,8),(-17,-21),(21,-18),(51,13)],TAN,12)
        else:
            path=curve(points([(-26,-38),(-37,-6),(-42,23),(-17,42),
                               (10,63),(44,28),(43,0),(45,-30),(14,-15),(10,-35)]))
            art.polygon(path,CORAL,INK,4)
            dot(8,20,12,GOLD)
    elif name in {'bitten-piece','flat-paper','folded-paper','torn-paper','window-frame','umbrella','wedding-band',
                  'wheel-control','bicycle-shape','ice-blade','board-wheels','sled-runner','plane-shape',
                  'shovel','hole-ground','pill'}:
        if name=='bitten-piece':
            poly([(-53,24),(-45,-38),(37,-37),(28,-20),(43,-9),(23,4),(37,20),(27,39),(-43,41)],GOLD)
        elif name in {'flat-paper','folded-paper','torn-paper','window-frame'}:
            if name=='flat-paper':
                box(-53,-42,52,40,WHITE,5)
            elif name=='folded-paper':
                poly([(-52,-34),(22,-34),(53,-2),(53,41),(-52,41)],WHITE)
                poly([(21,-34),(53,-2),(21,-2)],BLUE)
                line([(0,-28),(0,36)],TEAL,3)
            elif name=='torn-paper':
                poly([(-57,-42),(-6,-42),(-16,-20),(-5,-2),(-23,17),(-10,42),(-57,42)],WHITE)
                poly([(14,-41),(55,-41),(55,42),(16,42),(3,17),(20,-2),(8,-20)],WHITE)
            else:
                box(-62,-44,61,47,'#c0dcd5',4)
                poly([(-40,-38),(3,-24),(3,37),(-42,46)],BLUE)
                line([(12,2),(57,2)],WHITE,5)
        elif name=='umbrella':
            canopy=curve(points([(-65,13),(-62,-52),(62,-52),(66,13)]))
            art.polygon(canopy,CORAL,INK,4)
            line([(0,-29),(0,49),(15,49)],INK,5)
        elif name=='wedding-band':
            for a in (-23,23):
                art.ellipse((*p(a-27,-28),*p(a+27,26)),None,GOLD,7)
        elif name in {'wheel-control','bicycle-shape','ice-blade','board-wheels','sled-runner'}:
            if name=='wheel-control':
                art.ellipse((*p(-41,-40),*p(41,40)),None,INK,7)
                for a,b in ((-33,-15),(33,-15),(0,31)):
                    line([(0,0),(a,b)],TEAL,7)
                dot(0,0,8,GOLD)
            elif name=='bicycle-shape':
                for a in (-40,40):
                    art.ellipse((*p(a-22,3),*p(a+22,47)),None,INK,5)
                line([(-40,24),(-9,-13),(40,24),(-40,24),(-1,23),(-9,-13)],TEAL,5)
            elif name=='ice-blade':
                box(-40,-28,43,1,BLUE,4)
                line([(-32,4),(-32,18),(43,18),(55,11)],INK,5)
                line([(-57,32),(59,32)],TEAL,4)
            elif name=='board-wheels':
                line([(-61,-12),(-46,-5),(46,-5),(60,-14)],TEAL,9)
                for a in (-33,33):
                    dot(a,12,11,INK)
            else:
                line([(-52,-11),(54,-11)],TAN,12)
                line([(-60,16),(55,16),(61,7)],TEAL,8)
        elif name=='plane-shape':
            poly([(-61,8),(-10,-4),(-28,-44),(0,-43),(23,-12),(54,-13),(66,0),
                  (41,18),(19,17),(-8,43),(-28,43),(-12,20),(-61,22)],WHITE)
        elif name=='shovel':
            line([(-44,-39),(24,14)],TAN,10)
            poly([(14,11),(41,1),(57,29),(44,45),(23,39)],BLUE)
        elif name=='hole-ground':
            art.ellipse((*p(-58,-28),*p(56,33)),TAN,INK,4)
            art.ellipse((*p(-39,-17),*p(39,24)),INK,INK,3)
        else:
            box(-49,-20,45,22,WHITE,19)
            box(-43,-18,-2,20,CORAL,15)
    elif not draw_primary_cue(art, name, x, y, scale) and not draw_phrase_cue(art, name, x, y, scale):
        motif(art,name,x,y,scale)
