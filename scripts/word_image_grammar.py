"""Use visual reference and position to illustrate basic grammar words."""

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, INK, TAN, TEAL, VIOLET, WHITE, arrow, curve, scenery


GRAMMAR_SCENES = {
    'i': ('气泡来自说话的人，箭头指回说话者本人', '我|说话的人称自己'),
    'you': ('说话者把话送给面前正在听的人', '你|你，你们|你们|对方本人'),
    'he': ('说话的两个人之外，箭头标出被谈到的一名男孩', '他|那个男生|他本人'),
    'she': ('说话的两个人之外，箭头标出被谈到的一名女孩', '她|那个女生|她本人'),
    'it': ('两位谈话者指向旁边正在被谈论的物品', '它|所说的物件'),
    'we': ('讲话的人与站在身边的一位同伴被放进同一组', '我们|我和同伴'),
    'they': ('离说话者较远的两个人被一起圈起来', '他们|她们|他们几个|那几个人'),
    'my': ('说话者指向自己身边与自己连着的物品', '我的|属于我的|我所有的'),
    'your': ('说话者指向听话者身边与对方连着的物品', '你的|你的，你们的|你的东西|你们的|属于你的'),
    'his': ('小物件和第三位被谈到的男孩用颜色配对', '他的|属于他的'),
    'her': ('小物件和第三位被谈到的女孩用颜色配对', '她的|属于她的'),
    'its': ('用线标出属于方形物件的一小部分', '它的|动物或物件的'),
    'our': ('说话者及同伴一起与他们持有的物品相连', '我们的|属于我们的'),
    'their': ('第三方的一组人物和他们的物品画在一起', '他们的|她们的|属于他们的'),
    'myself': ('指向自己去做，而同伴站在一旁', '我自己|我亲自'),
    'yourself': ('箭头绕回正在听话的人，表示由他自己去做', '你自己|你亲自|你们自己'),
    'himself': ('箭头绕回被谈到的男孩本人', '他自己|他亲自'),
    'herself': ('箭头绕回被谈到的女孩本人', '她自己|她亲自'),
    'themselves': ('箭头绕回到同一组人物，由他们自己做', '他们自己|她们自己|他们亲自'),
    'everybody': ('一组人物中，每个人都盖上相同的确认标记', '每个人|每一个人|所有的人|人人'),
    'somebody': ('几个位置中有一个不指定身份的人物轮廓', '某人|某个人|有人|某一个人'),
    'nobody': ('应该有人站的位置画着空轮廓，旁边有叉号', '没有人|无人|一个人也没有'),
    'something': ('一个物件只画出虚线轮廓，具体是什么还未指定', '某物|某件事物|某个东西|某件东西'),
    'everything': ('画框中的每一样东西都画上勾', '一切|所有事物|全部事物|所有东西'),
    'nothing': ('空空的框里没有任何物品', '无事|没有东西|没有任何东西|什么也没有'),
    'here': ('人物身旁的地面位置被圆圈画出', '这里|此处|在这里|在此处'),
    'there': ('人物指向离他较远的一个位置', '在那里|那里|在那儿|那边的地方'),
    'somewhere': ('几个没有指定的位置旁有一个问号', '在某处|某个地方|在某个地方|某处'),
    'this': ('人物伸手指向较近的一个物件', '这个|这一个|这件（近处）'),
    'that': ('人物伸手指向较远的一个物件', '那个|那一个|那件（远处）'),
    'these': ('人物指向近处的一组物件', '这些|这几个|这些东西'),
    'those': ('人物指向远处的一组物件', '那些|那几个|那些东西'),
    'definite': ('再次看到同一组物品时，圈出已经提到过的那一个', '定冠词|特指的冠词'),
    'plural': ('一件物品旁边放着同类的多件物品', '复数的|复数形式|复数|不止一件'),
    'noun': ('同一组图里是具体的人、场所和东西，代表可命名的对象', '名词|名词性的|名词词性'),
    'along': ('运动的箭头顺着一条弯曲的路线延伸', '沿着|顺着|沿着道路|沿着…走'),
    'beside': ('蓝色物件紧挨着黄色物件，彼此处在旁边', '在…旁边|在旁边|在…的旁边|挨着'),
    'direction': ('箭头从原处指向将要到达的地方', '朝向|向|朝着|朝…的方向|向…去'),
    'at': ('指定的位置以一个醒目的标记指出来', '在（具体地点）|在某地点|在一个位置上'),
    'through': ('箭头经过中间的窄道，到达另一边', '经过|经由|经过…之后到另一边|穿行经过'),
    'comparison': ('两个人站在刻度旁，箭头突出一个比较高的人', '比|相比时|作比较时'),
    'able': ('人物顺利完成了动作，旁边画着一个勾', '能够|会做某事|能做|能完成动作|可以做到'),
    'cannot': ('想做的动作被挡住，箭头旁画着叉号', '不能|无法|不能做到|没办法做到'),
    'must': ('任务旁盖着强调必须完成的标记', '必须|务必|一定得|必需这么做'),
    'should': ('给出一项建议做的事，并在它旁边打勾', '应该|应当|理应|建议做'),
    'permission': ('给通过的动作画上许可标记，人物从门口进入', '可以|得到允许|被允许|许可这样做'),
    'inside': ('一本书放在袋子的里面，外面画出袋子的边界', '在…里|在…的里面'),
    'on-top': ('一本书放在桌面上，箭头指向接触的位置', '在…上|贴在…的上面'),
    'linking': ('一个学生的肖像由等号与代表学生的课本配对', '是|就是|作为等同的连接'),
}


def grammar(kind):
    art = scenery('#e7efe9', '#d8e5d7', '#c2d7cc')

    def panel(x,y,w,h,fill=WHITE):
        art.rect((x,y,x+w,y+h),fill,INK,4,radius=11)

    def disk(x,y,r,fill,edge=INK):
        art.ellipse((x-r,y-r,x+r,y+r),fill,edge,3)

    def person(x,y,fill=TEAL,scale=1,female=False):
        if female:
            art.ellipse((x-17*scale,y-39*scale,x+17*scale,y-1*scale),'#5b4b53',INK,2)
        disk(x,y-22*scale,13*scale,TAN)
        art.rect((x-21*scale,y-3*scale,x+21*scale,y+27*scale),fill,INK,3,radius=8)

    def mark(x,y,correct=True):
        if correct:
            art.line([(x-10,y),(x-3,y+8),(x+12,y-11)],TEAL,6)
        else:
            art.line([(x-9,y-10),(x+9,y+10)],CORAL,6)
            art.line([(x-9,y+10),(x+9,y-10)],CORAL,6)

    pronoun_groups={
        'i':('speaker',False,False),'you':('listener',False,False),
        'he':('other',False,False),'she':('other',False,True),'it':('object',False,False),
        'we':('speaker',True,False),'they':('other',True,False),
        'my':('speaker',False,False),'your':('listener',False,False),'his':('other',False,False),
        'her':('other',False,True),'its':('object',False,False),
        'our':('speaker',True,False),'their':('other',True,False),
        'myself':('speaker',False,False),'yourself':('listener',False,False),
        'himself':('other',False,False),'herself':('other',False,True),
        'themselves':('other',True,False),
    }
    if kind in pronoun_groups:
        group, plural, female=pronoun_groups[kind]
        coords={'speaker':130,'listener':244,'other':356,'object':356}
        target=coords[group]
        panel(51,66,377,231)
        if plural:
            art.rect((target-64,154,target+65,240),None,TEAL,4,radius=13)
        elif group!='object':
            art.ellipse((target-35,151,target+35,242),None,TEAL,4)
        for position,x in (('speaker',130),('listener',244),('other',356)):
            if position=='other' and group=='object':
                panel(x-23,167,46,45,GOLD)
                continue
            if position==group and plural:
                person(x-24,197,TEAL,.62,female)
                person(x+24,197,TEAL,.62)
            else:
                person(x,196,TEAL if position==group else BLUE,.79,female and position==group)
        if kind in {'my','your','his','her','its','our','their'}:
            panel(target-23,257,46,27,GOLD)
            art.line([(target,223),(target,251)],TEAL,5)
        elif kind.endswith(('self','selves')):
            curve_points=curve([(target-32,155),(target-67,92),(target+66,92),(target+32,149)])
            art.line(curve_points,CORAL,5)
            arrow(art,curve_points[-4],curve_points[-1],CORAL,5)
        else:
            motif(art,'speech',131,117,.56)
            arrow(art,(164,120),(target,154),CORAL,5)
            if target==130:
                arrow(art,(150,126),(130,154),CORAL,5)
    elif kind in {'this','that','these','those','here','there','somewhere','something','everything','nothing',
                  'everybody','somebody','nobody','plural','noun','definite'}:
        panel(48,75,383,210)
        if kind in {'this','that','these','those','here','there','somewhere'}:
            person(125,204,BLUE,.86)
            distant=kind in {'that','those','there'}
            x=358 if distant else 225
            arrow(art,(151,163),(x-35,185),TEAL,7)
            if kind in {'here','there','somewhere'}:
                for i,a in enumerate((225,292,359)):
                    disk(a,219,14,GOLD if a==x and kind!='somewhere' else '#d3e3d6')
                if kind=='somewhere':
                    motif(art,'question',299,155,.67)
            else:
                for y in ((166,218) if kind in {'these','those'} else (195,)):
                    panel(x-19,y-18,39,36,GOLD)
                disk(225 if distant else 358,230,10,'#d3e3d6',None)
        elif kind in {'everybody','somebody','nobody'}:
            for i,x in enumerate((123,239,355)):
                if kind=='everybody' or kind=='somebody' and i==1:
                    person(x,186,TEAL,.91)
                else:
                    art.ellipse((x-19,147,x+19,224),None,'#a6bbbd',4)
                if kind=='everybody':
                    mark(x,241)
                elif kind=='nobody':
                    mark(x,241,False)
            if kind=='somebody':
                motif(art,'question',312,150,.45)
        elif kind=='definite':
            for x in (128,240,352):
                panel(x-22,154,44,45,GOLD if x==240 else '#b0cbca')
            art.ellipse((198,129,282,228),None,CORAL,5)
            motif(art,'eye',240,248,.38)
        elif kind=='noun':
            person(124,178,TEAL,.78)
            art.polygon([(205,164),(243,130),(285,165),(285,210),(205,210)],TAN,INK,4)
            panel(325,160,57,51,BLUE)
        elif kind=='something':
            panel(201,146,77,76,None)
            motif(art,'question',240,184,.67)
        elif kind=='nothing':
            panel(149,137,181,91,'#e3ecde')
        else:
            objects=(107,260,318,373)
            for x in objects:
                disk(x,177,22,GOLD)
                if kind=='everything':
                    mark(x,230)
            if kind=='plural':
                art.line([(174,119),(174,248)],TEAL,4)
    elif kind in {'along','beside','direction','at','through','comparison','inside','on-top','linking'}:
        panel(45,73,390,215)
        if kind=='along':
            path=curve([(82,222),(166,224),(188,115),(392,166)])
            art.line(path,'#bfd4ca',25)
            art.line(path,TEAL,7)
            arrow(art,path[-5],path[-1],TEAL,7)
        elif kind in {'direction','at','through'}:
            if kind=='through':
                panel(216,107,47,63,TAN)
                panel(216,206,47,57,TAN)
            elif kind=='at':
                panel(292,130,73,87,TAN)
            disk(112,185,19,GOLD)
            arrow(art,(142,185),(365 if kind=='through' else 309,185),TEAL,8)
            if kind=='at':
                disk(311,184,17,CORAL)
        elif kind=='beside':
            panel(159,148,78,77,BLUE)
            panel(258,157,63,61,GOLD)
        elif kind=='inside':
            panel(138,131,204,116,'#b7d7d9')
            art.line(curve([(183,131),(182,64),(294,64),(296,131)]),INK,6)
            panel(192,145,94,77,WHITE)
            art.line([(205,163),(273,163)],TEAL,5)
            art.line([(205,181),(273,181)],TEAL,5)
            art.line([(205,199),(256,199)],TEAL,5)
            art.line([(139,229),(339,229)],TEAL,5)
        elif kind=='on-top':
            panel(155,185,167,21,TAN)
            for x in (172,306):
                art.line([(x,206),(x,257)],INK,6)
            panel(181,124,112,60,BLUE)
            art.line([(197,147),(278,147)],WHITE,5)
            arrow(art,(362,173),(313,187),CORAL,6)
        elif kind=='linking':
            person(134,185,TEAL,1.02)
            for y in (171,194):
                art.line([(218,y),(257,y)],INK,5)
            panel(309,132,64,103,BLUE)
            art.line([(320,162),(362,162)],WHITE,5)
        else:
            person(149,212,BLUE,.97)
            person(306,194,TEAL,1.44)
            art.line([(235,112),(235,241)],INK,4)
            for y in (137,169,199,232):
                art.line([(227,y),(245,y)],INK,3)
            arrow(art,(369,133),(330,154),CORAL,6)
    elif kind in {'able','cannot','must','should','permission'}:
        panel(59,77,362,198)
        person(125,190,BLUE,.89)
        arrow(art,(163,186),(218,186),CORAL if kind=='cannot' else TEAL,6)
        if kind in {'must','should'}:
            motif(art,'list',279,183,.98)
            mark(368,166)
            if kind=='must':
                art.line([(366,123),(366,144)],CORAL,8)
                disk(366,159,4,CORAL,None)
        else:
            panel(244,116,98,112,TAN)
            panel(261,126,61,91,'#c0ddcd')
            if kind=='cannot':
                art.line([(245,147),(341,209)],CORAL,7)
            mark(367,178,kind!='cannot')
    else:
        raise ValueError(kind)
    return art.frame()
