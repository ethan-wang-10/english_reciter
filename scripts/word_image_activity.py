"""Original scene drawings for relationships, abstract actions, and movement."""

from math import cos, pi, sin

from word_image_concepts import motif
from word_image_scenes import (
    BLUE, CORAL, GOLD, GREEN, INK, TAN, TEAL, VIOLET, WHITE,
    arrow, curve, person, scenery, star,
)


def activity(kind):
    art = scenery('#edf0e4', '#dfe7d2', '#ccd7be')

    def dot(x, y, radius=16, color=GOLD):
        art.ellipse((x-radius,y-radius,x+radius,y+radius),color,INK,3)

    def panel(x,y,w,h,color=WHITE):
        art.rect((x,y,x+w,y+h),color,INK,3,radius=8)

    def check(x,y,color=TEAL):
        art.line([(x-14,y),(x-4,y+12),(x+16,y-11)],color,6)

    def cross(x,y,color=CORAL):
        art.line([(x-12,y-12),(x+12,y+12)],color,6)
        art.line([(x-12,y+12),(x+12,y-12)],color,6)

    if kind in {'support','mitigate','restrain','comply','violate','control','force','adjust','equalize',
                'avoid','restrict','conceal','exclude','include','contain','attain','sustain'}:
        if kind == 'support':
            art.polygon([(101,164),(378,164),(365,202),(115,202)],BLUE,INK,4)
            for x in (143,337):
                panel(x-14,200,28,85,TAN)
                arrow(art,(x,272),(x,214),TEAL,6)
            dot(241,135,27)
        elif kind == 'mitigate':
            dot(189,105,30,BLUE)
            arrow(art,(189,142),(189,204),CORAL,8)
            art.polygon(curve([(135,232),(153,199),(213,212),(243,231),
                               (256,277),(165,285),(135,247)]),GOLD,INK,4)
            art.line([(114,273),(375,273)],TEAL,5)
            arrow(art,(274,234),(351,235),TEAL,4)
        elif kind in {'restrain','restrict','force','control','sustain'}:
            panel(109,216,274,51,'#d5e3d6')
            dot(217,198,32,BLUE)
            end=273 if kind in {'restrain','restrict'} else 350
            arrow(art,(258,184),(end+26,184),TEAL,7)
            if kind in {'restrain','restrict'}:
                art.line([(287,135),(287,267)],CORAL,13)
                if kind=='restrict':
                    art.line([(148,136),(148,267)],CORAL,8)
            elif kind in {'force','control'}:
                art.line([(128,177),(169,184),(187,189)],TAN,18)
                if kind=='control':
                    art.line([(163,157),(236,156),(261,141)],VIOLET,8)
            elif kind=='sustain':
                for x in (186,250,314):
                    art.line([(x,269),(x,304)],TAN,8)
        elif kind in {'comply','violate','avoid'}:
            art.line([(78,227),(402,227)],TEAL,5)
            art.line([(78,157),(402,157)],TEAL,3)
            if kind=='comply':
                dot(234,194,22,BLUE)
                arrow(art,(270,195),(355,195),TEAL,6)
                check(370,113)
            elif kind=='violate':
                dot(232,181,24,BLUE)
                arrow(art,(262,197),(335,247),CORAL,7)
                cross(365,271)
            else:
                panel(206,158,63,80,TAN)
                dot(120,202,19,BLUE)
                path=curve([(143,202),(162,121),(278,110),(348,170)])
                art.line(path,TEAL,7)
                arrow(art,path[-6],path[-1],TEAL,6)
        elif kind in {'adjust','equalize'}:
            panel(72,102,336,170,WHITE)
            for i,y in enumerate((144,187,230)):
                art.line([(97,y),(383,y)],'#93aca1',5)
                dot(239 if kind=='equalize' else (173,282,218)[i],y,13,TEAL)
            if kind=='adjust':
                arrow(art,(254,132),(287,132),CORAL,5)
        elif kind in {'contain','include','exclude','conceal'}:
            if kind=='conceal':
                panel(137,119,194,150,TEAL)
                dot(162,248,12,GOLD)
                art.line([(151,145),(316,145)],'#a8c5b9',5)
            else:
                panel(111,119,257,152,WHITE)
                for x,y in ((154,184),(192,218),(246,167)):
                    dot(x,y,16,BLUE)
                if kind=='contain':
                    dot(288,218,16)
                else:
                    dot(369,158,15)
                    if kind=='include':
                        arrow(art,(391,222),(302,220),TEAL,7)
                    else:
                        arrow(art,(302,221),(396,220),CORAL,7)
        else:
            panel(101,146,268,114,WHITE)
            art.line([(131,226),(350,175)],TEAL,7)
            for x,y in ((136,227),(198,213),(261,198)):
                dot(x,y,12,BLUE)
            star(art,344,179,29)
            check(375,117)
    elif kind in {'appear','disappear','alter','improve','deteriorate','adapt','manufacture','decorate',
                  'remove','dismantle','fertilize','recover','speed-up','predict','clarify','prohibit'}:
        frame1=(81,121,127,137)
        frame2=(279,121,127,137)
        panel(*frame1)
        panel(*frame2)
        arrow(art,(211,193),(268,193),TEAL,7)
        if kind in {'appear','disappear'}:
            target=342 if kind=='appear' else 143
            star(art,target,190,42)
            alt=143 if kind=='appear' else 342
            art.ellipse((alt-37,152,alt+37,226),None,'#b8ccbd',4)
        elif kind=='alter':
            dot(142,191,35,BLUE)
            art.polygon([(341,148),(386,225),(296,225)],CORAL,INK,4)
        elif kind in {'improve','deteriorate'}:
            great=342 if kind=='improve' else 142
            low=142 if kind=='improve' else 342
            star(art,great,193,42)
            star(art,low,193,27,'#acbeb1')
            if kind=='deteriorate':
                cross(366,157)
        elif kind=='adapt':
            dot(141,191,28,BLUE)
            art.polygon([(300,144),(381,144),(381,236),(300,236),(300,213),(327,191),(300,169)],
                        '#b9d5c3',INK,4)
            art.polygon([(311,170),(337,191),(311,213)],BLUE,INK,3)
        elif kind=='manufacture':
            motif(art,'tool',142,194,.64)
            motif(art,'gears',342,197,.68)
        elif kind=='decorate':
            panel(103,153,82,79,'#b7d4ca')
            panel(302,153,82,79,'#b7d4ca')
            star(art,343,190,29,GOLD)
        elif kind in {'remove','dismantle'}:
            panel(106,151,74,79,BLUE)
            if kind=='dismantle':
                motif(art,'fragment',344,191,.8)
            else:
                cross(343,194)
        elif kind=='fertilize':
            motif(art,'sprout',143,192,.73)
            motif(art,'plant',342,191,.76)
            for x,y in ((312,234),(328,234),(350,236),(366,234)):
                dot(x,y,3,TAN)
        elif kind=='recover':
            motif(art,'broken-shield',142,191,.8)
            motif(art,'shield',344,191,.8)
        elif kind=='speed-up':
            arrow(art,(110,188),(175,188),BLUE,6)
            arrow(art,(293,188),(384,188),CORAL,10)
            art.line([(286,224),(344,224)],CORAL,5)
        elif kind=='predict':
            motif(art,'chart',141,191,.75)
            motif(art,'calendar',342,190,.72)
            star(art,356,170,12)
        elif kind=='clarify':
            motif(art,'question',142,191,.72)
            motif(art,'eye',343,190,.75)
            check(376,225)
        else:
            art.line([(110,190),(176,190)],TEAL,7)
            art.line([(342,145),(342,233)],CORAL,7)
            art.ellipse((304,152,380,229),None,CORAL,6)
    elif kind in {'give','obtain','store','return','earn','purchase','share','arrive','live','work','enroll',
                  'survey','design','show','practice','review','calculate','interpret','resist'}:
        a,b = {
            'give':('tool','person'), 'obtain':('star','person'), 'store':('coins','jar'),
            'return':('person','mail'), 'earn':('tool','coins'), 'purchase':('coins','price'),
            'share':('document','group'), 'arrive':('person','target'), 'live':('person','house'),
            'work':('person','tool'), 'enroll':('person','list'), 'survey':('lens','chart'),
            'design':('question','document'), 'show':('document','eye'), 'practice':('document','target'),
            'review':('document','lens'), 'calculate':('measure','chart'), 'interpret':('document','speech'),
            'resist':('shield','reject'),
        }[kind]
        for x,n in ((125,a),(353,b)):
            if n=='house':
                art.rect((293,166,412,249),TAN,INK,4,radius=8)
                art.polygon([(276,174),(354,105),(428,174)],CORAL,INK,4)
                art.rect((342,203,368,249),WHITE,INK,3,radius=3)
            else:
                motif(art,n,x,188,1.24)
        arrow(art,(214,189),(270,189),TEAL,7)
    elif kind in {'persuade','apologize','forgive','celebrate','acknowledge','entice','suspect','deceive',
                  'annoy','mock','admire','encourage','disturb','appreciate','compromise','call-for','propose',
                  'admit','reject','favor','reconcile','greet','defy','hush','comfort'}:
        intense = kind in {'annoy','mock','deceive','defy','reject','disturb'}
        marks = {
            'persuade':('speech','check'), 'apologize':('speech','heart'),
            'forgive':('reject','heart'), 'celebrate':('star','check'), 'acknowledge':('speech','check'),
            'entice':('star','target'), 'suspect':('eye','question'), 'deceive':('mask','speech'),
            'annoy':('loud','reject'), 'mock':('speech','reject'), 'admire':('eye','heart'),
            'encourage':('heart','star'), 'disturb':('loud','question'), 'appreciate':('heart','check'),
            'compromise':('question','handshake'), 'call-for':('loud','speech'), 'propose':('speech','star'),
            'admit':('reject','check'), 'reject':('speech','reject'), 'favor':('star','heart'),
            'reconcile':('reject','handshake'), 'greet':('person','handshake'), 'defy':('shield','reject'),
            'hush':('loud','silent'), 'comfort':('drop','heart'),
        }
        person(art,104,126,1,BLUE,'#d0a084','#3e3c48',heated=intense)
        person(art,385,127,-1,CORAL,'#be8c72','#3f3a46',heated=kind=='defy')
        for x,mark in zip((200,281),marks[kind],strict=True):
            motif(art,mark,x,116,.55)
        arrow(art,(196,203),(287,203),CORAL if intense else TEAL,6)
    else:
        raise ValueError(kind)
    return art.frame()


def movement(kind):
    art = scenery('#e8f0ec', '#dbe6d4', '#c5d7c5')
    posture = {
        'walk': ((221,144),(229,209),(207,254),(174,298),(257,258),(284,300),(192,179),(160,205),(258,191),(278,211)),
        'run': ((234,130),(209,200),(178,237),(142,226),(251,235),(284,283),(200,158),(175,192),(267,152),(288,132)),
        'crawl': ((230,175),(181,199),(160,237),(130,240),(223,235),(244,245),(257,198),(275,232),(194,217),(185,249)),
        'climb': ((249,131),(230,198),(207,235),(175,235),(248,250),(235,284),(216,158),(196,143),(273,113),(283,97)),
        'swim': ((244,183),(187,192),(144,205),(112,200),(162,226),(119,232),(259,158),(296,143),(281,192),(315,192)),
        'sit': ((221,99),(222,199),(267,206),(266,274),(240,207),(239,273),(196,151),(233,197),(246,154),(262,194)),
        'stand': ((239,116),(239,197),(220,249),(213,301),(259,250),(266,301),(196,179),(175,207),(282,177),(306,207)),
        'lie': ((148,210),(222,227),(265,229),(322,235),(266,248),(322,253),(186,252),(228,267),(185,195),(222,212)),
        'bend': ((259,133),(225,205),(211,252),(194,291),(249,248),(270,295),(294,156),(324,186),(278,187),(306,204)),
        'carry': ((213,108),(221,196),(195,247),(160,293),(247,240),(288,286),(241,165),(298,175),(239,186),(289,204)),
        'throw': ((196,98),(190,191),(173,252),(147,292),(229,242),(265,290),(217,117),(272,102),(149,164),(122,194)),
        'catch': ((195,105),(203,199),(171,248),(144,290),(241,245),(285,287),(229,150),(284,135),(228,168),(287,165)),
        'dance': ((238,103),(233,193),(202,239),(175,263),(258,227),(298,277),(200,140),(154,109),(271,127),(308,91)),
        'wave': ((232,119),(236,197),(220,253),(218,299),(253,255),(254,300),(191,170),(173,198),(275,127),(299,100)),
        'kneel': ((235,112),(235,188),(209,238),(173,248),(260,228),(287,251),(198,157),(193,203),(267,154),(289,195)),
    }[kind]
    torso,hip,leg1,foot1,leg2,foot2,arm1,hand1,arm2,hand2=posture
    hx,hy=torso
    hx,hy=(hx+34,hy-21) if kind in {'swim','crawl','lie'} else (hx,hy-37)
    if kind=='sit':
        art.line([(180,195),(255,195),(255,289)],TAN,10)
    elif kind=='climb':
        art.line([(286,83),(286,291)],TAN,8)
        for y in (117,158,199,240,281):
            art.line([(261,y),(311,y)],TAN,7)
    elif kind=='lie':
        art.rect((100,260,386,287),TAN,INK,4,radius=9)
    for points in ((hip,leg1,foot1),(hip,leg2,foot2)):
        art.line(points,TEAL,18)
    art.line([torso,hip],BLUE,29)
    for points in ((torso,arm1,hand1),(torso,arm2,hand2)):
        art.line(points,'#d3a486',12)
    art.ellipse((hx-24,hy-24,hx+24,hy+24),'#d8aa8c',INK,3)
    if kind=='carry':
        art.rect((273,130,343,207),GOLD,INK,4,radius=5)
        art.line([(283,143),(332,143)],TAN,4)
    if kind in {'throw','catch'}:
        ball=(346,93) if kind=='throw' else (317,156)
        art.ellipse((ball[0]-16,ball[1]-16,ball[0]+16,ball[1]+16),CORAL,INK,3)
        arrow(art,(291,102),(325,92),TEAL,5) if kind=='throw' else arrow(art,(373,126),(334,147),TEAL,5)
    if kind=='swim':
        for y in (207,239,268):
            art.line(curve([(54,y),(133,y-22),(179,y+19),(240,y),
                            (313,y-21),(359,y+21),(424,y)]),BLUE,5)
    elif kind in {'walk','run','crawl'}:
        arrow(art,(315,251),(392,251),TEAL,6)
        if kind=='run':
            for y in (149,177,203):
                art.line([(71,y),(114,y)],CORAL,4)
    elif kind=='dance':
        for x,y in ((123,174),(346,134),(365,202)):
            star(art,x,y,13)
    elif kind=='wave':
        art.line([(312,73),(326,67),(333,79)],GOLD,5)
        art.line([(325,97),(339,91),(346,103)],GOLD,5)
    return art.frame()
