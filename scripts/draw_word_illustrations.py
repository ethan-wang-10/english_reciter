"""Draw vocabulary illustrations with Pillow and audit a complete word bank."""

from __future__ import annotations

import argparse
import csv
from functools import partial
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from word_images import meaning_key
from wordbank_v2 import format_single_sense_chinese, normalize_english_key
import word_image_scenes as scenes


# A row assigns one authored scene to equivalent meanings. Unmatched meanings
# are reported rather than assigned a speculative illustration.
DRAWINGS = {
    scenes.fruit: {
        'apple': ('一个带叶子的红苹果', '苹果'),
        'banana': ('一根弯弯的黄香蕉', '香蕉'),
        'orange': ('一个带叶子的橙子', '橙子|橘子'),
        'lemon': ('一个椭圆形的黄柠檬', '柠檬'),
        'pear': ('一个上窄下宽的梨', '梨|梨子'),
        'grapes': ('一串紫色葡萄', '葡萄'),
        'strawberry': ('一颗有籽和绿叶的草莓', '草莓'),
        'watermelon': ('一块切开的西瓜', '西瓜'),
        'pineapple': ('一个带叶冠的菠萝', '菠萝|凤梨'),
        'cherry': ('两颗带梗的樱桃', '樱桃'),
    },
    scenes.food: {
        'bread': ('一个带烤痕的长面包', '面包'),
        'cake': ('一个有糖霜和蜡烛的蛋糕', '蛋糕'),
        'mushroom': ('一个有伞状菌盖和菌柄的蘑菇', '蘑菇|菌菇'),
        'pumpkin': ('一个带茎的圆南瓜', '南瓜'),
        'egg': ('一个完整的蛋', '蛋|鸡蛋'),
        'carrot': ('一根带叶子的胡萝卜', '胡萝卜'),
        'cheese': ('一块带圆孔的奶酪', '奶酪|干酪'),
    },
    scenes.desk_item: {
        'book': ('一本摊开的书', '书|书籍|书本'),
        'dictionary': ('一本带索引标签的词典', '词典|字典'),
        'clock': ('一个有指针的圆形时钟', '时钟|钟'),
        'watch': ('一块带表带的手表', '手表|腕表'),
        'backpack': ('一个有拉链和前袋的双肩包', '双肩背包|双肩包|背包'),
        'envelope': ('一个封好的信封', '信封'),
        'scissors': ('一把打开的剪刀', '剪刀'),
        'key': ('一把有齿的钥匙', '钥匙'),
        'ladder': ('一架木梯', '梯子|梯'),
        'pencil': ('一支削尖的铅笔', '铅笔'),
        'hourglass': ('上面的沙子流入下面的玻璃容器', '沙漏'),
        'compass': ('一个有双色指针的指南针', '指南针|罗盘'),
        'candle': ('一根正在燃烧的蜡烛', '蜡烛'),
        'lantern': ('一个悬挂的红灯笼', '灯笼'),
        'guitar': ('一把带琴弦和音孔的吉他', '吉他'),
    },
    scenes.landscape: {
        'mountain': ('一座带雪峰的高山', '山|山岳|高山'),
        'hill': ('一座圆缓的小山', '小山|山丘|丘陵'),
        'river': ('河水蜿蜒流过两岸的平地', '河|河流|江河|江'),
        'waterfall': ('水从高处落下，落水处有白色水花', '瀑布'),
        'volcano': ('熔岩沿山口向下流动', '火山'),
        'bridge': ('一座拱桥连通两侧河岸', '桥|桥梁'),
        'riverbank': ('箭头指向河水和陆地相接的位置', '河岸|河堤'),
        'island': ('水面围着一小块陆地', '岛|岛屿|小岛'),
        'desert': ('太阳下是一道道沙丘', '沙漠'),
        'cactus': ('盆中有一株带刺的仙人掌', '仙人掌'),
        'rainbow': ('云层上方有彩色的拱形光带', '彩虹|虹'),
        'cloud': ('天空中飘着云朵', '云|云朵|云层|多云的'),
        'fog': ('白雾遮住了部分山谷', '雾|薄雾|浓雾|雾气|有雾的'),
        'thunder': ('乌云放出闪电，旁边有两道雷声的波纹', '雷声|打雷'),
        'sunrise': ('太阳从地平线上方升起', '日出'),
        'sunset': ('太阳落向地平线', '日落|落日'),
        'sun': ('太阳从中心向四周放出光线', '太阳'),
        'moon': ('夜空中挂着一轮新月', '月亮|月球|月'),
        'planet': ('星空里有一颗带环的行星', '行星'),
        'eclipse': ('明亮圆盘的中心被另一圆盘遮住', '日食|日食或月食|食'),
    },
    scenes.vehicle: {
        'bicycle': ('一辆有车架和脚踏的自行车', '自行车|单车'),
        'car': ('一辆红色小汽车', '小汽车|汽车|轿车'),
        'bus': ('一辆有成排窗户的公共汽车', '公共汽车|公交车|巴士'),
        'truck': ('一辆有货箱和驾驶室的卡车', '卡车|货车|载货汽车'),
        'ambulance': ('一辆带医疗标志和警灯的救护车', '救护车'),
        'boat': ('一艘在水面上航行的帆船', '船|小船|帆船|舟'),
        'airplane': ('一架从云上飞过的飞机', '飞机|航空器'),
        'rocket': ('一枚向上飞并喷出火焰的火箭', '火箭'),
    },
    scenes.building: {
        'bank': ('有柱子的建筑，正面有硬币标志', '银行'),
        'museum': ('展馆正面有展品标志', '博物馆'),
        'library': ('图书馆的正面有一本打开的书的标志', '图书馆'),
        'house': ('一栋有门窗和屋顶的房屋', '房屋|房子|住宅'),
        'hospital': ('建筑门口有红色医疗标志', '医院'),
        'school': ('有成排窗户和钟楼的学校', '学校'),
    },
    scenes.animal: {
        'bee': ('一只带黄黑条纹和透明翅膀的蜜蜂', '蜜蜂|蜂'),
        'butterfly': ('一只展开两对彩色翅膀的蝴蝶', '蝴蝶'),
        'turtle': ('一只带硬壳和四只脚的龟', '龟|乌龟|陆龟'),
        'sea-turtle': ('一只在水中的海龟', '海龟'),
        'fish': ('一条在水里游的鱼', '鱼|鱼类'),
        'goldfish': ('一条在水里的橙色金鱼', '金鱼'),
        'cat': ('一只长胡须和尖耳朵的猫', '猫|小猫'),
        'rabbit': ('一只长耳朵的兔子', '兔|兔子|小兔'),
        'bear': ('一只圆耳朵的棕熊', '熊|棕熊'),
        'dog': ('一只有垂耳的小狗', '狗|犬|小狗'),
    },
    scenes.symbols: {
        'circle': ('一个圆形图案', '圆|圆圈|圆形|圆形的'),
        'triangle': ('一个有三个角的图形', '三角形|三角形的'),
        'square': ('一个四边等长的正方形', '正方形|正方形的'),
        'rectangle': ('一个长方形', '长方形|矩形|矩形的'),
        'oval': ('一个扁圆的椭圆形', '椭圆|椭圆形|椭圆形的'),
        'diamond': ('一个斜放的菱形', '菱形|菱形的'),
        'hexagon': ('一个有六条边的图形', '六边形|六角形'),
        'star': ('夜空中有一颗突出的星星', '星星|星辰|恒星'),
        'up': ('一支朝上的箭头', '向上|朝上|向上的|往上'),
        'down': ('一支朝下的箭头', '向下|朝下|向下的|往下'),
        'left': ('一支朝左的箭头', '向左|左边|左侧'),
        'right': ('一支朝右的箭头', '向右|右边|右侧'),
        'increase': ('折线从低处不断升高', '增加|增长|上升|上涨|升高|增多|增大|上扬|上涨的|增长的'),
        'decrease': ('折线总体从高处向低处走', '减少|下降|下跌|降低|衰减|下滑|递减|减少的'),
        'oscillate': ('折线反复升降', '波动|起伏|上下波动|振荡'),
        'stable': ('折线在接近同一高度小幅变化', '稳定的|平稳的|稳定地|平稳地|不变的'),
        'peak': ('折线的最高点被圈出', '峰值|最高点|顶点|达到顶峰'),
        'equal': ('两边载重相同，秤杆保持水平', '相等|相等的|相同的|等量|平衡|平衡的|均衡'),
        'unbalanced': ('一边多放了一个重物，秤杆倾斜', '不平衡|不平衡的|失衡|不等的|不均衡'),
        'big': ('两个圆里较大的一个被标亮', '大的|巨大的|庞大的|硕大的|非常大的'),
        'small': ('两个圆里较小的一个被标亮', '小的|很小的|较小的|微小的|极小的|细小的'),
        'long': ('两根条形物里较长的一根被标亮', '长的|较长的'),
        'short': ('两根条形物里较短的一根被标亮', '短的|较短的'),
        'wide': ('两个开口里较宽的一个被标亮', '宽的|宽阔的|宽广的'),
        'narrow': ('两个开口里较窄的一个被标亮', '窄的|狭窄的|狭小的'),
        'thick': ('两块板中比较厚的一块被标亮', '厚的|厚实的|较厚的'),
        'thin': ('两块板中比较薄的一块被标亮', '薄的|较薄的'),
        'inside': ('一个圆点位于方框里面', '里面|内部|在里面|在内部|内侧|内部的|在…里面|在…内部'),
        'outside': ('一个圆点位于方框外面', '外面|外部|在外面|外部的|在…外面|在…外部'),
        'above': ('一个圆点位于方框上方', '在上方|在…上方|在…之上|在…上面|上方|上面的'),
        'below': ('一个圆点位于方框下方', '在下方|在…下方|在…下面|在…之下|下方|下边'),
        'center': ('圆点正好位于方框中央', '中央|中心|中间|正中间|中心的|中央的'),
        'between': ('一个圆点位于两个方块之间', '在…之间|在两者之间|居中'),
        'separate': ('箭头把两个方块分别指向两边', '分开|分离|使分离|拆开|隔开|分隔|分开的'),
        'connect': ('一条线连接两个方块', '连接|连结|把…连接起来|相连|使相连|连接的'),
        'open': ('一扇门向外打开', '打开|敞开|敞开的|开着的'),
        'closed': ('一扇关着的门', '关闭|关上|关闭的|关着的'),
        'full': ('玻璃杯几乎装满了水', '满的|装满的|满满的'),
        'empty': ('玻璃杯里面没有水', '空的|空着的'),
        'half': ('玻璃杯里装了一半的水', '一半|半数|半'),
        'hot': ('温度计读数高，周围有热气', '热的|炎热的|高温的'),
        'cold': ('温度计读数低，周围有雪花', '冷的|寒冷的|冰冷的|严寒的'),
        'melt': ('冰块变成一滩水', '融化|熔化|使融化|使熔化|化冻'),
        'freeze': ('水凝结成一块冰', '冻结|结冰|冻住|使冻结'),
        'spill': ('水从倾斜的杯子里流到桌面', '洒出|洒出物|泼出|溢出'),
    },
    scenes.relationship: {
        'parallel': ('两条斜线始终保持同样的间距', '平行|平行的'),
        'perpendicular': ('两条线交出一个直角', '垂直|垂直的|成直角的'),
        'intersect': ('两条线相交，交点被标出', '相交|交叉|交汇|交叉的'),
        'overlap': ('两个圆交叠的区域颜色更深', '重叠|交叠|重合|重叠的'),
        'symmetry': ('两侧的形状关于中轴线互为镜像', '对称|对称的|对称性'),
        'bend': ('直线的一段弯成了圆角', '弯曲|使弯曲|弯曲的|弯折'),
        'slant': ('一条斜线相对水平线逐渐升高', '倾斜|斜的|倾斜的|倾斜地'),
        'near': ('两个圆挨得很近', '近的|附近的|接近|靠近|在…附近|在附近'),
        'far': ('两个圆相隔很远', '远的|遥远的|遥远地|在远处'),
        'distance': ('两个圆之间的距离由箭头标明', '距离|间距'),
        'apart': ('两个圆向左右分开', '分离地|分隔开|相距'),
        'follow': ('三个圆朝同一方向排队，后面的跟着前面的', '跟随|跟着|尾随|跟踪'),
        'together': ('三个圆聚在同一处', '一起|共同|在一起|聚集|集合'),
        'collide': ('两个圆相向移动，碰撞处闪出星形', '碰撞|相撞|撞击|撞'),
        'expand': ('圆点从小变大', '扩大|扩张|膨胀|扩展|扩充|扩大的'),
        'shrink': ('圆点从大变小', '收缩|缩小|缩减|萎缩|使变小'),
        'scatter': ('一组圆点由密集变得疏散', '散开|分散|撒开|驱散|散布|散落'),
        'collect': ('几个分散的圆点被收集到一起', '收集|搜集|汇集|汇聚|收拢|汇合'),
        'rotate': ('指针围绕中间的方块旋转', '旋转|转动|转圈|回转|使旋转'),
        'repeat': ('三个圆点旁的环形箭头表示再次重复', '重复|反复|再做一次|重复地'),
        'reverse': ('两支箭头指向相反的方向', '逆转|反转|相反的|相反'),
        'choice': ('三个备选方块中间的一项被勾选', '选择|选取|挑选|选定|抉择|选项|选择权'),
        'allow': ('圆牌里有一个允许通行的绿色勾号', '允许|许可|准许|容许|获准'),
        'ban': ('圆牌里有禁止通行的红色斜杠', '禁止|禁令|禁用|严禁|禁制|禁止的'),
        'equal-sign': ('两个一样大的圆之间有等号', '等于|等同|等同于|一样'),
        'different': ('圆和方形有明显的形状差异', '不同|不同的|有区别的|不一样的'),
        'some': ('五个圆点里只有两个被选中', '一些|部分|某些|若干|一些的'),
        'none': ('圆点都未被选中，整排被划掉', '没有|无一|没有一个|一个也没有'),
        'more': ('数量较多的一组圆点被标亮', '更多的|较多的|更多|较多'),
        'less': ('数量较少的一组圆点被标亮', '较少的|较少地|更少的|更少|较少'),
        'start': ('三角形播放键代表开始', '开始|开端|启动|起始|起头|开始的'),
        'stop': ('方形停止键表示停止', '停止|终止|停止的|停住|中止'),
        'pause': ('双竖线按键表示暂停', '暂停|停顿|暂时停止|停歇'),
        'continue': ('播放键代表继续进行', '继续|续行|继续进行'),
        'finish': ('格纹终点旗标记了结束的位置', '终点|完成|结束|终结|完毕|完结'),
        'success': ('终点旗上画着一个勾，表示事情达成', '成功|成功的|成功地|成就|奏效|达成|实现'),
        'urgent': ('醒目的感叹号表示要马上引起注意', '紧急的|紧迫的|急迫的|紧急|紧急地|急切地'),
        'goal': ('一支箭头指向带星星的目标旗', '目标|目标的|目的|标的'),
        'crack': ('木板上出现一条明显的裂缝', '裂缝|裂纹|裂痕|缝隙|裂口|破裂'),
        'break': ('木板沿着裂口向两边分开', '打破|弄坏|打碎|碎裂|折断|使破裂|击碎'),
        'repair': ('裂开的木板被一块补片重新固定', '修理|修补|维修|修复|修缮|补缀|修补的'),
        'join': ('两块材料在中间接合', '接合|接合处|结合|拼接|粘合'),
        'cut': ('剪刀把一根绳子剪成两半', '剪断|切断|剪开|剪切|切开'),
        'tie': ('两股绳子在中间系成一个结', '系上|捆扎|绑上|绑|打结|绳结'),
        'untie': ('结被松开，绳子的两端分离', '解开|松开|解开结|松绑'),
        'wrap': ('盒子外包着纸，缠有交叉的丝带', '包装|包裹|包起来|包扎|包住'),
        'sharp': ('物体尖细的末端被圆点标出', '尖的|尖锐的|锋利的|尖利的'),
        'dull': ('圆点指向一个钝的末端', '钝的|不锋利的'),
    },
    scenes.people_action: {
        'whisper': ('一个人轻轻说话，另一个人对着他听', '低语|低语声|耳语|悄悄话|小声说|私语'),
        'agree': ('交谈的两个人之间画着一个表示同意的勾', '同意|赞成|认同|赞同|同意的|达成一致'),
        'share': ('两个人分着拿一件东西', '分享|共享|分担|分摊'),
        'give': ('左边的人把一个盒子递给右边的人', '给|给予|递给|赠送|给与'),
        'cooperate': ('两个人各拿一块拼图，把它们接起来', '合作|协作|协同|协力|配合|合作的'),
        'help': ('两个人一起把一个盒子往上托', '帮助|协助|援助|帮忙|援助的'),
        'yawn': ('一个人张大嘴，抬手遮住嘴', '打哈欠|哈欠'),
        'laugh': ('一个人张开嘴笑，嘴边有表示笑声的线条', '笑|笑声|大笑|发笑'),
        'sad': ('一个人皱着嘴，脸颊挂着眼泪', '悲伤的|难过的|伤心的|哀伤的|悲哀的|伤心|哭泣|哭'),
        'angry': ('一个人皱眉张嘴，旁边有锯齿状的线条', '生气的|愤怒的|恼火的|发怒|愤怒|生气|激怒|使愤怒|使生气'),
        'scared': ('一个人表情紧张，看着边上的锯齿形线条', '害怕的|恐惧的|受惊的|惊恐的|担惊受怕的|畏惧|害怕'),
        'happy': ('一个人露出笑容，旁边有几颗小星星', '高兴的|快乐的|开心的|喜悦的|幸福的|高兴|快乐|开心|微笑|笑容'),
        'surprised': ('一个人惊讶得张开嘴，嘴边有突然散开的线条', '惊讶的|惊奇的|吃惊的|惊讶|惊奇|吃惊'),
        'think': ('一个人专心思考，头上浮出一个想法', '想|思考|思索|深思|考虑|思考的|沉思|仔细考虑'),
        'listen': ('一个人面向传来的声波', '听|听取|听着|倾听|聆听'),
    },
}

COLORS = {
    '#d66555': '红|红色|红色的|红的',
    '#5d9abb': '蓝|蓝色|蓝色的|蓝的',
    '#6a9f68': '绿|绿色|绿色的|绿的',
    '#edc04f': '黄|黄色|黄色的|黄的',
    '#e99346': '橙色|橙色的|橘黄色|橘黄色的',
    '#d98caa': '粉色|粉红色|粉红色的|粉色的',
    '#8c71a7': '紫|紫色|紫色的|紫的',
    '#825d47': '棕色|棕色的|褐色|褐色的',
    '#8b9293': '灰色|灰色的|灰白色的',
    '#242e38': '黑|黑色|黑色的|黑的',
    '#fffdf4': '白|白色|白色的|白的',
    '#6caea7': '青绿色|蓝绿色|蓝绿色的',
}


def drawing_catalog():
    rows = {}

    def register(drawer, description, meanings):
        for meaning in meanings.split('|'):
            key = meaning_key(meaning)
            if key in rows:
                raise ValueError(f'Duplicate scene for {meaning!r}')
            rows[key] = (drawer, description)

    for draw, family in DRAWINGS.items():
        for style, (description, meanings) in family.items():
            register(partial(draw, style), description, meanings)
    register(scenes.disagreement, '两个人指着同一张纸，激烈地争辩。', '争论|争辩|争执|争吵|吵架|激烈的争吵')
    register(scenes.evidence, '讲解者把两条证据画在白板上，支持上面列出的一项主张。', '论点|论证|立论')
    register(scenes.umbrella, '雨中撑开了一把黄色的伞。', '雨伞|伞')
    for color, meanings in COLORS.items():
        register(partial(scenes.swatch, color), f'{meanings.split("|")[0]}色样。', meanings)
    numbers = '零 一 二 三 四 五 六 七 八 九 十 十一 十二 十三 十四 十五 十六 十七 十八 十九 二十'.split()
    for number, zh in enumerate(numbers):
        aliases = f'{zh}|{number}'
        if number == 1:
            aliases += '|一个|一（个）'
        if number == 12:
            aliases += '|一打'
        register(partial(scenes.count_objects, number), f'方框中有 {number} 个圆点。', aliases)
    return rows


def load_inventory(bank):
    csv_path = bank / 'words.csv'
    v2_path = bank / 'words_v2.json'
    with csv_path.open(encoding='utf-8-sig', newline='') as stream:
        words = {
            normalize_english_key(row['english']): (row.get('level', ''), [{
                'display': str(row.get('chinese') or '').strip(),
                'meaning': str(row.get('chinese') or '').strip(),
                'example': row.get('example1_cn') or '',
            }])
            for row in csv.DictReader(stream) if normalize_english_key(row.get('english', ''))
        }
    for row in json.loads(v2_path.read_text(encoding='utf-8')):
        english = normalize_english_key(row.get('english', ''))
        if not english:
            continue
        senses = [
            {'display': format_single_sense_chinese(sense), 'meaning': sense['definition_zh'],
             'example': sense.get('example_cn', '')}
            for sense in (row.get('senses') or []) if isinstance(sense, dict) and format_single_sense_chinese(sense)
        ]
        if not senses:
            chinese = str(row.get('chinese_summary') or row.get('chinese') or '').strip()
            senses = [{'display': chinese, 'meaning': chinese, 'example': ''}]
        words[english] = str(row.get('level', '')).strip(), senses
    return words


def match_drawing(catalog, meaning):
    key = meaning_key(meaning)
    if key in catalog:
        return catalog[key]
    parts = [part.strip() for part in re.split(r'[;,、]', key) if part.strip()]
    if len(parts) > 1 and parts[0] in catalog:
        first = catalog[parts[0]]
        if all(catalog.get(part) == first for part in parts[1:]):
            return first
    return None


def save_drawing(drawer, assets):
    with BytesIO() as stream:
        drawer().save(stream, format='WEBP', quality=80, method=6)
        image = stream.getvalue()
    with Image.open(BytesIO(image)) as check:
        if check.format != 'WEBP' or check.size != (scenes.W, scenes.H):
            raise ValueError('Unexpected illustration format')
        check.verify()
    name = hashlib.sha256(image).hexdigest()[:24] + '.webp'
    (assets / name).write_bytes(image)
    return name


def build(bank, output):
    definitions = drawing_catalog()
    source_files = ('words.csv', 'words_v2.json')
    source_digests = {name: hashlib.sha256((bank / name).read_bytes()).hexdigest() for name in source_files}
    inventory = load_inventory(bank)
    if not inventory:
        raise ValueError('The source word bank is empty')
    if any(hashlib.sha256((bank / name).read_bytes()).hexdigest() != checksum
           for name, checksum in source_digests.items()):
        raise ValueError('The source word bank changed during the read')
    assets = output / 'assets'
    assets.mkdir(parents=True, exist_ok=True)
    rendered = {}
    index = {}
    needs_art = []
    total_senses = 0
    covered_senses = 0
    full_words = 0
    for english, (level, senses) in sorted(inventory.items()):
        complete = True
        for sense in senses:
            total_senses += 1
            match = match_drawing(definitions, sense['meaning'])
            if match is None:
                complete = False
                needs_art.append({'english': english, 'level': level, **sense})
                continue
            drawer, alt = match
            if drawer not in rendered:
                rendered[drawer] = save_drawing(drawer, assets)
            index.setdefault(english, {})[meaning_key(sense['display'])] = {'file': rendered[drawer], 'alt': alt}
            covered_senses += 1
        full_words += complete
    (assets / 'catalog.json').write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (output / 'missing.jsonl').write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in needs_art),
                                         encoding='utf-8')
    missing_words = sorted(set(inventory) - index.keys())
    (output / 'missing-words.txt').write_text(''.join(f'{word}\n' for word in missing_words), encoding='utf-8')
    report = {
        'source_sha256': source_digests,
        'words': len(inventory),
        'fully_illustrated_words': full_words,
        'words_with_an_illustration': len(index),
        'missing_words': len(missing_words),
        'senses': total_senses,
        'illustrated_senses': covered_senses,
        'missing_senses': len(needs_art),
        'image_files': len(set(rendered.values())),
        'ready_to_publish': not missing_words,
    }
    (output / 'coverage.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bank', type=Path, required=True, help='Directory containing public words.csv and words_v2.json.')
    parser.add_argument('--output', type=Path, required=True, help='Output folder for WebP assets and coverage reports.')
    parser.add_argument('--require-complete', action='store_true', help='Require at least one matching drawing for every word.')
    args = parser.parse_args()
    report = build(args.bank, args.output)
    print(json.dumps(report, ensure_ascii=False))
    return int(args.require_complete and not report['ready_to_publish'])


if __name__ == '__main__':
    raise SystemExit(main())
