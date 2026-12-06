"""Draw geographic references using checked maps, flags, and landmarks."""

import json
from functools import lru_cache
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw

from word_image_clipart import geometry
from word_image_concepts import motif
from word_image_locations import LOCATION_RECIPES
from word_image_scenes import BLUE, CORAL, GOLD, INK, SCALE, TAN, TEAL, WHITE, curve, scenery, star
from word_image_symbols import render_vector


DATA = Path(__file__).with_name('word_image_geography.json')
CONTEXT_DATA = Path(__file__).with_name('word_image_geography_context.json')


@lru_cache(maxsize=1)
def geography_data():
    if not DATA.is_file():
        return {'land': [], 'recipes': LOCATION_RECIPES}
    data = json.loads(DATA.read_text(encoding='utf-8'))
    data['recipes'].extend(LOCATION_RECIPES)
    return data


@lru_cache(maxsize=1)
def map_context():
    return json.loads(CONTEXT_DATA.read_text(encoding='utf-8'))


def _map(art, bounds, extent, regions, points, lines=(), capital=False, details=False):
    x1, y1, x2, y2 = bounds
    west, south, east, north = extent
    art.rect(bounds,'#b9d8dc',INK,4,radius=10)
    dx=(x2-x1-12)/(east-west)
    dy=(y2-y1-12)/(north-south)

    def locate(longitude, latitude):
        return x1+6+(longitude-west)*dx,y1+6+(north-latitude)*dy

    def visible(path):
        xs,ys=zip(*path)
        return max(xs)>=west and min(xs)<=east and max(ys)>=south and min(ys)<=north

    mask = Image.new('L',art.img.size,255)
    ImageDraw.Draw(mask).rounded_rectangle(art.box((x1+3,y1+3,x2-3,y2-3)),radius=7*SCALE,fill=0)
    base = art.img.copy()
    for ring in geography_data()['land']:
        longitudes, latitudes = zip(*ring)
        if max(latitudes) < south or min(latitudes) > north:
            continue
        if max(longitudes) - min(longitudes) > 180:
            unwrapped = [ring[0]]
            for lon, lat in ring[1:]:
                prior = unwrapped[-1][0]
                lon = prior + (lon-prior+180) % 360 - 180
                unwrapped.append((lon, lat))
            candidates = ([(lon+shift, lat) for lon,lat in unwrapped] for shift in (-360,0,360))
        else:
            candidates = (ring,)
        for outline in candidates:
            xs = [p[0] for p in outline]
            if max(xs) >= west and min(xs) <= east:
                art.polygon([locate(*p) for p in outline],'#8caa8b','#668c75',2)
    if details:
        context = map_context()
        for island in context['islands']:
            if visible(island):
                art.polygon([locate(*p) for p in island],'#8caa8b','#668c75',2)
        for lake in context['lakes']:
            if visible(lake):
                art.polygon([locate(*p) for p in lake],'#b9d8dc','#7daab0',2)
        for border in context['borders']:
            if visible(border):
                art.line([locate(*p) for p in border],'#5d7f71',2)
    for region in regions:
        art.polygon([locate(*p) for p in region],GOLD,TEAL,3)
    for course in lines:
        art.line([locate(*p) for p in course],BLUE,4)
    art.img.paste(base, mask=mask)
    for lon,lat,radius in points:
        if west<=lon<=east and south<=lat<=north:
            x,y=locate(lon,lat)
            art.ellipse((x-radius,y-radius,x+radius,y+radius),None,CORAL,5)
            if capital:
                star(art,x,y,11,GOLD)
            else:
                art.ellipse((x-4,y-4,x+4,y+4),GOLD,INK,2)


def _landmark(art, city):
    x=345
    if city=='london':
        art.rect((x-28,120,x+29,255),TAN,INK,4,radius=3)
        art.polygon([(x-33,120),(x,61),(x+34,120)],BLUE,INK,4)
        art.ellipse((x-17,141,x+19,176),WHITE,INK,3)
        art.line([(x,148),(x,160),(x+11,161)],TEAL,4)
        for dx in (-15,14):
            art.line([(x+dx,199),(x+dx,250)],INK,3)
    elif city in {'shanghai','tokyo','paris'}:
        if city=='shanghai':
            art.line([(x,81),(x,259)],INK,9)
            for a,b,r in ((x,126,17),(x,175,29)):
                art.ellipse((a-r,b-r,a+r,b+r),CORAL,INK,4)
                art.line([(a-r+4,b),(a+r-4,b)],GOLD,5)
            for direction in (-1,1):
                art.line([(x,179),(x+direction*53,259)],TEAL,7)
        else:
            fill=CORAL if city=='tokyo' else TAN
            art.polygon([(x-61,257),(x-27,167),(x-8,83),(x+9,83),
                         (x+27,166),(x+60,257),(x+34,257),(x,220),(x-35,257)],fill,INK,4)
            for y,r in ((139,18),(175,27),(212,38)):
                art.line([(x-r,y),(x+r,y)],WHITE if city=='tokyo' else TEAL,6)
    elif city=='hong-kong':
        for j,(y,w) in enumerate(((135,23),(114,27),(156,23),(93,29))):
            a=279+j*32
            art.rect((a,y,a+w,232),BLUE if j%2 else TAN,INK,3,radius=3)
        art.line(curve([(272,257),(301,227),(362,287),(415,251)]),TEAL,7)
    elif city=='dover':
        art.polygon([(257,161),(293,139),(354,159),(400,151),(421,176),(366,187),(351,248),
                     (260,259)],WHITE,INK,4)
        art.polygon([(257,161),(293,139),(354,159),(400,151),(421,176),(367,186),(310,173)],'#95b28a',INK,3)
        art.line([(346,191),(334,239)],'#9caaa8',4)
        art.line([(280,187),(268,250)],'#9caaa8',4)
        art.line(curve([(302,272),(339,260),(382,282),(420,271)]),BLUE,6)
    elif city=='sydney':
        for x,y,height in ((323,205,83),(350,199,106),(379,205,72)):
            shell=curve([(x-28,y+26),(x-33,y-7),(x-19,y-height*.79),(x+2,y-height),
                         (x+7,y-height*.55),(x+26,y-28),(x+36,y+27)])
            art.polygon(shell,WHITE,INK,3)
        art.polygon([(268,231),(415,231),(408,252),(273,252)],TAN,INK,4)
        art.line([(279,273),(412,273)],BLUE,6)
    elif city=='moscow':
        for j,h in enumerate((53,88,120,88,53)):
            x=278+j*30
            art.rect((x-12,249-h,x+13,249),TAN,INK,3,radius=2)
            dome=curve([(x-18,252-h),(x-20,234-h),(x-1,232-h),(x,214-h),
                        (x+4,231-h),(x+19,239-h),(x+18,252-h)])
            art.polygon(dome,(TEAL,CORAL,GOLD,CORAL,TEAL)[j],INK,3)
        art.rect((262,249,412,260),TEAL,INK,3,radius=2)
    elif city in {'greenwich','trafalgar'}:
        art.rect((286,239,408,254),TAN,INK,3,radius=2)
        if city=='greenwich':
            art.line([(347,76),(347,264)],CORAL,5)
            art.rect((293,140,400,221),WHITE,INK,3,radius=5)
            art.ellipse((324,153,371,200),WHITE,INK,3)
            art.line([(348,159),(348,177),(361,177)],TEAL,3)
        else:
            art.rect((339,113,353,237),TAN,INK,3)
            art.line([(333,111),(360,111)],TEAL,6)
            art.ellipse((342,83,352,93),BLUE,INK,2)
            art.line([(348,94),(346,106)],INK,7)
    elif city in {'chamonix','zermatt'}:
        peaks = [(263,256),(327,126),(352,158),(377,101),(425,256)] if city=='chamonix' else [
            (269,256),(334,121),(367,99),(415,256)]
        art.polygon(peaks,BLUE,INK,4)
        if city=='zermatt':
            art.polygon([(313,161),(334,121),(367,99),(384,151),(349,139),(330,165)],WHITE,INK,3)
        else:
            art.polygon([(352,158),(377,101),(399,169),(380,155),(366,174)],WHITE,INK,3)
    else:
        art.polygon([(276,255),(310,150),(337,179),(362,116),(420,256)],BLUE,INK,4)
        art.polygon([(345,151),(362,116),(386,173),(364,156)],WHITE,INK,3)


def _flag(art, code, center, width):
    height=width/{'us':1.9, 'in':1.5, 'ch':1, 'gb-sct':5/3}[code]
    left=center-width/2
    top=185-height/2
    if code=='us':
        for stripe in range(13):
            y=top+stripe*height/13
            art.rect((left,y,left+width,y+height/13),'#B31942' if stripe%2==0 else '#ffffff')
        canton_width=width*.4
        canton_height=height*7/13
        art.rect((left,top,left+canton_width,top+canton_height),'#0A3161')
        for row in range(9):
            count=6 if row%2==0 else 5
            for column in range(count):
                a=left+(column+(.5 if count==6 else 1))*canton_width/6
                b=top+(row+.5)*canton_height/9
                radius=height*.031
                vertices=[
                    (a+radius*(1 if i%2==0 else .382)*cos(i*pi/5-pi/2),
                     b+radius*(1 if i%2==0 else .382)*sin(i*pi/5-pi/2))
                    for i in range(10)
                ]
                art.polygon(vertices,'#ffffff')
    elif code=='in':
        for stripe,color in enumerate(('#FF671F','#FFFFFF','#046A38')):
            y=top+stripe*height/3
            art.rect((left,y,left+width,y+height/3),color)
        radius=height*.126
        navy='#06038D'
        art.ellipse((center-radius,185-radius,center+radius,185+radius),None,navy,2)
        for i in range(24):
            angle=i*pi/12
            art.line([(center,185),(center+radius*cos(angle),185+radius*sin(angle))],navy,1)
        art.ellipse((center-2.5,182.5,center+2.5,187.5),navy)
    elif code=='ch':
        a=height/2
        art.rect((center-a,185-a,center+a,185+a),'#FF0000')
        art.rect((center-height*.094,185-height*.3,center+height*.094,185+height*.3),'#FFFFFF')
        art.rect((center-height*.3,185-height*.094,center+height*.3,185+height*.094),'#FFFFFF')
    else:
        right=left+width
        bottom=top+height
        art.rect((left,top,right,bottom),'#005EB8')
        a,b=width*.1,height*.125
        art.polygon([(left,top),(left+a,top),(right,bottom-b),(right,bottom),
                     (right-a,bottom),(left,top+b)],WHITE)
        art.polygon([(right,top),(right-a,top),(left,bottom-b),(left,bottom),
                     (left+a,bottom),(right,top+b)],WHITE)


def draw_geography(code):
    recipe=next(row for row in geography_data()['recipes'] if row['id']==code)
    art=scenery('#e8eff0','#d9e6e4','#c3d8d7')
    points=recipe.get('points',[])
    if recipe.get('flag'):
        context=recipe.get('context')
        center=318 if context else 240
        if context:
            motif(art, 'speech' if context=='language' else 'person', 123,177,1.3)
        flag_code=code if code=='gb-sct' else code.split('-',1)[0]
        if flag_code in {'us','in','ch','gb-sct'}:
            _flag(art,flag_code,center,205 if context else 190 if flag_code=='ch' else 264)
            return art.frame()
        flag=render_vector(geometry(recipe['flag'], recolor=False))
        flag.thumbnail((205,154) if context else (264,198),Image.Resampling.LANCZOS)
        result=art.frame()
        result.paste(flag,(center-flag.width//2,185-flag.height//2),flag)
        return result
    if recipe.get('coordinate'):
        radius=108
        art.ellipse((240-radius,181-radius,240+radius,181+radius),BLUE,INK,4)
        for offset in (-65,-33,0,33,65):
            height=(radius*radius-offset*offset)**.5
            points_at_latitude=[(240+height*cos(i*pi/70),181+offset+24*sin(i*pi/70)) for i in range(71)]
            art.line(points_at_latitude,TEAL,3)
        for w in (42,81):
            art.ellipse((240-w,73,240+w,289),None,TEAL,3)
        if recipe['coordinate']=='longitude':
            art.ellipse((189,73,291,289),None,CORAL,7)
        else:
            offset=0 if recipe['coordinate']=='equator' else -47
            width=(radius*radius-offset*offset)**.5
            path=[(240+width*cos(i*pi/100),181+offset+23*sin(i*pi/100)) for i in range(101)]
            art.line(path,CORAL,7)
    elif recipe.get('city'):
        _map(art,(45,87,245,258),recipe['extent'],[],points,details=recipe.get('details',False))
        _landmark(art,recipe['city'])
    else:
        _map(art,(44,73,436,289),recipe.get('extent',[-179,-64,179,84]),recipe.get('regions',[]),points,
             recipe.get('lines',()),recipe.get('mark')=='capital',recipe.get('details',False))
    return art.frame()
