"""Hand-drawn diagrams for logical relationships and school concepts."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_scenes import (
    BLUE, CORAL, GOLD, INK, TAN, TEAL, WHITE,
    arrow, curve, scenery, star,
)


def logic(kind):
    art = scenery('#edf1e7', '#dce7d5', '#cadacb')

    def dot(x, y, radius=20, color=GOLD):
        art.ellipse((x-radius,y-radius,x+radius,y+radius),color,INK,3)

    def card(x,y,w,h,fill=WHITE):
        art.rect((x,y,x+w,y+h),fill,INK,3,radius=8)

    def check(x,y):
        art.line([(x-11,y),(x-3,y+9),(x+12,y-8)],TEAL,5)

    def cross(x,y):
        art.line([(x-10,y-10),(x+10,y+10)],CORAL,5)
        art.line([(x-10,y+10),(x+10,y-10)],CORAL,5)

    if kind in {'and','or','both','neither','either','only','also','not-all','none','all','each',
                'any','another','whichever','instead','alternative','several','same','less','more'}:
        if kind in {'and','or','both','neither','either','only','instead','alternative','same'}:
            for x in (104,277):
                card(x,114,103,145)
            dot(156,169,23,BLUE)
            dot(328,169,23,BLUE if kind=='same' else GOLD)
            if kind in {'and','both'}:
                for x in (156,328):
                    check(x,222)
                if kind=='and':
                    art.line([(222,177),(258,177)],TEAL,6)
                    art.line([(241,159),(241,195)],TEAL,6)
                else:
                    art.line([(128,280),(354,280)],TEAL,5)
            elif kind=='neither':
                cross(156,225)
                cross(328,225)
            elif kind in {'either','only','instead'}:
                check(328,225)
                if kind!='either':
                    cross(156,225)
                if kind=='instead':
                    arrow(art,(208,175),(275,175),TEAL,6)
            elif kind in {'or','alternative'}:
                dot(241,89,5,TEAL)
                arrow(art,(238,94),(198,120),TEAL,4)
                arrow(art,(244,94),(281,121),TEAL,4)
                if kind=='alternative':
                    check(328,226)
            else:
                art.line([(222,170),(262,170)],TEAL,5)
                art.line([(222,192),(262,192)],TEAL,5)
        else:
            card(76,106,328,161)
            included = {
                'also':(0,1,2,3), 'not-all':(0,1,3),'none':(), 'all':(0,1,2,3,4),
                'each':(0,1,2,3,4), 'any':(1,), 'another':(0,3),'whichever':(4,),
                'several':(0,2,4),'less':(0,1),'more':(0,1,2,3),
            }[kind]
            for i in range(5):
                x=116+i*62
                selected=i in included
                dot(x,164,17,TEAL if selected else '#d0ddd0')
                if kind=='each' or kind in {'any','whichever'} and selected:
                    check(x,223)
                elif kind in {'none','not-all'} and not selected:
                    cross(x,223)
                elif kind in {'also','another'} and i==3:
                    star(art,x,222,16,GOLD)
    elif kind in {'because','result','although','unless','if','perhaps','certain','impossible','possible',
                  'why','as-long-as','whether','contrast','versus'}:
        card(80,124,124,131)
        card(276,124,124,131)
        if kind in {'because','result'}:
            motif(art,'rain',142,183,.76)
            motif(art,'water',337,183,.79)
            arrow(art,(207,191),(269,191),TEAL,7)
            if kind=='because':
                star(art,143,289,17)
            else:
                star(art,339,289,17)
        elif kind=='although':
            motif(art,'storm',143,183,.67)
            motif(art,'unlock',335,183,.76)
            arrow(art,(208,189),(269,189),TEAL,7)
            check(338,284)
        elif kind in {'unless','if','as-long-as'}:
            motif(art,'lock',142,186,.8)
            motif(art,'unlock',338,187,.8)
            arrow(art,(209,191),(269,191),CORAL if kind=='unless' else TEAL,6)
            if kind=='unless':
                cross(143,283)
            else:
                check(340 if kind=='as-long-as' else 241,99)
        elif kind in {'certain','impossible','possible','perhaps','whether','why'}:
            motif(art,'question',143,186,.79)
            motif(art,{'certain':'check','impossible':'reject','possible':'check',
                       'perhaps':'star','whether':'question','why':'lens'}[kind],338,184,.8)
            arrow(art,(209,192),(270,192),TEAL if kind in {'certain','possible','why'} else CORAL,6)
            if kind=='certain':
                check(343,284)
        else:
            dot(144,185,37,BLUE)
            art.polygon([(339,144),(382,224),(294,224)],CORAL,INK,3)
            if kind=='versus':
                arrow(art,(213,175),(267,175),TEAL,6)
                arrow(art,(267,211),(213,211),CORAL,6)
            else:
                art.line([(239,153),(239,232)],INK,4)
    elif kind in {'past','present','future','before','after','until','since','during','already','yet','immediate',
                  'brief','permanent','temporary','simultaneous','eventual','later','formerly','early','late'}:
        card(54,94,373,198)
        points=(100,173,247,320,385)
        arrow(art,(83,199),(407,199),TEAL,6)
        for x in points:
            art.line([(x,188),(x,210)],INK,3)
        marks={
            'past':((100,176,CORAL),),'present':((247,176,GOLD),),'future':((385,176,BLUE),),
            'before':((100,176,CORAL),(247,176,BLUE)),'after':((247,176,BLUE),(385,176,CORAL)),
            'until':((320,176,CORAL),),'since':((100,176,CORAL),(385,176,BLUE)),
            'during':((173,176,CORAL),(320,176,CORAL)),'already':((173,176,GOLD),),'yet':((385,176,'#d8e6db'),),
            'immediate':((247,176,CORAL),(276,176,GOLD)),'brief':((242,176,GOLD),(272,176,GOLD)),
            'permanent':((100,176,BLUE),(385,176,BLUE)),'temporary':((173,176,BLUE),(247,176,CORAL)),
            'simultaneous':((247,168,CORAL),(247,231,GOLD)),'eventual':((385,176,GOLD),),
            'later':((320,176,BLUE),),'formerly':((100,176,GOLD),),'early':((100,176,BLUE),),'late':((385,176,CORAL),),
        }[kind]
        for x,y,color in marks:
            dot(x,y,11,color)
        intervals={'until':(99,320),'since':(99,385),'during':(173,320),
                   'brief':(242,272),'permanent':(100,385),'temporary':(173,247)}
        if kind in intervals:
            a,b=intervals[kind];art.line([(a,247),(b,247)],CORAL,6)
        if kind=='already':
            check(172,249)
        elif kind=='eventual':
            star(art,385,248,15)
        elif kind in {'early','late','past','future','present'}:
            motif(art,'clock',marks[0][0],251,.38)
    else:
        raise ValueError(kind)
    return art.frame()


def spatial(kind):
    art=scenery('#e7efe9','#d9e5d8','#c1d8cb')

    def circle(x,y,r,fill=BLUE):
        art.ellipse((x-r,y-r,x+r,y+r),fill,INK,4)

    if kind in {'sphere','cone','cylinder','cube','hemisphere','oval-solid','torus','ring','disc','arch'}:
        if kind in {'sphere','oval-solid','hemisphere'}:
            if kind=='hemisphere':
                half=curve([(129,242),(129,92),(351,92),(351,242)])
                art.polygon(half,BLUE,INK,4)
                art.ellipse((129,222,351,268),'#b4d6d9',INK,4)
                art.line(curve([(170,231),(174,187),(194,146),(228,132)]),WHITE,4)
            else:
                w,h=(106,106) if kind=='sphere' else (128,76)
                art.ellipse((240-w,190-h,240+w,190+h),BLUE,INK,4)
                art.ellipse((240-w*.97,166,240+w*.97,216),None,'#aad2d4',4)
                art.ellipse((202,190-h*.96,277,190+h*.96),None,'#aad2d4',4)
        elif kind=='cylinder':
            art.polygon([(145,119),(335,119),(335,247),(145,247)],BLUE,INK,4)
            art.ellipse((145,218,335,274),BLUE,INK,4)
            art.ellipse((145,91,335,147),'#b4d6d9',INK,4)
            art.line([(169,155),(169,235)],WHITE,5)
        elif kind=='cone':
            art.polygon([(240,73),(126,241),(354,241)],GOLD,INK,4)
            art.ellipse((126,214,354,268),GOLD,INK,4)
            art.line([(224,101),(154,216)],'#ffe8ac',5)
        elif kind=='cube':
            art.polygon([(131,130),(241,79),(350,128),(350,239),(241,285),(131,238)],BLUE,INK,4)
            art.polygon([(131,130),(241,79),(350,128),(241,179)],'#bfdddc',INK,4)
            art.line([(241,179),(241,285)],INK,4)
        elif kind in {'torus','ring'}:
            art.ellipse((119,110,361,278),GOLD,INK,4)
            art.ellipse((174,150,306,237),'#e7efe9',INK,4)
            if kind=='torus':
                art.line(curve([(122,184),(154,269),(328,273),(357,188)]),TAN,6)
        elif kind=='disc':
            art.ellipse((122,148,358,251),BLUE,INK,4)
            art.line(curve([(130,196),(167,248),(312,246),(348,197)]),'#a9cecf',6)
        else:
            outer=curve([(111,262),(111,74),(369,73),(369,262)])
            inner=curve([(318,262),(318,150),(162,149),(162,262)])
            art.polygon([*outer,*inner],TAN,INK,4)
    elif kind in {'axis','angle','acute','obtuse','vertex','edge','surface','area','circumference','radius','diameter',
                  'tangent','horizontal','vertical','diagonal','coordinate','slope','right-angle','curve','straight',
                  'arc'}:
        art.rect((62,72,418,289),WHITE,INK,4,radius=13)
        if kind in {'axis','coordinate','slope'}:
            arrow(art,(101,251),(382,251),TEAL,5)
            arrow(art,(102,250),(102,99),TEAL,5)
            if kind=='coordinate':
                art.line([(103,155),(285,155),(285,247)],'#9cbbb6',3)
                circle(285,155,12,GOLD)
            elif kind=='slope':
                art.line([(129,238),(369,126)],CORAL,7)
        elif kind in {'angle','acute','obtuse','right-angle','vertex'}:
            a=(124,119)
            if kind=='obtuse':
                a=(111,147)
            elif kind=='acute':
                a=(263,114)
            elif kind=='right-angle':
                a=(239,113)
            art.line([a,(239,230),(374,230)],TEAL,7)
            theta={'angle':-2.35,'vertex':-2.35,'acute':-1.34,'obtuse':-2.56,'right-angle':-pi/2}[kind]
            path=[(239+44*cos(i*theta/30),230+44*sin(i*theta/30)) for i in range(31)]
            art.line(path,CORAL,5)
            if kind=='vertex':
                circle(239,229,11,GOLD)
        elif kind in {'edge','area','surface'}:
            art.polygon([(150,115),(333,115),(333,246),(150,246)],'#bad6cc',INK,4)
            if kind=='edge':
                art.line([(150,115),(150,246)],CORAL,8)
            else:
                for k in range(5):
                    x=161+29*k
                    art.line([(x,235),(x+23,127)],'#89bab2',3)
                if kind=='surface':
                    arrow(art,(369,154),(310,170),CORAL,5)
        elif kind in {'circumference','radius','diameter','tangent'}:
            circle(239,182,69,'#c0ddd5')
            if kind=='circumference':
                art.ellipse((169,111,309,253),None,CORAL,7)
            elif kind=='tangent':
                art.line([(97,112),(380,112)],CORAL,6)
                circle(239,112,7,GOLD)
            else:
                art.line([(170 if kind=='diameter' else 239,183),(307,183)],CORAL,7)
                circle(239,183,6,GOLD)
        elif kind=='arc':
            art.line(curve([(116,217),(191,106),(289,106),(364,217)]),TEAL,9)
        elif kind=='curve':
            art.line(curve([(113,193),(176,84),(244,283),(362,174)]),TEAL,9)
        else:
            endpoints={'horizontal':((108,179),(375,179)),'vertical':((239,100),(239,261)),
                       'diagonal':((129,239),(351,119)),'straight':((115,209),(375,143))}[kind]
            if kind=='diagonal':
                art.rect((129,119,351,239),None,'#a7c9c1',4)
            art.line(endpoints,TEAL,9)
    elif kind in {'addition','subtraction','multiplication','division','percentage','fraction','zero','equal-op','unequal'}:
        art.rect((59,90,421,276),WHITE,INK,4,radius=16)
        a,b,c={
            'addition':(2,3,5),'subtraction':(5,2,3),'multiplication':(2,2,4),'division':(4,2,2),
            'percentage':(4,5,0),'fraction':(2,4,0),'zero':(0,0,0),'equal-op':(3,0,3),'unequal':(2,0,3),
        }[kind]
        if kind=='percentage':
            for row in range(10):
                for column in range(10):
                    x,y=158+17*column,103+15*row
                    art.rect((x,y,x+14,y+12),TEAL if row>=2 else '#dce9dd',INK,1,radius=2)
        elif kind=='fraction':
            for i in range(b):
                art.rect((103+i*55,153,151+i*55,210),TEAL if i<a else '#dce9dd',INK,3,radius=4)
        elif kind=='zero':
            art.ellipse((193,122,287,241),None,TEAL,9)
        else:
            for x,n,col in ((109,a,BLUE),(213,b,GOLD),(354,c,TEAL)):
                for i in range(n):
                    xx=x+18*(i%2); yy=148+31*(i//2)
                    circle(xx,yy,9,col)
            if kind in {'addition','subtraction','multiplication','division'}:
                x=169
                if kind in {'addition','subtraction','division'}:
                    art.line([(x-11,172),(x+11,172)],INK,5)
                if kind=='addition':
                    art.line([(x,160),(x,184)],INK,5)
                elif kind=='multiplication':
                    art.line([(x-9,161),(x+9,183)],INK,5)
                    art.line([(x-9,183),(x+9,161)],INK,5)
                elif kind=='division':
                    circle(x,154,3);circle(x,190,3)
            symbol=272 if b else 224
            art.line([(symbol-13,164),(symbol+13,164)],INK,4)
            art.line([(symbol-13,184),(symbol+13,184)],INK,4)
            if kind=='unequal':
                art.line([(symbol-13,193),(symbol+13,154)],CORAL,4)
    else:
        raise ValueError(kind)
    return art.frame()
