"""Illustrate reviewed changes to meanings that already have an authored scene."""

import json
from pathlib import Path

from PIL import Image, ImageEnhance

from word_image_concepts import motif
from word_image_scenes import BLUE, CORAL, GOLD, INK, TEAL, arrow, curve, scenery


RECIPES = Path(__file__).with_name('word_image_derived.json')


def derived_recipes():
    if not RECIPES.is_file():
        return []
    return json.loads(RECIPES.read_text(encoding='utf-8'))


OPERATION_ALT = {
    'again': '两格重复同一个动作，表示再次发生',
    'before': '时间标记在前，表示这件事预先发生',
    'can': '绿色勾号表示这一动作可以做到',
    'cause': '前面的事件沿箭头引起后面的变化',
    'deny': '红叉表示缺少或否定图中的性质',
    'too': '超出标线的一段表示程度已经过多',
    'without': '右侧原应出现的事物只剩下淡淡的轮廓',
}


def draw_derived(operation, original):
    art = scenery('#e7eee9', '#d8e4da', '#c7d9cf')
    tile = original().convert('RGB')
    if operation in {'again','before','cause','without'}:
        tile.thumbnail((182,153), Image.Resampling.LANCZOS)
        if operation == 'again':
            path = curve([(205,94),(202,52),(281,52),(283,96)])
            art.line(path, TEAL, 5)
            arrow(art,path[-4],path[-1],TEAL,5)
        else:
            if operation == 'before':
                motif(art,'clock',113,174,1)
            elif operation == 'cause':
                art.polygon([(77,208),(91,145),(118,152),(103,214)],GOLD,INK,4)
                art.polygon([(111,213),(132,156),(155,171),(135,226)],BLUE,INK,4)
                art.ellipse((91,164,99,172),INK)
                art.ellipse((129,178,137,186),INK)
            else:
                motif(art,'reject',383,86,.62)
            direction = ((197,180),(258,180))
            arrow(art,*direction,TEAL,6)
        picture = art.frame()
        if operation == 'again':
            picture.paste(tile,(37,111))
            picture.paste(tile,(257,111))
        elif operation == 'without':
            picture.paste(tile,(37,111))
            faded = ImageEnhance.Contrast(tile).enhance(.48)
            pale = Image.new('RGB', faded.size, '#e8eee3')
            picture.paste(Image.blend(faded,pale,.63),(257,111))
        else:
            picture.paste(tile,(257,111))
        return picture
    tile.thumbnail((325,244), Image.Resampling.LANCZOS)
    if operation in {'can','deny'}:
        motif(art, 'check' if operation=='can' else 'reject',387,76,.7)
    else:
        art.line([(115,306),(365,306)],TEAL,4)
        art.line([(115,306),(265,306)],GOLD,12)
        art.line([(266,306),(364,306)],CORAL,12)
        art.line([(266,289),(266,326)],BLUE,4)
    result = art.frame()
    result.paste(tile,((480-tile.width)//2,98 if operation in {'can','deny'} else 52))
    return result
