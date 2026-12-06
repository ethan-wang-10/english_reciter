"""Illustrate categories with several distinct examples."""

from collections.abc import Callable
from functools import partial
from math import cos, pi, sin

from PIL import Image

import word_image_scenes as scenes
from word_image_daily import clothing, profession
from word_image_home import home
from word_image_landforms import landform
from word_image_observation import observation
from word_image_places import place
from word_image_relations import spatial
from word_image_roles import role
from word_image_science import science


def polygon_examples():
    art = scenes.scenery('#e7eee6', '#dbe6d7', '#c7d8c9')
    for x, sides, fill in ((104, 3, scenes.BLUE), (241, 5, scenes.GOLD), (376, 8, scenes.TEAL)):
        points = []
        for vertex in range(sides):
            angle = vertex * 2 * pi / sides - pi / 2
            points.append((x + 54 * cos(angle), 175 + 54 * sin(angle)))
        art.polygon(points, fill, scenes.INK, 4)
    return art.frame()


def collection(*drawings: Callable[[], Image.Image]) -> Image.Image:
    """Keep each example large enough to recognize on a study card."""
    art = scenes.scenery('#ecf1e8', '#dce6d7', '#cbd9ca')
    frame = art.frame()
    tile_width = 184 if len(drawings) == 2 else 138
    tile_height = round(tile_width * scenes.H / scenes.W)
    total_width = len(drawings) * tile_width + (len(drawings) - 1) * 8
    left = (scenes.W - total_width) // 2
    top = (scenes.H - tile_height) // 2
    for i, draw in enumerate(drawings):
        tile = draw().resize((tile_width, tile_height), Image.Resampling.LANCZOS)
        frame.paste(tile, (left + i * (tile_width + 8), top))
    return frame


COLLECTIONS = {
    '动物|各种动物|动物群': ('兔子、鱼和蝴蝶是不同种类的动物', (
        partial(scenes.animal, 'rabbit'), partial(scenes.animal, 'fish'),
        partial(scenes.animal, 'butterfly'),
    )),
    '昆虫|虫类': ('蜜蜂、蝴蝶和甲虫分别展示了昆虫的触角和足', (
        partial(scenes.animal, 'bee'), partial(scenes.animal, 'butterfly'),
        partial(observation, 'antenna'),
    )),
    '哺乳动物|乳哺动物': ('猫、兔子和人都是哺乳动物', (
        partial(scenes.animal, 'cat'), partial(scenes.animal, 'rabbit'),
        partial(observation, 'body'),
    )),
    '蔬菜|青菜|蔬菜类': ('胡萝卜、南瓜和豆类蔬菜摆在一起', (
        partial(scenes.food, 'carrot'), partial(scenes.food, 'pumpkin'), partial(home, 'bean'),
    )),
    '衣服|衣物|服装|服装，服饰|服饰|衣着|一件衣服': ('三件不同款式的衣物', (
        partial(clothing, 'shirt'), partial(clothing, 'pants'), partial(clothing, 'dress'),
    )),
    '包|手提包类': ('不同用途的手提袋和双肩包', (
        partial(scenes.household, 'bag'), partial(scenes.desk_item, 'backpack'),
    )),
    '车辆|交通车辆|陆上车辆': ('自行车、公交车和卡车是车辆的不同例子', (
        partial(scenes.vehicle, 'bicycle'), partial(scenes.vehicle, 'bus'),
        partial(scenes.vehicle, 'truck'),
    )),
    '工作场所|工作地点|工作环境': ('面包店、农场和实验室是三种工作场所', (
        partial(place, 'bakery'), partial(place, 'farm'), partial(science, 'lab'),
    )),
    '设备|设备；装置|仪器设备|仪器装置': ('电脑、发电机和温度计是不同用途的设备', (
        partial(scenes.household, 'computer'), partial(science, 'generator'),
        partial(science, 'thermometer'),
    )),
    '乐器|音乐器具': ('吉他和手铃都能用来演奏音乐', (
        partial(scenes.desk_item, 'guitar'), partial(scenes.household, 'bell'),
    )),
    '水道|水路通道': ('小溪与河流都是水流经过的通道', (
        partial(landform, 'stream'), partial(scenes.landscape, 'river'),
    )),
    '教育工作者|教育人员': ('教师和学校校长是教育工作者的两个例子', (
        partial(profession, 'teacher'), partial(home, 'school-principal'),
    )),
    '知识分子|脑力劳动者': ('研究学者和历史研究者正在查阅各自的资料', (
        partial(role, 'scholar'), partial(role, 'historian'),
    )),
    '症状|病症表现': ('抽筋和发热是两种不同的症状', (
        partial(observation, 'cramp'), partial(observation, 'very-hot'),
    )),
    '人工制品|人工物件|人工制作的物件': ('人制作的杯子、书架和筷子放在一起', (
        partial(home, 'porcelain'), partial(home, 'bookshelf'), partial(home, 'chopsticks'),
    )),
    '算术|算术的': ('并列展示加法、减法和乘法示意图', (
        partial(spatial, 'addition'), partial(spatial, 'subtraction'),
        partial(spatial, 'multiplication'),
    )),
}
