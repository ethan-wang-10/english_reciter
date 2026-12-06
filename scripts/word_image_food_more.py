"""Illustrations of ingredients, prepared food, and cultivation."""

from PIL import ImageFont

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, GREEN, INK, SCALE, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery


FOOD_SCENES = {
    'tofu': ('浅色的豆腐切成几块，盘边有三颗黄豆', '豆腐|豆制的嫩豆腐|豆腐块'),
    'bun': ('烤成圆形的小面包顶有几粒芝麻', '小圆面包|圆面包'),
    'cracker': ('一片薄脆饼干有小孔和一圈锯齿边', '薄脆饼干|咸味薄饼干'),
    'crisps': ('浅黄色的炸薯片一片片叠在一起', '薯片|炸薯片|马铃薯片'),
    'dairy': ('牛奶、奶酪和酸奶都是乳制品', '乳制品|奶制品|乳品'),
    'flesh-fruit': ('切开的水果可以看到果皮里面软的果肉', '果肉|水果肉|水果的肉'),
    'garnish': ('一片用作点缀的香草放在已经装好的菜上', '装饰菜|点缀菜肴|以香草装饰菜肴|用香草点缀'),
    'gruel': ('小碗中有较多水和少量散开的米粒', '稀粥|稀饭|米汤粥'),
    'jerky': ('把肉切成几条，风干后颜色变深', '肉干|干肉条|风干肉'),
    'nut-kernel': ('打碎的坚硬果壳里露出完整的果仁', '果仁|坚果仁|种仁'),
    'leftover': ('没吃完的一部分饭菜被装进有盖的盒子', '剩菜|剩饭|剩饭菜|吃剩的食物'),
    'mince': ('细碎的肉末聚成一堆，旁边是砧板和切刀', '肉末|碎肉|绞碎的肉|肉馅'),
    'mooncake': ('一个有花纹的圆月饼切下一块，里面露出馅', '月饼'),
    'mustard': ('用黄色芥末酱挤出的细线旁放着芥菜籽', '芥末|芥末酱|芥子酱'),
    'mutton': ('盘中羊肉片旁画出有卷毛的羊头像', '羊肉|成年羊肉'),
    'veal': ('肉片旁有一头尚未长成的小牛', '小牛肉|嫩牛肉'),
    'nectar': ('花瓣中心有水滴表示花蜜，旁边有采蜜昆虫', '花蜜|植物花蜜'),
    'olive': ('两颗青色和一颗深紫的橄榄旁有狭长叶片', '橄榄|橄榄果'),
    'orchard': ('果园中几排树的枝头都结了果实', '果园|种有果树的园子'),
    'paddy': ('成排的水稻长在有薄水层的方形田里', '稻田|水稻田'),
    'peel': ('果皮从水果表面剥离下来卷成一条', '果皮|剥果皮|削去果皮'),
    'rapeseed': ('有四片黄色花瓣和青色长叶的油菜成片生长', '油菜|油菜花'),
    'refreshments': ('茶杯旁配着一小碟点心', '茶点|小点心与饮料|茶水点心'),
    'roast': ('烤肉的表面呈焦褐色，上面留有烤制纹路', '烤肉|烧烤肉'),
    'sauerkraut': ('罐子里装着切丝后发酵的德国酸菜', '德国酸菜|发酵卷心菜丝'),
    'starter': ('正餐前有一小盘份量较小的开胃菜', '开胃菜|餐前小菜|前菜'),
    'stew': ('装炖菜的锅里浮着炖软的蔬菜块', '炖菜|炖煮的菜肴'),
    'succulent': ('盆中多肉植物长着厚厚的储水叶片', '多肉植物|肉质植物'),
    'teaspoonful': ('一把小茶匙装起一茶匙的份量', '一茶匙的量|一茶匙|一小茶匙'),
    'umami': ('舌头旁的蘑菇和汤代表食物的鲜味', '鲜味|鲜香味'),
    'vineyard': ('沿支架排开的一行行葡萄藤结着紫葡萄', '葡萄园|葡萄种植园'),
    'yam': ('外皮粗糙的山药切片后露出白色内瓤', '山药|山药块茎'),
    'sweet-potato': ('红薯的红褐外皮围着橙黄色内瓤', '红薯|甘薯|番薯'),
    'coke': ('有气泡的深色可乐倒在装冰块的杯子里', '可乐饮料|可乐'),
    'ale': ('杯中盛着有泡沫的麦芽啤酒，杯旁是麦穗', '麦芽啤酒|淡色麦芽啤酒'),
    'mead': ('蜂蜜罐旁是一杯金色的蜂蜜酒', '蜂蜜酒|蜜酒'),
    'gin': ('透明酒杯旁有可以给杜松子酒调味的小果实', '杜松子酒|金酒|琴酒'),
    'brew': ('液体在大桶中酿造，旁边有盛出来的一杯', '酿造的饮料|酿造|发酵酿制'),
    'brewery': ('啤酒厂内有通向装瓶处的大型酿造罐', '啤酒厂|酿啤酒厂'),
    'winery': ('酿酒厂内的瓶子与葡萄酒陈放用的桶在一起', '酿酒厂|葡萄酒厂|酿葡萄酒的厂'),
    'vintage': ('两瓶酒旁标出不同年份，强调其中一瓶的年份', '年份酒|某个年份出产的酒'),
    'churn': ('容器里有一根皮带带动的搅乳杆', '搅乳器|奶油搅拌桶'),
    'carbohydrate': ('面包、米饭和土豆是几类含碳水化合物的食物', '碳水化合物|糖类营养物'),
    'glucose': ('带六边形环的结构示意图代表葡萄糖分子', '葡萄糖'),
    'lactose': ('两组相连的糖分子与牛奶放在一起，表示乳糖', '乳糖'),
    'nutrition': ('蛋白质、谷物和蔬菜三组食物一起提供营养', '营养|营养物|营养素|营养物质'),
    'kernel-grain': ('脱去外壳的几颗谷粒放在从穗子上取下的位置', '谷物|粮粒|谷粒|谷类作物'),
    'stale-food': ('同一种面包从刚出炉的柔软状态变成干硬状态', '不新鲜的|放久变硬的|陈放过久的食物'),
    'salad': ('浅碗里拌有生菜、番茄和其他切碎的鲜菜', '凉拌菜|拌菜'),
    'flavour': ('水果和汤上方画着气味线，表示闻与尝结合起来的风味', '风味|特有的味道|特有风味'),
    'tang': ('尝到柠檬之后，人物对浓烈的酸味作出反应', '强烈味道|强烈的味道|很突出的味道'),
    'bitter': ('尝过苦味药汁的人皱起眉头', '苦的|味道苦的|苦味的'),
    'bland': ('食物旁的味道刻度只出现很短的一段', '淡而无味的|无味的食物|味道寡淡的'),
}


def extra_food(kind):
    art=scenery('#f3ecdd','#e4dac8','#d2c7b5')

    def dot(x,y,rx,ry,fill,edge=INK):
        art.ellipse((x-rx,y-ry,x+rx,y+ry),fill,edge,3)

    def box(x,y,w,h,fill,r=6):
        art.rect((x,y,x+w,y+h),fill,INK,3,radius=r)

    def line(coords,fill=INK,width=5):
        art.line(coords,fill,width)

    def label(text,x,y,size=22):
        font=ImageFont.load_default(size*SCALE)
        art.draw.text(art.box((x,y)),text,font=font,fill=INK,anchor='mm')

    def plate(x,y,w,h):
        dot(x,y,w,h,WHITE)
        dot(x,y,w*.77,h*.72,None,'#98b2a5')

    def cup(x,y,color,stem=False):
        art.polygon([(x-45,y-38),(x+45,y-38),(x+25,y+40),(x-22,y+40)],'#c9dbd5',INK,3)
        art.polygon([(x-38,y-11),(x+38,y-11),(x+23,y+35),(x-20,y+35)],color,INK,3)
        if stem:
            line([(x,y+40),(x,y+75),(x-29,y+75),(x+30,y+75)],INK,4)

    def bottle(x,y,fill,wide=55):
        art.polygon([(x-wide,y+72),(x-wide,y-28),(x-25,y-60),(x-25,y-96),
                     (x+25,y-96),(x+25,y-61),(x+wide,y-29),(x+wide,y+72)],fill,INK,4)
        box(x-27,y-105,55,18,TAN,5)

    def seed(x,y,fill=TAN):
        dot(x,y,12,8,fill)
        line([(x-6,y+1),(x+6,y-2)],TEAL,2)

    if kind in {'tofu','bun','cracker','crisps','dairy','flesh-fruit','garnish','gruel','leftover','mince','starter','salad'}:
        plate(239,223,155,62)
        if kind=='tofu':
            for x,y in ((117,144),(211,134),(300,172),(183,204)):
                art.polygon([(x,y),(x+62,y-12),(x+92,y+17),(x+25,y+29)],WHITE,INK,3)
                art.polygon([(x+25,y+29),(x+92,y+17),(x+91,y+45),(x+25,y+54)],'#eaddbf',INK,3)
                art.polygon([(x,y),(x+25,y+29),(x+25,y+54),(x,y+30)],TAN,INK,3)
            for x,y in ((337,224),(358,238),(321,238)):
                seed(x,y,GOLD)
        elif kind=='bun':
            dot(235,172,110,63,GOLD)
            for x,y in ((165,156),(202,135),(228,169),(278,143),(299,159),(253,124),(263,177)):
                dot(x,y,6,3,WHITE,None)
        elif kind=='cracker':
            box(136,102,208,140,GOLD,r=10)
            for y in (132,167,203):
                for x in (169,215,260,306):
                    dot(x,y,4,4,TAN)
            for y in (110,236):
                line([(151,y),(331,y)],'#c99a58',4)
        elif kind=='crisps':
            for x,y in ((170,144),(259,127),(286,188),(215,178),(151,210),(330,218)):
                dot(x,y,61,23,GOLD)
                art.line(curve([(x-44,y+1),(x-8,y-17),(x+16,y+14),(x+49,y-2)]),TAN,4)
        elif kind=='dairy':
            bottle(134,171,WHITE,24)
            art.polygon([(198,232),(220,154),(289,226)],GOLD,INK,3)
            for x,y in ((217,211),(233,192),(253,218)):
                dot(x,y,5,5,TAN)
            cup(343,201,'#dbc8db')
        elif kind=='flesh-fruit':
            dot(239,176,100,81,CORAL)
            dot(239,176,88,71,GOLD)
            dot(239,176,28,25,TAN)
            arrow(art,(384,141),(300,160),TEAL,6)
        elif kind in {'garnish','gruel','starter','salad'}:
            dot(240,197,106,37,GOLD if kind=='gruel' else '#dbb478')
            if kind=='gruel':
                for x,y in ((164,194),(196,179),(231,209),(263,180),(297,199),(309,185)):
                    dot(x,y,7,4,WHITE)
            elif kind=='starter':
                for x,y,color in ((177,198,TEAL),(235,195,CORAL),(290,198,GREEN)):
                    dot(x,y,22,13,color)
            else:
                for x,y in ((180,174),(230,212),(279,181)):
                    motif(art,'leaf',x,y,.41)
                for x,y in ((185,204),(268,215),(299,201)):
                    dot(x,y,14,10,CORAL)
                if kind=='garnish':
                    arrow(art,(370,121),(291,155),TEAL,6)
        elif kind=='leftover':
            box(112,143,252,104,'#b9d3ce',12)
            for x,y,fill in ((161,198,GREEN),(223,174,CORAL),(217,219,TAN)):
                dot(x,y,23,13,fill)
            art.polygon([(111,145),(300,117),(369,148),(191,171)],None,TEAL,4)
        else:
            for i in range(22):
                x=115+(i%7)*34+(i//7%2)*13
                y=148+(i//7)*29+(i%3)*4
                dot(x,y,20,12,'#d69990' if i%2 else CORAL)
            line([(325,137),(374,111)],BLUE,11)
    elif kind in {'jerky','nut-kernel','mooncake','mustard','mutton','veal','nectar','olive','peel','yam',
                  'sweet-potato','stale-food','roast','sauerkraut'}:
        if kind=='roast':
            plate(239,215,144,63)
            dot(213,169,100,58,'#895f4c')
            for x in (170,206,243):
                line([(x-6,132),(x+7,192)],'#5f4a42',7)
            for x,y in ((307,191),(335,223)):
                dot(x,y,32,24,'#b97b6d')
                dot(x,y,22,15,CORAL)
        elif kind=='sauerkraut':
            box(142,101,197,153,'#bed5ca',14)
            box(135,86,210,36,TAN,7)
            box(158,141,165,96,'#e0d3a9',8)
            for x,y in ((173,177),(211,167),(253,197),(187,217),(268,160),(301,215)):
                art.line(curve([(x-9,y-4),(x+17,y-19),(x-21,y+16),(x+13,y+5)]),TEAL,4)
        elif kind in {'jerky','mutton','veal'}:
            plate(237,209,153,59)
            for x,y in ((143,173),(205,186),(271,179),(327,196)):
                art.polygon([(x-33,y-12),(x+18,y-27),(x+42,y-4),
                             (x+25,y+23),(x-25,y+24)],'#a26057' if kind!='veal' else '#d6a391',INK,3)
            if kind!='jerky':
                dot(326,111,33,26,WHITE if kind=='mutton' else TAN)
                for x in (304,347):
                    dot(x,109,11,10,TAN)
                dot(329,115,18,16,TAN)
                if kind=='mutton':
                    for x in (313,329,345):
                        dot(x,94,10,10,WHITE)
        elif kind=='nut-kernel':
            dot(157,179,64,51,TAN)
            dot(157,181,43,35,GOLD)
            art.polygon([(133,123),(182,138),(161,163),(183,183),(146,202),(154,233),
                         (104,196),(106,146)],'#997152',INK,4)
            dot(302,181,54,40,'#e2c18b')
            for y in (165,184,205):
                line([(268,y),(333,y+5)],TAN,4)
        elif kind=='mooncake':
            dot(217,218,114,53,'#aa7757')
            dot(217,173,114,60,GOLD)
            dot(217,172,93,44,None,TAN)
            for x,y in ((215,168),(185,156),(242,156),(182,184),(248,186)):
                dot(x,y,11,8,TAN)
            art.polygon([(282,181),(372,136),(397,201),(330,240)],'#dbb16f',INK,4)
            dot(346,188,20,15,CORAL)
        elif kind=='mustard':
            plate(239,206,137,56)
            art.line(curve([(129,187),(191,132),(216,232),(267,176),
                            (289,126),(316,218),(361,177)]),GOLD,19)
            for x,y in ((276,245),(308,243),(322,255),(338,241)):
                seed(x,y,TAN)
        elif kind=='nectar':
            motif(art,'flower',217,194,1.35)
            dot(265,157,12,17,BLUE)
            dot(349,113,28,15,GOLD)
            for x in (339,354):
                line([(x,103),(x+3,125)],INK,4)
            dot(343,95,12,11,'#bcd9d6')
        elif kind=='olive':
            for x,y,w,h,fill in ((166,174,52,35,'#758f65'),(277,147,49,33,GREEN),(282,220,47,29,VIOLET)):
                dot(x,y,w,h,fill)
                dot(x-11,y-10,10,4,'#d8dfb9',None)
            motif(art,'leaf',308,105,.71)
        elif kind=='peel':
            dot(174,177,75,66,CORAL)
            dot(174,176,61,53,GOLD)
            art.line(curve([(222,142),(391,107),(376,250),(210,259)]),CORAL,19)
            for x,y in ((290,151),(314,203),(267,235)):
                dot(x,y,7,4,GOLD,None)
        elif kind in {'yam','sweet-potato'}:
            fill=WHITE if kind=='yam' else GOLD
            for x,y in ((159,159),(243,185),(306,222)):
                dot(x,y,65,39,'#a87a62' if kind=='yam' else CORAL)
            dot(330,215,46,33,fill)
            dot(364,171,43,22,fill)
        else:
            for x,color in ((147,GOLD),(335,TAN)):
                box(x-61,133,121,103,color,r=24)
            for y in (149,169,191,215):
                dot(346,y,4,4,'#947058',None)
            arrow(art,(215,182),(263,182),TEAL,6)
    elif kind in {'orchard','paddy','rapeseed','succulent','vineyard','kernel-grain'}:
        box(53,87,374,192,'#c6d9b0',12)
        if kind in {'orchard','vineyard'}:
            for y in (136,223):
                for x in (114,237,360):
                    line([(x,y-10),(x,y+32)],TAN,9)
                    dot(x,y-14,36,28,TEAL)
                    fruits=[(x-15,y-11),(x+4,y-22),(x+17,y-10)]
                    if kind=='vineyard':
                        line([(x-44,y+10),(x+43,y+10)],INK,4)
                        fruits += [(x+12,y+3),(x-7,y+7)]
                    for a,b in fruits:
                        dot(a,b,7,7,VIOLET if kind=='vineyard' else CORAL)
        elif kind=='paddy':
            art.polygon([(99,122),(382,122),(418,258),(61,258)],BLUE,INK,4)
            for y in (149,190,233):
                for x in (133,210,287,362):
                    line([(x,y),(x-12,y-18),(x,y),(x+12,y-23)],TEAL,5)
        elif kind in {'rapeseed','kernel-grain'}:
            for x,y in ((133,163),(217,128),(287,168),(366,128)):
                line([(x,y),(x,y+81)],TEAL,7)
                if kind=='rapeseed':
                    for a,b in ((x-12,y),(x+14,y),(x,y-13),(x,y+13)):
                        dot(a,b,11,11,GOLD)
                else:
                    for i in range(4):
                        seed(x-11+i%2*22,y-i*13,GOLD)
        else:
            art.polygon([(161,221),(316,221),(284,276),(187,276)],TAN,INK,4)
            for x,y in ((155,175),(320,174),(207,139),(263,139),(238,112)):
                dot(x,y,32,46,GREEN)
                line([(x,y+27),(x,y-17)],TEAL,4)
    elif kind in {'refreshments','coke','ale','mead','gin','brew','brewery','winery','vintage','churn'}:
        if kind in {'refreshments','coke','ale','mead','gin'}:
            color={'refreshments':'#a67657','coke':'#75564d','ale':GOLD,'mead':'#deb16a','gin':'#d8e4d6'}[kind]
            cup(191,171,color,kind in {'mead','gin'})
            if kind=='coke':
                for x,y in ((177,175),(201,161),(205,193),(162,158)):
                    dot(x,y,4,4,WHITE)
                box(279,142,62,109,CORAL,r=12)
            elif kind=='ale':
                for x in (166,192,215):
                    dot(x,140,13,7,WHITE)
                motif(art,'wheat',323,173,.79)
            elif kind=='mead':
                motif(art,'jar',337,185,.85)
                dot(344,187,18,10,GOLD)
            elif kind=='gin':
                motif(art,'leaf',328,149,.77)
                for x,y in ((310,201),(341,194),(357,213)):
                    dot(x,y,11,10,VIOLET)
            else:
                plate(316,214,61,32)
                for x,y in ((295,191),(322,207),(342,190)):
                    dot(x,y,15,10,GOLD)
        elif kind in {'brew','brewery','winery','churn'}:
            fields=(153,302) if kind in {'brewery','winery'} else (180,)
            for x in fields:
                box(x-65,116,131,139,BLUE if kind=='brewery' else TAN,18)
                dot(x,118,65,23,'#b6c6bf' if kind=='brewery' else '#bc926e')
                for y in (151,221):
                    line([(x-61,y),(x+60,y)],TEAL,6)
                if kind=='churn':
                    line([(x,116),(x,79),(x+51,79)],INK,8)
            if kind=='winery':
                bottle(376,201,VIOLET,24)
            elif kind=='brew':
                cup(325,213,GOLD)
            elif kind=='brewery':
                line([(160,110),(160,89),(304,89),(304,111)],INK,7)
        else:
            for x,color,year in ((145,TEAL,'2019'),(312,VIOLET,'2022')):
                bottle(x,203,color,42)
                box(x-31,166,62,54,WHITE)
                label(year,x,194,19)
    elif kind in {'stew','teaspoonful','umami','carbohydrate','glucose','lactose','nutrition','flavour','tang','bitter','bland'}:
        if kind in {'stew','teaspoonful'}:
            if kind=='stew':
                box(109,163,254,97,BLUE,21)
                dot(237,169,126,41,TAN)
                for x,y,c in ((164,155,GREEN),(218,182,GOLD),(281,157,CORAL),(310,185,TEAL)):
                    box(x-14,y-8,29,16,c)
                motif(art,'steam',288,112,.52)
                line([(92,182),(115,182)],INK,12)
                line([(360,181),(389,181)],INK,12)
            else:
                line([(214,179),(372,204)],INK,13)
                dot(158,171,72,37,BLUE)
                dot(156,166,54,24,TAN)
        elif kind in {'umami','flavour','tang','bitter','bland'}:
            plate(159,205,84,42)
            if kind=='umami':
                for x,y in ((129,176),(177,188)):
                    box(x-11,y,22,30,TAN)
                    dot(x,y,31,16,CORAL)
                cup(209,220,GOLD)
            elif kind=='bitter':
                cup(159,173,'#817353')
            else:
                dot(159,181,45,28,GOLD)
            if kind=='bland':
                line([(282,192),(384,192)],TEAL,5)
                line([(282,192),(306,192)],CORAL,9)
            else:
                motif(art,'steam',230,126,.61)
                dot(334,176,47,47,TAN)
                for x in (318,348):
                    dot(x,165,4,5,INK)
                mouth = ([(317,193),(328,221),(346,220),(354,192)]
                         if kind in {'umami','flavour'} else [(317,201),(334,179),(343,184),(354,203)])
                art.line(curve(mouth),CORAL,6)
        elif kind in {'glucose','lactose'}:
            def sugar_ring(x,y,s,left_link=False,right_link=False,galactose=False):
                p=[(x+a*s,y+b*s) for a,b in ((69,0),(34,46),(-34,46),(-69,0),(-34,-46),(34,-46))]
                art.polygon(p,'#bdd5c0',INK,4)
                a,b=p[5]
                dot(a,b,12*s,12*s,WHITE)
                label('O',a,b,round(22*s))
                for i,shift,group in ((0,36,'OH'),(1,36,'OH'),(2,-31,'OH'),
                                      (3,-35 if galactose else 36,'OH'),(4,-36,'CH2OH')):
                    if (left_link and i==3) or (right_link and i==0):
                        continue
                    a,b=p[i]
                    line([(a,b),(a,b+shift*s)],TEAL,4)
                    label(group,a,b+(shift+(11 if shift>0 else -11))*s,round(19*s))

            if kind=='glucose':
                sugar_ring(240,184,1.18)
            else:
                sugar_ring(154,177,.94,right_link=True,galactose=True)
                sugar_ring(326,177,.94,left_link=True)
                line([(219,177),(261,177)],TEAL,5)
                dot(240,177,12,12,WHITE)
                label('O',240,177,21)
        else:
            plate(239,207,146,72)
            box(111,145,62,66,TAN,15)
            dot(239,178,36,24,WHITE)
            for x,y in ((226,173),(246,172),(243,189)):
                line([(x-4,y),(x+5,y+1)],'#b8ab91',3)
            if kind=='nutrition':
                motif(art,'leaf',331,185,.67)
            else:
                dot(326,182,36,26,'#a77b62')
            if kind=='nutrition':
                motif(art,'heart',239,246,.39)
    else:
        raise ValueError(kind)
    return art.frame()
