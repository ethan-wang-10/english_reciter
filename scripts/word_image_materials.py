"""Show material words through specimens and visible comparisons."""

from PIL import ImageFilter

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, WHITE, arrow, curve, scenery


MATERIAL_SCENES = {
    'clear': ('透过透明片仍能清楚看到后面的图形', '透明的|清澈的，透明的|透明玻璃片|透明物|透光且清晰'),
    'translucent': ('半透明片后面的形状仍能辨认，但边缘不清楚', '半透明的|半透明|半透明物质'),
    'opaque': ('不透明片挡住了后面的图形', '不透明的|不透明|完全不透光的'),
    'blurred': ('清晰的图形旁边是轮廓模糊的同一图形', '模糊的|不清楚的|模糊|使模糊|图像模糊|模糊不清的'),
    'rough': ('右侧材料的表面布满刮痕和凸起', '粗糙的|粗糙表面|触感粗糙|砂纸般粗糙的'),
    'gloss': ('亮面的样片反射出高光', '光亮的|闪亮的|有光泽的|光泽|亮泽|锃亮的'),
    'texture': ('箭头指向织物样片上凸起的纹理', '质地|纹理|表面纹理|质感'),
    'flexible': ('薄片在两端用力后弯曲而未折断', '易弯曲的|柔韧的|可弯曲的|可塑的（材料）'),
    'rigid': ('支撑物上方的硬杆保持笔直', '不易弯曲的|刚性的|刚硬的|刚性的材料'),
    'fragile': ('一个完整的玻璃杯旁是碰碎的玻璃杯', '易碎的|易碎的；脆弱的|容易破裂的|易碎性|脆性的'),
    'hardening': ('压痕留在软泥上，干燥后的材料外形保持不变', '变硬|干硬|固化变硬'),
    'damp': ('布上出现了一块湿痕', '潮湿的|微湿的|润湿的|使潮湿|湿润的|微潮的'),
    'humid-air': ('一阵潮湿空气在凉玻璃上凝成小水滴', '空气潮湿|空气湿润|湿度|空气湿度'),
    'grimy': ('前后对照的两块布中，右侧布料染上污渍', '肮脏的|脏污|污秽的|肮脏的，邋遢的|弄脏|污渍|弄脏的|染污'),
    'dust': ('只擦掉了一半的积灰，另一半仍有一层粉尘', '灰尘|积灰|尘屑|尘埃|粉尘|布满灰尘的|蒙尘的'),
    'faded': ('同一布样的颜色在日晒之后变浅', '褪色|褪色的|褪去颜色|颜色变淡|颜色消退'),
    'mold': ('一片面包上长出了成团的霉斑', '发霉的|发霉|有霉斑的|霉变的|发霉变质'),
    'tattered': ('布料下缘破开几道参差的裂口', '破烂的|破烂地|破旧的（布料）|破布条|破碎成条'),
    'grease': ('油脂在锅面聚集，旁边有涂抹用的刷子', '油脂|涂油脂|油腻的|油乎乎的|多油的'),
    'viscous': ('缓慢流下的黏稠液体拉出一条长丝', '黏稠的|黏滞的|黏的，胶质的|黏度大的|黏性液体'),
    'murky': ('与清水相比，另一杯浑水底部的石子看不清', '浑浊的|混浊的|浑水|水浑浊'),
    'luminescent': ('暗处的表盘刻度和指针发亮', '发光的|发亮的|自己发光|发出光辉'),
    'granules': ('勺子里的颗粒被放大，可以看到每一小粒', '颗粒|颗粒状的|颗粒状|小颗粒|微粒'),
    'powder': ('勺子里堆着一撮细粉', '粉末|粉状|粉末状的|细粉|粉剂'),
    'cotton': ('灰绿的棉枝上长着三团绽开的白棉花', '棉花|棉铃|棉纤维'),
    'cotton-fabric': ('白棉花和织成的棉布放在一起', '棉布|棉质|棉质的'),
    'silk': ('有光滑褶皱的丝绸旁放着两个蚕茧', '丝绸|丝织品|丝绸的|绸缎|丝质的'),
    'wool': ('毛线团旁边是一件织好的羊毛衫', '羊毛的|羊毛织物|毛织的|毛呢的|羊毛制成的'),
    'nylon': ('一束带有细密编织纹的尼龙绳', '尼龙|尼龙纤维|尼龙的'),
    'leather': ('带缝线的皮革样片保留着细小纹理', '皮革|真皮|皮革制品|皮革的|生皮'),
    'textile': ('卷起的织物露出交错的经纬线', '纺织品|布料|纺织物|织物材料'),
    'wood': ('木材截面露出树木的年轮', '木材|木制的|木质的|木头做的|木制品'),
    'rubber': ('弹性橡胶带旁边画着常见的橡胶轮胎', '橡胶|橡胶的|弹性橡胶'),
    'glass': ('透明窗格上可以看见斜线形反光', '玻璃|窗玻璃|玻璃的|玻璃板'),
    'windscreen': ('汽车的正面围出一块有雨刷的前挡风玻璃', '挡风玻璃|前风挡玻璃|挡风窗'),
    'iron': ('铁件上保留金属表面，边缘出现锈色', '铁|铁制的（材料）|生铁'),
    'copper': ('橘红色的铜丝盘起来，旁边是剪断的截面', '铜|铜制的|紫铜|铜丝'),
    'brass': ('黄铜做成金黄色的门把手和短管', '黄铜|黄铜制的'),
    'bronze': ('青铜器皿上有褐色表面和青色铜锈', '青铜|青铜器|青铜制的'),
    'aluminum': ('轻薄的银灰色铝箔卷和铝片', '铝|铝制的|铝箔|铝片'),
    'steel': ('两根钢梁露出工字形端面', '钢|钢材|钢制的|钢梁|结构钢'),
    'stainless': ('擦亮的金属餐具没有锈斑', '不锈钢|不锈的|不生锈的'),
    'coal': ('一堆刚开采的黑色块煤', '煤炭|煤|块煤|煤块'),
    'ash': ('浅灰色灰烬里还有小块已经烧透的木头', '灰烬|炉灰|余灰'),
    'petroleum': ('井架旁的桶内是深色的原油', '石油|原油|原油的'),
    'oil': ('深色玻璃瓶内装着浅黄色的食用油', '油|食用油|烹调用油|植物油'),
    'paint': ('滚筒经过后，墙面留下刚涂的一道油漆', '油漆|油漆涂料|上油漆|刷油漆'),
    'adhesive': ('两片材料之间用一条胶黏在一起', '粘合剂|黏合剂|胶黏剂|胶粘剂'),
    'sealant': ('接缝里的密封剂挡住了外侧的水滴', '密封剂|密封胶'),
    'film': ('薄膜覆盖杯口，边角有一小片翘起', '薄膜|塑料薄膜|薄膜覆盖'),
    'sparse': ('一排只有少量稀疏的点，旁边是相同面积的密点', '稀疏的|稀稀落落|稀稀疏疏|稀疏'),
    'dense': ('标出的圆点在这一侧排得很密', '密集的|密集|密密麻麻|稠密的|高密度'),
    'raw-material': ('加工台上放着未加工的木料、金属与布卷', '材料|原材料|原料|料材'),
}


def material(kind):
    art = scenery('#eff0e6', '#e0e4d7', '#cad8c9')

    def box(x,y,w,h,fill,r=7):
        art.rect((x,y,x+w,y+h),fill,INK,3,radius=r)

    def dot(x,y,r,fill,outline=INK):
        art.ellipse((x-r,y-r,x+r,y+r),fill,outline,2)

    def line(points,fill=INK,width=5):
        art.line(points,fill,width)

    def drop(x,y,scale=1,fill=BLUE):
        body=curve([(x,y-28*scale),(x-10*scale,y-9*scale),(x-29*scale,y+22*scale),(x,y+26*scale),
                    (x+26*scale,y+22*scale),(x+12*scale,y-6*scale),(x,y-28*scale)])
        art.polygon(body,fill,INK,3)

    def swatch(x,y,w,h,fill=TEAL):
        art.polygon([(x,y),(x+w,y-13),(x+w+21,y+h),(x+18,y+h+13)],fill,INK,4)

    def grain(x,y,w,h,colors):
        for i in range(23):
            xx=x+(i*37%81)*w/81
            yy=y+(i*53%67)*h/67
            dot(xx,yy,2+i%3,colors[i%len(colors)],None)

    if kind in {'clear','translucent','opaque','blurred','murky','luminescent'}:
        if kind=='luminescent':
            box(100,57,282,246,INK,22)
            dot(240,176,87,'#617873')
            dot(240,176,74,'#53615e')
            for p,q in (((240,120),(240,131)),((240,222),(240,233)),((185,176),(194,176)),((283,176),(296,176))):
                line([p,q],'#d5eab6',7)
            line([(214,148),(240,176),(274,149)],'#e7f2bd',8)
        elif kind=='murky':
            for c in (145,334):
                art.polygon([(c-63,105),(c+63,105),(c+53,260),(c-53,260)],WHITE,INK,4)
                art.polygon([(c-56,145),(c+56,145),(c+50,257),(c-50,257)],
                            '#add3d5' if c==145 else '#8a8560',INK,3)
                for dx in (-20,12,29):
                    dot(c+dx,237+dx%9,8,'#7697a0' if c==145 else '#867d62',None)
        else:
            box(63,78,355,209,WHITE,12)
            for x in (147,333):
                if x==147 or kind=='clear':
                    art.polygon([(x,116),(x-51,230),(x+51,230)],GOLD,INK,4)
                else:
                    if kind=='opaque':
                        box(x-61,116,122,119,'#75999e',4)
                    else:
                        color = GOLD if kind=='blurred' else '#c0c9ae'
                        art.polygon([(x,116),(x-51,230),(x+51,230)],color)
                        region = art.box((x-70,95,x+70,252))
                        radius = 6 if kind=='blurred' else 2
                        softened = art.img.crop(region).filter(ImageFilter.GaussianBlur(radius*SCALE))
                        art.img.paste(softened, region[:2])
            if kind in {'clear','translucent'}:
                box(x-61,116,122,119,None)
                line([(x-49,206),(x+42,133)],WHITE,5)
    elif kind in {'rough','gloss','texture','flexible','rigid','fragile','hardening','damp','humid-air'}:
        if kind in {'rough','gloss','texture'}:
            for x in (75,257):
                swatch(x,112,124,113,'#b2cbbe' if x==75 else TEAL)
            if kind=='gloss':
                for y in (135,165,194):
                    line([(279,y+20),(334,y-10)],WHITE,7)
            else:
                for y in (141,169,195):
                    line([(271,y),(295,y+6),(312,y-2),(335,y+5),(365,y-4)],TAN,4)
                if kind=='texture':
                    arrow(art,(237,253),(277,211),CORAL,6)
        elif kind in {'flexible','rigid','hardening'}:
            for x in (128,351):
                box(x-34,218,68,36,TAN)
            if kind=='flexible':
                sample=curve([(105,212),(175,206),(164,136),(239,170),(305,190),(300,213),(374,210)])
                line(sample,INK,26)
                line(sample,TEAL,18)
            elif kind=='rigid':
                box(99,185,282,37,BLUE)
                arrow(art,(239,86),(239,174),CORAL,7)
            else:
                box(80,151,124,60,TAN)
                box(277,151,124,60,BLUE)
                dot(140,171,18,'#b37c58')
                dot(350,132,16,TEAL)
                arrow(art,(213,182),(263,182),TEAL,6)
        elif kind=='fragile':
            for x in (144,335):
                art.polygon([(x-58,122),(x+58,122),(x+47,258),(x-47,258)],'#c4e0db',INK,4)
            line([(337,118),(315,159),(339,176),(310,206),(332,254)],CORAL,6)
            line([(338,177),(360,192),(371,225)],CORAL,5)
        elif kind=='humid-air':
            box(105,95,270,181,'#c5dcdb',14)
            for x,y in ((139,148),(221,131),(296,154),(178,221),(262,212),(344,215)):
                drop(x,y,.45)
        else:
            swatch(97,110,241,133,'#a9bfbd')
            art.ellipse((180,161,285,239),'#75989f',INK,3)
            drop(340,116,.63)
    elif kind in {'grimy','dust','faded','mold','tattered','grease','viscous','adhesive','sealant','film','paint'}:
        if kind in {'grimy','dust','faded','tattered','mold'}:
            if kind=='tattered':
                art.polygon([(115,103),(351,100),(374,247),(328,226),(301,269),(281,232),
                             (216,271),(198,240),(159,262),(129,237),(100,255)],BLUE,INK,4)
                line([(136,141),(329,135)],WHITE,5)
            elif kind=='mold':
                bread=curve([(131,225),(124,118),(287,114),(342,161),
                             (379,223),(341,260),(302,266),(232,280),(139,269),(131,225)])
                art.polygon(bread,GOLD,INK,5)
                for x,y in ((220,168),(251,199),(282,172),(206,229),(305,227)):
                    dot(x,y,14,GREEN)
                    dot(x+4,y-3,5,TEAL,None)
            else:
                swatch(78,120,122,108,CORAL if kind=='faded' else '#e2d9be')
                swatch(259,120,122,108,'#e5bba8' if kind=='faded' else '#b9ab8d')
                if kind=='dust':
                    grain(276,134,94,88,('#706960','#8e8567','#d6c3a0'))
                elif kind=='grimy':
                    for x,y,r in ((298,170,20),(337,185,17),(354,216,12),(303,217,13)):
                        dot(x,y,r,'#847c61',None)
                else:
                    motif(art,'sun',334,90,.43)
                arrow(art,(221,185),(259,185),TEAL,5)
        elif kind in {'grease','viscous','paint'}:
            if kind=='viscous':
                line(curve([(156,103),(203,67),(208,83),(262,137)]),INK,15)
                line(curve([(263,136),(234,169),(250,226),(248,269)]),GOLD,14)
                art.ellipse((173,260,324,286),GOLD,INK,4)
            elif kind=='grease':
                art.ellipse((106,140,352,261),INK,INK,4)
                art.ellipse((122,156,334,246),'#99a8a4',INK,4)
                art.ellipse((169,184,306,233),GOLD,INK,3)
                line([(331,200),(419,206)],INK,19)
                line([(135,133),(221,174),(245,201)],TAN,15)
            else:
                box(89,81,303,197,'#d8ddc8')
                box(124,116,165,125,BLUE)
                box(184,128,161,34,TEAL)
                line([(345,148),(365,148),(366,180),(310,199),(310,240)],INK,6)
        else:
            if kind=='film':
                box(138,137,201,132,'#d1e1d7',12)
                art.polygon([(129,137),(325,125),(374,161),(339,171),(146,160)],'#a8cbd0',INK,4)
                art.line([(328,124),(339,99),(374,160)],WHITE,6)
            else:
                for x in (86,247):
                    box(x,148,139,110,BLUE)
                box(222,164,27,77,GOLD)
                if kind=='sealant':
                    drop(238,118,.53)
                    line([(207,135),(268,135)],TEAL,7)
                else:
                    arrow(art,(238,94),(238,149),CORAL,7)
    elif kind in {'powder','granules','cotton','cotton-fabric','silk','wool','nylon','leather','textile','wood','rubber','raw-material'}:
        if kind in {'powder','granules'}:
            line([(127,211),(349,237)],INK,18)
            art.ellipse((82,127,334,230),'#d9dcc3',INK,4)
            grain(121,147,166,62,(TAN,TEAL,GOLD) if kind=='granules' else (WHITE,WHITE))
            if kind=='granules':
                motif(art,'lens',342,139,.74)
        elif kind in {'cotton','cotton-fabric'}:
            line([(162,265),(174,136)],TEAL,8)
            line([(173,221),(235,148)],TEAL,7)
            line([(175,194),(119,151)],TEAL,7)
            for x,y in ((117,129),(174,109),(237,129)):
                for d,e in ((-14,2),(7,-15),(16,8)):
                    dot(x+d,y+e,22,WHITE)
            if kind=='cotton-fabric':
                swatch(278,145,99,110,'#a9cbc4')
                for k in (20,43,66,89):
                    line([(279+k,141),(297+k,252)],WHITE,3)
        elif kind in {'silk','wool','nylon','leather','textile'}:
            if kind=='wool':
                motif(art,'thread',145,179,1.06)
                art.polygon([(246,143),(285,114),(337,114),(382,146),(350,179),
                             (334,155),(334,246),(274,246),(274,154),(259,179)],TEAL,INK,4)
                line([(279,221),(332,220)],WHITE,5)
            elif kind=='nylon':
                path=curve([(112,224),(159,87),(245,258),(295,156),(339,85),(372,113),(369,172)])
                line(path,INK,22)
                line(path,BLUE,16)
                for x,y in ((126,197),(157,178),(185,185),(216,201),(261,189),(305,143),(358,132)):
                    line([(x-5,y-8),(x+5,y+8)],WHITE,3)
            else:
                swatch(116,103,224,135,TAN if kind=='leather' else '#a4c7c2')
                if kind=='silk':
                    for i in range(4):
                        line(curve([(136+i*49,109),(99+i*49,144),(166+i*48,195),(154+i*48,240)]),WHITE,5)
                    for x in (367,397):
                        art.ellipse((x-15,217,x+15,251),'#f0e3ba',INK,3)
                elif kind=='leather':
                    for y in (127,157,187,217):
                        line([(142,y),(153,y+3)],INK,4)
                    grain(176,123,151,95,('#a57961','#9f755d'))
                else:
                    for i in range(9):
                        line([(135+i*21,112),(155+i*21,240)],TEAL,4)
                    for i in range(7):
                        line([(131+i*2,121+i*18),(343+i*2,104+i*18)],WHITE,4)
        elif kind in {'wood','raw-material'}:
            box(103,133,221,98,TAN)
            for y in (148,177,205):
                line(curve([(122,y),(171,y-11),(219,y+12),(286,y-4)]),'#af7d59',4)
            art.ellipse((239,126,345,238),'#e3b587',INK,4)
            for r in (18,31,40):
                art.ellipse((292-r,182-r,292+r,182+r),None,'#a67553',3)
            if kind=='raw-material':
                box(305,230,102,38,BLUE)
                swatch(78,213,99,55,TEAL)
        else:
            dot(301,178,86,INK)
            dot(301,178,56,'#aeccbf')
            line(curve([(98,136),(63,196),(103,234),(169,215),
                        (239,194),(187,112),(98,136)]),CORAL,11)
    elif kind in {'glass','windscreen','iron','copper','brass','bronze','aluminum','steel','stainless','coal','ash','petroleum','oil','sparse','dense'}:
        if kind in {'glass','windscreen'}:
            bounds=[(103,81),(371,82),(371,265),(103,264)] if kind=='glass' else [(158,102),(324,102),(404,236),(76,236)]
            art.polygon(bounds,'#b6dbdb',INK,5)
            for i in range(3):
                line([(171+i*53,206),(223+i*53,127)],WHITE,6)
            if kind=='glass':
                line([(238,84),(238,259)],TEAL,6)
            else:
                box(84,240,311,22,BLUE)
                for x in (173,278):
                    line([(x,232),(x+45,206)],INK,7)
        elif kind in {'iron','copper','brass','bronze','aluminum','steel','stainless'}:
            if kind=='iron':
                box(111,133,261,100,'#8b9ea7')
                grain(128,145,219,67,('#876452','#a76d58','#c6906c'))
            elif kind=='copper':
                for i in range(4):
                    art.ellipse((95+i*12,94+i*12,331-i*12,260-i*12),None,'#a9634a',12)
                line([(296,185),(382,215)],CORAL,13)
            elif kind=='brass':
                box(100,135,259,79,GOLD)
                dot(140,173,46,'#d9b352')
                dot(140,173,20,'#8d7340')
                line([(240,145),(345,145)],WHITE,5)
            elif kind=='bronze':
                art.polygon([(165,118),(314,118),(288,160),(327,242),(155,242),(192,161)],'#9f764b',INK,4)
                art.ellipse((165,100,315,142),'#ad8952',INK,4)
                grain(188,162,103,62,(TEAL,GREEN,'#7c9271'))
            elif kind=='aluminum':
                swatch(121,111,211,143,'#a9bcc2')
                art.ellipse((262,82,352,231),'#c8d6d5',INK,4)
                art.ellipse((284,96,341,219),'#738993',INK,4)
            elif kind=='stainless':
                for x,y in ((163,123),(238,109),(312,129)):
                    line([(x,y+16),(x-20,y+123)],'#97aeb2',12)
                    art.ellipse((x-14,y-23,x+17,y+24),'#b7c9c8',INK,3)
                line([(336,147),(381,112)],WHITE,5)
            else:
                for x,y in ((108,110),(223,198)):
                    art.polygon([(x,y),(x+158,y),(x+158,y+19),(x+103,y+19),
                                 (x+103,y+64),(x+158,y+64),(x+158,y+81),(x,y+81),
                                 (x,y+63),(x+54,y+63),(x+54,y+19),(x,y+19)],BLUE,INK,4)
        elif kind in {'coal','ash'}:
            art.ellipse((71,176,412,278),'#6e7a7d' if kind=='coal' else '#aeb3ac',INK,4)
            for x,y,s in ((130,202,1),(193,172,.92),(255,203,1.14),(331,188,.74)):
                art.polygon([(x-34*s,y),(x-18*s,y-45*s),(x+29*s,y-36*s),(x+41*s,y+11*s),
                             (x+7*s,y+24*s),(x-36*s,y+19*s)],INK if kind=='coal' else '#808a87',INK,3)
        elif kind in {'sparse','dense'}:
            box(64,95,154,170,WHITE)
            box(262,95,154,170,WHITE)
            for x,y in ((90,136),(143,190),(113,224),(177,154),(163,234)):
                dot(x,y,6,BLUE,None)
            for i in range(30):
                dot(282+i%5*28,117+i//5*24,5,TEAL,None)
            arrow(art,(241,76),(166 if kind=='sparse' else 319,91),CORAL,5)
        elif kind=='oil':
            art.polygon([(181,128),(210,102),(210,77),(267,77),(267,102),(302,130),
                         (303,269),(176,269)],'#a8bbb1',INK,4)
            box(184,179,111,78,GOLD,4)
            box(205,64,69,24,TAN,5)
            drop(338,222,.65,GOLD)
        else:
            box(115,160,94,103,INK,7)
            line([(126,195),(199,195)],TAN,6)
            line([(252,247),(322,104),(392,247)],INK,7)
            line([(312,112),(385,112)],INK,8)
            drop(379,151,.48,INK)
    else:
        raise ValueError(kind)
    return art.frame()
