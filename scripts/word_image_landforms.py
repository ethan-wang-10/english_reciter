"""Draw the shape and context of landforms, rocks, and bodies of water."""

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, WHITE, arrow, cloud, curve, scenery


LAND_SCENES = {
    'archipelago': ('俯视图中有多座彼此靠近的小岛', '群岛|群岛的|列岛|多岛群'),
    'peninsula': ('一片陆地向海中伸出，三侧被水围住', '半岛|半岛的|半岛状的'),
    'bay': ('弯曲的海岸把一片水域围住一部分', '海湾|小海湾|湾|海湾的'),
    'strait': ('两片陆地之间的狭窄水道连通两侧海域', '海峡|海峡，困境|海峡；困境'),
    'coast': ('海浪涌向陆地与海水相接的岸线', '海岸|海岸的|海岸线|海边|沿海地区|沿海的'),
    'lake': ('一片湖水被四周的陆地围绕', '湖|湖水|湖泊|湖的|湖泊的'),
    'mainland': ('一大片连续陆地的旁边有一座离岸的小岛', '大陆|大陆块|大陆的|大陆本土|本土（与岛屿相对）'),
    'canyon': ('河水流过两边陡直的岩壁之间', '峡谷|沟壑，峡谷|大峡谷|深峡谷|沟壑|深沟'),
    'valley': ('两侧山坡向下汇成一道绿色的山谷', '山谷|河谷|谷地|低谷地带'),
    'cliff': ('箭头指向高而陡直的岩壁边缘', '悬崖|悬崖边|崖壁|陡崖|绝壁|陡直的悬崖'),
    'summit': ('箭头指向山的最高处', '山顶|山峰|顶峰|峰顶|山峰顶端'),
    'hillside': ('箭头指向山从顶端到地面的斜坡', '山坡|山腹|山腰|山坡地带'),
    'ridge': ('山地上方的一条连续高脊用红线标出', '山脊|岭脊|山脊线|脊状山峰'),
    'highland': ('较高的大块平坦地面高于附近的低地', '高原|高地|高地地区|高原地区'),
    'plain': ('大块平坦的土地一直延伸到地平线', '平原|平坦的平原|大平地|平原地区'),
    'grassland': ('地平线前是一望无际的草地', '草原|大草原|草地原野|原野|开阔的草地'),
    'savannah': ('一棵平顶树立在开阔的热带草地上', '热带草原|热带稀树草原|稀树草原'),
    'dune': ('沙地上有风吹成的细长沙丘', '沙丘|沙山|沙丘的'),
    'stream': ('林地间穿过一条蜿蜒的小溪', '溪流|小溪|溪|溪水|小河沟'),
    'current': ('河里的箭头标出水流方向', '水流|河水流动|流动的水|水流方向'),
    'marsh': ('浅水间冒出密集的芦苇和水草', '沼泽|沼泽般的|湿地|沼泽地|泥沼'),
    'reservoir': ('水坝后方的水库蓄着一大片水', '水库|蓄水库|蓄水池|水坝|拦水坝|大坝'),
    'greenhouse': ('透明顶棚下有成排的蔬菜幼苗', '温室|玻璃温室|植物温室|暖房'),
    'cave': ('山壁下方有一个通向里面的黑色洞口', '洞穴|大洞穴|山洞|洞窟|岩洞'),
    'burrow': ('地面以下有一条窄洞通到藏身处', '地洞|兽穴|洞穴通道|挖洞|掘洞'),
    'glacier': ('厚冰沿高山之间的坡谷向下伸展', '冰川|冰河|冰川的|冰川的，冰冷的|山地冰川'),
    'iceberg': ('水面上可见小冰峰，水下还有更大一截', '冰山|海中冰山'),
    'crater': ('山口下面轮廓凹进去，形成一个火山口', '火山口|火山口的'),
    'magma': ('地面以下的红色岩浆通过通道接近山口', '岩浆|地下熔岩'),
    'lava': ('红色的熔岩从火山口流向地面', '熔岩|火山熔岩|熔岩流'),
    'earthquake': ('地裂缝的两侧是有摆动线的房屋', '地震|地震的|地面震动|震波'),
    'flood': ('房屋的下半部分被上涨的水淹没', '洪水|洪灾|水灾|泛滥成灾|被洪水淹没'),
    'soil': ('土壤剖面里可以看见扎入泥土的根和小石粒', '土壤|泥土|松土|表土|土质'),
    'stratum': ('陡壁剖面里有一层层形成的岩石和泥沙', '地层|岩层|沉积层|岩石层'),
    'crust': ('地球剖面外侧的薄层用箭头指出', '地壳|地壳；面包皮|地球外壳'),
    'granite': ('花岗岩样本散布着浅色、粉色和黑色矿粒', '花岗岩|花岗石'),
    'limestone': ('浅灰色石灰岩岩层上有细密的纹理', '石灰岩|石灰石'),
    'conglomerate': ('岩石中嵌着磨圆的多色砾石', '砾岩|圆砾岩'),
    'rock': ('地面上有几块带棱角的岩石', '岩石|石块|多岩石的|崎岖多石的'),
    'pebble': ('光滑的鹅卵石在浅水边露出圆边', '鹅卵石|卵石|圆石|圆滑的小石头'),
    'gravel': ('几堆细碎石子铺成一小段路面', '砾石|砂砾|碎石子|碎石路'),
    'sand': ('一小堆沙由细小的浅黄色颗粒组成', '沙子|沙粒|砂子|沙质的|多沙的'),
    'gem': ('光线照见宝石切出的几个平面', '宝石|珠宝用宝石'),
    'sapphire': ('一颗带明暗切面的蓝色宝石', '蓝宝石'),
    'pearl': ('打开的贝壳里有一颗圆润的珍珠', '珍珠|天然珍珠'),
    'ore': ('深色岩石中露出斑点状的矿物颗粒', '矿石|矿物|矿物质|原矿'),
}


def landform(kind):
    art = scenery('#e4eef0', '#d5e4da', '#c0d4cd')

    def rock_shape(x,y,size,color):
        points=[(-.86,.35),(-.68,-.35),(-.19,-.74),(.46,-.57),(.83,.11),(.72,.6),(-.49,.72)]
        art.polygon([(x+dx*size,y+dy*size) for dx,dy in points],color,INK,4)
        art.line([(x-.66*size,y-.35*size),(x+.05*size,y+.05*size),(x+.46*size,y-.57*size)],'#abbebe',3)

    def mountain(x,y,width,height,fill=TEAL):
        art.polygon([(x-width,y),(x-width*.46,y-height*.56),(x,y-height),
                     (x+width*.51,y-height*.57),(x+width,y)],fill,INK,4)

    def blue_panel(bounds=(56,62,425,299)):
        art.rect(bounds,'#92bfca',INK,4,radius=12)

    if kind in {'bay','strait','peninsula','archipelago','mainland','lake','coast'}:
        blue_panel()
        if kind=='peninsula':
            shoreline=curve([(66,195),(92,185),(99,180),(128,182),
                              (165,186),(192,194),(246,174),(303,143),(317,161),(321,185),
                              (328,222),(279,243),(213,230),(165,220),(115,215),(66,244)])
            land=[(66,73),(198,73),(178,113),(102,132),*shoreline,(66,288)]
        elif kind=='bay':
            shore=curve([(415,161),(368,165),(352,98),(249,109),
                          (190,113),(176,177),(203,220),(236,269),(337,263),(415,217)])
            land=[(65,75),(415,75),*shore,(415,288),(65,288)]
        elif kind=='strait':
            upper=curve([(66,173),(153,105),(275,119),(414,159)])
            lower=curve([(65,258),(156,180),(292,191),(414,236)])
            art.polygon([(66,73),(414,73),*reversed(upper)],GREEN,INK,4)
            land=[*lower,(414,287),(64,287)]
            arrow(art,(148,216),(341,199),WHITE,6)
        elif kind in {'archipelago','lake'}:
            land=[(68,72),(412,72),(412,289),(68,289)] if kind=='lake' else []
        else:
            edge=curve([(251,72),(277,101),(227,126),(265,153),
                         (302,185),(226,221),(274,289)])
            land=[(66,72),*edge,(66,289)]
        if land:
            art.polygon(land,GREEN,INK,4)
        if kind=='lake':
            lake=curve([(139,166),(133,108),(291,106),(310,143),
                       (365,169),(353,234),(289,249),(222,263),(143,229),(139,166)])
            art.polygon(lake,BLUE,INK,4)
        elif kind in {'archipelago','mainland'}:
            islands=[(351,158,34)] if kind=='mainland' else [(133,122,31),(221,153,38),(317,136,25),
                                                            (174,219,36),(286,218,43),(370,237,19)]
            for x,y,w in islands:
                art.polygon([(x-w,y),(x-w*.42,y-w*.52),(x+w*.22,y-w*.43),(x+w,y+w*.07),
                             (x+w*.58,y+w*.56),(x-w*.41,y+w*.52)],GREEN,INK,3)
        elif kind=='coast':
            for x,y in ((295,109),(323,158),(301,217),(330,252)):
                art.line(curve([(x,y),(x+12,y-7),(x+21,y+7),(x+33,y)]),WHITE,4)
    elif kind in {'canyon','valley','cliff','summit','hillside','ridge','highland','plain','grassland','savannah','dune'}:
        if kind=='canyon':
            for side in (-1,1):
                art.polygon([(240+side*37,245),(240+side*59,136),(240+side*117,97),
                             (240+side*198,105),(240+side*198,275)],TAN,INK,4)
                art.line([(240+side*48,194),(240+side*137,147),(240+side*194,160)],CORAL,5)
            art.line(curve([(242,289),(193,257),(291,242),(245,146)]),BLUE,17)
        elif kind in {'valley','summit','hillside','ridge','highland','cliff'}:
            if kind in {'highland','cliff'}:
                art.polygon([(55,283),(55,234),(138,229),(174,94),(362,94),(420,274)],TAN,INK,4)
                art.line([(174,96),(227,112),(362,94)],GREEN,11)
                target = (164,121) if kind=='cliff' else (253,97)
                arrow(art,(91,72),target,CORAL,7)
            else:
                mountain(153,278,138,138,GREEN)
                mountain(324,278,134,177,TEAL)
                if kind=='summit':
                    arrow(art,(380,52),(331,95),CORAL,7)
                elif kind=='hillside':
                    arrow(art,(440,157),(382,181),CORAL,7)
                elif kind=='ridge':
                    art.line([(217,235),(249,183),(324,103),(393,179)],CORAL,7)
                else:
                    art.line(curve([(235,250),(269,258),(197,271),(257,303)]),BLUE,12)
        elif kind=='dune':
            for x,y,w,h in ((165,221,130,97),(314,244,150,120),(223,287,179,91)):
                bend=curve([(x-w,y),(x-w*.35,y-h*.04),(x-w*.04,y-h),(x+w*.44,y-h*.47),
                            (x+w*.64,y-h*.31),(x+w*.86,y-h*.13),(x+w,y)])
                art.polygon([*bend,(x+w,y+34),(x-w,y+34)],GOLD,INK,3)
        else:
            art.polygon([(44,175),(436,175),(468,296),(12,296)],GREEN,INK,4)
            art.line([(50,174),(430,174)],TEAL,5)
            if kind in {'grassland','savannah'}:
                for x,y in ((83,229),(164,267),(340,251),(393,204),(284,278),(236,207)):
                    art.line([(x-9,y-12),(x,y),(x+9,y-15)],TEAL,4)
                if kind=='savannah':
                    art.line([(239,222),(239,129),(218,109)],TAN,13)
                    art.ellipse((154,88,327,133),TEAL,INK,4)
            else:
                cloud(art,234,125,.77)
    elif kind in {'stream','current','marsh','reservoir','greenhouse','cave','burrow'}:
        if kind in {'stream','current','marsh','reservoir'}:
            art.ellipse((54,123,431,283),'#95c3cd',INK,4)
            if kind=='stream':
                art.rect((49,89,431,292),GREEN,INK,4,radius=18)
                art.line(curve([(82,147),(278,115),(243,268),(400,231)]),BLUE,31)
                for x,y in ((103,246),(189,148),(365,111)):
                    motif(art,'tree',x,y,.69)
            elif kind=='current':
                for a,b in (((98,176),(212,184)),((181,212),(289,211)),((265,175),(376,180))):
                    arrow(art,a,b,WHITE,7)
            elif kind=='marsh':
                for x,y in ((107,245),(186,177),(242,255),(333,216),(387,257)):
                    art.line([(x-14,y-36),(x,y),(x+12,y-39)],TEAL,6)
                    art.ellipse((x+6,y-50,x+17,y-30),TAN,INK,2)
            else:
                art.polygon([(105,207),(371,200),(355,268),(122,272)],'#a1abac',INK,4)
                for x in (152,209,263,323):
                    art.line([(x,208),(x-9,265)],INK,3)
        elif kind=='greenhouse':
            art.polygon([(78,277),(78,145),(240,60),(401,145),(401,277)],'#bbdad8',INK,4)
            for x in (130,239,348):
                motif(art,'plant',x,202,.97)
            for x in (132,240,346):
                art.line([(x,125 if x!=240 else 63),(x,273)],TEAL,5)
            art.line([(80,146),(399,146)],TEAL,4)
        elif kind=='cave':
            mountain(240,285,175,214,TAN)
            opening=curve([(148,285),(148,106),(333,106),(333,285)])
            art.polygon(opening,INK,INK,4)
        else:
            art.rect((61,132,420,290),TAN,INK,4,radius=8)
            art.line([(61,132),(420,132)],GREEN,11)
            burrow=curve([(147,131),(176,199),(203,218),(312,233)])
            art.line(burrow,INK,29)
            art.ellipse((270,199,356,265),INK,INK,4)
    elif kind in {'glacier','iceberg','crater','magma','lava','earthquake','flood'}:
        if kind in {'glacier','iceberg'}:
            if kind=='glacier':
                mountain(158,275,132,202,TEAL)
                mountain(305,272,123,163,BLUE)
                art.polygon([(215,113),(237,125),(259,165),(242,197),(270,233),
                             (303,283),(180,284),(188,222),(212,184),(193,151)], '#c9e5e8',INK,4)
                for x,y in ((218,154),(224,208),(216,245)):
                    art.line([(x-11,y),(x+26,y+11)],BLUE,5)
            else:
                blue_panel()
                art.rect((60,66,421,177),'#e8f0e7',INK,3,radius=10)
                art.polygon([(172,177),(205,105),(233,128),(268,82),(316,177),(290,247),
                             (239,273),(179,250),(150,215)],'#c7e0e5',INK,4)
                art.line([(60,177),(422,177)],BLUE,6)
        elif kind in {'crater','magma','lava'}:
            art.polygon([(89,283),(193,112),(212,101),(250,110),(275,102),(395,283)],TAN,INK,4)
            art.ellipse((190,100,278,142),'#765d52',INK,3)
            if kind=='crater':
                arrow(art,(337,73),(270,109),CORAL,7)
            elif kind=='magma':
                art.ellipse((168,222,308,280),CORAL,INK,4)
                art.line([(240,242),(232,155),(248,127)],CORAL,19)
            else:
                art.line(curve([(245,127),(277,185),(287,145),(297,204),
                                (309,254),(337,255),(352,271)]),CORAL,14)
        else:
            for x in (141,329):
                art.rect((x-56,165,x+56,257),TAN,INK,4,radius=5)
                art.polygon([(x-67,164),(x,107),(x+67,165)],CORAL,INK,4)
                art.rect((x-13,209,x+13,255),TEAL,INK,3,radius=2)
            if kind=='flood':
                art.rect((51,229,429,294),BLUE,INK,3,radius=6)
                for x in (101,202,306):
                    art.line(curve([(x,255),(x+17,240),(x+51,271),(x+71,250)]),WHITE,4)
            else:
                art.line([(229,168),(249,209),(215,241),(253,275),(233,309)],INK,9)
                for x in (94,186,284,379):
                    art.line([(x-9,106),(x+7,118)],CORAL,5)
    elif kind in {'soil','stratum','crust','granite','limestone','conglomerate','rock','pebble','gravel','sand','ore'}:
        if kind=='crust':
            for r, c in ((106, BLUE), (95, TAN), (66, CORAL), (29, GOLD)):
                art.ellipse((239-r,183-r,239+r,183+r),c,INK,4)
            arrow(art,(395,119),(330,129),TEAL,7)
        elif kind in {'soil','stratum'}:
            art.rect((65,109,415,282),TAN,INK,4,radius=8)
            for y,c in ((135,'#9f7561'),(167,'#c29c76'),(205,'#e4c988'),(246,'#b0b3a0')):
                art.line([(71,y+14),(178,y),(289,y+13),(410,y)],c,19)
            if kind=='soil':
                motif(art,'plant',237,100,.72)
                art.line([(239,140),(239,191),(218,209)],'#8f6c4d',5)
                art.line([(239,168),(260,192),(268,212)],'#8f6c4d',4)
        elif kind=='limestone':
            rock_shape(240,178,128,'#dad5bf')
            for y, w in ((124,91),(149,143),(180,165),(212,192)):
                art.line([(240-w/2,y+12),(248,y),(240+w/2,y+5)],'#8d8d7f',4)
        elif kind in {'granite','conglomerate','ore'}:
            rock_shape(240,178,128,'#b8aaa0' if kind!='limestone' else '#dad5bf')
            for x,y in ((174,149),(211,113),(258,143),(299,168),(184,220),(238,203),(268,228),
                        (315,202),(226,163),(217,231),(264,111),(159,196)):
                color=('#8e7c75' if (x+y)%2 else GOLD) if kind in {'granite','ore'} else '#929c89'
                r=14 if kind=='conglomerate' else 4
                art.ellipse((x-r,y-r,x+r,y+r),color,INK,1)
        elif kind=='rock':
            for x,y,w in ((137,203,63),(238,157,92),(350,223,54)):
                rock_shape(x,y,w,BLUE if x==238 else '#9faeac')
        elif kind=='pebble':
            for x,y,w in ((138,203,43),(232,153,62),(329,217,53)):
                art.ellipse((x-w,y-w*.53,x+w,y+w*.53), '#9ba9a1',INK,4)
        else:
            art.ellipse((68,130,411,266),TAN if kind=='sand' else '#a5b3ab',INK,4)
            for i in range(37):
                x,y=94+i%9*35,172+i//9*16
                r=2 if kind=='sand' else 7
                art.ellipse((x-r,y-r,x+r,y+r),GOLD if kind=='sand' else '#c9cebd',INK,1)
    elif kind in {'gem','sapphire','pearl'}:
        if kind=='pearl':
            shell=curve([(96,154),(140,98),(338,98),(384,154),
                         (344,282),(139,281),(96,154)])
            art.polygon(shell,'#d4af9d',INK,4)
            art.ellipse((195,129,284,218),WHITE,INK,4)
            art.ellipse((214,145,244,162),'#eee9d2')
        else:
            art.polygon([(128,151),(181,92),(298,92),(352,151),(240,280)],
                        BLUE if kind=='sapphire' else '#80b8a8',INK,5)
            art.line([(128,151),(352,151)],WHITE,5)
            art.line([(182,92),(211,150),(240,278),(277,150),(298,92)],WHITE,5)
    else:
        raise ValueError(kind)
    return art.frame()
